# GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para fines, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad de Aalto. Se trata de un modelo wav2vec 2.0 X-Large en el que el codificador transformer original se ha sustituido por un codificador E-Branchformer de 48 capas, preentrenado de forma autosupervisada con 471.000 horas de audio en finlandés y posteriormente ajustado con CTC sobre 4.600 horas de habla transcrita.

El modelo forma parte de una familia de modelos publicados junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que investiga el efecto del filtrado por confianza del ASR y la elección de arquitectura a gran escala. Con 964 millones de parámetros, es una de las primeras propuestas de modelos fundacionales de habla específicos para una única lengua con este volumen de datos, lo que resulta relevante para lenguas con pocos recursos como el finlandés.

La relevancia práctica del modelo reside en su buen comportamiento en habla real de radiodifusión (WER del 19,96 % en el conjunto KAVI), un dominio históricamente difícil, y en su licencia Apache 2.0, que permite uso comercial. No obstante, requiere cargar código personalizado (`trust_remote_code=True`) para reproducir el codificador de fairseq, lo que añade una dependencia técnica a tener en cuenta en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con codificador E-Branchformer (48 capas, dim. 1024, FFN 2048) |
| Parametros totales | 964.247.714 (aprox. 966M segun model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; no se especifica límite explícito) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint original fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma wav2vec 2.0: un codificador convolucional de características (CNN) que convierte audio mono a 16 kHz en representaciones latentes, seguido de un codificador contextual de 48 capas E-Branchformer con dimensión de modelo 1024 y dimensión feed-forward 2048. El E-Branchformer combina atención global con ramas convolucionales locales, lo que mejora la captura de dependencias locales en la señal de audio frente al transformer estándar. El preentrenamiento autosupervisado se realizó durante 400.000 actualizaciones con una tasa de aprendizaje de 1e-4, procesando aproximadamente un minuto de audio por GPU en 512 GPUs.

Los datos de preentrenamiento suman 471.000 horas de habla finlandesa procedente del Archivo de Radio y Televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Las 2,1 millones de horas de audio bruto de radiodifusión pasaron por detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza del ASR con umbral τ = −0,10. El ajuste fino se hizo con CTC sobre 4.600 horas transcritas (Parlamento finlandés y Lahjoita puhetta) durante 45.000 actualizaciones en 128 GPUs, con el codificador CNN congelado. La innovación principal es la sustitución del codificador por E-Branchformer y el análisis sistemático del filtrado por confianza a escala masiva.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés con salida a nivel de carácter mediante CTC.
- Procesamiento de audio mono a 16 kHz con normalización de entrada (`do_normalize=True`).
- Transcripción de habla espontánea y de radiodifusión (dominio KAVI), incluyendo conversaciones multipartícipes.
- Buen rendimiento en habla parlamentaria y en corpus de donación de voz (Lahjoita puhetta).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-secuencial.
- No dispone de capacidades multimodales más allá del audio (sin visión, sin texto generativo).
- Capacidad monolingüe: únicamente finlandés.

## Casos de uso

- Transcripción de archivos audiovisuales de radiodifusión: el modelo está entrenado específicamente con audio de archivo finlandés (KUVI/KAVI) y obtiene WER del 19,96 % en ese dominio, por lo que es adecuado para digitalizar y buscar contenido en archivos históricos de radio y televisión.
- Subtitulado automático de programas de televisión en finlandés: su buen rendimiento en habla espontánea (WER 16,74 % en Lahjoita puhetta) permite generar subtítulos con revisión humana posterior en emisiones de entretenimiento y debate.
- Actas y transcripción parlamentaria: el ajuste fino incluye el corpus del Parlamento finlandés y logra WER del 7,63 % en FP'16, lo que lo hace idóneo para transcribir sesiones parlamentarias y generar actas indexables.
- Investigación lingüística y corpus orales: sirve como herramienta de anotación automática de grandes corpus de habla finlandesa para estudios fonéticos, sociolingüísticos o de variación dialectal.
- Sistemas de accesibilidad para personas con discapacidad auditiva: puede alimentar servicios de transcripción en directo de contenido en finlandés, con la ventaja de una licencia Apache 2.0 que permite integración comercial.
- Preentrenamiento y ajuste para tareas derivadas: al ser un modelo fundacional de habla, puede servir como inicialización para clasificación de emociones, diarización o reconocimiento de habla con vocabulario específico en finlandés.
- Búsqueda por voz en archivos multimedia: combinado con un indexador de texto, permite búsquedas semánticas sobre grabaciones de audio finlandesas de gran duración.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos X-Large ajustados (Tabla III del artículo). LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Params | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 48 capas (baseline previo, 158K h) | 965,5M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| Transformer 48 capas | 965,5M | **16,27** | 7,83 | **6,26** | 3,85 | 9,37 | **19,54** |
| Conformer 48 capas | 964,7M | 17,13 | 7,78 | 6,45 | **3,68** | **9,08** | 20,75 |
| **E-Branchformer 48 capas (este modelo)** | 965,6M | 16,74 | **7,63** | 6,38 | 4,45 | 9,13 | 19,96 |

