# litert-community/Nemotron-3-Diarization-LiteRT

## Resumen

Nemotron-3-Diarization-LiteRT es la conversión a LiteRT (TFLite) del modelo Nemotron-3-Diarization de NVIDIA, un sistema de diarización de hablantes en streaming basado en Sortformer. El modelo identifica "quién habla y cuándo" tomando una decisión por cada trama de 10 ms, con capacidad para hasta 8 hablantes simultáneos. Lo publica la comunidad litert-community, orientada a despliegue en dispositivos, y está pensado para ejecutarse íntegramente en la GPU de un móvil Android mediante LiteRT CompiledModel.

La relevancia de esta versión radica en que traslada un modelo de diarización de 100 millones de parámetros al entorno on-device con latencia muy baja: en un Galaxy S26 la red completa (2.915 de 2.915 nodos en una única partición GPU) procesa audio en tiempo real en 171 ms por cada paso de 0,72 s, con decisiones de hablante en FP32 idénticas a la referencia. El repositorio ocupa 0,4 GB e incluye dos grafos TFLite (frontend mel y encoder), los ficheros auxiliares (banco de filtros mel, ventana Hann, embedding de silencio), scripts de conversión y verificación en Python, y una app de ejemplo en Kotlin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de 31 capas con atención rotatoria (RoPE) y cabeza de salida; streaming Sortformer con caché de hablantes y FIFO en host |
| Parametros totales | 100 M (modelo base Nemotron-3-Diarization) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de streaming fija: T = 541 filas en modo low_latency (264 caché + 264 FIFO + 13 chunk/look-ahead); T = 684 en modo offline |
| Tipos de cuantizacion | Pesos float16 (convertidos desde bfloat16), cómputo float32; frontend en float32 |
| Idiomas soportados | No disponible (modelo de audio, independiente del idioma) |
| Licencia | openmdw-1.1 |
| Formato de pesos | TFLite (LiteRT): `nemotron3_diar_frontend.tflite` (2,1 MB), `nemotron3_diar_encoder_low_latency_fp16.tflite` (198,7 MB), `nemotron3_diar_encoder_offline_fp16.tflite` (198,7 MB) |

## Arquitectura y entrenamiento

El modelo es un diarizador streaming basado en Sortformer: un encoder transformer de 31 capas que recibe embeddings de audio y puntúa cada trama para cada hablante. El pipeline se divide en dos grafos: el grafo A (`nemotron3_diar_frontend`) apila 8 tramas mel y las proyecta a embeddings de 512 dimensiones; el grafo B (encoder + cabeza de salida) procesa `[caché de hablantes | FIFO | chunk + look-ahead]` y produce logits por hablante, que el host convierte en probabilidades mediante sigmoide. La gestión del estado de streaming (caché de hablantes y FIFO) es código host, implementado en Python y Kotlin.

La conversión desde el checkpoint original en bfloat16 a float16 altera solo el 0,0055 % de los pesos, con una diferencia máxima de 3,0e-8. El modo `low_latency` usa chunk de 9 tramas más 4 de look-ahead (0,72 s por paso, 1,04 s de audio antes de la primera decisión), mientras que el modo `offline` procesa el fichero completo en pasos de 27,2 s. Las tablas rotatorias (RoPE) se pasan como entradas calculadas por el host para evitar tablas constantes grandes, un patrón que ha dado problemas en la ruta GPU ML Drift. No se dispone de información sobre el dataset de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Diarización de hablantes en streaming con una decisión cada 10 ms y hasta 8 hablantes simultáneos.
- Detección de actividad de voz (pipeline declarado: voice-activity-detection).
- Procesamiento de audio en tiempo real con baja latencia (1,04 s de audio antes de la primera decisión en modo low_latency).
- Modo offline para procesar ficheros completos con mayor contexto (T = 684 filas).
- Ejecución íntegra en GPU de dispositivo móvil mediante LiteRT CompiledModel (Android).
- Interfaz de grafos con tensores float32 y máscaras de atención (`attn_bias`) para gestionar filas reales frente a relleno.
- No se mencionan capacidades de generación de texto, visión, tool calling ni agentes; el modelo es exclusivamente de audio.

## Casos de uso

