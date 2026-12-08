# GetmanY1/wav2vec2-base-conformer-17l-fi-471k

## Resumen

wav2vec2-base-conformer-17l-fi-471k es un modelo de representación de voz (feature extraction) auto-supervisado para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnologías del habla de la Universidad Aalto (equipo de Mikko Kurimo). Se trata de una variante de wav2vec 2.0 Base en la que el codificador Transformer original se ha sustituido por un codificador Conformer de 17 capas, y que se ha preentrenado sobre 471.000 horas de audio de habla finlandesa. Forma parte de la familia de modelos publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL".

El modelo resuelve el problema de obtener representaciones acústicas de alta calidad para finlandés, un idioma con relativamente pocos recursos en comparación con el inglés, a partir de audio de radiodifusión en bruto. No es un modelo de reconocimiento automático del habla (ASR) listo para usar: no incluye tokenizador ni cabeza CTC, sino que sirve como base para hacer fine-tuning sobre transcripciones. Su relevancia actual reside en que demuestra que arquitecturas híbridas como Conformer superan a los Transformers puros en tareas de habla auto-supervisada a escala de cientos de miles de horas, y en que libera pesos y código bajo licencia Apache 2.0.

Con 96,2 millones de parámetros (según safetensors), dimensión de modelo 512 y dimensión feed-forward 1536, es un modelo compacto que puede ejecutarse en hardware modesto. La longitud de contexto no está especificada en términos de tokens en la información disponible, ya que se trata de un modelo de audio que opera sobre ventanas de muestras a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador Conformer (17 capas) |
| Parametros totales | 96.205.952 (96,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio a 16 kHz; opera sobre ventanas de muestras) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; incluye tambien checkpoint original fairseq (`fairseq/checkpoint.pt`) |
| Dimension del modelo | 512 |
| Dimension feed-forward | 1536 |
| Entrada | audio mono a 16 kHz, `do_normalize=False` |
| Libreria | transformers (con `trust_remote_code=True`) |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de preentrenamiento auto-supervisado de wav2vec 2.0, pero sustituye el codificador Transformer estándar por un Conformer de 17 capas, que combina bloques de autoatención con convoluciones para capturar dependencias locales y globales en la señal de audio. La dimensión del modelo es 512 y la dimensión feed-forward es 1536, lo que da un total de aproximadamente 97 millones de parámetros (96,2 M según los pesos publicados). El modelo usa código de modelado personalizado para reproducir el codificador de fairseq, por lo que requiere cargarse con `trust_remote_code=True`.

El preentrenamiento se realizó sobre 471.000 horas de habla finlandesa procedente del Archivo de Radio y Televisión de la Agencia Finlandesa de Arte y Cultura, KUVI (antes Instituto Audiovisual Nacional, KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Las 2,1 millones de horas de audio de radiodifusión en bruto pasaron por detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10). El entrenamiento consistió en 125.000 actualizaciones con una tasa de aprendizaje de 6e-4, procesando unos 3 minutos de audio por GPU en 512 GPUs. No se documenta en la información disponible el uso de RLHF ni DPO, algo esperable en un modelo de representación auto-supervisado.

## Capacidades

- Extracción de características acústicas (feature extraction) a partir de audio de habla finlandesa a 16 kHz.
- Base para fine-tuning en tareas de reconocimiento automático del habla (ASR) en finlandés, tal como demuestra la versión fine-tuned publicada por el mismo autor.
- Representaciones contextualizadas útiles para otras tareas de habla: diarización, detección de actividad de voz, clasificación de emociones o identificación de hablante, previo fine-tuning.
- Modelo monolingüe: no soporta otros idiomas distintos del finlandés.
- No incluye tokenizador ni cabeza CTC; no genera texto directamente.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de representación, no un modelo generativo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión ni audio generativo.
- Capacidad multilingüe: no disponible (solo finlandés).

## Casos de uso

