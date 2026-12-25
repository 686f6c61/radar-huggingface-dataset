# KittenML/multimodal.cpp-ggufs

## Resumen

`KittenML/multimodal.cpp-ggufs` es un repositorio de pesos en formato GGUF preparados para [Multimodal.cpp](https://github.com/KittenML/multimodal.cpp), un runtime en C++ nativo que ejecuta modelos de voz, transcripción, clasificación de audio, imagen y vídeo sin depender de Python ni de frameworks de aprendizaje profundo. Lo mantiene KittenML y agrupa decenas de modelos de terceros convertidos a GGUF y cuantizados con la librería `ggml`, con el objetivo de habilitar inferencia multimodal directamente en dispositivo (on-device).

No es un modelo único, sino una colección de conversiones. El repositorio declara más de 40 modelos base distintos, entre ellos Breeze-TTS-2, FLUX.2-klein-4B, FLUX.3-image-klein, Whisper-large-v3-turbo, Kokoro-82M, Qwen3-ASR-0.6B, Qwen3-TTS-12Hz-0.6B, LTX-2.5, Wan2.2-TI2V-5B y varios modelos propios de KittenML (kitten-tts-2, kitten-asr-tiny, kitten-asr-small-enhanced, kitten-asr-medium-enhanced). Cada carpeta del repositorio contiene una o varias precisiones del mismo modelo original.

Su relevancia actual radica en que ofrece una vía de despliegue portable para modelos multimodales (TTS, ASR, clasificación de audio, generación de imagen y vídeo) en C++, lo que facilita la integración en aplicaciones de escritorio, móviles y entornos embebidos donde no es viable cargar stacks de Python. El repositorio ocupa 1064,8 GB y acumula 96.255 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (colección de modelos heterogéneos: TTS, ASR, clasificación de audio, difusión de imagen y vídeo) |
| Parámetros totales | No disponible (varía por modelo; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | `f32`, `bf16`, `f16`, `fp8`, `nvfp4`, `q8_0`, `q6_k`, `q5_k`, `q5_1`, `q5_0`, `q4_k`, `q4_1`, `q4_0`, `q3_k`, `q2_k`, `iq3_xxs`, `int8`, `int4` (según el modelo) |
| Idiomas soportados | No disponible |
| Licencia | `other` (hereda la licencia de cada modelo base; mezcla de MIT, Apache-2.0, BSD-3-Clause, FLUX Kommunity License, BreezeBlue Research and Non-Commercial License, Fish Audio Community License y modelos sin licencia declarada) |
| Formato de pesos | GGUF (librería `gguf`, runtime `multimodal.cpp` sobre `ggml`) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: actúa como capa de conversión y cuantización. Cada entrada corresponde a un modelo base con su arquitectura original (Conformer para ASR de IndicConformer, difusión para FLUX y LTX, modelos TTS como Kokoro, Chatterbox, Breeze-TTS-2, Drama3 y la familia KittenTTS, y clasificadores de audio como AST-AudioSet). Los pesos se convierten a GGUF y se ofrecen en varias precisiones para ajustar el equilibrio entre tamaño y calidad.

No hay información sobre datos de entrenamiento, número de tokens, composición de datasets ni procesos de RLHF o DPO, ya que esos detalles pertenecen a cada modelo base y no se documentan en esta ficha. La innovación técnica del proyecto es el propio runtime `multimodal.cpp`: ejecución nativa en C++ con `ggml`, pensada para despliegue on-device y sin dependencias de Python.

## Capacidades

- Texto a voz (TTS): Breeze-TTS-2, Chatterbox-Turbo, Drama3-Small, Kokoro, KittenTTS 0.8, KittenTTS-2 (mini, nano, pico, micro), Qwen3-TTS-12Hz-0.6B (Base y CustomVoice), VieNeu-TTS-v3-Turbo, kyutai/tts-1.6b-en_fr, k2-fsa/OmniVoice, ampixa/sanoTTS.
- Reconocimiento automático de voz (ASR): Cohere-Transcribe-2.0 y su variante Nano, IndicConformer-600M, KittenASR (tiny, small-enhanced, medium-enhanced), Whisper-large-v3-turbo, Qwen3-ASR-0.6B, parakeet-tdt-0.6b-v3, moonshine-streaming (tiny, small, medium), nemotron-3.5-asr-streaming-0.6b.
- Clasificación de audio: AST-AudioSet (MIT/ast-finetuned-audioset-10-10-0.4593).
- Diarización de hablantes: nvidia/Nemotron-3-Diarization y Wespeaker (wespeaker-voxceleb-resnet34-LM).
- Generación de imagen: FLUX.2-klein-4B, FLUX.3-image-klein, Qwen-Image-2.1 y su variante Turbo, Tongyi-MAI/Z-Image-Turbo.
- Generación de vídeo: LTX-2.5, Wan2.2-TI2V-5B.
- Ejecución on-device mediante el runtime `multimodal.cpp` con pesos cuantizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Síntesis de voz en aplicaciones de escritorio: usar Kokoro o KittenTTS-0.8 (714,4 MB en `f32`/`int8`) para generar audio local sin servidor ni GPU dedicada, integrándolo en un cliente nativo en C++.
- Transcripción local de reuniones y notas de voz: Cohere-Transcribe-2.0-Nano (1,8 GB en `bf16`/`q8_0`/`q4_k`) o KittenASR-Tiny (1,8 GB) permiten ASR en portátiles y dispositivos móviles con memoria limitada.
- Subtitulado y transcripción multilingüe en servidor: Cohere-Transcribe-2.0 (8,5 GB) o Whisper-large-v3-turbo cubren casos de mayor calidad cuando hay GPU disponible.
- Clasificación de eventos sonoros en sistemas de monitorización: AST-AudioSet en `f32` (0,3 GB) sirve para etiquetar audio ambiental en pipelines embebidos.
- Generación de imágenes en producción con control de licencia: FLUX.2-klein-4B bajo Apache-2.0 (72,1 GB en todas las precisiones) o Z-Image-Turbo y Qwen-Image-2.1 para casos con requisitos de licencia permisiva.
- Generación de vídeo de corta duración: LTX-2.5 o Wan2.2-TI2V-5B para prototipos de texto-a-vídeo o imagen-a-vídeo ejecutados con el runtime C++.
- Diarización en transcripciones de reuniones: combinar Nemotron-3-Diarization o Wespeaker con un modelo ASR para separar hablantes en grabaciones multi-participante.
- Integración en dispositivos sin Python: el runtime `multimodal.cpp` permite desplegar TTS y ASR en entornos donde no se puede instalar PyTorch, usando los GGUF directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del modelo y la precisión elegidos. Los tamaños de carpeta publicados van desde 0,3 GB (AST-AudioSet en `f32`) hasta 72,1 GB (FLUX.2-Klein-4B en todas las precisiones) y 62,3 GB (FLUX.3-Image-Klein).
- Modelos pequeños aptos para consumer GPU: KittenTTS-0.8 (714,4 MB), Cohere-Transcribe-2.0-Nano (1,8 GB), KittenASR-Tiny (1,8 GB), KittenASR-Small-Enhanced (3,0 GB), AST-AudioSet (0,3 GB).
- Modelos medianos: Chatterbox-Turbo (6,1 GB), IndicConformer-600M (6,4 GB), KittenASR-Medium-Enhanced (7,7 GB), Cohere-Transcribe-2.0 (8,5 GB), Drama3-Small (10,5 GB en `iq3_xxs`).
- Modelos grandes: Breeze-TTS-2 (41,0 GB), FLUX.3-Image-Klein (62,3 GB), FLUX.2-Klein-4B (72,1 GB); requieren GPU de datacenter (A100, H100) o configuraciones multi-GPU.
- GPU recomendadas: no disponibles de forma explícita en la información; por tamaño, los modelos pequeños caben en RTX 4090 y GPUs consumer de 8-16 GB, y los grandes necesitan A100/H100.
- Opciones de despliegue: runtime `multimodal.cpp` (instalación vía `install.sh` y comandos `multimodal pull` / `multimodal run`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KittenML/multimodal.cpp-ggufs | Colección GGUF multimodal (TTS, ASR, audio, imagen, vídeo) | 1064,8 GB (repo completo) | Múltiples (`f32` a `q2_k`, `iq3_xxs`) | `other` (hereda licencias base) | Hugging Face + runtime C++ |
| hexgrad/Kokoro-82M | TTS | 82M parámetros | Original | Apache-2.0 (según modelo base) | Hugging Face |
| openai/whisper-large-v3-turbo | ASR | No disponible en la información | Original | MIT (según modelo base) | Hugging Face |
| black-forest-labs/FLUX.2-klein-4B | Generación de imagen | 4B (según nombre) | Original | Apache-2.0 | Hugging Face |

La comparativa directa no está disponible porque el repositorio agrupa modelos de categorías distintas; las alternativas mostradas son los propios modelos base incluidos en la colección.

## Limitaciones y advertencias

- Licencias heterogéneas: el repositorio declara `other` y cada carpeta hereda la licencia del modelo base. Breeze-TTS-2 usa una licencia de investigación y no comercial; FLUX.3-Image-Klein usa FLUX Kommunity License; Drama3 usa Fish Audio Community License; KittenASR-Medium-Enhanced y KittenASR-Tiny no declaran licencia. Verificar la licencia de cada carpeta antes de uso comercial.
- Riesgo de alucinación: no se documenta para cada modelo; aplica el riesgo propio de cada modelo base (ASR, TTS, difusión).
- Idiomas: no disponibles en la ficha; dependen del modelo base (por ejemplo, IndicConformer está orientado a lenguas índicas y kyutai/tts-1.6b-en_fr a inglés y francés).
- Tamaño del repositorio: 1064,8 GB, lo que implica descargas parciales por carpeta y no del repositorio completo.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El pipeline declarado es `text-to-speech`, pero la colección cubre varias tareas; no asumir que todas las carpetas son TTS.
- No se documentan requisitos de hardware, latencia ni benchmarks; la planificación de producción debe basarse en pruebas propias por modelo y precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KittenML/multimodal.cpp-ggufs
- Runtime Multimodal.cpp: https://github.com/KittenML/multimodal.cpp
- Script de instalación: https://raw.githubusercontent.com/KittenML/multimodal.cpp/main/install.sh
- Modelo base Breeze-TTS-2: https://huggingface.co/BreezeBlue/Breeze-TTS-2
- Modelo base FLUX.2-klein-4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base FLUX.3-image-klein: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base Cohere-Transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Cohere-Transcribe-2.0-Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base Drama3: https://huggingface.co/fishaudio/drama-3
- Modelo base IndicConformer-600M: https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual
- Modelo base AST-AudioSet: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- Modelo base Chatterbox-Turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Modelo base Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base Qwen3-TTS-12Hz-0.6B-Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base LTX-2.5: https://huggingface.co/Lightricks/LTX-2.5
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base Nemotron-3-Diarization: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Modelo base Nemotron-3.5-asr-streaming-0.6b: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo base parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo base moonshine-streaming-tiny: https://huggingface.co/moonshine-ai/moonshine-streaming-tiny
- Modelo base moonshine-streaming-small: https://huggingface.co/moonshine-ai/moonshine-streaming-small
- Modelo base moonshine-streaming-medium: https://huggingface.co/moonshine-ai/moonshine-streaming-medium
- Modelo base Wespeaker: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen-Image-2.1-Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Modelo base VieNeu-TTS-v3-Turbo: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Modelo base kyutai/tts-1.6b-en_fr: https://huggingface.co/kyutai/tts-1.6b-en_fr
- Modelo base k2-fsa/OmniVoice: https://huggingface.co/k2-fsa/OmniVoice
- Modelo base ampixa/sanoTTS: https://huggingface.co/ampixa/sanoTTS
- Modelo base Oomni/mithi-v1-flash: https://huggingface.co/Oomni/mithi-v1-flash
- Modelo base KittenML/kitten-asr-medium-enhanced: https://huggingface.co/KittenML/kitten-asr-medium-enhanced
- Modelo base KittenML/kitten-asr-small-enhanced: https://huggingface.co/KittenML/kitten-asr-small-enhanced
- Modelo base KittenML/kitten-asr-tiny: https://huggingface.co/KittenML/kitten-asr-tiny
- Modelo base KittenML/kitten-tts-2: https://huggingface.co/KittenML/kitten-tts-2
- Modelo base KittenML/kitten-tts-2-mini: https://huggingface.co/KittenML/kitten-tts-2-mini
- Modelo base KittenML/kitten-tts-2-nano: https://huggingface.co/KittenML/kitten-tts-2-nano
- Modelo base KittenML/kitten-tts-2-pico: https://huggingface.co/KittenML/kitten-tts-2-pico
- Modelo base KittenML/kitten-tts-micro-0.8: https://huggingface.co/KittenML/kitten-tts-micro-0.8
- Modelo base KittenML/kitten-tts-mini-0.8: https://huggingface.co/KittenML/kitten-tts-mini-0.8
- Modelo base KittenML/kitten-tts-nano-0.8: https://huggingface.co/KittenML/kitten-tts-nano-0.8
- Modelo base KittenML/kitten-tts-nano-0.8-int8: https://huggingface.co/KittenML/kitten-tts-nano-0.8-int8
