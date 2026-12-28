# litert-community/VibeVoice-ASR-Streaming-1.5B

## Resumen

VibeVoice-ASR-Streaming-1.5B es un modelo de reconocimiento automático del habla (ASR) en modo streaming desarrollado por Microsoft, distribuido en formato LiteRT-LM por litert-community para su ejecución en dispositivo (on-device). El modelo parte de una arquitectura de tokenizadores acústico y semántico σ-VAE (audio a 24 kHz convertido en 7,5 tramas latentes por segundo) que alimenta un modelo de lenguaje con la forma de Qwen2.5-1.5B, entrenado para transcribir ventanas de 2,93 s con 0,53 s de look-ahead y prefijar cada segmento con una etiqueta de hablante (`Speaker 0: …`).

El problema que resuelve es la transcripción continua y con atribución de hablante en dispositivos con recursos limitados (móviles, portátiles), sin depender de la nube. Se distribuye en dos variantes `.litertlm`: una con el LM cuantizado a int4 (1,99 GB) y otra con el LM en int8 (2,77 GB), ambas con el codificador de audio incluido en el mismo archivo. Soporta 10 idiomas y tiene licencia MIT.

Su relevancia ahora radica en que permite streaming real de ASR en GPU de móvil (Galaxy S26) con velocidades de decodificación de 51,7 tokens/s (int4) y 32,9 tokens/s (int8) tras un prefill de 1.024 tokens, con tasas de error (WER) cercanas a la referencia fp32 en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizadores σ-VAE (acústico + semántico) + LM con forma de Qwen2.5-1.5B |
| Parametros totales | 1,5B (según nombre del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de 2.048 tokens de KV cache (~2,5 minutos de audio continuo; ~40 tokens por cada 2,93 s de habla) |
| Tipos de cuantizacion | LM int4 blockwise-128 (min-max) con embeddings int8; LM int8 dynamic; codificador de audio int8 dynamic en lineales, fp32 en convoluciones |
| Idiomas soportados | en, zh, es, pt, de, ja, ko, fr, ru, it |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (`.litertlm`) |

## Arquitectura y entrenamiento

El modelo combina dos tokenizadores σ-VAE (acústico y semántico) que convierten audio a 24 kHz en 7,5 tramas latentes por segundo, y un modelo de lenguaje con la estructura de Qwen2.5-1.5B. La variante streaming está entrenada para procesar ventanas de 2,93 s con 0,53 s de look-ahead, emitiendo cada segmento con una etiqueta de hablante (`Speaker 0: …`). El protocolo de streaming es el del proveedor: un prompt base pide transcribir con las claves `speaker, content`; en cada turno se insertan 26 embeddings de audio entre `<|object_ref_start|>` y `<|object_ref_end|>`, y el modelo genera el texto del fragmento hasta `<|text_chunk_end|>`, que el runtime añade al historial.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a LiteRT-LM reescribe los grafos de prefill/decode para GPU sin modificar los pesos (actualización del 2026-11-17). El codificador de audio usa ventana de 3,47 s; el bucle de streaming envía 83.200 muestras a 24 kHz (26 tramas × 3200) y avanza 70.400 muestras (22 tramas), conservando las últimas 4 tramas como look-ahead. Los hotwords se pasan en un mensaje de sistema con la clave `extra info`.

## Capacidades

- Reconocimiento automático del habla en modo streaming con ventanas de 2,93 s y look-ahead de 0,53 s.
- Atribución de hablante por segmento mediante etiquetas `Speaker N:`.
- Soporte multilingüe en 10 idiomas (en, zh, es, pt, de, ja, ko, fr, ru, it).
- Procesamiento de audio a 24 kHz con tokenizadores σ-VAE acústico y semántico.
- Soporte de hotwords mediante mensaje de sistema para sesgar el reconocimiento.
- Ejecución on-device en CPU y GPU (Metal en Apple, OpenCL en Snapdragon, Mali en Tensor).
- Protocolo multi-turno obligatorio: un ventana de audio por turno; alimentar un clip completo en un solo turno devuelve solo los últimos 3,5 s.

## Casos de uso

- Subtitulado en directo en dispositivos móviles: el modelo transcribe fragmentos de 2,93 s con look-ahead de 0,53 s, lo que permite generar subtítulos con latencia baja sin conexión a la nube.
- Actas de reuniones con atribución de hablante: las etiquetas `Speaker N:` permiten separar intervenciones en grabaciones multi-participante; con 2.048 tokens de KV cache se cubren ~2,5 minutos de audio continuo por conversación.
- Asistentes de voz on-device: integrado en aplicaciones móviles mediante LiteRT-LM (Python, Kotlin o Swift), permite dictado y comandos de voz sin enviar audio a servidores.
- Transcripción de contenido multimedia en portátiles Apple: la variante int8 con LM en Metal GPU alcanza 32,9 tokens/s en Galaxy S26 y funciona en CPU/Metal en Apple M4 Max, adecuada para procesar podcasts o vídeos localmente.
- Sistemas de atención al cliente con hotwords: el sesgo mediante `extra info` permite mejorar el reconocimiento de nombres de producto, términos técnicos o jerga específica del dominio.
- Accesibilidad y transcripción en tiempo real en dispositivos de gama media: la variante int4 (1,99 GB) cabe en memoria de móviles con Snapdragon y se ejecuta en CPU o GPU OpenCL.
- Pipelines de análisis de audio en edge: integrado en el runtime LiteRT-LM con API de conversación, permite procesar flujos de audio en dispositivos sin infraestructura cloud.

## Benchmarks y rendimiento

Evaluación con 20 clips de LibriSpeech dev-clean (448 palabras, 2–29 s, 73 ventanas), decodificación greedy, bucle de streaming, WER tras mayúsculas, eliminación de puntuación y etiqueta `Speaker N:`:

| Configuración | Archivo int4 | Archivo int8 |
|---|---|---|
| Referencia PyTorch fp32 (`streaming_generate`) | 7,59 % (34/448) | 7,59 % (34/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en Metal GPU, audio en CPU | 6,92 % (31/448) | 7,37 % (33/448) |
| LiteRT-LM v0.16.1 CLI `--multi_turns`, Galaxy S26 (SM-S942Q), CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM v0.16.1 CLI, Galaxy S26, LM en OpenCL GPU, audio en CPU | 7,14 % (32/448) | 6,92 % (31/448) |
| LiteRT-LM v0.16.1 CLI `--multi_turns`, Pixel 8a (Tensor G3), CPU | 7,81 % (35/448) | no medido |
| LiteRT-LM v0.16.1 CLI, Pixel 8a, LM en Mali GPU, audio en CPU | 7,37 % (33/448) | no medido |

Rendimiento de decodificación en GPU de Galaxy S26 (archivos actualizados 2026-11-17, LiteRT-LM v0.19.0, tras prefill de 1.024 tokens): 51,7 tokens/s para int4 y 32,9 tokens/s para int8. Los archivos nuevos solo se probaron con LiteRT-LM 0.19.0 a 0.19.2.

## Requisitos de hardware

- VRAM/memoria estimada: 1,99 GB para el archivo int4 y 2,77 GB para el int8 (incluye codificador de audio y tokenizador).
- Desglose de secciones (int4): prefill/decode 802 MB, embedder 237 MB, codificador de audio 951 MB; el int8 usa 1.581 MB para prefill/decode.
- GPU recomendadas: Apple M4 Max (Metal), Snapdragon Galaxy S26 (OpenCL), Pixel 8a Tensor G3 (Mali).
- Cabe en GPU consumer y móvil: sí, en dispositivos de gama alta con ≥3 GB disponibles; el int4 funciona en CPU de gama media como Pixel 8a.
- Opciones de despliegue: LiteRT-LM (Python, Kotlin, Swift), CLI con modo `--multi_turns`.
- Latencia y throughput: 51,7 tokens/s (int4) y 32,9 tokens/s (int8) en Galaxy S26 GPU tras prefill de 1.024 tokens.
- Restricción de host: una aplicación de chat que envíe un clip por mensaje (como AI Edge Gallery) no es el host adecuado; se requiere el bucle multi-turno con una ventana de audio por turno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VibeVoice-ASR-Streaming-1.5B (LiteRT-LM) | 1,5B | 2.048 tokens KV (~2,5 min audio) | Streaming, ventana 2,93 s + 0,53 s look-ahead | MIT | Hugging Face (litert-community) |
| VibeVoice-ASR-BitNet (LiteRT-LM) | no disponible | no disponible | No streaming, ventana 30 s (WER 2,68 % en LibriSpeech dev-clean 20 clips) | no disponible | Hugging Face (litert-community) |
| VibeVoice-ASR-Streaming-1.5B (original Microsoft) | 1,5B | no disponible | Streaming | MIT | Hugging Face (microsoft) |

## Limitaciones y advertencias

- El WER residual de ~7 % en LibriSpeech dev-clean 20 clips es una consecuencia del diseño streaming; la variante no streaming VibeVoice-ASR-BitNet obtiene 2,68 % con ventana de 30 s.
- Protocolo de uso estricto: un clip completo en un solo turno devuelve solo los últimos 3,5 s; es obligatorio el bucle multi-turno con una ventana de 83.200 muestras por turno.
- Los archivos actualizados el 2026-11-17 solo se probaron con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores no verificadas.
- Ventana de contexto limitada: 2.048 tokens de KV cache equivalen a ~2,5 minutos de audio continuo por conversación; para grabaciones largas hay que reiniciar la conversación.
- La model card del proveedor no publica cifra de LibriSpeech para el modelo streaming ni datos sobre sesgos, datos de entrenamiento o alucinación.
- El modelo está orientado a ASR; no se documentan capacidades de visión, tool calling ni razonamiento agentico.
- Las etiquetas de hablante (`Speaker N:`) no garantizan diarización perfecta en solapamientos o cambios rápidos de turno.

## Enlaces

- [Hugging Face: litert-community/VibeVoice-ASR-Streaming-1.5B](https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B)
- [Archivo int8: VibeVoice-ASR-Streaming-1.5B_int8.litertlm](https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B/blob/main/VibeVoice-ASR-Streaming-1.5B_int8.litertlm)
- [Archivo int4: VibeVoice-ASR-Streaming-1.5B.litertlm](https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B/blob/main/VibeVoice-ASR-Streaming-1.5B.litertlm)
- [Modelo base: microsoft/VibeVoice-ASR-Streaming-1.5B](https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-1.5B)
- [VibeVoice-ASR-BitNet (litert-community)](https://huggingface.co/litert-community/VibeVoice-ASR-BitNet)
- [Repositorio Google LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM)
