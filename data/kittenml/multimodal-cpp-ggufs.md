# KittenML/multimodal.cpp-ggufs

## Resumen

Multimodal.cpp-ggufs es un repositorio de coleccion de pesos en formato GGUF publicados por KittenML para su motor de inferencia multimodal escrito en C++ nativo, multimodal.cpp. No contiene un unico modelo, sino el catalogo de conversiones a GGUF y ggml de decenas de modelos base de terceros que cubren voz sintetica (text-to-speech), reconocimiento automatico del habla, clasificacion de audio, generacion de imagen y generacion de video. El repositorio actua como espejo de distribucion: cada subcarpeta corresponde a un modelo original con sus precisiones disponibles (f32, bf16, f16, q8_0, q4_k y, en el caso de imagen, fp8, nvfp4, q6_k, q5_k, q3_k, q2_k).

El objetivo es permitir la ejecucion on-device de modelos de audio y generacion visual sin dependencias de Python ni de entornos CUDA propietarios, usando la libreria GGML y una interfaz de linea de comandos unificada (`multimodal pull`, `multimodal run`). Por su alcance, es un recurso de utilidad practica para equipos que desplieguen inferencia local en CPU, GPU o dispositivos embebidos, mas que un modelo innovador en si mismo. Su relevancia actual reside en la amplia cobertura de licencias y sistemas (desde Kokoro-82M hasta FLUX.2-klein-4B o Wan2.2-TI2V-5B) bajo una misma interfaz de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos heterogeneos (conformer, transformers de TTS/ASR, difusion, clasificadores de audio); no disponible un valor unico |
| Parametros totales | No disponible; el repo agrupa modelos desde 82M hasta varios miles de millones |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32, bf16, f16, fp8, nvfp4, q8_0, q6_k, q5_k, q5_1, q5_0, q4_k, q4_1, q4_0, q3_k, q2_k, iq3_xxs, int8, int4 (Q4_K_M + Q8_0), segun cada modelo |
| Idiomas soportados | No disponible (el modelo base indic-conformer-600m-multilingual sugiere soporte multilingue de lenguas indias, pero no se detalla) |
| Licencia | other (licencia del repositorio). Cada submodelo conserva la licencia de origen: MIT, BSD-3-Clause, Apache-2.0, FLUX Kommunity License, BreezeBlue Research and Non-Commercial, Fish Audio Community License, etc. |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura unica: agrupa cuantizaciones de modelos de terceros. Cada carpeta contiene los pesos GGUF de un modelo original y una ficha en `README.md` propia. Se distinguen claramente varios dominios: clasificacion de audio (AST-AudioSet, basado en MIT/ast-finetuned-audioset-10-10-0.4593, en f32), ASR (IndicConformer-600M, Cohere-Transcribe-2.0 en variantes standard y nano, KittenASR en tiny/small/medium), TTS (KittenTTS-0.8, Chatterbox-Turbo, Breeze-TTS-2, Drama3-Small) y generacion visual (FLUX.2-Klein-4B, FLUX.3-Image-Klein, y referencias a Wan2.2-TI2V-5B, Qwen-Image-2.1 y Z-Image-Turbo entre los modelos base).

No se proporcionan detalles de entrenamiento propios (tokens, composicion de dataset, RLHF/DPO) porque el autor del repositorio no entrena modelos: realiza la conversion a GGUF. Las innovaciones tecnicas destacables son de infraestructura: la integracion con multimodal.cpp (inferencia nativa en C++ con GGML) y la disponibilidad de cuantizaciones multiples (desde f32 hasta q2_k o iq3_xxs) para ajustar huella de memoria y calidad.

## Capacidades

