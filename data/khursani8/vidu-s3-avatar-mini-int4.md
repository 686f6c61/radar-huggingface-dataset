# khursani8/vidu-s3-avatar-mini-int4

## Resumen

Vidu S3 Avatar Mini INT4 es un paquete de pesos cuantizados del modelo Avatar Mini de Vidu S3, reempaquetado por el usuario khursani8 para el runtime nativo C++/CUDA de LocAvatar. El modelo original lo desarrolla GensPI (Shengshu AI) y resuelve la generacion de video de avatar con habla sincronizada a partir de un retrato, audio de conduccion y un prompt de texto o una linea temporal de prompts. El repositorio no contiene un modelo unico, sino un bundle de aproximadamente 41,58 GB que ensambla backbone de difusion, refiner, VAEs de video y audio, encoders de texto y audio, y un modelo de superresolucion.

La pieza central es un backbone denso de 19B parametros para Avatar Mini, cuantizado a W4A16 por grupos de 128, acompanado de un refiner de 13B en W8A8. El resto del bundle incluye el VAE de video Wan2.2, el decoder LightVAE podado de Vidu S3, el VAE de audio derivado de Descript Audio Codec, el encoder de texto T5Gemma 9B en INT4, Wav2vec2 Base como encoder de audio y NanoVSR-644K para upscaling opcional.

