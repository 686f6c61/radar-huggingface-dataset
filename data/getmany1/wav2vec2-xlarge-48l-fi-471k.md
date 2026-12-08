# GetmanY1/wav2vec2-xlarge-48l-fi-471k

## Resumen

wav2vec2-xlarge-48l-fi-471k es un modelo de representaciones acústicas autorregresivas (SSL, self-supervised learning) basado en la arquitectura wav2vec 2.0 con un encoder Transformer de 48 capas y 966 millones de parámetros. Lo desarrolla Yaroslav Getman y el equipo de Aalto Speech (Aalto University), en colaboración con Tamás Grósz, Tommi Lehtonen y Mikko Kurimo, y forma parte de la familia de modelos publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". El modelo se ha preentrenado sobre 471.000 horas de audio en finés, lo que lo convierte en uno de los modelos SSL monolingües de mayor escala para este idioma.

El problema que resuelve es la falta de modelos fundacionales de voz de alta calidad para finés: la mayoría de los SSL multilingües (XLS-R, MMS) dedican una fracción pequeña de su presupuesto a lenguas de menor recursos. Este modelo ofrece un encoder especializado que sirve como base para tareas posteriores de reconocimiento automático del habla (ASR), diarización, clasificación de emociones o búsqueda por voz, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial.

La relevancia actual radica en su escala (471K horas de audio real de radiodifusión, con filtrado por confianza de ASR y deduplicación por transcripción) y en que se publica junto con un checkpoint fairseq original y un modelo afinado para ASR. No es un modelo generativo: no tiene tokenizer ni cabeza CTC, por lo que debe afinarse para cada tarea concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Transformer (48 capas) |
| Parámetros totales | 965.514.752 (≈966 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana efectiva determinada por la arquitectura, no publicada) |
| Tipos de cuantización | safetensors en fp32 (no se publican versiones GGUF, int8 ni int4) |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la receta de wav2vec 2.0: un extractor convolucional de características seguido de un encoder Transformer de 48 capas con dimensión de modelo 1280 y dimensión feed-forward 5120, sumando 966 M de parámetros. La entrada es audio mono a 16 kHz con `do_normalize=True`. El preentrenamiento se realizó durante 400.000 actualizaciones con una tasa de aprendizaje de 1e-4, procesando aproximadamente un minuto de audio por GPU en 512 GPUs, lo que da una idea del coste computacional (del orden de cientos de miles de horas GPU).

Los datos de preentrenamiento son 471.000 horas de voz en finés: el archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de filtrado partió de 2,1 millones de horas de audio de radiodifusión en bruto y aplicó detección de actividad de voz (VAD), deduplicación basada en transcripciones y filtrado por confianza de ASR con umbral τ = −0,10. No se menciona en la información disponible el uso de RLHF ni DPO (no aplica a un modelo SSL). La innovación principal es el escalado masivo de datos monolingües con filtrado por confianza, junto con el análisis arquitectónico (Transformer vs. Conformer vs. E-Branchformer) a igual número de parámetros.

## Capacidades

- Extracción de representaciones acústicas auto-supervisadas a partir de audio en finés a 16 kHz.
- Base para ASR tras afinamiento con una cabeza CTC o un decoder (el modelo base no incluye cabeza ni tokenizer).
- Apta para otras tareas de voz de tipo "downstream": diarización, detección de emociones, clasificación de habla, keyword spotting y búsqueda por voz.
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso: es exclusivamente un encoder de audio.
- Capacidades multilingües: limitadas al finés; no se ha entrenado para otros idiomas.
- No dispone de modo "thinking", visión ni audio de salida.

## Casos de uso

- **ASR en finés para servicios públicos**: afinando el modelo con una cabeza CTC sobre transcripciones del Parlamento o Lahjoita puhetta se obtiene un reconocedor con WER en torno al 6-8 % en dominios formales, adecuado para subtitulado automático de sesiones parlamentarias.
- **Transcripción de archivos de radiodifusión**: el modelo se ha preentrenado con audio real de KUVI/KAVI, por lo que es especialmente robusto en el dominio de broadcast (WER de 19,54 % en KAVI tras afinamiento), útil para digitalización y búsqueda de archivos históricos.
- **Subtitulado en directo de medios finlandeses**: con una latencia controlada por el tamaño del encoder y despliegue en GPU, se puede integrar en pipelines de subtitulado para televisión y radio.
- **Diarización y segmentación de hablantes**: las representaciones del encoder sirven como features para clustering de hablantes en reuniones o llamadas, combinadas con un modelo de segmentación.
- **Búsqueda por voz en archivos**: indexando embeddings del encoder se puede implementar búsqueda semántica de fragmentos de audio en grandes archivos finlandeses.
- **Análisis de emociones y prosodia en atención al cliente**: afinando una cabeza de clasificación sobre las representaciones se pueden detectar estados emocionales en llamadas, aprovechando el dominio de audio telefónico y de radiodifusión.
- **Investigación en SSL de voz**: como baseline reproducible (checkpoint fairseq incluido) para estudiar el efecto del escalado de datos y de la arquitectura en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos X-Large afinados para ASR (Tabla III del artículo), con recuento de parámetros equivalente:

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 48 capas (baseline previo, 158K h) | 965,5 M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| **Transformer 48 capas (este modelo)** | 965,5 M | **16,27** | 7,83 | **6,26** | 3,85 | 9,37 | **19,54** |
| Conformer 48 capas | 964,7 M | 17,13 | 7,78 | 6,45 | **3,68** | **9,08** | 20,75 |
| E-Branchformer 48 capas | 965,6 M | 16,74 | **7,63** | 6,38 | 4,45 | 9,13 | 19,96 |