- Sintesis de voz (TTS) con varios modelos y tamanos, desde KittenTTS-0.8 (714,4 MB en total con todas sus variantes) y Kokoro-82M hasta Breeze-TTS-2 (41,0 GB en el repositorio).
- Reconocimiento automatico del habla (ASR), incluyendo variantes ASR ligadas a modelos de tipo Whisper, Cohere Transcribe, Parakeet TDT y Moonshine.
- Clasificacion de audio con AST-AudioSet (clasificacion de eventos sonoros sobre AudioSet).
- Generacion de imagen (text-to-image) mediante FLUX.2-Klein-4B, FLUX.3-Image-Klein y otros modelos de imagen listados como base.
- Generacion de video (text-to-video / image-to-video) con soporte declarado en los tags y modelos base como Wan2.2-TI2V-5B o LTX-2.5.
- Ejecucion on-device mediante GGML, sin necesidad de Python en tiempo de inferencia.
- Gestion de modelos con CLI unificada (`multimodal pull` y `multimodal run`).
- Múltiples precisiones y esquemas de cuantizacion para adaptar el modelo al hardware disponible.
- No se documenta soporte de tool calling ni de agentes; esas capacidades no son propias de este repositorio.

## Casos de uso

- Sintesis de voz en dispositivos empotrados: ejecutar KittenTTS-0.8 o Kokoro-82M via multimodal.cpp sin dependencias Python, con pesos de pocos cientos de MB en CPU ARM o GPU integrada.
- Transcripcion local en tiempo real: usar Cohere-Transcribe-2.0-Nano (1,8 GB) o KittenASR-Tiny (1,8 GB) para dictado, subtitulado o asistentes offline con baja huella de disco.
- Generacion de imagenes local sin nube: cargar FLUX.2-Klein-4B en cuantizacion q4_k para prototipado creativo en estaciones de trabajo con GPU de gama alta.
- Clasificacion de eventos acusticos: integracion de AST-AudioSet en pipelines de monitorizacion industrial, domotica o deteccion de sonidos de alerta.
- Traduccion o accesibilidad multilingue: IndicConformer-600M para reconocimiento del habla en lenguas indias y modelos TTS multilingues para doblaje automatico en produccion local.
- Generacion de video con modelos Wan2.2-TI2V-5B o LTX-2.5 en cuantizaciones bajas para prototipado de cortos o animaciones en equipos con VRAM limitada.
- Empaquetado de cadenas ASR + LLM + TTS en aplicaciones de escritorio (por ejemplo, un asistente de voz) usando el mismo runtime C++ para todos los componentes.
- Benchmarking comparativo de cuantizaciones: dado que cada modelo se ofrece en varios formatos (f32 hasta q2_k), permite evaluar la degradacion de calidad frente a la reduccion de tamano en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se aportan metricas (MMLU, WER, MOS, FID, PSNR, latencias o throughput) en la model card ni en los metadatos de Hugging Face. El repositorio se limita a listar precisiones, tamanos y licencias por submodelo.

## Requisitos de hardware

