from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)

user_question = input("سوال : ")

completion = client.chat.completions.create(
    model="openai/gpt-4o",
    messages=[
        {"role": "user", "content": user_question}
    ],
    max_tokens=1024
)

print(completion.choices[0].message.content)