El modelo E-Branchformer obtiene el mejor resultado en FP'16 (7,63 %) y el segundo mejor en KAVI (19,96 %), mientras que queda por detrás del transformer estándar en CV y FLEURS y del Conformer en CV y FLEURS. En conjunto, el rendimiento es competitivo pero no dominante en todas las categorías.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos (966M parámetros × 4 bytes), más activaciones y buffers de audio; en la práctica, entre 5 y 8 GB según longitud de audio y batch.
- VRAM estimada en fp16/bf16: unos 2 GB para pesos; entre 3 y 5 GB con activaciones.
- GPU recomendadas: A100 (40/80 GB) o H100 para procesamiento por lotes a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia individual; RTX 4080 (16 GB) también suficiente para audio corto.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y GPUs con al menos 8 GB para audio de duración moderada.
- Opciones de despliegue: transformers con `AutoModelForCTC` y `trust_remote_code=True` (requerido por el código personalizado); el checkpoint fairseq original puede cargarse con el fork del autor. No se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a ASR CTC).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto/entrada | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E-Branchformer 48 capas (este modelo) | 965,6M | audio 16 kHz | 19,96 % | Apache 2.0 | Hugging Face |
| Transformer 48 capas (misma familia) | 965,5M | audio 16 kHz | 19,54 % | Apache 2.0 (presumible) | Hugging Face (familia del artículo) |
| Conformer 48 capas (misma familia) | 964,7M | audio 16 kHz | 20,75 % | Apache 2.0 (presumible) | Hugging Face (familia del artículo) |
| Transformer 48 capas baseline previo (158K h) | 965,5M | audio 16 kHz | 22,42 % | no disponible | no disponible |

La comparación se limita a los modelos de la misma familia publicados en el artículo; no se dispone de datos de comparación con otros modelos ASR finlandeses externos en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe finlandés; su uso con otras lenguas producirá resultados incorrectos.
- Requiere `trust_remote_code=True` para cargar el codificador personalizado, lo que implica ejecutar código del autor y auditar su procedencia antes de usarlo en producción.
- Dependencia de la versión de transformers y del código personalizado: cambios en la librería pueden romper la carga del modelo.
- Riesgo de alucinación en ASR: en audio con ruido, solapamiento de hablantes o acentos no representados puede generar transcripciones plausibles pero incorrectas; se recomienda validación humana en dominios críticos.
- Sesgos potenciales derivados del corpus de entrenamiento (radiodifusión finlandesa, parlamento y donaciones de voz), que pueden infrarrepresentar variedades dialectales, habla infantil o hablantes con trastornos del habla.
- El WER en habla de radiodifusión real (19,96 % en KAVI) sigue siendo elevado para aplicaciones que requieran transcripción literal exacta.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI/KAVI, VoxPopuli, Parlamento finlandés, Lahjoita puhetta) por si imponen restricciones adicionales sobre los datos derivados.
- No se documentan cuantizaciones oficiales ni soporte en runtimes de inferencia optimizados, lo que puede limitar el despliegue en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k-finetuned
- Modelo base (preentrenado): https://huggingface.co/GetmanY1/wav2vec2-xlarge-ebranch-48l-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Yaroslav Getman en Hugging Face: https://huggingface.co/GetmanY1
- Perfil de Yaroslav Getman en LinkedIn: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Tamás Grósz en Hugging Face: https://huggingface.co/Grosy
- Perfil de Tamás Grósz en LinkedIn: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
