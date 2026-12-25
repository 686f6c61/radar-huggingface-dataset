# litert-community/VibeVoice-ASR-Streaming-1.5B

## Resumen
VibeVoice-ASR-Streaming-1.5B es un modelo de reconocimiento automatico del habla (ASR) en modo streaming desarrollado por Microsoft y redistribuido por la comunidad litert-community en formato LiteRT-LM para ejecucion on-device. Convierte audio de 24 kHz en texto con etiquetas de hablante (`Speaker N:`) procesando el flujo por ventanas solapadas, de modo que la transcripcion avanza mientras se sigue grabando audio.

El modelo combina los tokenizadores acustico y semantico sigma-VAE de VibeVoice (que comprimen 24 kHz a 7,5 tramas latentes por segundo) con un modelo de lenguaje de ~1,5B de parametros con arquitectura equivalente a Qwen2.5-1.5B. Se entrenó para transcribir fragmentos de 2,93 s con 0,53 s de look-ahead, lo que permite baja latencia en dispositivos de borde.

Su relevancia radica en que demuestra ASR con diarizacion y streaming de calidad util ejecutandose integramente en un telefono (Pixel 8a, Galaxy S26) o en un portatil con GPU integrada, sin conexion a la nube, con licencia MIT y soporte de 10 idiomas. Es la variante "streaming" de la familia VibeVoice-ASR de Microsoft, y estos pesos son una cuantizacion del modelo base para el runtime LiteRT-LM de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder acustico sigma-VAE + LLM tipo Qwen2.5-1.5B (conversacional, multi-turno) |
| Parametros totales | ~1,5B (LM); cifra exacta no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de KV cache (~2,5 min de audio continuo) |
| Tipos de cuantizacion | int4 blockwise-128 + int8 embeddings (archivo principal, 1,99 GB); int8 dynamic linears (archivo desktop, 2,77 GB); encoder acustico int8 dynamic linears con convs fp32 |
| Idiomas soportados | en, zh, es, pt, de, ja, ko, fr, ru, it |
| Licencia | MIT |
| Formato de pesos | LiteRT-LM (.litertlm) |
| Ventana de audio | 3,467 s (83.200 muestras a 24 kHz) con avance de 2,933 s y look-ahead de 0,53 s |
| Tamano del repositorio | 14,3 GB (incluye archivos de conversion y variantes) |

## Arquitectura y entrenamiento
El modelo sigue un diseno encoder-decoder al estilo de un sistema ASR moderno: un tokenizador acustico sigma-VAE de Microsoft procesa audio a 24 kHz y lo comprime a 7,5 tramas latentes por segundo, y esas tramas se alimentan como embeddings a un LLM de ~1,5B con estructura tipo Qwen2.5-1.5B. La transcripcion se emite como texto estructurado con etiquetas de hablante y claves (`speaker`, `content`), entrenado de forma que cada turno corresponde a una ventana de audio y el modelo cierra su respuesta con la etiqueta `text_chunk_end`.

Microsoft entreno originalmente esta variante para streaming con ventanas de 2,93 s y 0,53 s de look-ahead, lo que obliga a la aplicacion a invocar el modelo en modo conversacional multi-turno enviando un chunk por turno. La cuantizacion redistribuida por litert-community mantiene los pesos intactos y reescribe los grafos de prefill/decode para GPU: la version int4 usa cuantizacion blockwise-128 con min-max en el LM y embeddings en int8, mientras que el encoder acustico usa capas lineales int8 dinamicas con convoluciones fp32. El modelo soporta hotwords mediante un mensaje de sistema adicional. No se han publicado detalles del dataset de entrenamiento (numero de horas, composicion, proporciones por idioma) en la informacion disponible.