- No es posible dar una cifra unica de VRAM porque el repositorio agrupa modelos con tamanos muy diferentes: desde KittenTTS-0.8 (714,4 MB) o KittenASR-Tiny (1,8 GB) hasta Breeze-TTS-2 (41,0 GB en su conjunto) o FLUX.2-Klein-4B (72,1 GB en todas sus precisiones). La huella de inferencia depende del submodelo y de la precision elegidos.
- Modelos pequenos (KittenTTS-0.8, IndicConformer-600M, Cohere-Transcribe-2.0-Nano, KittenASR-Tiny) caben en GPUs de consumo (RTX 3060 8 GB o superiores) y en muchas CPU.
- Modelos medios (Chatterbox-Turbo 6,1 GB, Cohere-Transcribe-2.0 8,5 GB, Drama3-Small 10,5 GB) requieren GPU con 12-24 GB o cuantizaciones q4_k/q8_0 en equipos de 8-16 GB.
- Modelos grandes (FLUX.2-Klein-4B, FLUX.3-Image-Klein, Breeze-TTS-2) requieren cuantizaciones bajas (q4_k, q3_k, q2_k) para caber en 24 GB; en precision completa se recomienda A100/H100 80 GB o GPUs de 48 GB o mas.
- Opciones de despliegue: el runtime oficial es multimodal.cpp, que usa GGML y ofrece CLI (`multimodal pull` / `multimodal run`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, aunque el formato GGUF es compatible con herramientas del ecosistema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El repositorio no es comparable con un modelo concreto, por lo que se ofrece una comparativa de los submodelos mas representativos frente a alternativas de su misma categoria:

| Componente | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KittenTTS-0.8 (multimodal.cpp) | ~0,8 B | no disponible | TTS | Segun variante (0.8/int8) | HF (KittenML) |
| Kokoro-82M | 82 M | no disponible | TTS | Apache-2.0 (segun modelo original) | HF (hexgrad/Kokoro-82M) |
| IndicConformer-600M | 600 M | no disponible | ASR multilingue (lenguas indias) | MIT | HF (ai4bharat) |
| Cohere-Transcribe-2.0 / Nano | no disponible | no disponible | ASR | Apache-2.0 | HF (CohereLabs) |
| FLUX.2-Klein-4B | 4 B | no disponible | Text-to-image | Apache-2.0 | HF (black-forest-labs) |
| Wan2.2-TI2V-5B | 5 B | no disponible | Text/image-to-video | no disponible | HF (Wan-AI) |

La diferencia respecto a los modelos originales es la disponibilidad en formato GGUF y la integracion en un runtime C++ especifico, no una mejora de calidad del modelo subyacente.

## Limitaciones y advertencias

- Licencias heterogeneas: aunque el repositorio declara `license: other`, cada submodelo mantiene su propia licencia original; algunas restringen el uso comercial (BreezeBlue Research and Non-Commercial License, Fish Audio Community License, FLUX Kommunity License). Deben revisarse por separado antes de produccion.
- Algunos modelos marcados como "No licence stated" (KittenASR-Medium-Enhanced, KittenASR-Tiny) tienen estatus legal incierto para uso comercial.
- No hay datos de benchmarks, calidad, WER/MOS, ni de comportamiento en dominios no ingleses en la informacion disponible.
- Ausencia de informacion sobre longitudes de contexto y ventanas de audio/video maximas.
- Riesgo de alucinacion o artefactos en generacion (audio, imagen, video) no cuantificado; la cuantizacion agresiva (q2_k, iq3_xxs) puede degradar la calidad de forma perceptible, especialmente en modelos de difusion.
- El repositorio pesa 1123,7 GB; el coste de almacenamiento y de descarga es alto si se desea todo el catalogo.
- La inferencia via multimodal.cpp esta sujeta a la madurez del motor: no hay evidencia publicada en la informacion disponible de cobertura de GPUs, precision o multiplataforma.
- Uso de video, imagen y audio generativos puede requerir cumplimiento con legislacion de derechos de autor y de transparencia en la Union Europea; no hay advertencias al respecto en el repositorio.
- No hay garantia de compatibilidad con el ecosistema llama.cpp/vLLM; el formato GGUF es comun, pero la carga de tensores multimodales puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Repositorio del runtime: https://github.com/KittenML/multimodal.cpp
- Script de instalacion: https://raw.githubusercontent.com/KittenML/multimodal.cpp/main/install.sh
- Modelos base relevantes:
  - https://huggingface.co/hexgrad/Kokoro-82M
  - https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0
  - https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
  - https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
  - https://huggingface.co/black-forest-labs/flux-3-image-klein
  - https://huggingface.co/BreezeBlue/Breeze-TTS-2
  - https://huggingface.co/fishaudio/drama-3
  - https://huggingface.co/ResembleAI/chatterbox-turbo
  - https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
  - https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
  - https://huggingface.co/KittenML/kitten-asr-tiny
  - https://huggingface.co/KittenML/kitten-tts-micro-0.8
- Licencias referenciadas:
  - https://opensource.org/license/mit
  - https://opensource.org/license/bsd-3-clause
  - https://www.apache.org/licenses/LICENSE-2.0