- Transcripción de reuniones con etiquetado de hablante: el modelo asigna cada segmento a uno de hasta 8 hablantes en tiempo real, lo que permite generar actas o transcripciones anotadas por participante en dispositivos móviles sin enviar audio a la nube.
- Asistentes de voz on-device: integrar el diarizador en apps Android para separar la voz del usuario de otras personas presentes antes de aplicar reconocimiento de voz, aprovechando la ejecución en GPU del móvil con 171 ms por paso de 0,72 s.
- Grabación y análisis de entrevistas o podcasts: el modo offline procesa ficheros completos con ventanas de 27,2 s, adecuado para etiquetar conversaciones grabadas y generar timelines por hablante.
- Sistemas de videoconferencia con identificación de interlocutor: el streaming de baja latencia (chunk de 0,72 s con 4 tramas de look-ahead) permite mostrar quién habla en tiempo casi real.
- Atención al cliente y call centers: segmentar llamadas por hablante (agente y cliente) para análisis de calidad, métricas de tiempo de habla y detección de turnos, ejecutándose en el propio dispositivo por privacidad.
- Investigación en procesamiento de audio: el repositorio incluye scripts de conversión y verificación en Python que permiten reproducir el pipeline de referencia y validar decisiones FP32 frente al modelo original de NVIDIA.
- Aplicaciones de accesibilidad: identificar cambios de hablante en tiempo real para subtitulado o descripción de conversaciones en dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento proporcionados son de despliegue: en un Galaxy S26, la red completa se ejecuta en la GPU de LiteRT CompiledModel (2.915 de 2.915 nodos, una partición) con 171 ms de cómputo por paso de 0,72 s de audio, y decisiones de hablante en FP32 idénticas a la referencia. La demo de Android muestra 1,04 s de audio más unos 0,16 s de cómputo de retardo respecto al sonido.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 0,4 GB; los grafos TFLite suman aproximadamente 200 MB (encoder) más 2,1 MB (frontend), con pesos en float16 y cómputo float32.
- GPU recomendadas: el caso objetivo es GPU integrada de móvil Android (probado en Galaxy S26 con LiteRT CompiledModel). No se proporcionan requisitos para GPU de escritorio o servidor.
- Cabe en GPU consumer: sí, por tamaño (aproximadamente 200 MB de pesos), aunque la información disponible solo documenta la ruta Android/LiteRT.
- Opciones de despliegue: LiteRT CompiledModel en Android (GPU), con app de ejemplo en Kotlin; scripts de referencia en Python/numpy para host. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: 171 ms por paso de 0,72 s de audio en Galaxy S26 (modo low_latency, FP32); retardo total de 1,04 s de audio más ~0,16 s de cómputo en la demo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3-Diarization-LiteRT | 100 M | T = 541 (streaming) / 684 (offline) | openmdw-1.1 | Hugging Face (litert-community) |
| Nemotron-3-Diarization (NVIDIA) | 100 M | Configuración upstream de streaming Sortformer | No disponible en la información | Hugging Face (nvidia) |
| Otros diarizadores (p. ej. pyannote, Sortformer) | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es con el modelo base de NVIDIA, del que esta versión es una cuantización/conversión a LiteRT con decisiones FP32 idénticas. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente de diarización y detección de actividad de voz; no genera texto ni transcripciones.
- El límite de hablantes es de 8; conversaciones con más participantes no se modelan correctamente.
- La ventana de contexto es fija y pequeña en streaming (T = 541 filas, equivalente a unos 0,72 s por paso más caché y FIFO); el modo offline requiere procesar el fichero completo en pasos de 27,2 s.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el repositorio incluye LICENSE y NOTICE con el acuerdo y los cambios respecto al modelo original.
- Los pesos se almacenan en float16 (desde bfloat16), con una alteración del 0,0055 % de los valores (máximo 3,0e-8); el cómputo es float32.
- La gestión del estado de streaming (caché de hablantes y FIFO) es responsabilidad del host; una implementación incorrecta del bucle de streaming puede degradar las decisiones.
- El rendimiento documentado corresponde a un dispositivo concreto (Galaxy S26); no hay datos de latencia en otros hardware.
- No se dispone de información sobre sesgos, idiomas soportados ni robustez frente a ruido o solapamiento de voces.
- El audio de las demos no forma parte del repositorio; los ejemplos usan audio de dominio público o sintético.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Nemotron-3-Diarization-LiteRT
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Paper referenciado (arXiv:2507.18446): https://arxiv.org/abs/2507.18446
- Paper referenciado (arXiv:2409.06656): https://arxiv.org/abs/2409.06656
- Audio de la demo (LibriVox, dominio público): https://archive.org/details/aliceinwonderland_1102_librivox
- Demo en vídeo: https://huggingface.co/litert-community/Nemotron-3-Diarization-LiteRT/resolve/main/assets/demo.mp4
