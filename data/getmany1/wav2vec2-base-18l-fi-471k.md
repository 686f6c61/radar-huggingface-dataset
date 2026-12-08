# GetmanY1/wav2vec2-base-18l-fi-471k

## Resumen

wav2vec2-base-18l-fi-471k es un modelo de representación del habla (speech SSL) basado en wav2vec 2.0 con un encoder Transformer de 18 capas, preentrenado sobre 471.000 horas de audio en finés. Lo desarrolla un equipo del grupo de investigación en tecnología del habla de la Universidad Aalto (Yaroslav Getman, Tamás Grósz, Tommi Lehtonen y Mikko Kurimo) y se publica junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". No es un modelo de reconocimiento automático del habla (ASR) listo para usar: es un extractor de representaciones autocontenido que debe afinarse con datos transcritos para tareas concretas.

El modelo resuelve el problema de disponer de una base acústica monolingüe de alta calidad para finés, un idioma con recursos limitados en comparación con el inglés. Parte de 2,1 millones de horas de audio de radiodifusión en bruto, filtradas mediante detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (τ = −0,10), hasta llegar a las 471.000 horas efectivas de preentrenamiento. Con 95 millones de parámetros, mantiene el mismo presupuesto que los modelos base habituales de wav2vec 2.0, pero sustituye las 12 capas por 18 con dimensión de modelo 768 y dimensión feed-forward 1536.

