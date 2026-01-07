import os
from dotenv import load_dotenv
from openai import OpenAI

# Debugging: check where Python is looking
print(f"Current Folder: {os.getcwd()}")
print(f"File exists? {os.path.exists('.env')}")

load_dotenv()
print(f"Key loaded: {os.getenv('OPENAI_API_KEY')[:5]}***") # Shows first 5 chars

# 1. Wake up the environment variables from a .env file
load_dotenv()

# 2. Grab the key from the environment variables
api_key = os.getenv("OPENAI_API_KEY")

# 3. Create an OpenAI client (Bridge to the OpenAI API)
client = OpenAI(api_key=api_key)

try:
    # 4. Ask a tiny question to verify connection with OpenAI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Hello, confirming connection. Are you there?"}]
    )
    print(f"Success! The AI says: {response.choices[0].message.content}")

except Exception as e:
    print(f"Error connecting to OpenAI: {e}")
# End of file