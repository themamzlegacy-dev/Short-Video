
# YouTube Shorts - Educational Content Idea Generator
# Monthly Target: 40 Videos
# Style: Animated Educational Storytelling

CATEGORIES = {
    "Science & Human Body": 10,
    "Psychology & Human Behaviour": 10,
    "History": 10,
    "General Knowledge": 10
}

MASTER_PROMPT = """
Act as a professional YouTube Shorts content strategist,
viral storytelling writer and educational animation creator.

Your task is to generate 40 unique YouTube Shorts ideas.

CONTENT STYLE:
- Animated 2D cartoon storytelling.
- Similar pacing and storytelling approach to popular
  educational animation channels such as HeyHistorically.
- Strong curiosity-driven hooks.
- Unexpected facts, surprising discoveries and funny angles.
- Simple language that anyone can understand.
- Engaging storytelling, not boring textbook explanations.

TARGET AUDIENCE:
Global English-speaking audience.
Age group: 16-40.

VIDEO REQUIREMENTS:
- Duration: 30-60 seconds.
- Vertical format: 9:16.
- Hook viewers within the first 2 seconds.
- Include a strong opening statement.
- Build curiosity throughout the video.
- Deliver a surprising or memorable payoff.
- Ensure factual accuracy.
- Avoid misleading clickbait.

TITLE STYLE:
Use short, punchy and curiosity-driven titles.

Examples of the desired style:
- WW1 Was One Big Family Argument
- Your Brain Is Lying to You
- The Human Body Is Actually Insane
- This Ancient Invention Changed Everything

MONTHLY CONTENT BREAKDOWN:
"""

for category, quantity in CATEGORIES.items():
    MASTER_PROMPT += f"\n{category}: {quantity} videos"

MASTER_PROMPT += """

FOR EACH VIDEO, GENERATE:

1. Video Title
2. Alternative Title
3. Opening Hook (first 2 seconds)
4. Short Story / Narration (30-60 seconds)
5. Visual Animation Description
6. On-screen Text
7. Ending / Payoff
8. YouTube Description
9. Relevant Hashtags

IMPORTANT:
- Generate exactly 40 ideas.
- Do not repeat topics or storytelling angles.
- Use natural conversational English.
- Make every video interesting enough to encourage
  viewers to watch until the end.
- Separate all four categories clearly.
- Prioritise originality, retention and shareability.

Return the results in a structured table.
"""

if __name__ == "__main__":
    with open("monthly_shorts_prompt.txt", "w", encoding="utf-8") as file:
        file.write(MASTER_PROMPT)

    print("Successfully generated monthly_shorts_prompt.txt")
    print("Monthly target: 40 educational Shorts")
    print("Categories: 4")
    print("Videos per category: 10")
