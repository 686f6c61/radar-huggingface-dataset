# a8nova/adreno-llms-weights

## Resumen

`a8nova/adreno-llms-weights` es un repositorio de pesos preconvertidos en fp16 (y en un caso, formato ternario `tqb`) para una coleccion de modelos pequenos optimizados para ejecutarse en GPUs Adreno 6xx de telefonos Android no insignia. El autor, a8nova, mantiene el proyecto `adreno-llms`, un runtime C++/OpenCL que consume estos binarios mediante un layout propio generado por una herramienta llamada NNOpt. No son pesos compatibles con `transformers` ni PyTorch: el formato es propietario y solo lo entiende el runtime del repositorio de GitHub.

El repositorio agrupa modelos de muy distinto tipo y tamano: desde SSM (Mamba, Mamba2) y transformers pequenos (SmolLM2-135M, Qwen2.5-0.5B, LFM2.5-350M, OpenELM-270M) hasta modelos de audio y vision (Whisper-tiny, Kokoro-82M, MusicGen-small, SeamlessM4T, Depth-Anything-V2-Small, Stable Audio Open Small, OpenVoiceV2, Pocket-TTS, Moonshine-tiny) y un modelo ternario de 27B (Ternary-Bonsai-2.5-27B) con torre de vision. El tamano total del repo es de 112,7 GB.

