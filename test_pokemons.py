import pokemons_war

def test_pokemons_war():
    assert  pokemons_war.attack(2,6,"Psychic Dark,Fire,Ghost Ice,Fairy Electric,Normal Steel,Ghost,Poison Fire,Dark Bug") ==  (17.0,16.0,"ME")
    assert  pokemons_war.attack(2,2,"Fire Fighting,Fire Fighting,Ice Steel,Ice Steel") == (16.0,2.0,"ME")
    assert  pokemons_war.attack(3,3,"Rock,Rock,Rock,Rock,Rock,Rock") == (9.0,9.0,"EQUAL")
    assert pokemons_war.attack(3,3,"Ghost Poison,Ghost Poison,Ghost Poison,Ghost Poison,Ghost Poison,Ghost Poison")== (4.5,4.5,"EQUAL")
    assert pokemons_war.attack(3,3,"Fighting,Fighting,Fighting,Ghost Fairy,Ghost Fairy,Ghost Fairy")== (0.0,18.0,"FOE")
    assert pokemons_war.attack(3,4 ,"Fire,Fire,Fire,Grass Steel,Grass Steel,Grass Steel,Grass Steel")== (48.0,6.0,"ME")
