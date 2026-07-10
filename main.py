from chatbot import ask_ai

print("=" * 40)
print("🤖 AI Chatbot")
print("Type 'exit' to quit")
print("=" * 40)

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye! 👋")
        break

    try:
        reply = ask_ai(user_input)
        print("\nBot:", reply)
    except Exception as e:
        print("Error:", e)
        