Su relevancia practica es que permite ejecutar un pipeline completo de generacion de avatares parlantes en una unica GPU consumer: la model card reporta una ejecucion de 5 segundos y 120 fotogramas con NanoVSR 2x (salida 576x960) en 5,54 segundos de inferencia en caliente sobre una RTX 4090. La licencia es la Vidu S3 Community Model License, no una licencia open source estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion para image-to-video con backbone denso y refiner; VAE de video Wan2.2 y VAE de audio derivado de Descript Audio Codec; encoder de texto T5Gemma 9B; encoder de audio Wav2vec2 Base |
| Parametros totales | 19B (backbone Avatar Mini) + 13B (refiner) + 9B (encoder de texto T5Gemma) + componentes auxiliares; tamano del bundle 41,58 GB |
| Parametros activos | No aplica (backbone denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone W4A16 groupwise (grupos de 128); refiner W8A8 simetrico groupwise; encoder de texto W4A16 groupwise (grupos de 128); VAE de audio FP32; VAE de video BF16; NanoVSR en Safetensors |
| Idiomas soportados | No disponible |
| Licencia | Vidu S3 Community Model License (license: other) |
| Formato de pesos | Safetensors (backbone, refiner, VAEs, NanoVSR); directorios con tokenizer y configuracion para T5Gemma y Wav2vec2; fichero sidecar `avatar-mini-int4.json` para el mapeo de componentes |

## Arquitectura y entrenamiento

El bundle es un pipeline de difusion para generacion de video condicionada por imagen, audio y texto. El backbone Avatar Mini (19B, denso) genera los latentes de video base a partir del retrato, el audio y el prompt; el refiner Avatar Refiner (13B, compartido entre las variantes Mini y Pro) refina esos latentes a la resolucion de entrega. La codificacion de imagen y fotogramas de realimentacion la realiza el encoder del VAE Wan2.2 TI2V-5B en BF16, mientras que la decodificacion a RGB usa el decoder LightVAE podado de Vidu S3. El audio de conduccion se codifica con un VAE de audio FP32 de arquitectura derivada de Descript Audio Codec, y las caracteristicas de habla para el condicionamiento del avatar provienen de Wav2vec2 Base 960h. El condicionamiento textual lo aporta T5Gemma 9B-9B PrefixLM IT de Google, con sus pesos de proyeccion cuantizados a W4A16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion destacable de este repositorio es el reempaquetado y la cuantizacion: consolidacion de checkpoints en ficheros unicos, cuantizacion groupwise del backbone y del encoder de texto, y separacion del encoder Wan y del decoder LightVAE para permitir su carga independiente. El bundle incluye ademas NanoVSR-644K para superresolucion 2x y 4x, y, para la demo de voz interactiva, SenseVoice-Small-INT8 (ASR), MOSS-TTS-Nano-100M (TTS) y Silero VAD.

## Capacidades

- Generacion de video de avatar a partir de un unico retrato, audio de conduccion y prompt de texto o linea temporal de prompts.
- Sincronizacion labial y animacion facial coherente con el habla de entrada.
- Control temporal mediante prompt timeline y duracion exacta (`--duration`, `--exact-duration`).
- Superresolucion de video opcional con NanoVSR a 2x y 4x.
- Pipeline de voz interactivo completo: ASR con SenseVoice-Small-INT8, TTS con MOSS-TTS-Nano-100M y deteccion de actividad de voz con Silero VAD.
- Ejecucion en runtime nativo C++/CUDA mediante el binario `vidu_generate` de LocAvatar.
- Soporte de cache de backbone y de texto en BF16 (`--cache-backbone-bf16`, `--cache-text-bf16`) para acelerar inferencias sucesivas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni soporte multilingue explicito.

## Casos de uso

- Generacion de avatares parlantes para marketing y redes sociales: a partir de un retrato y una locucion se produce un video de 5 segundos con habla sincronizada, con la opcion de reescalar a 576x960 mediante NanoVSR 2x.
- Prototipado de asistentes virtuales con voz: la demo WebRTC de LocAvatar encadena VAD, ASR, TTS y el generador de avatar, lo que permite construir un asistente conversacional con cara animada en tiempo casi real.
- Doblaje y localizacion de contenido: sustituyendo el audio de conduccion por una locucion en otro idioma se regenera la animacion facial del hablante original, util para versionar videos corporativos o formativos.
- Formacion y e-learning: generar videos de instructores sinteticos a partir de una foto y un guion de texto, reduciendo el coste de produccion de material audiovisual.
- Presentaciones corporativas personalizadas: usar una linea temporal de prompts para variar la expresion o el estilo a lo largo del clip sin regenerar todo el video.
- Investigacion en generacion de video condicionada por audio: el bundle separa backbone, refiner, VAEs y encoders, lo que facilita experimentar con componentes individuales y medir el efecto de la cuantizacion W4A16 frente al checkpoint BF16 original.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el rendimiento reportado en RTX 4090 (5,54 s para 120 fotogramas a 288x480 con upscaling 2x) hace viable la generacion interactiva fuera de clusters.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento disponible es una medicion de inferencia:

| Metrica | Valor |
|---|---|
| Hardware | 1x RTX 4090 |
| Duracion del clip | 5 s (120 fotogramas) |
| Resolucion base | 288x480 |
| Upscaling | NanoVSR 2x |
| Resolucion de salida | 576x960 |
| Tiempo de inferencia en caliente | 5,54 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El bundle completo ocupa 41,58 GB en disco, pero la VRAM necesaria depende de los componentes cargados simultaneamente y del uso de las caches BF16 del backbone y del encoder de texto.
- GPU recomendada segun la model card: NVIDIA RTX 4090, unica configuracion con la que se reporta una medicion de inferencia.
- Compatibilidad con otras GPU consumer: no documentada; el runtime es C++/CUDA y requiere el stack NVIDIA en Linux (guia LINUX_NVIDIA del repositorio de LocAvatar).
- Opciones de despliegue: binario nativo `vidu_generate` de LocAvatar y demo WebRTC (`apps/web/run-demo.sh`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un pipeline de difusion de video.
- Latencia y throughput: 5,54 s de inferencia en caliente para 120 fotogramas a 288x480 con upscaling 2x en una RTX 4090; no hay datos de throughput para otras resoluciones o duraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Vidu S3 Avatar Mini INT4 (este repositorio) | 19B backbone + 13B refiner + 9B encoder de texto | No disponible | Vidu S3 Community Model License | Hugging Face, runtime LocAvatar | Cuantizado W4A16/W8A8; medicion en RTX 4090 |
| Vidu S3 Avatar Mini BF16 (GensPI/Vidu-S3) | 19B backbone + 13B refiner | No disponible | Vidu S3 Community Model License | Hugging Face | Checkpoint original sin cuantizar; mayor huella de memoria |
| Vidu S3 Avatar Pro (GensPI/Vidu-S3) | No disponible | No disponible | Vidu S3 Community Model License | Hugging Face | Variante Pro que comparte el refiner de 13B |
| Wan2.2 TI2V-5B (Wan-AI) | 5B | No disponible | No disponible en la informacion proporcionada | Hugging Face | Modelo de video del que se reutiliza el VAE; no es un generador de avatares parlantes |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia Vidu S3 Community Model License no es una licencia open source estandar; es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial.
- El repositorio es un reempaquetado de terceros (usuario khursani8) de pesos de GensPI; no es una publicacion oficial de Shengshu AI.
- El modelo esta disenado exclusivamente para generacion de video de avatar condicionada por audio; no es un modelo de proposito general ni soporta tareas de texto, codigo o razonamiento.
- Riesgo de deepfakes y suplantacion de identidad: la generacion de avatares parlantes realistas a partir de una sola foto exige consentimiento explicito de la persona retratada y cumplimiento de la normativa aplicable.
- No se documentan sesgos demograficos, pero los modelos de generacion facial suelen presentar sesgos de representacion segun la composicion del dataset de entrenamiento, que no se ha publicado.
- La cuantizacion W4A16 del backbone y del encoder de texto puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado comparativas de fidelidad.
- El soporte de idiomas no esta documentado; el rendimiento con locuciones en castellano no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 11 de diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento.
- El despliegue requiere compilar el runtime C++/CUDA de LocAvatar y disponer de un entorno Linux con stack NVIDIA; no hay soporte documentado para Windows ni para aceleradores no NVIDIA.
- Es necesario conservar los ficheros JSON sidecar, el tokenizer y los indices junto a los pesos; un download parcial rompe el mapeo de componentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/khursani8/vidu-s3-avatar-mini-int4
- Modelo base Vidu S3 (GensPI): https://huggingface.co/GensPI/Vidu-S3
- Codigo y ejemplos de Vidu S3: https://github.com/shengshu-ai/Vidu-S3
- Pagina de producto LocAvatar: https://locraft.app/locavatar
- Repositorio de LocAvatar: https://github.com/locraftapp/locavatar
- Guia de instalacion Linux y NVIDIA: https://github.com/locraftapp/locavatar/blob/main/docs/LINUX_NVIDIA.md
- Demo en ingles (26 s): https://files.locraft.app/locavatar/demo-en.mp4
- Checkpoint BF16 original de Avatar Mini: https://huggingface.co/GensPI/Vidu-S3/tree/main/avatar-mini/backbone/bf16
- Release cuantizada oficial del backbone: https://huggingface.co/GensPI/Vidu-S3/tree/main/avatar-mini/backbone/quantized
- Refiner Avatar INT8: https://huggingface.co/GensPI/Vidu-S3/tree/main/refiner/avatar/quantized
- VAE Wan2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Decoder LightVAE de Vidu S3: https://huggingface.co/GensPI/Vidu-S3/tree/main/lightvae
- Pesos del VAE de audio de Vidu S3: https://huggingface.co/GensPI/Vidu-S3/tree/main/audio_vae
- Arquitectura Descript Audio Codec: https://github.com/descriptinc/descript-audio-codec
- T5Gemma 9B-9B PrefixLM IT: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Wav2vec2 Base 960h: https://huggingface.co/facebook/wav2vec2-base-960h
- Proyecto NanoVSR: https://github.com/filippawlicki/nanovsr
- Checkpoint NanoVSR 644K: https://github.com/filippawlicki/nanovsr/releases/download/v1.0/nanovsr_644k.pth
