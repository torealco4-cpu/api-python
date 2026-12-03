from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="ModelHub", description="Un catalogue de modeles IA")

class Modele(BaseModel):
    nom: str= Field(min_length=3)
    tache: str
    accuracy: float = Field(ge=0, le=1)

MODELES = {
    1: {
      "id":  1,
      "nom": "Sentiments-fr",
      "tache": "Classificaion",
      "accuracy": "0.85"
    },
    2: {
          "id":  2,
          "nom": "Sentiments-en",
          "tache": "Classificaion",
          "accuracy": "0.87"
        }
}

@app.get('/modeles')
def lister_modeles():
    return list(MODELES.values())

@app.get("/modeles/{modele_id}")
def recup_medele_with_id(modele_id: int):
    if modele_id not in MODELES:
        raise HTTPException(status_code=404, detail="Modéle introuvable")
    return MODELES[modele_id]
    
@app.post("/create_model", status_code=201)
def create_model(model: Modele):
    new_id = max(MODELES, default=0) + 1
    MODELES[new_id] = {"id": new_id, **model.model_dump()}
    return MODELES[new_id]

@app.delete("/modeles/{modele_id}", status_code=204)
def delete_model(modele_id: int):
    if modele_id not in MODELES:
        raise HTTPException(status_code=404, detail="Modéle introuvable pour suppression")
    del MODELES[modele_id]