- Reconocimiento automático del habla en finlandés: hacer fine-tuning sobre transcripciones para construir un sistema ASR, tal como se documenta en la versión fine-tuned del mismo autor; es adecuado por su preentrenamiento sobre 471K horas de habla finlandesa real.
- Transcripción de archivos de radiodifusión: el modelo se preentrenó precisamente con audio de radio y televisión, por lo que sus representaciones están adaptadas al dominio de broadcast (ruido, solapamientos, distintos registros).
- Subtitulado automático de contenido audiovisual en finlandés: fine-tuning para ASR y posterior alineación con marcas de tiempo para generar subtítulos.
- Análisis de corpus parlamentarios: el modelo se entrenó con el corpus del Parlamento finlandés, lo que lo hace idóneo para tareas de análisis de discurso político, segmentación y clasificación de intervenciones.
- Investigación en tecnologías del habla para lenguas de bajos recursos: sirve como punto de partida para experimentos de comparación de arquitecturas (Conformer frente a Transformer o E-Branchformer) en preentrenamiento auto-supervisado.
- Extracción de embeddings para búsqueda por voz o recuperación de audio: las representaciones del codificador pueden indexarse para tareas de similitud acústica y recuperación.
- Detección de actividad de voz y segmentación de hablantes: fine-tuning ligero sobre las representaciones para preprocesar pipelines de ASR.

## Benchmarks y rendimiento

Los resultados publicados corresponden al modelo fine-tuned para ASR (no al modelo base de representación), medidos como WER (%) en varios conjuntos de test. Se comparan arquitecturas con número de parámetros similar. LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 12 capas (baseline previo, 158K horas) | 95,0 M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer, 12 capas | 95,0 M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| Transformer, 18 capas | 95,1 M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer, 12 capas | 96,7 M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| **Conformer, 17 capas (este modelo)** | 96,5 M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer, 12 capas | 98,4 M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer, 17 capas | 96,6 M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

El modelo Conformer de 17 capas obtiene el mejor WER en LP (18,50), CV (5,69) y FLEURS (10,56) entre los modelos comparados, y queda muy cerca del mejor en FP'20 (7,94 frente a 7,80) y KAVI (22,71 frente a 22,44). Los datos provienen de la Tabla III del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 96,2 M de parámetros; en fp32 ocupa aproximadamente 0,4 GB y en fp16 unos 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100). Para procesar lotes grandes de audio conviene una GPU con más memoria (A100 40/80 GB o H100) para maximizar el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1060 en adelante), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers con `trust_remote_code=True` (opción documentada); fairseq con el fork del autor para cargar el checkpoint original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no están orientadas a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento procesó unos 3 minutos de audio por GPU en 512 GPUs, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (WER medio en benchmarks del paper) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 17 capas (este modelo) | 96,5 M | audio 16 kHz | Mejor en LP, CV y FLEURS; competitivo en el resto | Apache 2.0 | Hugging Face |
| Transformer 18 capas | 95,1 M | audio 16 kHz | Peor que Conformer en todos los conjuntos | Apache 2.0 (misma familia) | Hugging Face |
| E-Branchformer 17 capas | 96,6 M | audio 16 kHz | Mejor en FP'16 y KAVI; ligeramente peor en LP, CV y FLEURS | Apache 2.0 (misma familia) | Hugging Face |
| wav2vec 2.0 Base original (inglés) | ~95 M | audio 16 kHz | No comparable directamente (otro idioma y dataset) | MIT / Apache 2.0 según versión | Hugging Face |

La comparación se limita a la familia de modelos del mismo artículo, ya que no se dispone de datos de benchmarks frente a otros modelos de habla finlandeses en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo finlandés; su uso con otros idiomas producirá representaciones de baja calidad.
- No es un modelo ASR listo para usar: carece de tokenizador y cabeza CTC; requiere fine-tuning sobre transcripciones para generar texto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las representaciones pueden amplificar sesgos presentes en el corpus de radiodifusión (registros formales, voces concretas, dominios específicos).
- Sesgos de dominio: el preentrenamiento se basa en audio de radiodifusión, el Parlamento y corpus específicos; puede rendir peor en habla espontánea, dialectos o audio de baja calidad no representados.
- Dependencia de código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene revisarlo antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus de origen si redistribuye derivados.
- Filtrado por confianza de ASR (τ = −0,10): el proceso de curación puede haber eliminado segmentos difíciles, lo que podría inflar el rendimiento en dominios similares al de entrenamiento.
- No se documentan cuantizaciones ni optimizaciones de inferencia; el rendimiento en producción dependerá de la implementación elegida.
- Fecha de creación del repositorio (2026) y número de descargas muy bajo (47): modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-17l-fi-471k
- Versión fine-tuned para ASR: https://huggingface.co/GetmanY1/wav2vec2-base-conformer-17l-fi-471k-finetuned
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
- Perfil de LinkedIn del autor: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Hugging Face de Tamas Grosz: https://huggingface.co/Grosy
- Perfil de LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