Su relevancia radica en que permite inferencia on-device en hardware movil modesto (por ejemplo, Adreno 618 en un Motorola Razr 2020) con tasas de decodificacion de entre 4 y 23 tokens por segundo segun el modelo, sin depender de la nube. La licencia del repositorio de artefactos es Apache 2.0, pero los pesos subyacentes tienen licencias diversas (Apache 2.0, MIT, CC-BY-NC 4.0, Apple Sample Code License, Liquid AI Open License y Stability AI Community License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: SSM (Mamba, Mamba2), transformer denso (SmolLM2, Qwen2.5, LFM2.5, OpenELM), encoder-decoder (Whisper, SeamlessM4T), modelos de audio (Kokoro, MusicGen, Stable Audio Open, Pocket-TTS, OpenVoiceV2), vision (Depth-Anything-V2), ASR (Moonshine), y un modelo ternario de 27B (Ternary-Bonsai-2.5-27B) con torre de vision |
| Parametros totales | Variable por modelo: 25M (Depth-Anything-V2-Small) a 27B (Ternary-Bonsai-2.5-27B); el resto entre 27M y 590M |
| Parametros activos | No aplica (no se describe ningun modelo MoE en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (mayoria de binarios) y formato ternario `tqb` (Bonsai 2.5 27B, Q2) |
| Idiomas soportados | No disponible (los modelos upstream tienen cobertura variable; no se detalla) |
| Licencia | Apache 2.0 para los artefactos de conversion; los pesos upstream tienen licencias diversas (Apache 2.0, MIT, CC-BY-NC 4.0, Apple ASCL, Liquid AI Open License, Stability AI Community License) |
| Formato de pesos | Binarios propietarios `model.fp16.bin`, `model.tqb`, `vision.nnb`, `model.fp16.meta.json`, `tokenizer.json`, `tokenizer_vocab.bin`; no compatibles con `transformers` ni PyTorch |

## Arquitectura y entrenamiento

Este repositorio no entrena modelos propios: redistribuye conversiones de pesos de modelos upstream ya entrenados. La arquitectura subyacente depende de cada entrada. Se incluyen:

- SSM: `mamba-130m` y `mamba2-130m` (state-spaces), con 130M parametros cada uno.
- Transformers densos: SmolLM2-135M-Instruct, Qwen2.5-0.5B-Instruct, LFM2.5-350M, OpenELM-270M-Instruct.
- Audio y voz: Whisper-tiny (39M, ASR), Kokoro-82M (TTS), MusicGen-small (~590M, text-to-music), SeamlessM4T-unity-small (~323M, S2ST/S2TT), OpenVoiceV2 (~32M, clonacion de voz), Pocket-TTS (~100M), Moonshine-tiny (~27M, ASR en streaming).
- Vision: Depth-Anything-V2-Small (~25M, estimacion de profundidad).
- Audio generativo: Stable Audio Open Small (~341M, text-to-audio).
- Modelo ternario grande: Ternary-Bonsai-2.5-27B (27B parametros, cuantizacion ternaria Q2) con torre de vision de 0,46B (`mmproj-Q8_0`).

La innovacion tecnica destacable es el pipeline de conversion y el runtime C++/OpenCL, generados por NNOpt (un agente de codigo para portar y optimizar redes neuronales a Android). Los binarios usan un layout propio descrito en ficheros `model.fp16.meta.json`, y el runtime los ejecuta directamente sobre OpenCL en GPUs Adreno. No se proporcionan detalles de datos de entrenamiento, tokens vistos, ni si hubo RLHF/DPO, porque el entrenamiento corresponde a los modelos upstream y no se documenta aqui.

## Capacidades

- Generacion de texto y chat: SmolLM2-135M-Instruct, Qwen2.5-0.5B-Instruct, LFM2.5-350M (instruct) y OpenELM-270M-Instruct.
- Razonamiento y matematicas: limitado por el tamano de los modelos (135M a 500M); no hay benchmarks publicados en la informacion disponible.
- Codigo: no se documenta soporte especifico; depende del modelo upstream.
- Vision: estimacion de profundidad con Depth-Anything-V2-Small; torre de vision en Ternary-Bonsai-2.5-27B (`vision.nnb`).
- Audio: ASR con Whisper-tiny y Moonshine-tiny (streaming); TTS con Kokoro-82M y Pocket-TTS; clonacion de voz con OpenVoiceV2; traduccion voz-a-voz y voz-a-texto con SeamlessM4T-unity-small; generacion de musica con MusicGen-small; generacion de audio a partir de texto con Stable Audio Open Small.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (depende del modelo upstream; SeamlessM4T soporta multiples idiomas, pero no se detalla).
- Modo thinking: no disponible.
- Inferencia on-device en Android via OpenCL sobre GPU Adreno 6xx.

## Casos de uso

- Asistente de chat offline en telefono Android: usar SmolLM2-135M-Instruct o Qwen2.5-0.5B-Instruct con el runtime C++/OpenCL para conversaciones locales sin conexion, con 14,57 y 8,45 tok/s respectivamente en Adreno 618.
- Transcripcion de voz en streaming: Moonshine-tiny (~27M) para ASR en tiempo real en el dispositivo, util para notas de voz o subtitulos locales.
- Sintesis de voz: Kokoro-82M para TTS on-device en aplicaciones de accesibilidad o lectura de textos.
- Traduccion de voz a voz: SeamlessM4T-unity-small (~323M) para traduccion simultanea en conversaciones presenciales sin salida a la nube.
- Generacion musical y de audio: MusicGen-small y Stable Audio Open Small para crear clips de musica o efectos de sonido a partir de texto en el telefono.
- Clonacion de voz: OpenVoiceV2 (~32M) para personalizar voces en apps de contenido o asistentes personales.
- Estimacion de profundidad para vision: Depth-Anything-V2-Small (~25M) para efectos AR o procesado de imagen en tiempo real.
- Razonamiento multimodal en dispositivo de gama alta: Ternary-Bonsai-2.5-27B con torre de vision en Adreno 840 (Galaxy S26+), a 7,16 tok/s, para tareas de comprension de imagen y texto sin nube.
- Integracion en apps Android: la app Edgi descarga estos pesos y ofrece chat, vision, speech-to-text, text-to-speech, musica, traduccion de voz y clonacion de voz sin cuenta y sin subir datos.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido en Motorola Razr 2020 (Adreno 618), fp16, greedy (`temperature=0, seed=42`), generacion de 32 tokens, mediana de 5 ejecuciones en caliente, medido el 2026-05-06:

| Modelo | Parametros | Decode tok/s | Licencia upstream |
|---|---:|---:|---|
| mamba2-130m | 130M | 23,18 | Apache 2.0 |
| mamba-130m | 130M | 22,15 | Apache 2.0 |
| smollm2-135m-instruct | 135M | 14,57 | Apache 2.0 |
| lfm2-5-350m-instruct | 350M | 10,20 | Liquid AI Open License |
| qwen2-5-0-5b-instruct | 500M | 8,45 | Apache 2.0 |
| openelm-270m-instruct | 270M | 4,47 | Apple ASCL |
| bonsai-2-5-27b-q2 | 27B | 7,16 (Adreno 840, Galaxy S26+) | Apache 2.0 (Prism ML) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Para Whisper-tiny, Kokoro-82M, MusicGen-small, SeamlessM4T, OpenVoiceV2, Pocket-TTS, Moonshine-tiny, Depth-Anything-V2-Small y Stable Audio Open Small la model card remite al repositorio de GitHub para metricas especificas.

## Requisitos de hardware

- GPU objetivo: Adreno 6xx en telefonos Android no insignia; el rendimiento de referencia se midio en Adreno 618 (Motorola Razr 2020). El modelo ternario de 27B se midio en Adreno 840 (Galaxy S26+).
- VRAM estimada: no disponible de forma explicita; los modelos de 25M a 500M en fp16 ocupan aproximadamente entre 50 MB y 1 GB de pesos, y el modelo ternario de 27B en Q2 ocupa bastante menos que su equivalente fp16, pero no se da cifra exacta.
- GPU recomendadas: Adreno 6xx para los modelos pequenos; Adreno 840 para Ternary-Bonsai-2.5-27B.
- Cabe en GPU consumer: no aplica directamente (no es CUDA); el runtime es OpenCL para Android. No se documenta soporte para GPUs de escritorio.
- Opciones de despliegue: runtime C++/OpenCL del repositorio `a8nova/adreno-llms` (scripts `build.sh`, `deploy_android.sh`, `run_android.sh`); app Android Edgi para uso directo. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 4,47 a 23,18 tok/s en Adreno 618 segun modelo, y 7,16 tok/s para el modelo de 27B en Adreno 840.
- Almacenamiento: el repositorio completo ocupa 112,7 GB; cada modelo se descarga por separado con `scripts/fetch_weights.sh`.

## Comparativa con modelos similares

No hay una categoria unica: el repositorio agrupa modelos de texto, audio y vision. La comparativa mas util es entre los modelos de texto pequenos incluidos, todos ellos ejecutables on-device:

| Modelo | Parametros | Contexto | Rendimiento (tok/s, Adreno 618) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| mamba2-130m | 130M | no disponible | 23,18 | Apache 2.0 | Incluido en el repo |
| mamba-130m | 130M | no disponible | 22,15 | Apache 2.0 | Incluido en el repo |
| smollm2-135m-instruct | 135M | no disponible | 14,57 | Apache 2.0 | Incluido en el repo |
| lfm2-5-350m-instruct | 350M | no disponible | 10,20 | Liquid AI Open License | Incluido en el repo |
| qwen2-5-0-5b-instruct | 500M | no disponible | 8,45 | Apache 2.0 | Incluido en el repo |
| openelm-270m-instruct | 270M | no disponible | 4,47 | Apple ASCL | Solo ficheros auxiliares; pesos se descargan y convierten localmente |
| bonsai-2-5-27b-q2 | 27B | no disponible | 7,16 (Adreno 840) | Apache 2.0 (Prism ML) | Incluido en el repo |

No se dispone de comparativas frente a alternativas externas de la misma categoria (por ejemplo, otros runtimes on-device como llama.cpp en Android) en la informacion proporcionada.

## Limitaciones y advertencias

- Los binarios no son compatibles con `transformers` ni PyTorch; solo funcionan con el runtime C++/OpenCL de `a8nova/adreno-llms`. No se pueden cargar en pipelines estandar.
- El layout de pesos es propietario y generado por NNOpt; no hay documentacion publica completa del formato mas alla de los ficheros `meta.json` incluidos.
- Los modelos de texto son muy pequenos (135M a 500M), por lo que su calidad en razonamiento, matematicas y codigo es limitada; no hay benchmarks publicados que la respalden.
- Riesgo de alucinacion: no se documenta, pero es esperable en modelos de este tamano.
- Licencias heterogeneas: aunque los artefactos de conversion son Apache 2.0, varios pesos upstream son CC-BY-NC 4.0 (MusicGen-small, SeamlessM4T-unity-small), lo que restringe el uso comercial; OpenELM-270M usa Apple Sample Code License y no se redistribuye; Pocket-TTS es un repo gated; Stable Audio Open Small usa Stability AI Community License; LFM2.5 usa Liquid AI Open License. Es necesario revisar cada licencia upstream antes de uso comercial.
- OpenELM-270M-Instruct solo incluye ficheros auxiliares; el `model.fp16.bin` debe generarse localmente con `scripts/fetch_openelm_weights.sh` y `scripts/convert_openelm_weights.py`.
- El rendimiento medido corresponde a un dispositivo concreto (Motorola Razr 2020, Adreno 618) y a un modelo concreto (Ternary-Bonsai en Adreno 840); no se garantiza en otros dispositivos.
- No se documentan idiomas soportados ni longitud de contexto para ningun modelo.
- El proyecto depende de un unico autor y de un runtime no estandar; el soporte y la evolucion del formato no estan garantizados.
- La app Edgi se distribuye via Google Play y descarga los pesos; no se detalla el modelo de privacidad mas alla de "no sube datos".

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/a8nova/adreno-llms-weights
- Repositorio GitHub del runtime: https://github.com/a8nova/adreno-llms
- App Edgi en Google Play: https://play.google.com/store/apps/details?id=com.edgi.app
- Modelos upstream citados:
  - https://huggingface.co/state-spaces/mamba2-130m
  - https://huggingface.co/state-spaces/mamba-130m-hf
  - https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
  - https://huggingface.co/LiquidAI/LFM2.5-350M
  - https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
  - https://huggingface.co/openai/whisper-tiny
  - https://huggingface.co/hexgrad/Kokoro-82M
  - https://huggingface.co/facebook/musicgen-small
  - https://huggingface.co/facebook/seamless-m4t-unity-small
  - https://huggingface.co/apple/OpenELM-270M-Instruct
  - https://huggingface.co/myshell-ai/OpenVoiceV2
  - https://huggingface.co/kyutai/pocket-tts
  - https://huggingface.co/UsefulSensors/moonshine-tiny
  - https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
  - https://huggingface.co/stabilityai/stable-audio-open-small
  - https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Contacto del autor para acceso anticipado a NNOpt: a8nova@gmail.com