## Capacidades
- Reconocimiento automatico del habla en streaming, emitiendo transcripciones parciales mientras el audio continua llegando.
- Diarizacion ligera: prefija cada segmento con etiquetas `Speaker N:`.
- Soporte de hotwords mediante mensaje de sistema para sesgar el reconocimiento hacia vocabulario especifico.
- Multilingue: 10 idiomas (en, zh, es, pt, de, ja, ko, fr, ru, it).
- Procesamiento conversacional multi-turno: cada ventana de 3,467 s es un turno; el modelo mantiene estado mediante la KV cache.
- No dispone de tool calling, vision ni generacion de texto general; es un modelo especializado en ASR.
- El modo "thinking" no aplica a esta arquitectura.

## Casos de uso
- Transcripcion de reuniones on-device: la aplicacion envia ventanas de 3,467 s con look-ahead y obtiene transcripciones etiquetadas por hablante, util para herramientas de notas en portatiles sin conexion.
- Subtitulado en directo en movil: la latencia de 0,53 s de look-ahead y la ejecucion en CPU/GPU de telefono permiten generar subtitulos en tiempo real para videos o llamadas.
- Accesibilidad para personas sordas: dictado continuo en aplicaciones moviles con diarizacion, sin enviar audio a la nube (privacidad).
- Asistentes de voz offline: integrar el modelo en un asistente para transcribir comandos de usuario en tono conversacional y luego pasar el texto a un componente de NLU.
- Grabacion y transcripcion de entrevistas de campo: 2,5 minutos por conversacion continua (2.048 tokens de ventana) adecuados para entrevistas cortas o por bloques en escenarios sin red.
- Verificacion de calidad de audio en pipelines: usar el WER observado (~7% en LibriSpeech dev-clean) para detectar segmentos con reconocimiento degradado.
- Indexado de contenido audiovisual en el dispositivo: generar transcripciones con diarizacion locales para busqueda posterior, evitando el coste de subir audio.

## Benchmarks y rendimiento
Los unicos datos numericos disponibles son WER medidos por la comunidad sobre 20 clips de LibriSpeech dev-clean (448 palabras, 73 ventanas), decodificacion greedy, tras quitar puntuacion, mayusculas y prefijos `Speaker N:`:

