import tkinter as tk
from tkinter import filedialog, messagebox
import speech_recognition as sr

def record_speech():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            status_label.config(text="Listening...")
            window.update()

            audio = recognizer.listen(source)

            text = recognizer.recognize_google(audio)

            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, text)

            status_label.config(text="Transcription Complete")

    except Exception as e:
        messagebox.showerror("Error", str(e))

from pydub import AudioSegment
import tempfile
import os

def upload_audio():
    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Audio Files", "*.wav *.mp3"),
            ("WAV Files", "*.wav"),
            ("MP3 Files", "*.mp3")
        ]
    )

    if not file_path:
        return

    recognizer = sr.Recognizer()

    try:
        # Convert MP3 to WAV
        if file_path.endswith(".mp3"):
            sound = AudioSegment.from_mp3(file_path)

            temp_wav = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".wav"
            )
            sound.export(temp_wav.name, format="wav")

            audio_path = temp_wav.name
        else:
            audio_path = file_path

        with sr.AudioFile(audio_path) as source:
            audio = recognizer.record(source)

        text = recognizer.recognize_google(audio)

        text_box.delete("1.0", tk.END)
        text_box.insert(tk.END, text)

        status_label.config(
            text="Transcription Complete"
        )

        if file_path.endswith(".mp3"):
            os.remove(audio_path)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def save_text():
    text = text_box.get("1.0", tk.END)

    file = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file:
        with open(file, "w", encoding="utf-8") as f:
            f.write(text)

        messagebox.showinfo("Success", "Text Saved Successfully")

def clear_text():
    text_box.delete("1.0", tk.END)

window = tk.Tk()
window.title("AI Speech-to-Text Transcription Tool")
window.geometry("700x500")

title = tk.Label(
    window,
    text="AI Speech-to-Text Transcription Tool",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

btn_frame = tk.Frame(window)
btn_frame.pack(pady=10)

record_btn = tk.Button(
    btn_frame,
    text="🎤 Record Speech",
    command=record_speech,
    width=20
)
record_btn.grid(row=0, column=0, padx=10)

upload_btn = tk.Button(
    btn_frame,
    text="📁 Upload Audio File",
    command=upload_audio,
    width=20
)
upload_btn.grid(row=0, column=1, padx=10)

status_label = tk.Label(window, text="Ready")
status_label.pack()

text_box = tk.Text(window, height=15, width=80)
text_box.pack(pady=10)

save_btn = tk.Button(window, text="Save Text", command=save_text)
save_btn.pack(side=tk.LEFT, padx=50, pady=10)

clear_btn = tk.Button(window, text="Clear Text", command=clear_text)
clear_btn.pack(side=tk.RIGHT, padx=50, pady=10)

window.mainloop()