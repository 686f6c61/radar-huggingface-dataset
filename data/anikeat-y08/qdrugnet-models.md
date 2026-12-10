# anikeat-y08/qdrugnet-models

## Resumen

QDrugNet es una familia de predictores multi-tarea de propiedades moleculares publicada como *research release* por Anikeat Yadav y Supratik Sangram, vinculada al articulo *Does the Circuit Matter? A Controlled Test of Hybrid Quantum Networks for Molecular Property Prediction*. El objetivo del trabajo es aislar si un circuito cuantico variacional simulado aporta alguna ventaja frente a una red clasica equivalente sobre descriptores de huella molecular (fingerprints) y grafos. La conclusion del estudio es negativa: el circuito no mejora al modelo clasico, y por eso los autores recomiendan la variante `v2-classical-twin`.

El repositorio no contiene un modelo generativo de lenguaje, sino un conjunto de pesos PyTorch (state dictionaries) para redes de prediccion de propiedades ADMET (absorcion, distribucion, metabolismo, excrecion y toxicidad) sobre 267 endpoints. La red de grafos ronda los 3,2 M de parametros y alcanza el AUROC mas alto del estudio (0,807-0,808), mientras que las variantes sobre fingerprints quedan en torno a 0,803-0,805 AUROC con cinco semillas.

Es relevante por dos motivos: primero, como evidencia empirica de resultado negativo en el campo de la quimica cuantica hibrida; segundo, como artefacto reproducible para quien quiera replicar el protocolo de comparacion con particion por scaffolds. La licencia es un marcador de posicion (`other`) y los propios autores advierten que las licencias de los datos de entrenamiento no han sido auditadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre fingerprints moleculares con nucleo intercambiable (circuito cuantico variacional simulado de 8 qubits, gemelo clasico o sin nucleo); red de grafos como variante independiente |
| Parametros totales | Aproximadamente 3,2 M en la red de grafos; no disponible para las variantes sobre fingerprints |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; pesos en precision nativa PyTorch (float32) |
| Idiomas soportados | No aplica (modelo de prediccion molecular, no linguistico) |
| Licencia | `other` (marcador de posicion; los autores no han auditado las licencias de MoleculeNet, TDC y otras fuentes) |
| Formato de pesos | PyTorch `model.pt` (state dictionaries de un ensemble de 5 folds) |

## Arquitectura y entrenamiento

El nucleo del diseno es un experimento controlado con cuatro brazos sobre la misma red base de fingerprints: un brazo con circuito cuantico variacional simulado de 8 qubits, un brazo con un "gemelo" clasico que sustituye al circuito, un brazo sin nucleo y un brazo con circuito congelado, ademas de una red de grafos evaluada por separado. Cada variante `v2-classical-twin` y `v2-quantum` se distribuye como un ensemble de 5 folds en un unico `model.pt`, acompanado de `endpoints.csv` (267 endpoints con sus puntuaciones de test), `metrics.json` y `card.json`. La carpeta `small-networks/` agrupa 20 redes pequenas con 5 semillas en los cuatro brazos.

Los datos de entrenamiento provienen de MoleculeNet, Therapeutics Data Commons y otras fuentes publicas, con particion por scaffolds (scaffold split), que es el protocolo estandar para evitar fuga de informacion entre conjuntos. De los 267 endpoints, 246 son de clasificacion y 16 de regresion; 216 de los 267 son ensayos de toxicidad. El circuito se simula, no se ejecuto en hardware cuantico real. Las huellas moleculares de entrenamiento no se incluyen en la release, por lo que la reproducibilidad completa depende del codigo del repositorio del proyecto (`backend/app/ml/qdrug/`).

## Capacidades

- Prediccion multi-tarea de propiedades moleculares sobre 267 endpoints ADMET, con 246 tareas de clasificacion y 16 de regresion.
- Prediccion a partir de fingerprints moleculares (variantes `v2-*`) y a partir de representaciones de grafo molecular (`graph-network/`).
- Ensemble de 5 folds por modelo, con puntuaciones por endpoint disponibles en `endpoints.csv` para inspeccion previa a cualquier uso.
- Comparacion controlada circuito cuantico simulado frente a gemelo clasico, util como linea base en experimentos de QML.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtrado temprano en descubrimiento de farmacos: usar `v2-classical-twin` para descartar compuestos con alta probabilidad de toxicidad antes de sintesis, consultando previamente el AUROC del endpoint concreto en `endpoints.csv`.
- Priorizacion de librerias quimicas: puntuar lotes de moleculas con el ensemble de 5 folds y ordenar por probabilidad de fallo en absorcion o metabolismo, reduciendo el numero de compuestos que pasan a ensayos in vitro.
- Linea base en investigacion de QML: emplear `v2-quantum` y `v2-classical-twin` como pareja controlada para medir si una nueva propuesta de circuito supera al gemelo clasico bajo particion por scaffolds.
- Reproduccion de resultados negativos: replicar el protocolo del articulo con `small-networks/` (20 redes, 5 semillas, 4 brazos) para verificar la robustez de la conclusion de que el circuito no aporta.
- Analisis de sensibilidad por endpoint: usar `metrics.json` y `endpoints.csv` para identificar familias de assays (por ejemplo, hepatotoxicidad frente a cardiotoxicidad) donde el modelo es fiable y donde no.
- Docencia y formacion en quimica computacional: demostrar de forma practica el sesgo de seleccion en benchmarks de QML y la importancia de particiones por scaffolds.