| Configuracion | Archivo int4 | Archivo int8 |
|---|---:|---:|
| PyTorch fp32 de referencia (streaming_generate del autor) | 7,59 % (34/448) | 7,59 % (34/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM 0.16.1, Apple M4 Max, LM en Metal GPU, audio en CPU | 6,92 % (31/448) | 7,37 % (33/448) |
| LiteRT-LM 0.16.1 CLI multi_turns, Galaxy S26, CPU | 7,81 % (35/448) | 7,14 % (32/448) |
| LiteRT-LM 0.16.1 CLI, Galaxy S26, LM en OpenCL GPU, audio en CPU | 7,14 % (32/448) | 6,92 % (31/448) |
| LiteRT-LM 0.16.1 CLI multi_turns, Pixel 8a (Tensor G3), CPU | 7,81 % (35/448) | no medido |
| LiteRT-LM 0.16.1 CLI, Pixel 8a, LM en Mali GPU, audio en CPU | 7,37 % (33/448) | no medido |

Referencia interna: la variante no streaming VibeVoice-ASR-BitNet obtiene 2,68 % en los mismos 20 clips con ventana de 30 s; la diferencia ilustra el compromiso de latencia frente a precision de la version streaming. En Galaxy S26, LiteRT-LM v0.19.0 reporta 51,7 tok/s de decodificacion para el archivo int4 y 32,9 tok/s para el int8, tras prefill de 1.024 tokens. Microsoft no publica cifras de LibriSpeech para el modelo streaming. No hay datos de MMLU, HumanEval o GSM8K porque el modelo no realiza esas tareas.

## Requisitos de hardware
- Archivo int4 (1,99 GB): adecuado para moviles y dispositivos de borde; se ejecuta en CPU o GPU (OpenCL, Mali) en Pixel 8a (Tensor G3) y Galaxy S26 (Snapdragon).
- Archivo int8 (2,77 GB): pensado para escritorio (Mac con M4 Max en CPU o Metal GPU).
- Memoria aproximada en ejecucion: la seccion de prefill/decode ocupa 802 MB (int4) o 1.581 MB (int8); el encoder acustico 951 MB; el embedder 237 MB. Sumar KV cache y overhead del runtime.
- Cabe en GPUs de consumo y en moviles de gama alta; no se requieren A100/H100.
- Opciones de despliegue: runtime LiteRT-LM (Python, Kotlin, Swift, CLI con modo `--multi_turns`), disponible en https://github.com/google-ai-edge/LiteRT-LM. No hay soporte publicado para vLLM, llama.cpp, Ollama o TGI.
- Throughput medido en Galaxy S26: 51,7 tok/s (int4) y 32,9 tok/s (int8) tras prefill de 1.024 tokens, con LiteRT-LM 0.19.0.
- Los archivos actuales (rewrite 2026-11-17) solo se han probado con LiteRT-LM 0.19.0–0.19.2; versiones anteriores no se han validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Streaming | Diarizacion | Licencia | Formato |
|---|---:|---|---|---|---|---|
| VibeVoice-ASR-Streaming-1.5B (LiteRT-LM) | ~1,5B | 2,5 min por conversacion (KV 2.048) | Si | Si | MIT | .litertlm |
| VibeVoice-ASR-BitNet (litert-community) | no disponible | Ventana 30 s (no streaming) | No | no disponible | MIT (heredada) | .litertlm |
| microsoft/VibeVoice-ASR-Streaming-1.5B (original) | ~1,5B | igual que el derivado | Si | Si | MIT | pesos HF (no cuantizados) |
| Whisper (variantes pequenas, referencia generica) | 244M–1,5B | Ventanas de 30 s | No nativo | No | MIT | safetensors, GGUF |

Comparativa estricta con Whisper: no hay cifras publicadas aqui para ese modelo. Las diferencias claras son: esta version esta optimizada para LiteRT-LM y ejecucion en dispositivo, hace streaming y diarizacion de serie, y sacrifica ~7% de WER frente a la variante no streaming de la misma familia.

## Limitaciones y advertencias
- El modelo solo transcribe correctamente si se usa en modo multi-turno, una ventana de audio por turno; si se le pasa un clip completo en un solo turno devuelve unicamente los ultimos ~3,5 s.
- Ventana maxima efectiva: 2.048 tokens de KV equivalen a ~2,5 minutos de audio continuo por conversacion; audios mas largos requieren reiniciar la sesion o segmentar.
- Precisión: el WER de ~7 % en LibriSpeech dev-clean es sensiblemente peor que el de la variante no streaming (2,68 %); no es adecuado para transcripcion batch de alta fidelidad.
- La aplicacion debe respetar el protocolo exacto del template (`object_ref_start`, `object_ref_end`, `text_chunk_end`) y el solapamiento de 4 tramas; implementaciones fuera de ese protocolo degradan el resultado.
- La diarizacion es ligera y no se han publicado metricas de DER; puede fallar en solapamientos de voz o cambios frecuentes de hablante.
- No se han publicado resultados por idioma por separado; los 10 idiomas estan anunciados pero la calidad probablemente varia.
- No hay datos sobre sesgos de generacion ni sobre comportamiento con audio ruidoso, musica o multiples locutores simultaneos.
- Riesgo de sustitucion o alucinacion en fragmentos ininteligibles, como en cualquier ASR.
- Los archivos actuales fueron reescritos para GPU el 2026-11-17 y solo se han validado con LiteRT-LM 0.19.0–0.19.2; usar versiones anteriores puede provocar errores o rendimiento degradado.
- Licencia MIT permite uso comercial sin restricciones tecnicas, pero el usuario es responsable de cumplir las leyes de grabacion aplicables.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B
- Modelo base: https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-1.5B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Variante no streaming BitNet: https://huggingface.co/litert-community/VibeVoice-ASR-BitNet
- Archivo int8: https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B/blob/main/VibeVoice-ASR-Streaming-1.5B_int8.litertlm
- Archivo int4: https://huggingface.co/litert-community/VibeVoice-ASR-Streaming-1.5B/blob/main/VibeVoice-ASR-Streaming-1.5B.litertlm
