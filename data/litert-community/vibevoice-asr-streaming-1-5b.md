# litert-community/VibeVoice-ASR-Streaming-1.5B

## Resumen

VibeVoice-ASR-Streaming-1.5B es un modelo de reconocimiento automático del habla (ASR) en modo streaming con atribución de hablante, desarrollado originalmente por Microsoft y distribuido aquí en formato LiteRT-LM (`.litertlm`) por la comunidad `litert-community` para su ejecución en dispositivo (on-device). El modelo combina tokenizadores acústicos y semánticos σ-VAE (audio a 24 kHz que produce 7,5 tramas latentes por segundo) con un modelo de lenguaje con la forma de Qwen2.5-1.5B, entrenado para transcribir fragmentos de 2,93 s con 0,53 s de look-ahead y prefijar cada segmento con una etiqueta de hablante (`Speaker 0: …`).

La relevancia de esta conversión radica en que empaqueta el codificador de audio y el LLM en un único archivo ejecutable con el runtime LiteRT-LM de Google, lo que permite transcripción continua en tiempo real en móviles (Galaxy S26, Pixel 8a) y portátiles (Apple M4 Max) sin depender de la nube. El repositorio ofrece dos recetas de cuantización: una versión int4 (1,99 GB) y una versión int8 (2,77 GB), ambas con licencia MIT y soporte para 10 idiomas.

