# GetmanY1/wav2vec2-large-conformer-24l-fi-471k

## Resumen

wav2vec2-large-conformer-24l-fi-471k es un modelo de representación del habla (feature extraction) basado en wav2vec 2.0 con un codificador Conformer de 24 capas, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad de Aalto (Finlandia). Se trata de uno de los modelos publicados junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que explora el preentrenamiento autosupervisado a gran escala para finlandés.

El modelo resuelve el problema de disponer de representaciones acústicas de alta calidad para finlandés, un idioma con recursos limitados en comparación con el inglés. Se preentrenó sobre 471 000 horas de audio de habla finlandesa, una cantidad muy superior a la de la mayoría de modelos SSL multilingües, lo que permite obtener representaciones robustas que después pueden ajustarse para tareas como reconocimiento automático del habla (ASR), diarización o clasificación de emociones.

Con 317 millones de parámetros (315,9 millones según los pesos en safetensors), el modelo emplea la arquitectura wav2vec 2.0 pero sustituye el codificador Transformer por un Conformer, que combina atención y convoluciones. El modelo base no incluye cabecera CTC ni tokenizador: está pensado para extracción de características y ajuste fino posterior. Es relevante ahora porque demuestra que el preentrenamiento monolingüe a gran escala con datos de radiodifusión mejora el rendimiento frente a baselines entrenados con menos horas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador Conformer (24 capas, dimensión de modelo 768, dimensión feed-forward 2608) |
| Parametros totales | 317M (315.957.888 según safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin límite explícito documentado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye además `fairseq/checkpoint.pt` original) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de wav2vec 2.0: un extractor convolucional de características seguido de un codificador contextual que se entrena de forma autosupervisada mediante enmascaramiento de representaciones latentes y una pérdida contrastiva. La innovación principal respecto al wav2vec 2.0 Large estándar es el uso de un codificador Conformer de 24 capas (en lugar de Transformer), que intercala bloques de auto-atención con convoluciones depthwise, lo que captura mejor las dependencias locales del habla. La dimensión de modelo es 768 y la dimensión feed-forward 2608, manteniendo el recuento de parámetros en ~317M para permitir comparaciones justas con variantes Transformer y E-Branchformer.

El preentrenamiento se realizó sobre 471 000 horas de habla finlandesa procedente de: el Archivo de Radio y Televisión de la Agencia Finlandesa de Arte y Cultura, KUVI (antiguo Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. A partir de 2,1 millones de horas de audio de radiodifusión en bruto se aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10). El entrenamiento se extendió durante 167 000 actualizaciones con una tasa de aprendizaje de 4e-4, procesando aproximadamente 2 minutos de audio por GPU en 512 GPUs. No se documenta el uso de RLHF ni DPO, ya que es un modelo puramente autosupervisado sin etapa de alineación.

## Capacidades

- Extracción de representaciones acústicas del habla en finlandés: genera embeddings contextuales por fotograma a partir de audio mono a 16 kHz.
- Base para ajuste fino en reconocimiento automático del habla (ASR): existe una versión ajustada publicada por el mismo autor.
- Capacidad de servir como backbone para otras tareas de habla: diarización, clasificación de emociones, detección de palabras clave, verificación de hablante, etc.
- No incluye cabecera de clasificación ni tokenizador, por lo que no genera texto directamente.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No es un modelo generativo ni de razonamiento multietapa.
- Capacidades multilingües: limitadas al finlandés.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Reconocimiento automático del habla en finlandés: ajustar el modelo con una cabecera CTC o un decodificador seq2seq sobre transcripciones para construir un sistema ASR de dominio amplio. Las 471K horas de preentrenamiento proporcionan representaciones robustas incluso con pocos datos etiquetados.
- Transcripción de archivos de radiodifusión: el modelo se preentrenó con audio de radio y televisión, por lo que es especialmente adecuado para transcribir material de archivo con ruido, música de fondo y variedades dialectales.
- Subtitulado automático de contenido audiovisual finlandés: integrar el modelo en un pipeline de ASR para generar subtítulos en emisiones de TV, entrevistas o parlamento.
- Análisis de discurso parlamentario: extraer embeddings para clasificar temas, detectar cambios de turno o analizar el habla de diputados usando el corpus del Parlamento finlandés con el que fue entrenado.
- Investigación en tecnología del habla para lenguas de bajos recursos: servir como punto de partida para experimentos de SSL monolingüe y comparar arquitecturas (Conformer vs. Transformer vs. E-Branchformer) con parámetros equiparables.
- Sistemas de verificación de hablante o diarización: usar los embeddings por fotograma como entrada a modelos de segmentación y agrupamiento de hablantes en reuniones o llamadas.
- Detección de emociones y prosodia en servicios de atención telefónica: ajustar el backbone para clasificar estados emocionales a partir del audio en centros de contacto en finlandés.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Large ajustados para ASR (Tabla III del artículo), con recuento de parámetros equiparable. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 24 capas (baseline previo, 158K horas) | 317.4M | 16.86 | 8.29 | 6.94 | 5.86 | 10.69 | 23.60 |
| Transformer, 24 capas | 317.4M | 16.78 | 8.41 | 6.77 | 6.20 | 10.42 | 21.02 |
| **Conformer, 24 capas (este modelo)** | 317.2M | 16.46 | 8.58 | **6.71** | 4.52 | 9.69 | **19.86** |
| Conformer, 36 capas | 317.1M | 16.36 | 8.16 | 6.81 | **4.28** | 9.43 | 21.02 |
| E-Branchformer, 24 capas | 317.1M | 16.30 | 8.22 | 6.84 | 4.33 | 9.59 | 20.01 |
| E-Branchformer, 36 capas | 317.4M | **16.11** | **8.15** | 6.88 | 5.24 | **9.30** | 20.09 |

