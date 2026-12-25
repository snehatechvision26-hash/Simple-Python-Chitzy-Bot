import random

def get_response(message, name):

    message = message.lower().strip()

    if message in ["bye", "exit", "goodbye"]:
        return f"Goodbye {name}! Have a nice day ❤️"

    elif message == "":
        return "Please enter something!"

    elif message == "help":
        return "Try greetings, mood messages, or ask me about Python!"

    elif "thank" in message:
        return "You're welcome! ❤️"

    elif message in ["hi", "hii", "hello", "hey"]:
        return random.choice(["Hello! 😊", f"Hey {name}!", "How are you?"])

    elif "happy" in message or "good" in message:
        return f"Keep smiling {name}! 🤗"

    elif "sad" in message or "upset" in message:
        return "Hope things get better soon! ❤️"

    elif "tired" in message:
        return "Take some rest!"

    elif "python" in message:
        return "Python is a popular programming language!"

    elif "how are you" in message:
        return "I'm doing great! Thanks for asking."

    elif "birthday" in message:
        return random.choice([
            "Is it your birthday today? Happy Birthday! 🎂❤️",
            "Wishing you a wonderful birthday! 🎉",
            "Another year, another reason to shine! ✨"
        ])

    else:
        return "Tell me more! I'm listening."


def main():

    print("Welcome to Chitzy Bot 🤖")

    name = input("Enter your name: ").strip().title()

    if name == "":
        name = "Friend"

    print(f"Hello {name}! Nice to meet you ❤️")

    while True:

        message = input("You: ")

        response = get_response(message, name)

        print("Chitzy:", response)

        if message.lower().strip() in ["bye", "exit", "goodbye"]:
            break


main()