## Benchmarks y rendimiento

Resultados del articulo, particion por scaffolds, media sobre endpoints con al menos 30 etiquetas de test (246 clasificacion, 16 regresion), media de cinco semillas:

| Variante | AUROC | Spearman |
|---|---|---|
| Con circuito cuantico (simulado) | 0,805 | Aproximadamente 0,707 |
| Gemelo clasico | 0,803 | Aproximadamente 0,707 |
| Sin circuito | 0,802 | Aproximadamente 0,707 |
| Red de grafos (una semilla, seed 0) | 0,807-0,808 | No disponible |

Las diferencias entre brazos quedan por debajo del margen fijado a priori por los autores, de ahi la conclusion de resultado negativo. Los ficheros publicados corresponden al ensemble de una sola semilla, por lo que sus puntuaciones individuales difieren ligeramente de las medias de cinco semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para la red de grafos de 3,2 M de parametros; el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes de tamano moderado.
- Opciones de despliegue: PyTorch nativo cargando los state dictionaries con el codigo del repositorio del proyecto (`backend/app/ml/qdrug/`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUROC (scaffold split) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QDrugNet (red de grafos) | Aproximadamente 3,2 M | No aplica | 0,807-0,808 | `other` (no auditada) | Pesos en HF, requiere codigo del proyecto |
| QDrugNet (v2-classical-twin) | No disponible | No aplica | 0,803 (5 semillas) | `other` (no auditada) | Pesos en HF, requiere codigo del proyecto |
| QDrugNet (v2-quantum) | No disponible | No aplica | 0,805 (5 semillas) | `other` (no auditada) | Pesos en HF, requiere codigo del proyecto |
| Alternativas tipo Chemprop o modelos ADMET de TDC | No disponible en esta busqueda | No aplica | No disponible en esta busqueda | Variable segun implementacion | No disponible en esta busqueda |

No se dispone de datos verificados de modelos comparables en la informacion proporcionada; la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: los propios autores indican que son ayudas de cribado y no deben emplearse en decisiones medicas, regulatorias o de seguridad.
- La precision varia mucho entre endpoints; es obligatorio consultar `endpoints.csv` antes de confiar en una propiedad concreta.
- 216 de los 267 endpoints son ensayos de toxicidad, lo que sesga la cobertura hacia ese tipo de tareas.
- Las licencias de MoleculeNet, TDC y otras fuentes de datos no han sido auditadas por los autores; el campo `other` es un marcador de posicion y debe verificarse antes de cualquier uso comercial.
- Las huellas moleculares de entrenamiento no se incluyen en la release, lo que limita la reproducibilidad completa.
- El circuito cuantico esta simulado; no se uso hardware cuantico real y no cabe extrapolar los resultados a ventajas de QPU.
- Los pesos son state dictionaries PyTorch que exigen el codigo del repositorio del proyecto para reconstruir la red; no son autocontenidos.
- No hay informacion sobre sesgos demograficos o de dominio; el sesgo relevante aqui es de cobertura de endpoints y de composicion del dataset de entrenamiento.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si el de sobreconfianza en predicciones de endpoints con pocas etiquetas de test.

## Enlaces

- Hugging Face: https://huggingface.co/anikeat-y08/qdrugnet-models
- Repositorio del proyecto con el codigo de carga (`backend/app/ml/qdrug/`): no disponible como enlace publico en la informacion proporcionada
- Articulo *Does the Circuit Matter? A Controlled Test of Hybrid Quantum Networks for Molecular Property Prediction* (Anikeat Yadav, Supratik Sangram): no disponible como enlace publico en la informacion proporcionada
- MoleculeNet: no disponible como enlace en la informacion proporcionada
- Therapeutics Data Commons: no disponible como enlace en la informacion proporcionada
