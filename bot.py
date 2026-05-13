import os
import telebot
import google.generativeai as genai

GEMINI_KEY = os.environ.get('GEMINI_API_KEY')
BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN')
CHAT_ID = os.environ.get('TELEGRAM_CHAT_ID')

genai.configure(api_key=GEMINI_KEY)
model = genai.GenerativeModel('gemini-pro')
bot = telebot.TeleBot(BOT_TOKEN)

def run_bot():
    try:
        response = model.generate_content("Give me a viral social media post idea.")
        bot.send_message(CHAT_ID, f"🤖 AI Content:\n\n{response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    run_bot()
