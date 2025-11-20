# Python Text-Adventure
# Ryan Thompson
# This program will take the user through a confusing escape game as they have to carefully navigate the puzzles and trials presented to them.

myplayer = {"haskey": False, "hasSword": False}

#Main function
def main():
  myplayer["haskey"] = False
  myplayer["hasSword"] = False

  answer = input("Would you like to play?\nEnter Yes or No  ")
  match answer:
    case "Yes":
      print("You wake up in a room you've seen before. It looks like a bedroom.\n")
      start()
    case "No":
      print("Quiting game")
      quit()
    case _:
      print("What? That's not an option")
      main()

#Branch Start
def start():
  choiceOne = input("What do you do? Search, Leave, or Wait? ")
  match choiceOne:
    case "Search":
      search()
    case "Leave":
      leave()
    case "Wait":
      print("You wait around...\n...\n...\nNothing happens")
      start()
    case _:
      print("What? That's not an option")
      start()


#Branch 1 Search
def search():
  print("You open some drawers and find a key.")
  myplayer["haskey"] = True
  start()

#Branch 1 Leave
def leave():
  if (myplayer["haskey"] == True):
    print("You insert the key...it opens! You now leave the room.")
    print("\nLeaving the room you find a bland looking hallway that splits to the left and the right, with a door at the end of each hallway.")
    hallway()
  else:
    print("You try turning the handle, but it won't budge.\nIt's probably locked.")
    start()

#Split 1 Hallway
def hallway():
  choiceTwo = input("Which direction do you go? Left or Right?") 
  match choiceTwo:
    case "Left":
      left()
    case "Right":
      right()
    case _:
      print("What? That's not an option")
      hallway()

#Branch 1 LeftDoor
def left():
  print("\nAfter heading down the left hallway and going through the door, " \
  "it suddenly slams shut and locks itself behind you.")
  print("\nThe room was completely dark, when all of a sudden the lights turn on " \
  "to reveal a pit with several plaforms forming a path of sorts to the other side of the pit where another door was.")
  print("\nThere are two clear paths you see before you: one that's longer but looks sturdier, "
  "and one that's shorter but looks unstable. However, you see something shiny on one of the risky platforms.")
  pit()

#Branch 1 Parkour Room
def pit():
  answerThree = input("Which path do you take? Safe or Risky?")
  match answerThree:
    case "Safe":
      print("\nYou carefully jump across the safer looking platforms, " \
      "deciding that safety is more important than what ever might be lying on the other platforms.")
      print("\nAfter reaching the other side you go and open the door and enter the next room.")
      print("\nUpon entering you see 2 doors, one with the label of 'Coward' and the other 'Bravery'.")
      split()
    case "Risky":
      print("\nYou decide to take the risk and leap across the more dangerous platforms, " \
      "figuring that whatever is on them is worth that risk.")
      print("\nEventually you get to the platform that the shiny object on it, and you find an antique dsiplay sword lying on it.")
      print("\nYou pick up sword and continue making your way across the platforms.")
      myplayer["hasSword"] = True
      print("\nAfter reaching the other side you go and open the door and enter the next room.")
      print("\nUpon entering you see 2 doors, one with the label of 'Coward' and the other 'Bravery'.")
      split()
    case _:
      print("What? That's not an option")
      pit()