El modelo Conformer de 24 capas obtiene el mejor WER en el conjunto KAVI (19,86 %) y en FP'20 (6,71 %), y mejora claramente al Transformer de 24 capas en CV (4,52 % frente a 6,20 %) y FLEURS (9,69 % frente a 10,42 %). El E-Branchformer de 36 capas lidera en LP, FP'16 y FLEURS, mientras que el Conformer de 36 capas logra el mejor resultado en CV.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en FP32 (317M parámetros × 4 bytes) más memoria para activaciones; en FP16/BF16 baja a ~0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; A100, H100 o RTX 4090 para ajuste fino a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para inferencia puntual.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código de modelado personalizado que reproduce el codificador fairseq); el checkpoint original `fairseq/checkpoint.pt` se carga con el fork de fairseq del autor. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de habla).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto / datos | Licencia | Disponibilidad |
|---|---|---|---|---|
| wav2vec2-large-conformer-24l-fi-471k (este) | 317M | 471K h de habla finlandesa | Apache 2.0 | Hugging Face |
| Transformer, 24 capas (mismo paper) | 317.4M | 471K h de habla finlandesa | Apache 2.0 | Hugging Face |
| E-Branchformer, 24 capas (mismo paper) | 317.1M | 471K h de habla finlandesa | Apache 2.0 | Hugging Face |
| wav2vec 2.0 Large estándar (multilingüe) | ~317M | Preentrenado en 53 idiomas (no finlandés específico) | MIT / Apache 2.0 según variante | Hugging Face |

La comparación directa más justa es con las otras variantes arquitectónicas del mismo artículo, que comparten datos y recuento de parámetros. Frente al wav2vec 2.0 Large multilingüe, este modelo está especializado en finlandés y preentrenado con un volumen de audio muy superior para ese idioma, lo que se traduce en mejores WER en los conjuntos finlandeses según la tabla del artículo.

## Limitaciones y advertencias

- Solo soporta finlandés; no está entrenado para otros idiomas.
- No incluye cabecera CTC ni tokenizador: no puede transcribir directamente sin ajuste fino previo.
- Requiere `trust_remote_code=True` para cargarse con transformers, lo que implica ejecutar código personalizado del autor; conviene revisar el código antes de usarlo en producción.
- Riesgo de sesgo hacia el dominio de radiodifusión: al preentrenarse con audio de radio y televisión, puede rendir peor en dominios muy distintos (conversación espontánea, audio telefónico, habla infantil).
- El filtrado por confianza de ASR (τ = −0,10) puede haber eliminado segmentos con acentos o dialectos poco representados en el sistema ASR usado para filtrar, introduciendo sesgo de selección.
- Riesgo de alucinación no aplica directamente (no es generativo), pero los embeddings pueden reflejar sesgos presentes en los datos de radiodifusión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el artículo y verificar los términos de los corpus originales (KUVI, VoxPopuli, Parlamento finlandés, Lahjoita puhetta) si se redistribuyen derivados.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia de alto rendimiento para habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-24l-fi-471k
- Versión ajustada para ASR: https://huggingface.co/GetmanY1/wav2vec2-large-conformer-24l-fi-471k-finetuned
- Artículo: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Hugging Face de Tamas Grosz: https://huggingface.co/Grosy
- Perfil de LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
