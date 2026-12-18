# locraftapp/vidu-s3-avatar-mini-int4

## Resumen

Vidu S3 Avatar Mini INT4 es un paquete de pesos cuantizados y reempaquetados por locraftapp a partir del modelo Vidu S3 de Shengshu (GensPI/Vidu-S3), orientado a la generacion de avatares animados con sincronizacion labial a partir de un retrato, audio de conduccion y un prompt de texto o linea temporal de prompts. No es un modelo de lenguaje, sino un pipeline de generacion de video image-to-video con componentes de difusion, VAE de video, VAE de audio, codificadores de texto y audio, y un upscaler opcional.

El paquete esta disenado para el runtime nativo C++/CUDA de LocAvatar, no para frameworks genericos como diffusers o transformers. Incluye el backbone Avatar Mini de 19B parametros en cuantizacion W4A16 por grupos de 128, el Avatar Refiner de 13B en W8A8 simetrico, el encoder T5Gemma 9B cuantizado a W4A16, el encoder de audio Wav2vec2 Base 960h, el VAE de video Wan2.2, el decoder LightVAE podado de Vidu S3, el VAE de audio DAC en FP32 y NanoVSR-644K para reescalado 2x y 4x. Ademas, el bundle incluye componentes auxiliares para una demo interactiva de voz: SenseVoice-Small-INT8 (ASR), MOSS-TTS-Nano-100M (TTS) y Silero VAD.

Su relevancia radica en que permite ejecutar un pipeline completo de avatar hablante de alta fidelidad en una unica GPU consumer de gama alta (RTX 4090), con una inferencia en caliente de 5,54 segundos para un clip de 5 segundos a 120 fotogramas y 576x960 tras upscaling 2x. El repo ocupa 56,1 GB y la licencia es la Vidu S3 Community Model License, que impone restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion para image-to-video con backbone denso Avatar Mini (19B), refiner (13B), VAE de video Wan2.2, decoder LightVAE, VAE de audio DAC, encoder de texto T5Gemma 9B y encoder de audio Wav2vec2 Base |
| Parametros totales | Backbone 19B + refiner 13B + encoder de texto 9B (aproximadamente 41B en el nucleo de generacion, sin contar VAE y auxiliares) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el condicionamiento textual lo gestiona T5Gemma 9B) |
| Tipos de cuantizacion | W4A16 por grupos de 128 (backbone y encoder de texto), W8A8 simetrico por grupos (refiner), INT8 (SenseVoice-Small), BF16 (VAE encoder, encoder de texto en cache opcional), FP32 (VAE de audio DAC) |
| Idiomas soportados | No disponible (el prompt textual se procesa con T5Gemma 9B, multilingue; el habla la aporta el audio de entrada) |
| Licencia | Vidu S3 Community Model License (campo `license: other`, `license_name: vidu-s3-community-model-license`) |
| Formato de pesos | Safetensors (mayoria de componentes), directorios con tokenizer y configuracion para T5Gemma y Wav2vec2; sidecar JSON `avatar-mini-int4.json` que mapea componentes a rutas |

## Arquitectura y entrenamiento

El pipeline sigue un esquema de difusion en latentes para generacion de video condicionada por imagen y audio. El backbone Avatar Mini (19B, denso) genera los latentes de video base a partir del retrato de referencia (codificado con el encoder Wan2.2), las caracteristicas de audio (Wav2vec2 Base 960h) y el condicionamiento textual (T5Gemma 9B). El Avatar Refiner (13B, compartido entre las variantes Mini y Pro del upstream) refina esos latentes a la resolucion de entrega. El decoder LightVAE podado de Vidu S3 convierte los latentes refinados en video RGB, mientras que el VAE de audio DAC en FP32 codifica la onda de conduccion en latentes de audio.

