# GetmanY1/wav2vec2-base-fi-conf030-filter

## Resumen

wav2vec2-base-fi-conf030-filter es un modelo base de representación del habla (speech SSL) entrenado con wav2vec 2.0 Base sobre audio en finlandés. Lo desarrolla Yaroslav Getman y colaboradores del grupo de investigación en voz de la Universidad de Aalto (Aalto Speech), en el marco de un estudio sobre filtrado de datos a gran escala para modelos fundacionales monolingües. El modelo no es un sistema ASR listo para usar: es un extractor de representaciones auto-supervisado que debe afinarse sobre habla transcrita para tareas de reconocimiento.

Su relevancia es metodológica: es uno de los checkpoints de la ablación de filtrado por confianza ASR que aparece en la Figura 1 del artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL". Concretamente, corresponde al umbral τ = −0.30, que retiene el 78 % de los datos tras deduplicación (689K horas). La model card recomienda usar los modelos principales del paper para uso general y reserva este checkpoint para comparaciones dentro de la ablación.

La arquitectura es un transformer convolucional de 12 capas (768 de dimensión de modelo, 3072 de feed-forward) con 95M de parámetros, entrenado con 125K actualizaciones sobre 512 GPU. El contexto de audio útil viene determinado por la ventana de atención del codificador (unas decenas de segundos en la práctica), no por un límite de tokens de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (CNN feature encoder + transformer de 12 capas, 768/3072) |
| Parametros totales | 95.044.608 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de atención del codificador; audio de 16 kHz) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y fairseq `checkpoint.pt` |

## Arquitectura y entrenamiento

wav2vec 2.0 Base combina un codificador convolucional de características con un transformer de 12 capas que aplica enmascaramiento contrastivo sobre representaciones latentes cuantizadas. El entrenamiento es auto-supervisado, sin transcripciones: se enmascaran tramos del audio y el modelo aprende a distinguir la representación correcta de distractores. El checkpoint se entrenó con 125K actualizaciones, learning rate 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPU.

Los datos de preentrenamiento provienen del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el material pasó por detección de actividad de voz (VAD) y deduplicación basada en transcripciones antes del filtrado. En este checkpoint se aplicó filtrado por confianza ASR con umbral τ = −0.30, reteniendo 689K horas (78 % de los datos deduplicados). La entrada es audio mono a 16 kHz con `do_normalize=False`. El modelo no incluye tokenizador ni cabeza CTC; para ASR hay que añadir una cabeza y afinar sobre habla transcrita.

## Capacidades

- Extracción de representaciones auto-supervisadas del habla en finlandés, pensadas para fine-tuning posterior.
- Base para reconocimiento automático del habla (ASR) tras añadir cabeza CTC o un decodificador y afinar sobre datos transcritos.
- Base para tareas de habla derivadas: identificación de idioma, verificación de hablante, clasificación de emociones o detección de palabras clave, mediante fine-tuning.
- No soporta tool calling ni function calling: no es un modelo de lenguaje, no genera texto.
- No soporta razonamiento multi-paso ni agentes.
- Capacidad multilingüe limitada al finlandés; no se documenta transferencia a otras lenguas.
- No incluye modo thinking, visión ni audio generativo.

## Casos de uso

- Investigación en filtrado de datos para SSL: este checkpoint sirve como punto de comparación dentro de la ablación de confianza ASR; se usa para reproducir la Figura 1 del paper y medir el efecto del umbral τ sobre el WER downstream.
- Desarrollo de ASR en finlandés: se añade una cabeza CTC o un decodificador y se afina sobre un corpus transcrito (por ejemplo, Common Voice fi o FLEURS fi) para obtener un sistema de transcripción.
- Transcripción de archivos de broadcast: el modelo se preentrenó sobre radio y televisión finlandesa, por lo que las representaciones se ajustan bien a ese dominio acústico tras fine-tuning.
- Verificación de hablante y diarización: las representaciones latentes sirven como features para clasificadores de hablante en pipelines de análisis de reuniones o llamadas.
- Detección de palabras clave y wake words en finlandés: fine-tuning ligero sobre el extractor para activación por voz en dispositivos empotrados, dado el tamaño de 95M de parámetros.
- Análisis de accesibilidad: transcripción de contenido audiovisual finlandés para subtitulado automático, aprovechando el preentrenamiento sobre material de archivo nacional.
- Baseline académico: comparación controlada frente a los modelos principales de la colección wav2vec2-fi-471k para estudiar el impacto del filtrado por confianza en el rendimiento final.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras fine-tuning sobre el conjunto transcrito de 4.6K horas (Figura 1 del paper). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación) | 100 % | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificación de idioma | 73 % | 20.49 | 15.49 | 12.24 | 12.45 |
| **Confianza, τ = −0.30 (este modelo)** | 78 % | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, τ = −0.25 | 76 % | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, τ = −0.20 | 72 % | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, τ = −0.15 | 66 % | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, τ = −0.10 | 53 % | 19.92 | 14.34 | 11.70 | 11.67 |

Este checkpoint concreto (τ = −0.30) queda por detrás de los umbrales más estrictos en FP, CV y FLEURS, y solo supera al modelo sin filtrar en LP. Los mejores resultados de la ablación se obtienen con τ = −0.10, que retiene el 53 % de los datos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,4 GB en fp32 para los 95M de parámetros; en fp16, alrededor de 0,2 GB. El consumo real lo domina el procesamiento de audio, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia; para fine-tuning se recomienda una GPU de 16 GB o más (RTX 4090, A100, H100) según el tamaño de lote y la longitud de audio.
- Cabe en GPU de consumo: sí, en GTX 1660, RTX 3060, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), fairseq para el checkpoint original, ONNX Runtime y TorchScript; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de texto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GetmanY1/wav2vec2-base-fi-conf030-filter | 95M | no disponible | fi | Apache 2.0 | Checkpoint de ablación, τ = −0.30 |
| Modelos principales de la colección GetmanY1/wav2vec2-fi-471k | 95M (wav2vec 2.0 Base) | no disponible | fi | Apache 2.0 | Recomendados por el autor para uso general |
| wav2vec 2.0 Base original (Facebook/Meta) | 95M | no disponible | multilingüe (entrenado en inglés mayoritariamente) | MIT / Apache 2.0 según checkpoint | Referencia de la arquitectura; sin preentrenamiento específico en finlandés |
| XLS-R (Meta) | 300M–2B | no disponible | 128 idiomas | MIT | Alternativa multilingüe de mayor tamaño, útil si se necesita cobertura fuera del finlandés |

## Limitaciones y advertencias

- No es un modelo ASR listo para producción: carece de tokenizador y de cabeza CTC; requiere fine-tuning sobre habla transcrita.
- La model card desaconseja su uso general y recomienda los modelos principales del paper; este checkpoint existe para comparaciones de ablación.
- Rendimiento inferior a los umbrales más estrictos de filtrado (τ = −0.10) en FP, CV y FLEURS, según los datos del propio paper.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre archivos de broadcast finlandeses, puede reflejar la distribución demográfica y dialectal de ese material.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero un ASR afinado sobre este modelo puede producir transcripciones incorrectas en dominios acústicos alejados del broadcast.
- Limitación de idioma: solo finlandés; no se documenta rendimiento en otras lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus de origen (KUVI, VoxPopuli, Parlamento finlandés, Lahjoita puhetta) para usos derivados.
- Caveat de producción: la entrada debe ser audio mono a 16 kHz con `do_normalize=False`; un preprocesado distinto degrada las representaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf030-filter
- Colección de modelos principales: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Paper: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