#Branch 1 split
def split():
  answerFour = input("Which door will you take, 'Coward' or 'Bravery'?")
  match answerFour:
    case "Coward":
      print("\nYou approach the 'Coward' door and open it. It opens just fine and you take a step inside the dark room before you.")
      print("\nOnce again, entering the room causes the door to slam shut and the lights to suddenly turn on.")
      print("\nThis time, however, you find yourself in the middle of a gladiator pit with a sword at your feet.")
      print("\nYou pick it up and realize its a real sword, but as you do so, at the far end of the gladiator pit, a pair of iron doors begin to screech open.")
      print("\nYour eyes widen in horror as you see a big, angry lion emerge from the shadows of the hallway it came from.")
      print("\nThe beast carefully stares you down, before suddenly charging at you.")
      coward()
    case "Bravery":
      print("\nWalking up to the 'Bravery' door, you notice a statue with it's arms together as if it's supposed to be holding something.")
      if (myplayer["hasSword"] == True):
        print("\nYou inspect the odd statue and see there's a hole in it's hands that can hold the display sword.")
        print("\nSeeing as you have no other use for this sword, you decide to insert it into the statue." \
        " Doing so makes a clicking noise by the door, which you now try and open.")
        print("\nThe door opens and you take a step inside the dark room.")
        print("\nShortly after entering, the lights suddenly turn on and you see a masked man standing at table in the middle of an empty gladiator pit.")
        print("\nYou cautiously approach him and the table hoping to get some answers. " \
        "However, as you reach the table, claws appear from the floor and lock you place.")
        print("\nThe masked man says nothing, but extend his arm across the table while casually holding his hand in a fist shape.")
        print("\nYou then realize that the table has the words 'Rock, Paper, Scissors' enscribed on it. " \
        "You then extend your arm like the masked man and begin playing Rock, Paper, Scissors.")
        bravery()
      else:
        print("\nIgnoring it, you try and open the door to no avail. Seeing that the door won't open, you give up and leave it.")
        split()
    case _:
      print("What? That's not an option")
      split()


#Branch 1 Safe
def coward():
  answerFive = input("You only have a sword in your hand, what do you do? Attack, Evade, or Pray?")
  match answerFive:
    case "Attack":
      print("\nYou try and swing your sword at the lion, but you're not quick enough. " \
      "The beast tackles you before you can even graze it's fur. You are eaten alive.")
      print("\nEnding 1/11: Consumed")
      main()
    case "Evade":
      print("\nAs the lion lunges at you, but you jump out of the way, barely evading the lion's jaws. " \
      "Doing so causes the lion to hit the wall behind you.")
      evade()
    case "Pray":
      print("\nThe lion does not care for your feeble prayers for God's help. " \
      "The lion bites your neck and tears out your thoat.")
      print("\nEnding 2/11: Ignored")
      main()
    case _:
      print("What? That's not an option")
      coward()

#Branch 1 Evade
def evade():
  answerSix = input("The lion is momentarily dazed and you have opening, do you Attack or try to Escape?")
  match answerSix:
    case "Attack":
      print("\nSeeing an opening, you charge at the beast and stab into it's side. " \
      "The lion roars out in pain, but you just stab it again, and again, and again.")
      print("\nEventually the lion stops roaring, and falls over. " \
      "You drop your now blood covered sword and walk towards the doors that released the lion.")
      print("\nYou enter the hallway and begin walking down it until you hear the sound of iron doors screeching open once again. " \
      "This time however a bright light shines through the opening.")
      print("\nYou step into the light and step out into another statium this one filled with spectators cheering for you. " \
      "Clearly whatever you just been through was broadcasted for the masses, with you as the star.")
      print("\nEnding 3/11: Warrior")
      main()
    case "Escape":
      print("\nYou attempt to flee the arena from where the lion came from, but its too far away. " \
      "The lion was able to recover and caught up to you, and clawed a huge gash into your back.")
      print("\nEnding 4/?: So Close, Yet So Far")
      main()
    case _:
      print("What? That's not an option")
      evade()

