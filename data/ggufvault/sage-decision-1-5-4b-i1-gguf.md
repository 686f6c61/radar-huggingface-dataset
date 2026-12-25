# ggufvault/Sage-Decision-1.5-4B-i1-GGUF

## Resumen

Sage-Decision-1.5-4B-i1-GGUF es la version cuantizada en formato GGUF del modelo internlm/Sage-Decision-1.5-4B, un modelo multimodal de 4.205.751.296 parametros (4.54B segun la model card) especializado en toma de decisiones ("decision-making") y prediccion estructurada. Lo publica el usuario ggufvault, que actua como cuantizador, y la arquitectura declarada es Qwen3_5ForConditionalGeneration, con linaje ascendente en Qwen/Qwen3.5-4B segun la propia model card.

La relevancia de esta ficha esta en que, dentro de la familia Sage-Decision-1.5, la variante de 4B alcanza 68.63 en el Public Decision Index 0.3 y 88.20 en la dimension de herramientas ("Tools"), cifras por encima de varios modelos cerrados de referencia listados por el autor (GPT-6 Luna, Microsoft Decision 1.1, Gemini Decision 1, Jev 1.14), lo que la sitúa como una opcion pequena y desplegable en local para tareas de decision y uso de herramientas.

Esta edicion concreta emplea cuantizacion no lineal IQ4_XS con imatrix (perfil "i1"), proteccion de tensores de embedding/salida en Q8_0 y un corpus de calibracion hibrido de chat, herramientas, codigo y razonamiento. El repositorio ocupa 2.7 GB y se distribuye bajo licencia Apache-2.0, lista para llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, linaje Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 (~4.54B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (imatrix, perfil i1); Q8_0/Q6_K/Q5_K_M/Q4_K_M disponibles en el repo hermano ggufvault/Sage-Decision-1.5-4B-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantizado desde internlm/Sage-Decision-1.5-4B) |

## Arquitectura y entrenamiento

El modelo base es un modelo multimodal de arquitectura Qwen3_5ForConditionalGeneration (la model card etiqueta el pipeline como image-text-to-text y menciona tareas de vision), con template de chat ChatML de Qwen preparado para modo "thinking" y con soporte de etiquetas tool_call para function calling. La cuantizacion la realiza ggufvault con llama.cpp usando cuantizacion no lineal IQ4_XS guiada por una matriz de importancia (imatrix) y con proteccion de tensores de embedding y salida en Q8_0, bajo el perfil de tensores "kaggle_27b_q8".

No se informa en la informacion disponible del numero de tokens de entrenamiento ni de la composicion completa del dataset de preentrenamiento o de si hubo RLHF/DPO. Lo que si se documenta es el corpus de calibracion usado para generar la imatrix: bartowski_v6, un conjunto hibrido compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, orientado a cubrir conversacion multi-turno, llamadas a herramientas, matematicas con razonamiento en cadena y fragmentos de codigo.

## Capacidades

- Generacion de texto conversacional con template ChatML y soporte de modo "thinking" (etiquetas think) segun la model card.
- Capacidades multimodales de imagenes: el repository declara image-text-to-text y el template Jinja embebido gestiona entradas de imagen y video con tokens de vision (vision_start, image_pad, vision_end).
- Function calling y tool calling mediante etiquetas tool_call con payload JSON y bloque de herramientas en el mensaje de sistema.
- Prediccion estructurada y toma de decisiones (tags structured-prediction, decision-making).
- Razonamiento matematico y de codigo, reflejado en la composicion del corpus de calibracion (gsm8k, Python code instructions).
- Capacidades de recuperacion ("Retrieval") evaluadas explicitamente en el Public Decision Index.
- Conversacion multi-turno.
- Soporte multilingue: no disponible.

## Casos de uso

- Agentes de decision automatizada: la dimension "Tools" (88.20) y "Public Decision Index" (68.63) hacen del modelo una opcion para pipelines de enrutamiento o seleccion de acciones con salida estructurada en local.
- Asistentes con function calling sobre APIs internas: el template ChatML con bloque y etiquetas tool_call permite integrar el modelo en entornos con herramientas JSON definidas por el usuario.
- Clasificacion y puntuacion de incidencias con razonamiento: la combinacion de "Research" y "Language" (71.58) permite generar explicaciones cortas acompanando cada decision en un flujo de triaje.
- Extraccion de informacion de imagenes de baja complejidad: al soportar entradas de imagen, puede usarse para triaje de tickets con captura adjunta, siempre con verificacion posterior.
- Asistencia de programacion en local: el corpus de calibracion incluye codigo y razonamiento matematico, por lo que encaja en autocompletado de fragmentos o generacion de tests sobre equipos sin GPU de gama alta gracias al tamano de 2.7 GB.
- Despliegue offline en portatiles o estaciones de trabajo: al distribuirse en GGUF, el modelo se puede servir con llama.cpp, Ollama, LM Studio o Jan sin infraestructura cloud.
- Automatizacion de tareas de retaguardia: con la dimension "Retrieval" (74.28) del indice, encaja en resolucion de preguntas sobre un corpus documental recuperado por un RAG externo.