Los pesos provienen del modelo Vidu S3 de Shengshu (GensPI/Vidu-S3). locraftapp no ha reentrenado el modelo: ha consolidado y cuantizado los checkpoints originales (BF16 a W4A16 en el backbone y el encoder de texto; W8A8 simetrico en el refiner) y los ha reempaquetado como Safetensors para su runtime nativo C++/CUDA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paquete incluye NanoVSR-644K para reescalado de video 2x y 4x, y componentes auxiliares para la demo interactiva de voz (SenseVoice-Small-INT8 para ASR, MOSS-TTS-Nano-100M para TTS y Silero VAD).

## Capacidades

- Generacion de video image-to-video a partir de un retrato y audio de conduccion, con sincronizacion labial del avatar.
- Condicionamiento por prompt de texto o linea temporal de prompts (prompt timeline), lo que permite controlar la evolucion de la animacion a lo largo del clip.
- Generacion de video con duracion exacta (opcion `--exact-duration`) y tamanos de avatar configurables (por ejemplo, 288x480).
- Reescalado de video 2x y 4x mediante NanoVSR-644K integrado.
- Cache de backbone y de texto en BF16 (`--cache-backbone-bf16`, `--cache-text-bf16`) para acelerar inferencias repetidas.
- Demo interactiva de voz WebRTC con ASR (SenseVoice-Small-INT8), TTS (MOSS-TTS-Nano-100M) y deteccion de actividad de voz (Silero VAD).
- No dispone de tool calling, function calling ni capacidades de agente: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles de forma explicita; el habla depende del audio de entrada y el prompt textual se procesa con T5Gemma 9B, que es multilingue.

## Casos de uso

- Avatares hablantes para atencion al cliente: dado un retrato corporativo y un audio con la respuesta generada por un TTS, el pipeline produce un video del avatar articulando el mensaje, con sincronizacion labial y resolucion configurable (por ejemplo, 288x480 con upscaling 2x a 576x960).
- Presentadores virtuales para contenidos formativos: se genera un clip de un presentador a partir de un retrato y una locucion grabada o sintetizada, con control de la animacion mediante una linea temporal de prompts que marca gestos o cambios de expresion por tramos.
- Demos interactivas de voz en tiempo real: el bundle incluye ASR, TTS y VAD, de modo que la demo WebRTC permite conversar con el avatar en un bucle cerrado de voz a video.
- Prototipado de asistentes personales con cara visible: integracion en aplicaciones de escritorio o web que necesiten un avatar animado que responda con voz y video sincronizados, usando el runtime C++/CUDA de LocAvatar.
- Generacion de clips cortos para redes sociales: clips de 5 segundos a 120 fotogramas con duracion exacta y upscaling 2x o 4x, adecuados para piezas breves de marketing o comunicacion interna.
- Investigacion en sincronizacion labial y generacion de video condicionada por audio: el paquete expone los componentes por separado (backbone, refiner, VAE de video, VAE de audio, encoders), lo que facilita experimentos controlados sobre cada etapa.
- Reconstruccion de videos de formacion a partir de material existente: se puede reutilizar un retrato fijo y sustituir la locucion por una nueva pista de audio para actualizar el contenido sin regrabar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado por el autor es una medicion de inferencia en caliente: en una RTX 4090, un clip de 5 segundos y 120 fotogramas con NanoVSR 2x produjo video de 576x960 en 5,54 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo ocupa 56,1 GB en disco y el bundle se describe como de aproximadamente 41,58 GB; el backbone de 19B en W4A16 y el refiner de 13B en W8A8 dominan el consumo. La medicion de referencia se hizo en una RTX 4090 (24 GB), lo que indica que el pipeline cabe en 24 GB de VRAM con las opciones de cache indicadas.
- GPU recomendadas: RTX 4090 (validada por el autor); no se han publicado pruebas en A100, H100 u otras GPU.
- Cabe en GPU consumer: si, al menos en RTX 4090 segun la medicion del autor. No hay datos para GPUs con menos VRAM.
- Opciones de despliegue: runtime nativo C++/CUDA de LocAvatar (`vidu_generate`, binario compilado desde el repositorio de GitHub); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: 5,54 segundos de inferencia en caliente para 5 segundos de video a 120 fotogramas y 576x960 con upscaling 2x en una RTX 4090. No hay datos de throughput para otras resoluciones ni para el modo interactivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vidu S3 Avatar Mini INT4 (este) | Backbone 19B + refiner 13B + encoder de texto 9B | No aplica | 5,54 s para 5 s de video 576x960 en RTX 4090 | Vidu S3 Community Model License | Hugging Face, runtime LocAvatar |
| Vidu S3 Avatar Mini BF16 (upstream) | Backbone 19B en BF16 + refiner 13B | No aplica | No disponible | Vidu S3 Community Model License | Hugging Face (GensPI/Vidu-S3) |
| Vidu S3 Avatar Pro (upstream) | No disponible | No aplica | No disponible | Vidu S3 Community Model License | Hugging Face (GensPI/Vidu-S3) |
| Otros modelos de avatar audio-driven | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del propio Vidu S3, ya que la informacion proporcionada no incluye datos de modelos competidores de generacion de avatar audio-driven.

