# Divi19/vibe-embed-teacher

## Resumen

vibe-embed-teacher es un sistema de recuperación texto-audio desarrollado por el usuario Divi19 que combina dos modelos de 7B parámetros (LCO-Embedding-Omni-7B y e5-omni-7B, ambos derivados de Qwen2.5-Omni-7B) para generar un espacio vectorial compartido de 512 dimensiones entre canciones y descripciones textuales. Su propósito es permitir búsqueda musical semántica por "cómo suena y se siente" una pieza, con consultas como "rainy Sunday coffee shop" o "upbeat but melancholic, no vocals".

El modelo se distribuye como un adaptador LoRA (rango 16, alpha 32) aplicado sobre las capas de atención del modelo de lenguaje y del codificador de audio de LCO-Embedding-Omni-7B, junto con una etapa de fusión PCA (`combine.safetensors`) que reduce y une los vectores de ambos modelos con pesos 40%/60%. La relevancia actual radica en que supera a modelos comerciales cerrados como Mixedbread Wholembed V3 o Gemini Embedding 2 en el benchmark IncompeBench (79,2 lenient / 71,2 strict), aunque requiere GPU, y actúa como modelo profesor de un estudiante pequeño (vibe-embed) que corre en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble codificador multimodal (Qwen2.5-Omni-7B) con LoRA sobre atención; fusión PCA a 512 dimensiones |
| Parametros totales | 2 × 7B (dos modelos de 7B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (consultas de ejemplo en inglés) |
| Licencia | Apache-2.0 (LoRA); modelos base: Apache-2.0 y MIT |
| Formato de pesos | safetensors (PEFT/LoRA); el repo pesa 0,1 GB sin los modelos base |

## Arquitectura y entrenamiento

El sistema une dos modelos multimodales de 7B: LCO-Embedding-Omni-7B (Apache-2.0), sobre el que se aplica un LoRA (rango 16, alpha 32) en las capas de atención del modelo de lenguaje y del codificador de audio, y e5-omni-7B (MIT), que se usa sin modificaciones. Ambos están construidos sobre Qwen2.5-Omni-7B (Apache-2.0). Cada modelo produce un vector de 3.584 dimensiones; ambos se normalizan, se ponderan al 40% y 60% respectivamente, se concatenan y se reducen a 512 dimensiones mediante PCA almacenada en `combine.safetensors`.

El procesamiento de audio utiliza señales a 16 kHz mono divididas en ventanas de 30 segundos (se conserva la última si tiene al menos 2 segundos). Los vectores por ventana se normalizan, se promedian y luego se fusionan entre modelos. El cargador (`vibe_teacher.py`) añade automáticamente el prompt propio de cada modelo, de modo que las búsquedas no requieren instrucción explícita. El adaptador se entrenó sobre el dataset Divi19/vibebench. No se dispone de información sobre la composición del dataset de entrenamiento, número de tokens ni uso de RLHF/DPO.

## Capacidades

- Recuperación texto-audio (text-to-audio-retrieval): búsqueda semántica de canciones a partir de descripciones en lenguaje natural.
- Generación de embeddings de 512 dimensiones en un espacio vectorial compartido para audio y texto.
- Búsqueda sin instrucción explícita: el cargador inyecta los prompts internos de cada modelo.
- Procesamiento de audio a 16 kHz mono con ventanas de 30 segundos.
- Similitud coseno como métrica de recuperación entre consultas y canciones.
- Capacidad como modelo profesor para destilación hacia un estudiante más pequeño (vibe-embed).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Búsqueda musical semántica en catálogos de bibliotecas: indexar canciones con el codificador de audio y permitir consultas en lenguaje natural como "upbeat but melancholic, no vocals", aprovechando el espacio vectorial de 512 dimensiones.
- Motores de recomendación por "vibe": generar embeddings de canciones nuevas y calcular similitud coseno con las preferencias textuales del usuario para construir listas afines.
- Curaduría de playlists para catalogos de música con licencia libre: filtrar canciones CC por descripción emocional antes de seleccionar candidatas para una playlist.
- Herramientas de descubrimiento musical para artistas y sellos: localizar referencias similares dentro de un catálogo propio a partir de descripciones textuales.
- Generación de conjuntos de datos de entrenamiento para destilación: usar los vectores del profesor para entrenar modelos pequeños como vibe-embed que funcionen en CPU.
- Investigación en recuperación multimodal: banco de pruebas con el dataset VibeBench para comparar sistemas CLAP, DCLAP y modelos cerrados bajo un mismo protocolo.
- Sistemas de etiquetado automático de audio: asignar etiquetas descriptivas a grabaciones buscando los vecinos más cercanos en el espacio vectorial frente a un diccionario de descripciones.

## Benchmarks y rendimiento

Resultados medidos por el autor con el mismo código para todos los modelos. IncompeBench: 500 búsquedas escritas sobre 1.574 canciones con licencia permisiva, nDCG@10 × 100. Song Describer: una descripción por grabación, recall@10.

| Modelo | Tamano | Licencia | IncompeBench lenient | IncompeBench strict | Song Describer R@10 |
|---|---|---|---|---|---|
| vibe-embed-teacher (este repo) | 2 × 7B (GPU) | Apache-2.0 (LoRA) | 79,2 | 71,2 | 58,8 |
| vibe-embed v1.3 (estudiante, CPU) | 35 MB audio + 664 MB búsqueda | Apache-2.0 | 72,1 | 62,4 | 47,5 |
| DCLAP (AudioMuse-AI) | No disponible | AGPL-3.0 | 56,2 | 46,5 | 30,8 |
| LAION-CLAP music + speech | No disponible | Apache-2.0 | 53,3 | 44,0 | 31,7 |
| PE-AV large | No disponible | Apache-2.0 | 55,9 | 47,8 | 48,6 |
| PE-AV base | No disponible | Apache-2.0 | 50,7 | 42,6 | 46,4 |
| PE-AV small | No disponible | Apache-2.0 | 52,8 | 44,6 | 47,8 |
| LCO-Embedding-Omni-7B | 7B | Apache-2.0 | 76,9 | 68,2 | 41,9 |
| e5-omni-7B | 7B | MIT | 74,4 | 65,3 | 53,0 |

En las mitades de test (nunca usadas para seleccionar): IncompeBench 80,2 (lenient) y 72,3 (strict), Song Describer R@10 56,5.

Resultados publicados en la página de Mixedbread para IncompeBench (medidos en marzo de 2026, no re-medidos por el autor):

| Modelo | IncompeBench lenient | IncompeBench strict |
|---|---|---|
| Mixedbread (Wholembed V3, solo API) | 77,3 | 65,1 |
| Gemini Embedding 2 (solo API) | 72,5 | 64,0 |
| CLaMP 3 | 70,4 | 57,9 |
| ColQwen-Omni | 65,4 | 51,4 |
| TTMR++ | 64,5 | 50,2 |
| CLAP | 59,4 | 46,0 |

VibeBench (1.831 canciones CC retenidas, 500 peticiones reales, top 10 graduado por Phi-4; acuerdo con humanos κ ≈ 0,47, señal secundaria):

| Sistema | nDCG@10 all | nDCG@10 test |
|---|---|---|
| vibe-embed-teacher (este repo) | 0,7939 | 0,7866 |
| LCO-Embedding-Omni-7B tal cual | 0,7494 | 0,7415 |
| e5-omni-7B tal cual | 0,7309 | 0,7214 |
| vibe-embed v1.2 (estudiante) | 0,7329 | 0,7191 |
| DCLAP (AudioMuse-AI) | 0,6371 | 0,6312 |
| LAION CLAP music + speech | 0,5740 | 0,5683 |
| BM25 sobre tarjetas de canción | 0,5307 | 0,5245 |

## Requisitos de hardware

- VRAM estimada: 20 GB pico medido en NVIDIA L4, cargando un modelo cada vez (comportamiento por defecto en GPU con menos de 60 GB).
- Con `low_memory=False` se mantienen ambos modelos en memoria, lo que requiere más de 60 GB de VRAM.
- GPU recomendadas: NVIDIA L4 (verificado); tarjetas con 24 GB o más (RTX 4090, A100) también deberían ser suficientes según el pico medido de 20 GB.
- No cabe en GPU de consumo con 8-16 GB en configuración estándar; el estudiante vibe-embed está pensado para CPU.
- Despliegue: requiere CUDA; dependencias `torch`, `transformers`, `peft`, `safetensors`, `numpy` y `ffmpeg` para `load_audio`. Probado con transformers 5.24.1, peft 0.22.0 y torch 2.14.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IncompeBench strict | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vibe-embed-teacher | 2 × 7B | No disponible | 71,2 | Apache-2.0 (LoRA) + bases | Hugging Face (requiere GPU) |
| LCO-Embedding-Omni-7B | 7B | No disponible | 68,2 | Apache-2.0 | Hugging Face |
| e5-omni-7B | 7B | No disponible | 65,3 | MIT | Hugging Face |
| Mixedbread Wholembed V3 | No disponible | No disponible | 65,1 | Propietaria | Solo API |
| Gemini Embedding 2 | No disponible | No disponible | 64,0 | Propietaria | Solo API |
| DCLAP | No disponible | No disponible | 46,5 | AGPL-3.0 | Repositorio abierto |
| LAION-CLAP music + speech | No disponible | No disponible | 44,0 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere GPU CUDA; no está diseñado para ejecutarse en CPU sin destilar hacia vibe-embed.
- El repo solo contiene el adaptador LoRA y la etapa de fusión (0,1 GB); los dos modelos base de 7B se descargan de sus propios repositorios en las revisiones fijadas en `config.json`.
- La evaluación VibeBench usa un LLM como juez (Phi-4) con acuerdo κ ≈ 0,47 frente a grados validados por humanos, por debajo del umbral habitual de 0,6; debe tratarse como señal secundaria.
- Los resultados en IncompeBench de modelos de terceros (Mixedbread, Gemini, CLaMP 3, etc.) proceden de la página publicada por Mixedbread y no han sido re-medidos por el autor; la comparación no es estrictamente homogénea.
- Riesgo de alucinación en la interpretación de consultas ambiguas no cuantificado; no se dispone de datos sobre sesgos.
- Idiomas soportados no documentados; los ejemplos de consulta están en inglés.
- El modelo base e5-omni-7B tiene licencia MIT y LCO-Embedding-Omni-7B Apache-2.0; la licencia del LoRA es Apache-2.0, pero deben respetarse las condiciones de ambos modelos base en uso comercial.
- El adaptador se entrenó sobre VibeBench, un dataset del mismo autor, por lo que existe riesgo de sobreajuste al dominio evaluado.
- El modelo no genera texto ni realiza tool calling; su único propósito es la generación de embeddings para recuperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Divi19/vibe-embed-teacher
- Estudiante (vibe-embed): https://huggingface.co/Divi19/vibe-embed
- Demo (vibe-search): https://huggingface.co/spaces/Divi19/vibe-search
- Dataset de benchmark (VibeBench): https://huggingface.co/datasets/Divi19/vibebench
- Modelo base LCO-Embedding-Omni-7B: https://huggingface.co/LCO-Embedding/LCO-Embedding-Omni-7B
- Modelo base e5-omni-7B: https://huggingface.co/Haon-Chen/e5-omni-7B
- Modelo base Qwen2.5-Omni-7B: https://huggingface.co/Qwen/Qwen2.5-Omni-7B
- Página de Mixedbread con resultados de IncompeBench: https://www.mixedbread.com/evals/incompebench