El modelo se opera como una conversación multiturno, enviando una ventana de audio por turno; alimentarlo con un clip completo en un solo turno produce resultados incorrectos (solo transcribe los últimos ~3,5 s). Es, por tanto, una pieza de infraestructura para aplicaciones de dictado, subtitulado y análisis de reuniones en el borde, no un transcriptor de ficheros por lotes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizadores σ-VAE (acústico + semántico) + LLM con forma Qwen2.5-1.5B; ventana de audio de 3,467 s (26 tramas × 3200 muestras a 24 kHz), avance de 2,933 s (22 tramas) con 4 tramas de look-ahead |
| Parametros totales | 1,5B (LLM); el codificador de audio se distribuye como sección separada del archivo `.litertlm` (951 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Presupuesto de KV cache de 2048 tokens (≈ 2,5 minutos de audio continuo por conversación; ~40 tokens por cada 2,93 s de habla) |
| Tipos de cuantizacion | LM int4 blockwise-128 (min-max) con embedding int8; LM int8 dinámico; codificador de audio int8 con lineales dinámicos y convoluciones fp32 |
| Idiomas soportados | en, zh, es, pt, de, ja, ko, fr, ru, it (10 idiomas) |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: int4 (1,99 GB) e int8 (2,77 GB) |

Secciones del fichero int4: prefill/decode 802 MB, embedder 237 MB, codificador de audio 951 MB y tokenizador. El fichero int8 sustituye la sección prefill/decode por 1581 MB.

## Arquitectura y entrenamiento

El modelo es una variante streaming y con atribución de hablante de VibeVoice-ASR de Microsoft. La entrada de audio se procesa mediante tokenizadores σ-VAE acústicos y semánticos que convierten audio a 24 kHz en 7,5 tramas latentes por segundo. Esas tramas alimentan un modelo de lenguaje con la forma de Qwen2.5-1.5B entrenado para transcribir fragmentos de 2,93 s con 0,53 s de look-ahead, emitiendo cada segmento precedido por una etiqueta de hablante (`Speaker 0: …`).

El protocolo de streaming es el del proveedor, literal: un prompt base (`You are a helpful assistant that transcribes audio input into text output. Please transcribe the following audios streamingly with these keys: speaker, content`), y por cada turno se insertan 26 embeddings de audio entre los tokens `<|object_ref_start|>` y `<|object_ref_end|>`; el modelo escribe el texto del fragmento y termina con `<|text_chunk_end|>`, que el runtime añade al historial antes del siguiente turno. Entre turnos no se recodifica audio; la KV cache crece unos 40 tokens por cada 2,93 s de habla. Por turno la aplicación envía una ventana de 83 200 muestras a 24 kHz (26 tramas × 3200 = 3,467 s) y avanza 70 400 muestras (22 tramas = 2,933 s), conservando las últimas 4 tramas como look-ahead. La ventana final se rellena con ceros hasta 83 200 muestras. Las palabras clave (hotwords) se pasan en un mensaje de sistema: `… with these keys: speaker, content and extra info: <palabras separadas por comas>`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la model card no los detalla. El 17 de noviembre de 2026 ambos ficheros del repositorio se reemplazaron por versiones cuyo grafo de prefill/decode se reescribió para GPU sin cambiar ningún peso.

## Capacidades

- Reconocimiento automático del habla en streaming con transcripción incremental por fragmentos de 2,93 s.
- Atribución de hablante por segmento mediante etiquetas `Speaker N:`.
- Soporte multilingüe en 10 idiomas: inglés, chino, español, portugués, alemán, japonés, coreano, francés, ruso e italiano.
- Personalización mediante hotwords en el mensaje de sistema para sesgar el reconocimiento hacia vocabulario específico.
- Ejecución on-device con el runtime LiteRT-LM (CPU, GPU Metal en Apple, GPU OpenCL en Android, GPU Mali en Pixel).
- Operación como conversación multiturno con una ventana de audio por turno, con gestión automática de la KV cache por parte del runtime.
- No dispone de tool calling, function calling, visión, audio de salida ni modo de razonamiento extendido; su única modalidad es audio de entrada y texto de salida.

## Casos de uso

- Dictado y transcripción en movilidad: la aplicación captura audio del micrófono, envía ventanas de 3,467 s con avance de 2,933 s al runtime LiteRT-LM y muestra el texto incremental en pantalla, todo sin conexión y con un fichero int4 de 1,99 GB que cabe en un móvil de gama alta.
- Subtitulado en directo de vídeos o retransmisiones: el bucle de streaming con look-ahead de 4 tramas permite emitir subtítulos con una latencia inferior a un segundo, suficiente para visualización en tiempo real en un portátil con GPU Metal.
- Actas de reuniones con separación de hablantes: las etiquetas `Speaker N:` permiten construir transcripciones estructuradas por intervención, útiles para generar resúmenes posteriores por participante.
- Asistentes de voz para aplicaciones de campo: en entornos sin cobertura (inspección industrial, sanidad rural), el modelo transcribe órdenes y notas dictadas localmente en el dispositivo, con los 10 idiomas cubiertos para equipos multinacionales.
- Análisis de llamadas y atención al cliente: el modelo puede transcribir conversaciones telefónicas en streaming y atribuir cada turno a agente o cliente, alimentando sistemas de QA y cumplimiento sin enviar audio a la nube.
- Transcripción de contenido multimedia en dispositivos de borde: integrado en un reproductor o grabadora, el modelo convierte grabaciones largas en texto por tramos de ~2,5 minutos por conversación (presupuesto de 2048 tokens de KV cache), reiniciando la conversación cuando se agota.
- Aplicaciones educativas y de accesibilidad: subtitulado de clases o generación de apuntes para personas con discapacidad auditiva en tablets y portátiles, aprovechando la licencia MIT para distribución comercial.

## Benchmarks y rendimiento

Evaluación de corrección con 20 clips de LibriSpeech dev-clean (448 palabras, 2–29 s, 73 ventanas), decodificación greedy, WER tras pasar a mayúsculas, eliminar puntuación y la etiqueta `Speaker N:`:

| Configuración | Fichero int4 | Fichero int8 |
|---|---|---|
| Referencia PyTorch fp32 (streaming_generate del proveedor, latentes medios) | 7,59 % (34/448) | 7,59 % (34/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en GPU Metal, audio en CPU | 6,92 % (31/448) | 7,37 % (33/448) |
| LiteRT-LM 0.16.1 CLI `--multi_turns`, Galaxy S26 (SM-S942Q), CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26, LM en GPU OpenCL, audio en CPU | 7,14 % (32/448) | 6,92 % (31/448) |
| LiteRT-LM 0.16.1 CLI `--multi_turns`, Pixel 8a (Tensor G3), CPU | 7,81 % (35/448) | No medido |
| LiteRT-LM 0.16.1 CLI, Pixel 8a, LM en GPU Mali, audio en CPU | 7,37 % (33/448) | No medido |

Las filas del runtime se sitúan a ±0,7 puntos porcentuales de la referencia fp32 en ambos sentidos. El ~7 % residual es el compromiso propio del modo streaming: el fichero no-streaming VibeVoice-ASR-BitNet obtiene 2,68 % en los mismos 20 clips con ventana de 30 s. LiteRT-LM 0.17.1 (Python) produjo transcripciones idénticas a 0.16.1 en los clips comprobados. La model card de Microsoft no publica cifra de LibriSpeech para el modelo streaming.

Rendimiento de los ficheros nuevos (reescritos para GPU el 17-11-2026), en GPU de Galaxy S26, tras un prefill de 1024 tokens con LiteRT-LM v0.19.0:

| Fichero | Velocidad de decodificación |
|---|---|
| int4 | 51,7 tokens/s |
| int8 | 32,9 tokens/s |

Los ficheros nuevos solo se probaron con LiteRT-LM 0.19.0 a 0.19.2. En comparación con los ficheros reemplazados, en Mac con litert-lm 0.19.2 (2026-11-15, greedy, codificador de audio en CPU): en CPU con 1 hilo ambos ficheros nuevos dieron transcripciones idénticas byte a byte a los anteriores en los 20 clips (32/448 errores para el par int4, 33/448 para el par int8); con el LM en GPU del Mac, el par int4 dio transcripciones idénticas en los 20 clips (32/448, 7,14 %) y el par int8 en 19 de 20 (33/448, 7,37 % con el fichero anterior; 34/448, 7,59 % con el nuevo).

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: fichero int4 de 1,99 GB (prefill/decode 802 MB, embedder 237 MB, codificador de audio 951 MB); fichero int8 de 2,77 GB (prefill/decode 1581 MB, mismo codificador). La KV cache añade ~40 tokens por cada 2,93 s de audio, con presupuesto de 2048 tokens.
- GPU recomendadas: no disponible. El modelo está orientado a aceleradores integrados; la documentación cita GPU Metal en Apple M4 Max, GPU OpenCL en Galaxy S26 y GPU Mali en Pixel 8a, todas con el codificador de audio en CPU.
- Cabe en dispositivos de consumo: sí, en móviles de gama alta (Galaxy S26, Pixel 8a) y portátiles Apple M4 Max. No hay datos de ejecución en GPUs de escritorio como RTX 4090, A100 o H100.
- Opciones de despliegue: runtime LiteRT-LM de Google (CLI con modo `--multi_turns`, API Conversation en Python, Kotlin y Swift; paquete `litert-lm-api`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,7 tokens/s (int4) y 32,9 tokens/s (int8) en GPU de Galaxy S26 tras prefill de 1024 tokens con LiteRT-LM v0.19.0. No se publican cifras de latencia extremo a extremo ni throughput de audio en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (LibriSpeech dev-clean, 20 clips) | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| VibeVoice-ASR-Streaming-1.5B (LiteRT-LM, int4/int8) | 1,5B (LLM) + codificador de audio | 2048 tokens de KV cache (~2,5 min de audio) | 7,14 %–7,81 % WER (streaming) | MIT | `.litertlm`, on-device, LiteRT-LM |
| VibeVoice-ASR-BitNet (LiteRT-LM) | No disponible | Ventana de 30 s | 2,68 % WER (no streaming) | MIT (según repositorio litert-community) | `.litertlm`, on-device |
| microsoft/VibeVoice-ASR-Streaming-1.5B (modelo base) | 1,5B (LLM) | No disponible | No disponible en la información proporcionada | MIT | Pesos originales de Microsoft |

No se dispone de datos de benchmarks ni de especificaciones detalladas de otros modelos ASR comparables (Whisper, Parakeet, etc.) en la información proporcionada, por lo que la comparativa se limita a las variantes de la propia familia VibeVoice.

## Limitaciones y advertencias

- El modelo solo transcribe correctamente si se opera como conversación multiturno con una ventana de audio por turno; alimentado con un clip completo en un solo turno devuelve únicamente los últimos ~3,5 s. Una aplicación de chat que envíe un clip por mensaje (como AI Edge Gallery) no es un host adecuado.
- El WER en streaming (~7 %) es notablemente superior al de la variante no-streaming de la misma familia (2,68 %); es un compromiso inherente al modo streaming con look-ahead de 0,53 s.
- El presupuesto de KV cache de 2048 tokens limita cada conversación a ~2,5 minutos de audio continuo; las grabaciones más largas requieren reiniciar la conversación.
- Los ficheros nuevos (reescritos para GPU el 17-11-2026) solo se han probado con LiteRT-LM 0.19.0 a 0.19.2; no se han probado runtimes anteriores.
- La model card menciona "known runtime issues" sobre lo que el runtime introduce en la cache entre turnos, sin detallar su alcance en la información disponible.
- No se publican datos sobre sesgos, tasas de alucinación, comportamiento en audio ruidoso ni calidad por idioma más allá del inglés (los benchmarks solo cubren LibriSpeech en inglés).
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base es de Microsoft y la conversión es de la comunidad `litert-community`; conviene verificar la procedencia de los pesos en producción.
- No hay soporte documentado para GPUs de escritorio ni para runtimes de servidor (vLLM, TGI, llama.cpp), lo que limita su uso a despliegues en el borde con LiteRT-LM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B
- Modelo base: https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-1.5B
- Variante no-streaming BitNet: https://huggingface.co/litert-community/VibeVoice-ASR-BitNet
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
