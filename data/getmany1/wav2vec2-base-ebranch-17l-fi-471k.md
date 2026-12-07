# GetmanY1/wav2vec2-base-ebranch-17l-fi-471k

## Resumen

El modelo `GetmanY1/wav2vec2-base-ebranch-17l-fi-471k` es un extractor de características acústicas auto-supervisado para finlandés desarrollado por Yaroslav Getman y Tamás Grósz (equipo de Aalto Speech, Universidad de Aalto, con la participación de Tommi Lehtonen y Mikko Kurimo). Se trata de un modelo wav2vec 2.0 de escala base cuyo codificador Transformer original ha sido sustituido por un E-Branchformer de 17 capas, preentrenado sobre 471.000 horas de audio de radiodifusión finlandés. Forma parte de la familia de modelos publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv:2610.13102).

El modelo resuelve el problema de disponer de representaciones acústicas auto-supervisadas de alta calidad para una lengua con recursos limitados como el finlandés, aprovechando un corpus masivo de audio de archivo (Radio and Television Archive de la Finnish Arts and Culture Agency, KUVI/KAVI, VoxPopuli, corpus del Parlamento finlandés y Lahjoita puhetta). No es un modelo de reconocimiento automático del habla (ASR) listo para usar: no incluye tokenizer ni cabeza CTC, sino que está pensado como base para fine-tuning posterior en tareas de voz.

Con 96,2 millones de parámetros (97M según la model card), es un modelo compacto que cabe en GPU de consumo. Su relevancia radica en que demuestra que arquitecturas híbridas como E-Branchformer superan a Transformers y Conformers de tamaño comparable en WER tras fine-tuning, y en que libera pesos, código de modelado custom y configuraciones bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador E-Branchformer (17 capas) |
| Parametros totales | 96.243.760 (97M según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz, ventana no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal) y `fairseq/checkpoint.pt` (checkpoint original fairseq) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma wav2vec 2.0 de auto-supervisión: enmascaramiento de representaciones latentes y predicción contrastiva, pero sustituye el codificador Transformer estándar por un E-Branchformer de 17 capas con dimensión de modelo 512 y dimensión feed-forward 1024. El E-Branchformer combina ramas de atención y de convolución/feed-forward en paralelo (branchformer) con fusión eficiente, lo que en la literatura previa mejora la captura de dependencias locales y globales en audio. El modelo usa código de modelado custom para reproducir el codificador de fairseq, por lo que requiere `trust_remote_code=True` al cargarse con Transformers.

El preentrenamiento se realizó sobre 471.000 horas de audio finlandés procedente del archivo de radio y televisión (KUVI/KAVI), VoxPopuli finlandés, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de datos aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (umbral τ = −0,10) sobre un total bruto de 2,1 millones de horas. El entrenamiento consistió en 125.000 actualizaciones con tasa de aprendizaje 6e-4, procesando aproximadamente 3 minutos de audio por GPU en 512 GPUs. La entrada es audio mono a 16 kHz con `do_normalize=False`.

## Capacidades

- Extracción de características acústicas auto-supervisadas a partir de audio en bruto a 16 kHz (pipeline `feature-extraction`).
- Base para fine-tuning en reconocimiento automático del habla (ASR) en finlandés; existe una versión ya ajustada publicada por el mismo autor.
- Representaciones útiles potencialmente para otras tareas de voz (diarización, verificación de hablante, clasificación de emociones), aunque no se documentan resultados en estas tareas.
- Específico para finlandés; no soporta otros idiomas de forma nativa.
- No incluye cabeza de clasificación ni tokenizer; no genera texto directamente.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Fine-tuning para ASR en finlandés: el modelo sirve como inicialización para entrenar un sistema de transcripción sobre corpus transcritos (Lahjoita puhetta, Parlamento, Common Voice), aprovechando las representaciones preentrenadas sobre 471K horas para reducir la cantidad de datos etiquetados necesaria.
- Transcripción de archivos audiovisuales de radiodifusión: dado que el preentrenamiento usó audio de archivo de radio y televisión (KAVI), el modelo es especialmente adecuado para dominios de broadcast, donde los sistemas genéricos sufren degradación por ruido, música y solapamientos.
- Investigación en arquitecturas de speech SSL: permite comparar E-Branchformer frente a Transformer y Conformer con recuentos de parámetros equiparables, útil para estudios académicos de arquitectura.
- Extracción de embeddings para búsqueda y recuperación de audio: las representaciones pueden alimentar índices vectoriales para búsqueda por similitud en archivos de voz finlandeses.
- Sistemas de subtitulado y accesibilidad para contenido en finlandés: fine-tuning sobre pares audio-transcripción permite generar subtítulos automáticos en emisiones y vídeos.
- Análisis de corpus parlamentarios y de medios: transcripción y análisis de grandes volúmenes de audio institucional en finlandés para estudios lingüísticos o de ciencias sociales.
- Detección de habla y segmentación previa: las representaciones pueden apoyar tareas de VAD o segmentación de hablantes como paso previo en pipelines de ASR.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base tras fine-tuning, según la Tabla III del artículo. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K h) | 95,0M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer, 17 capas | 96,5M | 18,50 | 9,83 | 7,94 | 5,69 | 10,56 | 22,71 |
| E-Branchformer, 12 capas | 98,4M | 19,14 | 10,10 | 7,80 | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas (este modelo) | 96,6M | 18,80 | 9,54 | 7,85 | 6,19 | 11,09 | 22,44 |