## Benchmarks y rendimiento

Los datos proceden de la model card de internlm/Sage-Decision-1.5-4B y son cifras de referencia del modelo base antes de cuantizar.

| Modelo | Decision Index 0.3 ↑ | Vision Decision Index 0.3 ↑ | Knowledge | Language | Retrieval | Tools | Arts |
|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-6 Luna (Decisions) | 47.34 | 59.89 | 31.34 | 51.06 | 49.37 | 68.05 | 37.13 |
| Microsoft Decision 1.1 | 60.78 | 68.71 | 50.32 | 63.51 | 65.28 | 75.90 | 44.07 |
| Gemini Decision 1 | 60.82 | 73.34 | 51.06 | 63.50 | 65.93 | 75.87 | 41.37 |
| Jev 1.14 | 60.70 | 74.08 | 57.12 | 61.18 | 63.53 | 73.78 | 39.16 |
| Intern-Decision-0.8B | 8.45 | 38.82 | 6.87 | 9.92 | 1.56 | 16.67 | 7.48 |
| Intern-Decision-2B | 14.99 | 53.40 | 11.50 | 18.98 | 10.81 | 19.33 | 14.17 |
| Intern-Decision-4B | 25.48 | 61.83 | 22.94 | 36.29 | 11.43 | 28.15 | 27.35 |
| Sage-Decision-1.5-0.8B | 50.82 | 58.71 | 26.50 | 53.51 | 66.14 | 71.82 | 37.64 |
| Sage-Decision-1.5-2B | 59.18 | 68.62 | 35.42 | 61.96 | 69.75 | 82.26 | 50.05 |
| **Sage-Decision-1.5-4B** | **68.63** | **75.61** | **51.59** | **71.58** | **74.28** | **88.20** | **58.00** |
| Sage-Decision-1.5-9B | 70.60 | 76.24 | 55.79 | 73.39 | 75.26 | 88.29 | 60.04 |
| Sage-Decision-1.5-27B | 73.76 | 79.35 | 62.99 | 76.03 | 76.14 | 89.01 | 63.11 |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia con IQ4_XS: el repositorio ocupa 2.7 GB, por lo que el modelo residente cabe en unos 3-4 GB de VRAM sumando el contexto.
- Cabe en GPU consumer: si, es viable en tarjetas con 6-8 GB de VRAM o mas (por ejemplo RTX 3060/4060, RX 7600, Apple Silicon con memoria unificada) con contextos moderados.
- GPUs recomendadas: para contextos largos o alto throughput, A100, H100, L40S o RTX 4090; para uso interactivo, RTX 4090 o RTX 3090 sobran.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI segun la model card; el template se describe como compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decision Index 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sage-Decision-1.5-4B (base de esta ficha) | ~4.54B | no disponible | 68.63 | Apache-2.0 | Hugging Face (internlm + GGUF) |
| Intern-Decision-4B | ~4B | no disponible | 25.48 | no disponible | Hugging Face |
| Sage-Decision-1.5-2B | ~2B | no disponible | 59.18 | Apache-2.0 | Hugging Face (variante GGUF disponible) |
| Sage-Decision-1.5-9B | ~9B | no disponible | 70.60 | Apache-2.0 | Hugging Face (variante GGUF disponible) |
| Gemini Decision 1 | no disponible | no disponible | 60.82 | propietaria | API |

## Limitaciones y advertencias

- La cuantizacion IQ4_XS introduce perdida de precision frente al modelo original en FP16/BF16; los benchmarks publicados corresponden al modelo base y no esta garantizado que se mantengan identicos tras cuantizar.
- El autor no documenta los idiomas soportados ni la longitud de contexto; conviene verificar ambos antes de usos con contextos largos o idiomas distintos del ingles.
- No se informa de las caracteristicas del dataset de preentrenamiento ni de si hubo RLHF/DPO, lo que dificulta estimar sesgos o riesgo de alucinacion.
- En tareas de vision, el template del chat exige que los mensajes de sistema no contengan imagenes; es una restriccion tecnica a tener en cuenta.
- Los casos de decision y tool calling en produccion deberian llevar validacion y verificacion humana: el modelo no documenta un systema de citaciones ni de comprobacion de hechos.
- El license Apache-2.0 es permisivo, pero conviene revisar la licencia del modelo base (internlm/Sage-Decision-1.5-4B) antes de uso comercial porque la informacion disponible no la detalla.
- El repo tiene 907 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de validacion es todavia pequena.
- No se ha publicado informacion sobre el rendimiento real del GGUF cuantizado en latency o calidad, ni sobre posibles diferencias frente al modelo de referencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-i1-GGUF
- Modelo base: https://huggingface.co/internlm/Sage-Decision-1.5-4B
- Repositorio hermano con K-quants estaticos: https://huggingface.co/ggufvault/Sage-Decision-1.5-4B-GGUF
- Linaje ascendente (Qwen 3.5): https://huggingface.co/Qwen/Qwen3.5-4B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5 ; https://huggingface.co/datasets/openai/gsm8k ; https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
