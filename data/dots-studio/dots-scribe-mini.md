# dots-studio/dots.scribe-mini

## Resumen

dots.scribe-mini es un modelo de reconocimiento automático del habla (ASR) con diarización de hablantes y marcas temporales, desarrollado por Dots Studio. Está especializado en transcribir reuniones en mandarín e inglés, devolviendo por cada turno una etiqueta de hablante, tiempos de inicio y fin en segundos y el texto pronunciado. Las etiquetas de hablante son locales a cada grabación y no identifican personas.

El modelo es un fine-tuning de Qwen/Qwen3-ASR-1.7B, con unos 2.349 millones de parámetros en el checkpoint completo (incluido el codificador de audio) y un tamaño de repositorio de 4,7 GB en BF16. Su ventana de contexto es de 81.920 tokens, que incluye audio, marcadores temporales, prompt y salida. Se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que combina transcripción, diarización y timestamps en una única pasada con salida JSON estructurada, lo que simplifica pipelines de actas de reuniones. No obstante, el repositorio solo contiene pesos BF16 y requiere un runtime TM2S compatible con Mini que no se incluye en la release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR-1.7B (modelo base adaptado para transcripción con atribución de hablante); arquitectura exacta del backbone no disponible |
| Parametros totales | 2.349.217.408 (aprox. 2,35B, incluye codificador de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 81.920 tokens (audio, marcadores temporales, prompt y salida) |
| Tipos de cuantizacion | BF16 únicamente en este repositorio; no se incluyen pesos GGUF |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

dots.scribe-mini se basa en Qwen/Qwen3-ASR-1.7B, al que Dots Studio adaptó mediante fine-tuning para transcripción con atribución de hablante. El checkpoint completo tiene unos 2,35B de parámetros, incluyendo el codificador de audio. La entrada se construye con un input builder TM2S compatible con Mini, con marcadores cada dos segundos, y la salida es un objeto JSON con `speaker_count` y una lista `segments`, donde cada segmento incluye `speaker`, `start_s`, `end_s` y `text`.

El modelo se evaluó con decodificación JSON restringida y anti-repetición; sin esas restricciones, el error aumenta (de 15,01% a 16,40% cpWER/cpCER y de 6,17% a 7,63% DER en las seis particiones bilingües de reuniones). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del formato de salida estructurado y los marcadores temporales de dos segundos.

## Capacidades

- Transcripción automática de voz en chino mandarín e inglés.
- Diarización de hablantes: asigna una etiqueta de hablante a cada turno (local a la grabación, no identifica personas).
- Marcas temporales: inicio y fin en segundos por segmento.
- Salida estructurada en JSON con `speaker_count` y `segments`.
- Manejo de solapamiento de habla (overlap), con F1 de 78,25% en las seis particiones bilingües.
- Contexto largo de 81.920 tokens, adecuado para reuniones de decenas de minutos.
- Decodificación JSON restringida y anti-repetición (recomendadas para reducir errores).
- No se mencionan soporte de tool calling, agentes, visión ni audio más allá de la propia transcripción.

## Casos de uso

- Actas automáticas de reuniones bilingües (chino-inglés): el modelo transcribe cada turno con etiqueta de hablante y timestamps, lo que permite generar actas estructuradas sin post-procesado de diarización separado.
- Generación de subtítulos con atribución de hablante: los campos `start_s` y `end_s` permiten construir ficheros de subtítulos que distinguen quién habla en cada intervención.
- Análisis de reuniones largas: con 81.920 tokens de contexto, puede procesar grabaciones de 31-40 minutos en una sola pasada (en la prueba del autor, 12 de 12 generaciones se completaron y 10 de 12 recuentos de hablantes coincidieron con la referencia).
- Indexación y búsqueda de conversaciones: la salida JSON estructurada facilita almacenar segmentos en bases de datos para búsqueda posterior por hablante o intervalo temporal.
- Transcripción de llamadas o entrevistas en centros de atención: permite separar interlocutor y cliente en grabaciones de dos o más participantes.
- Pipelines de cumplimiento y auditoría: la salida con marcas temporales y hablante facilita la revisión de conversaciones registradas.
- Evaluación de solapamiento de voz: su recall sostenido de solapamiento (93,10% en NOTSOFAR-1 single-channel) lo hace útil en escenarios con interrupciones frecuentes.

## Benchmarks y rendimiento

| Metrica | dots.scribe-mini | dots.scribe 30B | Contexto |
|---|---|---|---|
| cpWER/cpCER (6 particiones bilingües) | 15,01% | no disponible en la información | Con decodificación JSON restringida y anti-repetición |
| cpWER/cpCER (sin restricciones) | 16,40% | no disponible | Mismas 6 particiones |
| DER (6 particiones, collar 0,25 s) | 6,17% | no disponible | Con restricciones |
| DER (sin restricciones) | 7,63% | no disponible | Mismas 6 particiones |
| Overlap F1 (6 particiones) | 78,25% | no disponible | — |
| NOTSOFAR-1 single-channel blind: cpWER | 25,20% | 22,50% | Evaluación ciega |
| NOTSOFAR-1 single-channel blind: recall sostenido de solapamiento | 93,10% | 91,90% | Evaluación ciega |
| Reuniones de 31-40 min: generaciones completadas | 12/12 | no disponible | Prueba separada del autor |
| Reuniones de 31-40 min: recuento de hablantes correcto | 10/12 | no disponible | Prueba separada del autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint BF16 ocupa 4,70 GB, por lo que se requiere al menos esa cantidad más overhead del runtime y del codificador de audio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de pesos BF16 (4,7 GB) sugiere que podría caber en GPUs de consumo con 8 GB o más, pero no hay dato oficial.
- Opciones de despliegue: requiere un runtime TM2S compatible con Mini, que no se incluye en el repositorio. No se incluyen pesos GGUF, por lo que llama.cpp/Ollama no están soportados de serie según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | cpWER/cpCER (6 particiones) | DER | Overlap F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| dots.scribe-mini | ~2,35B | 81.920 tokens | 15,01% | 6,17% | 78,25% | Apache 2.0 | Pesos BF16 en HF; runtime TM2S no incluido |
| dots.scribe 30B | no disponible (30B según nombre) | no disponible | no disponible | no disponible | no disponible | no disponible | HF (enlace en la model card) |
| Qwen/Qwen3-ASR-1.7B | 1,7B (base) | no disponible | no disponible | no disponible | no disponible | no disponible | HF |

En NOTSOFAR-1 single-channel blind, dots.scribe-mini obtiene peor cpWER que dots.scribe 30B (25,20% frente a 22,50%) pero mejor recall sostenido de solapamiento (93,10% frente a 91,90%). No hay más datos comparativos disponibles.

## Limitaciones y advertencias

- Solo soporta chino mandarín e inglés; no hay soporte declarado para otros idiomas.
- Las etiquetas de hablante son locales a cada grabación y no identifican personas.
- Las etiquetas de hablante pueden derivar en reuniones largas (drift).
- Es necesario validar que la salida JSON esté completa antes de usarla en producción.
- La salida empeora sin decodificación JSON restringida y anti-repetición (cpWER/cpCER sube de 15,01% a 16,40%).
- El repositorio solo contiene pesos BF16; no incluye el runtime TM2S compatible con Mini ni pesos GGUF, lo que limita el despliegue directo.
- La duración del audio, la memoria, los límites de salida y la configuración del runtime afectan a la finalización de la generación (en la prueba de 31-40 minutos, 2 de 12 recuentos de hablantes no coincidieron con la referencia).
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento fuera de los idiomas declarados.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos; consultar ATTRIBUTION.md para modificaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dots-studio/dots.scribe-mini
- Colección dots.scribe: https://huggingface.co/collections/dots-studio/dotsscribe-6b23c70afeaa16e8424cd0a4
- Modelo base Qwen/Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- dots.scribe 30B: https://huggingface.co/dots-studio/dots.scribe
- Resultados de búsqueda web: los enlaces encontrados (openai.com/index/introducing-dots/, dotsactive.com, 01net.com, chatgpt.com/dots/) corresponden a productos y marcas distintas sin relación con este modelo y no se consideran fuentes relevantes.
