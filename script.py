from abvdev import ABV
import os
from dotenv import load_dotenv            

load_dotenv()

abv_api_key = os.getenv('ABV_API_KEY')

# Initialize with gateway (automatically traced!)
abv = ABV(
  api_key=abv_api_key,
  region="us"  # or "eu"
)
            

# Automatically traced!
response = abv.gateway.chat.completions.create(
  provider="openai",
  model="gpt-4o-mini",
  messages=[{"role": "user", "content": "Hello ABV"}]
)

print(response["choices"][0]["message"]["content"])
            