Su relevancia actual radica en que demuestra que, a igualdad de parámetros, aumentar la profundidad del encoder Transformer mejora de forma consistente el WER en todos los conjuntos de evaluación frente a la línea base de 12 capas, y se acerca a arquitecturas más modernas como Conformer o E-Branchformer. Es un punto de partida útil para quien necesite ASR en finés con recursos computacionales moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Transformer (18 capas) |
| Parametros totales | 95.076.864 (95,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; ventana de atención no especificada en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `fairseq/checkpoint.pt` original |
| Dimension del modelo | 768 |
| Dimension feed-forward | 1536 |
| Entrada | audio mono a 16 kHz, `do_normalize=False` |
| Cabecera CTC / tokenizer | no incluye |
| Tamano del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0: un extractor de características convolucional que convierte la forma de onda de 16 kHz en una secuencia latente, seguido de un encoder Transformer de 18 capas con dimensión 768 y feed-forward de 1536. El preentrenamiento es autocontenido (self-supervised), sin transcripciones, con enmascaramiento de la representación latente y una pérdida contrastiva. Se realizaron 125.000 actualizaciones con tasa de aprendizaje 6e-4, procesando aproximadamente 3 minutos de audio por GPU en un clúster de 512 GPUs.

Los datos de preentrenamiento proceden del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de depuración sobre las 2,1 millones de horas originales incluye detección de actividad de voz, deduplicación guiada por transcripciones y filtrado por confianza de ASR con umbral τ = −0,10. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones como decodificación especulativa o atención lineal; el cambio arquitectónico destacable es precisamente la profundización del encoder de 12 a 18 capas manteniendo el recuento de parámetros.

## Capacidades

- Extracción de representaciones acústicas autocontenidas del habla en finés a partir de audio mono a 16 kHz.
- Base para fine-tuning supervisado de ASR (requiere añadir cabecera CTC o un decodificador y datos transcritos).
- Base para otras tareas de habla: clasificación de utterances, detección de emociones, identificación de hablante o keyword spotting, previo ajuste.
- No incluye tokenizer ni cabecera CTC, por lo que no genera texto de forma directa.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: limitadas al finés; no se documenta transferencia a otros idiomas.
- Capacidades especiales (thinking mode, visión, audio generativo): no disponible.

## Casos de uso

- Reconocimiento automático del habla en finés: se parte de este checkpoint y se afina con datos transcritos (por ejemplo, Common Voice, Lahjoita puhetta o el corpus del Parlamento) para obtener un sistema ASR con WER competitivo en un presupuesto de 95 M de parámetros.
- Transcripción de archivos de radiodifusión finlandeses: el preentrenamiento sobre KUVI y audio de radio y televisión lo hace especialmente adecuado para dominios de emisión real, donde otros modelos entrenados en lectura de laboratorio degradan.
- Subtitulado automático de contenido audiovisual en finés: su robustez en habla espontánea (WER de 23,91 en KAVI) permite integrarlo en pipelines de generación de subtítulos con revisión humana.
- Análisis de sesiones parlamentarias: el corpus del Parlamento finlandés forma parte del entrenamiento, lo que facilita la transcripción y el análisis de debates públicos con vocabulario institucional.
- Investigación en tecnologías del habla para lenguas de bajos recursos: sirve como línea base reproducible para comparar técnicas de filtrado de datos o variantes arquitectónicas en finés.
- Extracción de embeddings para búsqueda y clasificación de audio: las representaciones del encoder pueden alimentar sistemas de búsqueda semántica de audio, clustering de hablantes o detección de eventos, sin necesidad de transcripción.
- Preentrenamiento de partida para modelos de habla con ajuste ligero (low-resource ASR): con pocas horas transcritas se pueden obtener resultados razonables, útil en proyectos con presupuesto limitado.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos Base afinados para ASR, según la Tabla III del artículo. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer 12 capas (línea base previa, 158K h) | 95,0 M | 22,27 | 10,92 | 8,42 | 10,61 | 13,27 | 27,45 |
| Transformer 12 capas | 95,0 M | 22,28 | 10,72 | 8,70 | 9,74 | 13,02 | 24,85 |
| **Transformer 18 capas (este modelo)** | 95,1 M | 21,33 | 10,64 | 8,66 | 8,99 | 12,71 | 23,91 |
| Conformer 12 capas | 96,7 M | 18,89 | 10,08 | 8,07 | 6,46 | 11,20 | 23,71 |
| Conformer 17 capas | 96,5 M | **18,50** | 9,83 | 7,94 | **5,69** | **10,56** | 22,71 |
| E-Branchformer 12 capas | 98,4 M | 19,14 | 10,10 | **7,80** | 6,91 | 11,53 | 22,89 |
| E-Branchformer 17 capas | 96,6 M | 18,80 | **9,54** | 7,85 | 6,19 | 11,09 | **22,44** |

El modelo de 18 capas mejora a la línea base de 12 capas en todos los conjuntos evaluados, con la mayor ganancia en KAVI (27,45 → 23,91) y CV (10,61 → 8,99). Queda por detrás de Conformer y E-Branchformer en la mayoría de conjuntos, especialmente en CV y FLEURS, pero se mantiene competitivo en FP'16 y KAVI.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 0,4 GB para los pesos (95 M de parámetros); en FP16, unos 0,2 GB. El cuello de botella real es la longitud del audio procesado y el tamaño de lote, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en tiempo real; para fine-tuning se recomienda A100, H100 o RTX 4090 con lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; también en CPU para audios cortos.
- Opciones de despliegue: transformers (PyTorch), fairseq (checkpoint original), ONNX Runtime; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER CV | WER KAVI | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| wav2vec2-base-18l-fi-471k (este) | 95,1 M | audio 16 kHz | 8,99 | 23,91 | Apache 2.0 | Hugging Face |
| Transformer 12 capas (línea base, 158K h) | 95,0 M | audio 16 kHz | 10,61 | 27,45 | no disponible en la información | Hugging Face |
| Conformer 17 capas | 96,5 M | audio 16 kHz | 5,69 | 22,71 | no disponible en la información | Hugging Face |
| E-Branchformer 17 capas | 96,6 M | audio 16 kHz | 6,19 | 22,44 | no disponible en la información | Hugging Face |

Los tres modelos comparables forman parte del mismo artículo y del mismo pipeline de datos; la comparativa se limita a ellos porque no se dispone de datos de otros modelos finlandeses en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo ASR listo para producción: no incluye tokenizer ni cabecera CTC; requiere fine-tuning supervisado con datos transcritos.
- El modelo solo cubre finés; su uso en otros idiomas no está documentado y probablemente degrade de forma severa.
- Riesgo de sesgo hacia el dominio de radiodifusión (KUVI, radio y televisión públicas) y hacia el registro del Parlamento finlandés; el habla con acentos marcados, ruido o dialectos poco representados puede dar peores resultados.
- Riesgo de alucinación en la salida solo si se añade un decodificador de lenguaje; el encoder en sí no genera texto, pero el sistema completo puede producir transcripciones incorrectas en segmentos ruidosos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI, VoxPopuli, Lahjoita puhetta) si se redistribuyen derivados.
- No se documentan cuantizaciones oficiales ni resultados en GPU de consumo; las estimaciones de VRAM son cálculos a partir del número de parámetros, no medidas publicadas.
- La ventana de contexto de audio no se especifica en la información disponible; audios muy largos requerirán segmentación.
- El checkpoint fairseq incluido puede requerir versiones concretas de fairseq para cargarse correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-18l-fi-471k
- Versión afinada para ASR en finés: https://huggingface.co/GetmanY1/wav2vec2-base-18l-fi-471k-finetuned
- Artículo: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Perfil del autor principal: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- Perfil de Tamás Grósz: https://huggingface.co/Grosy
- LinkedIn de Tamás Grósz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
