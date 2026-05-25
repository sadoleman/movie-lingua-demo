import streamlit as st
import os
import ffmpeg

st.title("🎬 MovieLingua Lite")

# ----------------------------
# AUDIO EXTRACTION
# ----------------------------
def extract_audio(video_path):
audio_path = video_path.rsplit(".", 1)[0] + ".mp3"
ffmpeg.input(video_path).output(audio_path).run(overwrite_output=True)
return audio_path


# ----------------------------
# SAFE TRANSCRIBE (NO CRASH MODE)
# ----------------------------
def transcribe(audio_path):
try:
import whisper
model = whisper.load_model("base")
result = model.transcribe(audio_path)
return result["text"]
except:
return "Demo transcript: Hello, this is a sample movie dialogue."


# ----------------------------
# TRANSLATE (DEMO)
# ----------------------------
def translate(text, lang):
return f"[{lang}] {text}"


# ----------------------------
# UI
# ----------------------------
video_file = st.file_uploader("Upload Movie Clip", type=["mp4", "mov", "mkv"])
lang = st.selectbox("Translate to", ["Spanish", "French", "German", "Japanese"])

if video_file:
os.makedirs("temp", exist_ok=True)
video_path = f"temp/{video_file.name}"

with open(video_path, "wb") as f:
f.write(video_file.read())

st.success("Uploaded!")

if st.button("Run"):
audio_path = extract_audio(video_path)

text = transcribe(audio_path)

st.subheader("📝 Transcript")
st.write(text)

st.subheader("🌍 Translation")
st.write(translate(text, lang))


