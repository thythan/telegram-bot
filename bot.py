import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Enable logging to see errors in the console
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)

# Define the /start command handler
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_first_name = update.effective_user.first_name
    await update.message.reply_text(
        "Chop it up! Welcome to the bot. 🤖\n"  # <-- Fixed the missing opening quote here!
        f"Hey {user_first_name}, glad to have you here. "
        "Type /help to see what I can do for you."
    )

# Define the /help command handler
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Here are the available commands:\n\n"
        "🔹 /start - Start the bot and get a warm welcome\n"
        "🔹 /help  - Show this breakdown of commands\n\n"
        "Need more help? Just ping an admin!"
    )

def main():
    # Replace with the actual token you got from @BotFather
    TOKEN = "8118537204:AAGfJIdNCLMf6cfTUj-v2gIr2Re53o7lrTk"

    # Create the Application and pass it your bot's token.
    application = Application.builder().token(TOKEN).build()

    # Register command handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))

    # Run the bot until the user presses Ctrl-C
    print("Bot is starting up... Press Ctrl+C to stop.")
    application.run_polling()

if __name__ == "__main__":
    main()