#Branch 2 Risky
def bravery():
  answerSeven = input("What will you play? Rock, Paper, or Scissors?")
  match answerSeven:
    case "Rock":
      print("\nYou decide to choose rock, and on shoot you clentch your fist hard. " \
      "However, the masked man sent out paper.")
      print("\nYou barely have time to process your loss, when all of a sudden you're wrapped in paper. " \
      "It's wrapped so tight you begin suffocating and die")
      print("\nEnding 5/11: Paper")
      main()
    case "Paper":
      print("\nYou decide to choose paper, and on shoot you extend your hand out completely flat, " \
      "but so does your opponent.")
      print("\nYou both refuse to budge and both of you keeping rematching just to both throw out paper again, and again, and again.")
      print("Ending 6/11: Insanity")
      main()
    case "Scissors":
      print("\nYou decide to choose scissors, and on shoot you extent your fist out with only two fingers also extended.")
      print("\nLuckily, your opponent chose paper. After seeing that you one, " \
      "they bow and press a button on the bottom side of the table releasing your legs and then gesturing to two iron doors which are now screeching open.")
      print("\nYou go to the doors and follow the hallway its now opened up to another pair of iron doors than then open as well.")
      print("\nOn the other side is a bright light followed accompanied by another masked man, " \
      "this time with a suitcase that is then opened to reveal stacks of cash.") 
      print("\nThe man then closes it and hands it to you before he disappears back into the odd building you just left.")
      print("\nEnding 7/11: Millionare")
      main()
    case _:
      print("What? That's not an option")
      bravery()
      
#Branch 3 RightDoor
def right():
  print("\nAfter heading down the right hallway and going through the door, " \
  "it suddenly slams shut and locks itself behind you.")
  print("\nSuddenly, the lights turn on to reveal two podiums on either side of a locked door. One says 'Problem' and the other 'Riddle'.")
  print("\nBoth podiums also have a piece of paper, a pen, and a slot that looks like the piece of paper can fit in it.")
  podiums()

#Branch 3 Podiums
def podiums():
  answerEight = input("Which podium will you go to? Problem or Riddle?")
  match answerEight:
    case "Problem":
      print("\nYou approach the Problem podium when part of the wall above the podium flips around, revealing a math problem.")
      print("It reads: '4 + 2 * 8 + 2 = ?'")
      problem()
    case "Riddle":
      print("\nYou approach the Riddle podium when part of the wall above the podium flips around, revealing a riddle.")
      print("It reads: 'I am an odd number. Take away a letter and I become even. What number am I?'")
      riddle()
    case _:
      print("What? That's not an option")
      podiums()

#Branch 3 Problem 
def problem():
  answerNine = input("What is the answer? (I.E. 1, 2, 11, etc)")
  match answerNine:
    case "22":
      print("\nYou write down your answer and enter it into the slot. After a moment a ding is heard, and the door then opens.")
      print("\nLeaving the room you find yourself outside with some kinda note at your feet.")
      print("\nThe note reads: 'Congrats you managed to do basic math, have this Denny's gift card'.")
      print("\nOn the back of the note was infact a Denny's gift card for $20")
      print("\nEnding 8/11: Denny's")
      main()
    case _:
      print("\nYou write down your answer and enter it into the slot. After a moment red lights cover the room as a loud alarm plays.")
      print("\nThe room is then suddenly filled with a mighty inferno and you are cooked alive.")
      print("\nEnding 9/11: Pants On Fire")
      main()

#Branch 4 Riddle 
def riddle():
  answerTen = input("What is the answer? (I.E. One, Two, etc)")
  match answerTen:
    case "Seven":
      print("\nYou write down your answer and enter it into the slot. After a moment a ding is heard, and the door then opens.")
      print("\nLeaving the room you find yourself outside with a group of masked men. " \
      "They then tell you that your intelligence is unmatched and that the they want you to work for them as the top of their intel division.")
      print("\nYou accept and get into their limosine as you're taken away to your new job.")
      print("\nEnding 10/11: Hired")
      main()
    case _:
      print("\nYou write down your answer and enter it into the slot. After a moment red lights cover the room as a loud alarm plays.")
      print("\nThen, water begins filling the room with water at an alarming rate until the entire room is completely filled.")
      print("\nYou hold your breath for as long as you can until you can't anymore and drown.")
      print("Ending 11/11: Out Of Breath")
      main()
  
  

if __name__ == "__main__":
  main()