import random as rd

subject = {
    "0": "My cat",
    "1": "Your uncle",
    "2": "That math teacher",
    "3": "A dancing monkey",
    "4": "The WiFi router",
    "5": "Your crush",
}

action = {
    "0": "stole",
    "1": "broke",
    "2": "licked",
    "3": "hacked",
    "4": "screamed at",
    "5": "accidentally married",
}

things = {
    "0": "a pizza",
    "1": "your homework",
    "2": "the TV remote",
    "3": "a shampoo bottle",
    "4": "a broken charger",
    "5": "my slippers",
}

game = {
    "0": "in PUBG",
    "1": "while playing Ludo",
    "2": "inside Minecraft",
    "3": "during chess",
    "4": "while speedrunning Mario",
    "5": "in GTA V",
}

fight = {
    "0": "like WWE fighters",
    "1": "with pillows",
    "2": "over Maggi noodles",
    "3": "for WiFi password",
    "4": "using water guns",
    "5": "like Tom & Jerry",
}

love = {
    "0": "fell in love with a toaster",
    "1": "proposed to Siri",
    "2": "started dating a watermelon",
    "3": "kissed their own hand",
    "4": "got rejected by Alexa",
    "5": "married Google Translate",
    "6": "she is cheater",
}

emojis = ["😂", "🤣", "😳", "🔥", "😅", "🤡"]

def random_message():
    subjec_t = rd.choice(list(subject.values()))
    actio_n = rd.choice(list(action.values()))
    thing_s = rd.choice(list(things.values()))
    gam_e = rd.choice(list(game.values()))
    figh_t = rd.choice(list(fight.values()))
    lov_e = rd.choice(list(love.values()))
    emoj_i = rd.choice(emojis)
    

    return f"Breaking News : {subjec_t} {actio_n} {thing_s} {gam_e}, then they {figh_t} and finally {lov_e}. {emoj_i}"


for i in range(2):
 print(random_message(),"\n")
 
print("Disclaimer : This is Fake Mesaage Genrator!! Thank You")