## Limitaciones y advertencias

- La licencia Vidu S3 Community Model License impone restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- El paquete esta disenado exclusivamente para el runtime nativo C++/CUDA de LocAvatar; no es directamente utilizable con diffusers, transformers u otros frameworks sin trabajo adicional de integracion.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- El rendimiento solo se ha validado en una RTX 4090; no hay datos de latencia ni de calidad en otras GPU.
- No se dispone de informacion sobre sesgos, tasa de alucinacion visual, calidad de sincronizacion labial en distintos idiomas o robustez ante audios ruidosos.
- El repo ocupa 56,1 GB, lo que exige espacio en disco considerable y descarga completa del bundle, incluyendo sidecar JSON, tokenizers e indices.
- La cuantizacion W4A16 del backbone y del encoder de texto puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado comparativas de calidad entre ambas versiones.
- El modelo base es de terceros (GensPI/Vidu-S3) y este paquete es una redistribucion cuantizada; los terminos de la licencia original se aplican en cascada.

## Enlaces

- Hugging Face: https://huggingface.co/locraftapp/vidu-s3-avatar-mini-int4
- Pagina de producto: https://locraft.app/locavatar
- Repositorio GitHub de LocAvatar: https://github.com/locraftapp/locavatar
- Guia de instalacion Linux y NVIDIA: https://github.com/locraftapp/locavatar/blob/main/docs/LINUX_NVIDIA.md
- Modelo upstream Vidu S3: https://huggingface.co/GensPI/Vidu-S3
- Codigo y ejemplos upstream Vidu S3: https://github.com/shengshu-ai/Vidu-S3
- Demo en ingles (26 s): https://files.locraft.app/locavatar/demo-en.mp4
- Checkpoint BF16 original del backbone: https://huggingface.co/GensPI/Vidu-S3/tree/main/avatar-mini/backbone/bf16
- Release cuantizado oficial del backbone: https://huggingface.co/GensPI/Vidu-S3/tree/main/avatar-mini/backbone/quantized
- Avatar Refiner INT8 upstream: https://huggingface.co/GensPI/Vidu-S3/tree/main/refiner/avatar/quantized
- VAE de Wan2.2 TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/main/Wan2.2_VAE.pth
- Decoder LightVAE de Vidu S3: https://huggingface.co/GensPI/Vidu-S3/tree/main/lightvae
- Pesos del VAE de audio de Vidu S3: https://huggingface.co/GensPI/Vidu-S3/tree/main/audio_vae
- Arquitectura Descript Audio Codec: https://github.com/descriptinc/descript-audio-codec
- Google T5Gemma 9B-9B PrefixLM IT: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Meta wav2vec2 Base 960h: https://huggingface.co/facebook/wav2vec2-base-960h
- Proyecto NanoVSR: https://github.com/filippawlicki/nanovsr
- Checkpoint NanoVSR 644K: https://github.com/filippawlicki/nanovsr/releases/download/v1.0/nanovsr_644k.pth