El E-Branchformer de 17 capas obtiene el mejor WER en FP'16 (9,54) y KAVI (22,44) entre los modelos de tamaño comparable, y queda cerca del mejor en el resto de conjuntos. Los resultados corresponden al modelo tras fine-tuning para ASR, no al modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (96M parámetros) y alrededor de 0,2 GB en fp16; el repo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; para fine-tuning, una RTX 3090/4090 (24 GB) o A100/H100 permiten lotes mayores.
- Cabe holgadamente en GPU de consumo: GTX 1660, RTX 3060, RTX 4090, etc.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por el código de modelado custom); también es posible cargar el checkpoint original con fairseq mediante el fork del autor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento procesó unos 3 minutos de audio por GPU en 512 GPUs, dato que no permite extrapolar latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | WER KAVI (fine-tuned) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 17 capas (este modelo) | 96,6M | audio 16 kHz | 22,44 | Apache 2.0 | Hugging Face |
| Conformer 17 capas (misma familia) | 96,5M | audio 16 kHz | 22,71 | no disponible en la información | Hugging Face (familia del artículo) |
| Transformer 18 capas (misma familia) | 95,1M | audio 16 kHz | 23,91 | no disponible en la información | Hugging Face (familia del artículo) |
| wav2vec 2.0 Base original (Meta) | ~95M | audio 16 kHz | no disponible (no entrenado en finlandés) | MIT (modelo original) | Hugging Face |

La comparación se limita a la familia publicada en el mismo artículo, ya que no se dispone de resultados de benchmarks de otros modelos SSL finlandeses en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de finlandés: no funciona correctamente con otros idiomas sin reentrenamiento.
- No es un modelo de ASR listo para producción: carece de tokenizer y cabeza CTC; debe fine-tunearse sobre habla transcrita.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado custom del autor; conviene auditar el código antes de desplegarlo.
- Riesgo de sesgo de dominio: el preentrenamiento se basa en audio de radiodifusión, por lo que el rendimiento puede degradarse en dominios muy distintos (conversación telefónica, audio muy ruidoso, acentos no representados).
- Riesgo de alucinación en la etapa de ASR tras fine-tuning: como todo sistema ASR, puede producir transcripciones plausibles pero incorrectas, especialmente en segmentos ruidosos o con solapamiento de hablantes.
- Datos de entrenamiento filtrados por confianza de ASR (τ = −0,10): el filtrado puede introducir sesgos hacia determinados estilos de habla o calidad de audio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base por sí solo no produce salidas de texto; el cumplimiento debe evaluarse en el modelo fine-tuneado final.
- No se documentan resultados en tareas distintas de ASR (hablante, emoción, etc.), por lo que su uso en esas áreas es especulativo.
- El checkpoint fairseq requiere un fork específico del autor, lo que añade dependencia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-17l-fi-471k
- Versión fine-tuneada para ASR: https://huggingface.co/GetmanY1/wav2vec2-base-ebranch-17l-fi-471k-finetuned
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Yaroslav Getman en Hugging Face: https://huggingface.co/GetmanY1
- Perfil de Tamás Grósz en Hugging Face: https://huggingface.co/Grosy
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamás Grósz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
