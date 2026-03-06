import os

def load_file(path):
    with open(path, "r") as f:
        return f.read()

resume = load_file("../data/sample_resume.txt")

prompt_files = [
    "../prompts/prompt_v1.txt",
    "../prompts/prompt_v2.txt",
    "../prompts/prompt_v3.txt"
]

for prompt_file in prompt_files:
    prompt = load_file(prompt_file)

    final_prompt = prompt.replace("{resume_text}", resume)

    print("\n==============================")
    print("Prompt:", prompt_file)
    print("==============================\n")
    print(final_prompt)