# la0ka1/ELF-M-T5Gemma2distilled

## Resumen

ELF-M-T5Gemma2distilled es un modelo de lenguaje de difusion continua (diffusion language model) desarrollado por la0ka1 en el marco del articulo *Scaling and Distilling Text Embeddings for Better Diffusibility* (arXiv:2610.01016). A diferencia de los modelos autorregresivos convencionales, ELF (Embedded Language Flow) genera una secuencia de embeddings de texto mediante flow matching y posteriormente los decodifica a tokens. El modelo no opera directamente sobre vocabulario de tokens, sino sobre el espacio latente de embeddings de un modelo T5Gemma-2-270M destilado.

Este checkpoint concreto es la variante ELF-M, entrenada sobre las embeddings congeladas del estudiante T5Gemma-2-270M-OWTdistilled, con secuencias de 1024 tokens y 5 epocas sobre OpenWebText-1024. El muestreo emplea un sampler SDE con self-conditioning guidance, parametrizado por la escala de guia (`--sc`) y el numero de pasos (`--nfe`).

Se trata de un artefacto de investigacion orientado a estudiar los embeddings de texto como espacio latente para difusion, no de un modelo listo para produccion. Su relevancia radica en que es el mejor modelo de la release del paper, con una perplexity de muestras (Gen. PPL) de 17.8 bajo GPT-2-Large, cercana a la del texto real (15.4) y mejor que GPT-2-M (20.8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion language model continuo (Embedded Language Flow) con flow matching sobre embeddings de texto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (secuencias de entrenamiento y muestreo) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato `.pt`) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy); codigo bajo MIT |
| Formato de pesos | PyTorch (`.pt`, pesos EMA con config embebida y tokenizer T5Gemma-2) |

## Arquitectura y entrenamiento

ELF-M es un modelo de difusion continua que modela el flujo (flow matching) sobre el espacio de embeddings de un encoder-decoder T5Gemma-2-270M previamente destilado (T5Gemma-2-270M-OWTdistilled). El proceso genera una secuencia completa de embeddings de 1024 posiciones y, en una etapa separada, los decodifica a tokens mediante el decodificador del modelo T5Gemma-2 subyacente. El muestreo se realiza con un sampler SDE y self-conditioning guidance, donde `--sc` controla la escala de guia y `--nfe` el numero de evaluaciones de funcion (pasos de integracion).

El entrenamiento se llevo a cabo sobre OpenWebText-1024 (secuencias de 1024 tokens), durante 5 epocas con batch de 512, sobre las embeddings congeladas del estudiante destilado. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de preferencias; el objetivo es la modelizacion generativa no condicionada de texto web en el espacio de embeddings. La innovacion principal es el propio planteamiento: demostrar que escalar y destilar los embeddings de texto mejora la "difusibilidad" del espacio latente, es decir, la facilidad con la que una difusion continua puede modelarlo y generar muestras coherentes.

## Capacidades

- Generacion de texto no condicionada (unconditional) en ingles, estilo texto web.
- Modelado generativo en espacio de embeddings continuos con decodificacion posterior a tokens.
- Control del muestreo mediante escala de guia (`--sc`) y numero de pasos (`--nfe`), lo que permite explorar el compromiso entre calidad y coste computacional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: solo ingles.
- No es un modelo de instrucciones ni de chat; no acepta prompts condicionantes en el sentido habitual.

## Casos de uso

- Investigacion sobre espacios latentes de embeddings: el modelo permite estudiar como se organiza el espacio de embeddings de un T5Gemma destilado y como una difusion continua lo modela, comparando con el modelo autorregresivo original.
- Reproduccion de experimentos del paper: sirve como checkpoint de referencia (el mejor de la release) para validar la metodologia de *Scaling and Distilling Text Embeddings for Better Diffusibility* con los scripts `sample.py` y `evaluate.py`.
- Evaluacion de tecnicas de muestreo en difusion: al exponer `--sc` y `--nfe`, permite barrer sistematicamente el compromiso calidad-coste y comparar samplers SDE con self-conditioning.
- Generacion de texto sintetico de estilo web para estudios de distribucion: util para analizar propiedades estadisticas (entropia unigram, perplexity bajo GPT-2-Large) de texto generado por difusion frente a texto real.
- Baseline en comparativas de modelos de difusion de lenguaje: proporciona un punto de referencia con metricas publicadas (Gen. PPL 17.8 a entropia 5.45) para contrastar nuevas arquitecturas.
- Docencia y divulgacion: ejemplo practico y reproducible de diffusion language models con flow matching sobre embeddings, con codigo abierto bajo MIT y pesos descargables sin login.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre OpenWebText-1024, con muestreo a `--sc 3 --nfe 512`:

| Modelo / referencia | Gen. PPL (GPT-2-Large) | Entropia unigram |
|---|---|---|
| Texto real (OpenWebText-1024) | 15.4 | 5.43 |
| ELF-M-T5Gemma2distilled | 17.8 | 5.45 |
| GPT-2-M | 20.8 | 5.45 |

Gen. PPL es la perplexity de las muestras evaluada con GPT-2-Large; la entropia es la entropia unigram de las muestras. El paper incluye un barrido completo sobre `--sc` y `--nfe`. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar de tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2.0 GB, lo que sugiere que el checkpoint en punto flotante cabe en GPUs de consumo con suficiente memoria (orientativamente, un checkpoint de ese tamano en FP32 requiere del orden de 2-4 GB de VRAM, ademas de la memoria del decodificador T5Gemma-2-270M).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 4090 o superior deberia ser suficiente, aunque el coste real depende del numero de pasos (`--nfe 512` implica 512 evaluaciones de red por muestra).
- Cabe en GPU de consumo: probablemente si, dado el tamano del checkpoint, aunque no hay confirmacion oficial.
- Opciones de despliegue: unicamente el codigo del paper (`sample.py`, `evaluate.py` del repositorio GitHub). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, lo cual es esperable al no ser un modelo autorregresivo con pesos en safetensors/GGUF.
- Latencia y throughput: no disponibles; el muestreo con 512 pasos de integracion SDE es intrinsecamente mas costoso que la decodificacion autorregresiva token a token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Gen. PPL (OWT-1024) | Licencia |
|---|---|---|---|---|---|
| ELF-M-T5Gemma2distilled | Difusion continua sobre embeddings | no disponible | 1024 | 17.8 (entropia 5.45) | Gemma Terms of Use |
| GPT-2-M | Autorregresivo | ~355M | 1024 | 20.8 (entropia 5.45) | MIT |
| T5Gemma-2-270M-OWTdistilled | Encoder-decoder (destilado) | ~270M | no disponible | no disponible (es el encoder de embeddings) | Gemma Terms of Use |

La comparacion directa con modelos de difusion de lenguaje de otros autores no esta disponible en la informacion proporcionada. Frente a GPT-2-M, ELF-M obtiene mejor Gen. PPL a igual entropia, lo que indica muestras mas cercanas a la distribucion del texto real segun el evaluador GPT-2-Large.

## Limitaciones y advertencias

- Genera texto web en ingles sin filtro; puede producir contenido falso o sesgado.
- Es un artefacto de investigacion para estudiar embeddings como espacio latente, explicitamente no destinado a uso downstream.
- No es un modelo de instrucciones: no acepta prompts condicionantes ni mantiene conversaciones.
- Solo admite ingles y secuencias de 1024 tokens; no hay soporte multilingue ni contextos largos.
- Riesgo de alucinacion inherente al texto no condicionado y no filtrado.
- Licencia Gemma Terms of Use, que incluye la Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos. El codigo es MIT, pero los pesos no.
- No es un producto de Google ni esta respaldado por Google, pese a derivar de T5Gemma-2.
- El muestreo requiere muchos pasos (`--nfe` alto) para buena calidad, lo que encarece la inferencia frente a modelos autorregresivos.
- No hay soporte de herramientas de despliegue estandar (vLLM, llama.cpp, Ollama), lo que complica su integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/la0ka1/ELF-M-T5Gemma2distilled
- Paper: https://arxiv.org/abs/2610.01016
- Codigo: https://github.com/la0ka1/diffusing-scaled-text-embeddings
- Pagina del proyecto: https://la0ka1.github.io/diffusing-scaled-text-embeddings/
- Coleccion de todos los modelos de la release: https://huggingface.co/collections/la0ka1/diffusing-scaled-text-embeddings-6abd7ff3c91fd70bd749c197
- Modelo estudiante base (embeddings): https://huggingface.co/la0ka1/T5Gemma-2-270M-OWTdistilled
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
