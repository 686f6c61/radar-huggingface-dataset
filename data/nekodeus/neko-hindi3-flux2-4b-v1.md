# Nekodeus/neko-hindi3-flux2-4b-v1

## Resumen

`Nekodeus/neko-hindi3-flux2-4b-v1` es un LoRA de personaje para generacion de imagenes mediante texto (text-to-image), entrenado sobre el modelo base `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de aproximadamente 4.000 millones de parametros con codificador de texto Qwen3-4B. Lo publica el usuario Nekodeus como parte de su conjunto "Hindi Top-10", y su objetivo concreto es reproducir el rostro del actor Aamir Khan a partir de la palabra clave de activacion `hindi3`.

El adaptador se entreno con 38 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme, durante 2000 pasos y con dimension de red y alpha de 16. Es un ejemplo tipico de LoRA de caracter para pipelines de difusion (diffusers/ComfyUI) que permite incorporar una identidad visual concreta sin reentrenar el modelo base completo.

Su relevancia es acotada pero clara: demuestra el flujo de trabajo de personalizacion de un modelo de difusion de 4B con recursos modestos (una GPU T4 en Kaggle), y sirve como referencia practica para quien quiera entrenar o evaluar LoRAs de personaje sobre la familia FLUX.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion FLUX.2-klein-base-4B con codificador de texto Qwen3-4B |
| Parametros totales | No disponible para el LoRA; el modelo base tiene aproximadamente 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el LoRA; el entrenamiento uso base cuantizado a 8 bits en fp16 |
| Idiomas soportados | No disponible (el codificador de texto base es Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de LoRA para diffusers (tamano del repo: 0,0 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) pensado para inyectarse en `black-forest-labs/FLUX.2-klein-base-4B`, un modelo de difusion de alrededor de 4B de parametros cuyo codificador de texto es Qwen3-4B. El LoRA se entreno con dimension de red y alpha de 16, tasa de aprendizaje 1e-4, optimizador AdamW8bit, batch size 1 y resoluciones en buckets de 512 y 768 pixeles, durante 2000 pasos.

El entrenamiento se realizo con la herramienta `ostris ai-toolkit` (arquitectura `flux2_klein_4b`) sobre una GPU T4 en Kaggle, en precision fp16 con gradient checkpointing y el modelo base cuantizado a 8 bits. El dataset consta de 38 imagenes de Aamir Khan verificadas con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi3 person`), parte del conjunto publico `nekodeus/hindi-top10-v2` (subcarpeta `hindi3/`). El token de activacion es `hindi3`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante el modelo base FLUX.2-4B.
- Personalizacion de identidad: reproduce el rostro de Aamir Khan cuando se incluye el token `hindi3` en el prompt.
- Integracion con pipelines de diffusers y ComfyUI.
- Control fino de la identidad mediante el token de activacion y prompts descriptivos (por ejemplo, iluminacion, plano, estilo).
- No dispone de capacidades de texto, codigo, vision, audio ni tool calling: es exclusivamente un adaptador de generacion de imagen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de retratos de personaje: usar `hindi3` junto a descripciones de estilo (por ejemplo, "portrait photo, studio lighting") para producir imagenes consistentes del actor en distintos encuadres.
- Prototipado de storyboards: incorporar la identidad del personaje en escenas variadas para previsualizar secuencias antes de produccion.
- Creacion de material editorial o de fan art: generar ilustraciones tematicas con coherencia facial entre imagenes.
- Pruebas de investigacion sobre LoRA de personaje: usar este adaptador como caso de estudio reproducible para comparar tecnicas de entrenamiento (dim/alpha, pasos, resolucion).
- Integracion en ComfyUI: cargar el LoRA en un flujo de trabajo de difusion para generar variaciones controladas por prompt.
- Evaluacion de pipelines de personalizacion: medir fidelidad de identidad y deriva de estilo con distintos prompts y semillas.
- Base para ampliar el conjunto "Hindi Top-10": reutilizar la metodologia y el dataset publico para entrenar LoRAs de otros personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base FLUX.2-4B (aproximadamente 4.000 millones de parametros) y de la cuantizacion empleada.
- GPU recomendadas: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una T4 (16 GB) con base cuantizada a 8 bits.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el entrenamiento en T4 sugiere que el modelo base en 8 bits cabe en VRAM de gama media-alta.
- Opciones de despliegue: pipelines de diffusers y ComfyUI (segun la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-hindi3-flux2-4b-v1 | LoRA de personaje sobre FLUX.2-4B | Base ~4B | No disponible | Apache 2.0 | Hugging Face |
| black-forest-labs/FLUX.2-klein-base-4B | Modelo base de difusion | ~4B | No disponible | No disponible | Hugging Face |
| Otros LoRA de personaje del conjunto Hindi Top-10 | LoRA de personaje | Base ~4B | No disponible | No disponible | Dataset publico `nekodeus/hindi-top10-v2` |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un LoRA de personaje sobre una persona real (Aamir Khan); su uso puede plantear cuestiones de derechos de imagen y consentimiento, no cubiertas por la licencia Apache 2.0 del adaptador.
- El dataset de entrenamiento es muy pequeno (38 imagenes), lo que puede limitar la generalizacion a poses, iluminaciones o angulos no vistos.
- El caption uniforme (`a photo of hindi3 person`) puede reducir la capacidad de control fino sobre atributos no descritos en el prompt.
- Riesgo de alucinacion visual y de deriva de identidad fuera de las condiciones de entrenamiento.
- La licencia Apache 2.0 se aplica al adaptador; el uso del modelo base FLUX.2-4B puede estar sujeto a condiciones adicionales no detalladas aqui.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones cuantitativas de fidelidad.
- El repositorio figura con 0,0 GB y 0 descargas, por lo que la disponibilidad y el contenido de los pesos no estan verificados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-hindi3-flux2-4b-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Dataset publico: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
