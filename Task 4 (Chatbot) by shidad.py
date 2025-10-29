# --- CodeAlpha Task 4: ChatAlpha (Advanced GUI Chatbot) ---
# Author: [Your Name]
# Description: A friendly rule-based chatbot with an attractive Tkinter UI.

import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

# ---------------- CHATBOT LOGIC ----------------
def get_response(user_input):
    user_input = user_input.lower()

    # Basic greetings
    if any(word in user_input for word in ["hi", "hello", "hey"]):
        return "Hello there! 👋 How are you doing today?"
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! 😊 How about you?"
    elif "who are you" in user_input or "your name" in user_input:
        return "I'm ChatAlpha 🤖 — your personal CodeAlpha chatbot assistant!"
    elif "help" in user_input:
        return "Sure! I can chat with you, tell you about CodeAlpha, or just keep you company. 💬"
    elif "codealpha" in user_input:
        return "CodeAlpha is a platform that helps students gain real-world experience through projects and internships! 🚀"
    elif "tasks" in user_input:
        return "There are 4 main Python tasks: Hangman, Stock Tracker, Automation Script, and this Chatbot! 🧠"
    elif "bye" in user_input or "exit" in user_input or "quit" in user_input:
        return "Goodbye! 👋 Have a wonderful day and keep coding!"
    elif "time" in user_input:
        return f"The current time is {datetime.now().strftime('%I:%M %p')} ⏰"
    elif "date" in user_input:
        return f"Today's date is {datetime.now().strftime('%B %d, %Y')} 📅"
    elif "thank" in user_input:
        return "You're very welcome! 😄"
    elif "love" in user_input:
        return "Aww ❤️ I appreciate the love! I'm just a bot, though!"
    elif "joke" in user_input:
        return "Why did the programmer quit his job? 😅 Because he didn’t get arrays (a raise)!"
    else:
        return "Hmm 🤔 I’m not sure about that. Could you try asking differently?"


# ---------------- SEND MESSAGE FUNCTION ----------------
def send_message(event=None):
    user_msg = user_entry.get().strip()
    if not user_msg:
        return

    chat_window.config(state=tk.NORMAL)
    chat_window.insert(tk.END, f"You 🧑: {user_msg}\n", "user")

    response = get_response(user_msg)
    chat_window.insert(tk.END, f"ChatAlpha 🤖: {response}\n\n", "bot")
    chat_window.config(state=tk.DISABLED)
    chat_window.see(tk.END)

    user_entry.delete(0, tk.END)


def clear_chat():
    chat_window.config(state=tk.NORMAL)
    chat_window.delete(1.0, tk.END)
    chat_window.config(state=tk.DISABLED)


# ---------------- UI SETUP ----------------
root = tk.Tk()
root.title("💬 ChatAlpha — CodeAlpha Chatbot")
root.geometry("600x600")
root.resizable(False, False)
root.config(bg="#E8EBEF")

# Header
tk.Label(root, text="💬 ChatAlpha", font=("Arial Rounded MT Bold", 22), fg="#2E4053", bg="#E8EBEF").pack(pady=10)
tk.Label(root, text="Your friendly CodeAlpha chatbot 🤖", font=("Arial", 11), bg="#E8EBEF", fg="#566573").pack()

# Chat display area
chat_frame = tk.Frame(root, bg="#E8EBEF")
chat_frame.pack(pady=10)

chat_window = scrolledtext.ScrolledText(chat_frame, wrap=tk.WORD, width=65, height=22, font=("Calibri", 11), bg="white", fg="#212F3C")
chat_window.pack()
chat_window.config(state=tk.DISABLED)

# Chat text colors
chat_window.tag_config("user", foreground="#1A5276", font=("Calibri", 11, "bold"))
chat_window.tag_config("bot", foreground="#117A65", font=("Calibri", 11))

# User input area
entry_frame = tk.Frame(root, bg="#E8EBEF")
entry_frame.pack(pady=10)

user_entry = tk.Entry(entry_frame, width=45, font=("Calibri", 12))
user_entry.grid(row=0, column=0, padx=10)
user_entry.bind("<Return>", send_message)

send_btn = tk.Button(entry_frame, text="Send", command=send_message, bg="#3498DB", fg="white",
                     font=("Arial", 11, "bold"), width=10)
send_btn.grid(row=0, column=1)

# Bottom buttons
btn_frame = tk.Frame(root, bg="#E8EBEF")
btn_frame.pack(pady=5)

clear_btn = tk.Button(btn_frame, text="🧹 Clear Chat", command=clear_chat, bg="#E67E22", fg="white",
                      font=("Arial", 10, "bold"), width=14)
clear_btn.grid(row=0, column=0, padx=8)

exit_btn = tk.Button(btn_frame, text="❌ Exit", command=root.destroy, bg="#CB4335", fg="white",
                     font=("Arial", 10, "bold"), width=10)
exit_btn.grid(row=0, column=1, padx=8)

# Welcome message
chat_window.config(state=tk.NORMAL)
chat_window.insert(tk.END, "ChatAlpha 🤖: Hello! I'm ChatAlpha — your CodeAlpha chatbot assistant. Type 'help' to get started! 💬\n\n", "bot")
chat_window.config(state=tk.DISABLED)

root.mainloop()