LP = Lahjoita puhetta; FP = Finnish Parliament; CV = Common Voice 16.1; KAVI = habla de radiodifusión real. El modelo destaca en KAVI (19,54 %, mejor de la tabla) y en CV (3,85 %), mientras que el Conformer gana en CV y FLEURS y el E-Branchformer en FP'16.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en fp32, los 966 M de parámetros ocupan aproximadamente 3,9 GB de pesos; con activaciones y buffers de audio, se recomienda al menos 8 GB de VRAM para lotes pequeños.
- **GPU recomendadas**: A100 40/80 GB o H100 para preentrenamiento y afinamiento a gran escala; RTX 4090 (24 GB) o RTX 3090 para afinamiento e inferencia en producción; RTX 3060 (12 GB) o superior para inferencia en lotes pequeños.
- **Consumer GPU**: sí cabe en GPUs de consumo con 8-12 GB de VRAM para inferencia; el afinamiento completo requiere más memoria o técnicas de gradient checkpointing.
- **Opciones de despliegue**: transformers (`AutoModel` + `Wav2Vec2FeatureExtractor`), fairseq (checkpoint original), y pipelines de Hugging Face. No se publican versiones GGUF ni compatibilidad con llama.cpp/Ollama (no aplica a este tipo de modelo).
- **Latencia y throughput**: no disponibles en la información proporcionada; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-xlarge-48l-fi-471k (este) | 965,5 M | audio 16 kHz | fi | Apache 2.0 | HF + fairseq |
| XLS-R 1B (Meta) | ~1,0 B | audio 16 kHz | 128 idiomas | MIT | HF |
| MMS (Meta) | ~1,0 B | audio 16 kHz | 1.100+ idiomas | CC-BY-NC 4.0 | HF |
| wav2vec2-large-fi (Aalto, baseline previo) | ~317 M | audio 16 kHz | fi | Apache 2.0 | HF |

El modelo se compara favorablemente con XLS-R y MMS en finés gracias a su especialización monolingüe y a las 471K horas de audio, aunque XLS-R y MMS ofrecen cobertura multilingüe mucho mayor. Frente al baseline finlandés de 158K horas (mismo tamaño), mejora el WER en KAVI (22,42 → 19,54) y CV (5,42 → 3,85).

## Limitaciones y advertencias

- **Sesgos**: el corpus está dominado por audio de radiodifusión y del Parlamento finlandés, lo que puede infrarepresentar acentos regionales, habla informal, dialectos y hablantes jóvenes.
- **Riesgo de alucinación**: al ser un encoder SSL sin decoder generativo, no "alucina" texto, pero un afinamiento posterior con decoder puede producir transcripciones incorrectas en audio ruidoso o con solapamiento de hablantes.
- **Limitaciones de idioma**: solo finés; no se ha validado para otras lenguas, y su uso en code-switching finés-inglés no está documentado.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base no incluye cabeza de ASR; es necesario afinarlo y validar el rendimiento en el dominio objetivo.
- **Caveat de producción**: el modelo no tiene tokenizer ni CTC head; desplegarlo directamente sin afinamiento no produce transcripciones. El checkpoint fairseq puede requerir versiones específicas de fairseq.
- **Longitud de audio**: no se documenta la ventana máxima; audios muy largos deben segmentarse antes de la inferencia.
- **Escasez de validación externa**: solo 39 descargas y 0 likes en el momento de la ficha; no hay evaluaciones independientes publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-48l-fi-471k
- Versión afinada para ASR: https://huggingface.co/GetmanY1/wav2vec2-xlarge-48l-fi-471k-finetuned
- Artículo (arXiv): https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamás Grósz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
