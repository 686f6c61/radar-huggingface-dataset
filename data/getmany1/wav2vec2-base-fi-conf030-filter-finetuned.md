# GetmanY1/wav2vec2-base-fi-conf030-filter-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-base-fi-conf030-filter-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto. Se trata de un checkpoint de wav2vec 2.0 Base (12 capas, 95M de parámetros) preentrenado sobre un archivo de audio de radiodifusión finlandesa y ajustado mediante CTC para transcripción.

El modelo forma parte de un ablation study sobre estrategias de filtrado de datos de preentrenamiento, descrito en el artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL" (arXiv:2610.13102). Concretamente, este checkpoint corresponde al filtrado por confianza ASR con umbral τ = −0.30, que retiene el 78% de las 689K horas de audio tras la deduplicación. El autor indica explícitamente que este checkpoint existe para comparación con otros del ablation y que, para uso general, deben preferirse los modelos principales del artículo.

La relevancia de este modelo radica en su valor metodológico: cuantifica el impacto del filtrado de datos por confianza en el rendimiento final de un sistema ASR monolingüe a gran escala, mostrando cómo umbrales más agresivos mejoran el WER a costa de descartar más datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer CNN + encoder, preentrenamiento auto-supervisado) |
| Parametros totales | 94.397.858 (aprox. 95M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio a 16 kHz; ventana dependiente de la implementación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un encoder convolucional de características seguido de un transformer de 12 capas con dimensión oculta 768 y dimensión de feed-forward 3072. El preentrenamiento es auto-supervisado (objetivo contrastivo con enmascaramiento), seguido de un ajuste fino supervisado con pérdida CTC sobre 4.6K horas de voz transcrita procedente del corpus del Parlamento finlandés y de Lahjoita puhetta. Durante el ajuste fino se congela el encoder convolucional de características y se realizan 16K actualizaciones.

Los datos de preentrenamiento provienen del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, anteriormente KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el material pasó por detección de actividad de voz (VAD) y deduplicación basada en transcripciones, tras lo cual se aplicó el filtrado por confianza ASR con umbral τ = −0.30, reteniendo 689K horas (78% del total deduplicado). El preentrenamiento se ejecutó durante 125K actualizaciones con learning rate 6e-4 sobre 512 GPU, procesando aproximadamente 3 minutos de audio por GPU.

## Capacidades

- Reconocimiento automático del habla (ASR) monolingüe para finés, con salida a nivel de carácter mediante CTC.
- Transcripción de audio a 16 kHz mono, con `do_normalize=False` en el preprocesado.
- Manejo de audio de dominio broadcast (radio y televisión), así como de corpus parlamentarios y de habla espontánea (Lahjoita puhetta).
- No soporta tool calling ni function calling (es un modelo puramente acústico-secuencial).
- No soporta razonamiento multi-paso, agentes ni modos de pensamiento.
- No dispone de capacidades de visión, audio generativo ni traducción.
- Capacidad multilingüe limitada exclusivamente al finés.

## Casos de uso

- Transcripción de archivos audiovisuales de radiodifusión finlandesa: el modelo fue preentrenado precisamente sobre este dominio (KUVI/KAVI), por lo que es adecuado para digitalizar y transcribir material de archivo de radio y televisión en finés.
- Subtitulado automático de contenido parlamentario: el ajuste fino incluye el corpus del Parlamento finlandés, lo que lo hace apropiado para generar actas y subtítulos de sesiones legislativas.
- Investigación en metodología de filtrado de datos: sirve como punto de comparación controlado frente a otros umbrales de confianza (τ = −0.25, −0.20, −0.15, −0.10) y frente al filtrado por identificación de idioma, para estudiar el impacto del filtrado en el WER.
- Análisis de habla espontánea: el corpus Lahjoita puhetta aporta diversidad de registros, útil para estudiar robustez en habla no leída.
- Evaluación comparativa de sistemas ASR en finés: puede usarse como baseline en benchmarks internos sobre Common Voice o FLEURS en finés.
- Reproducibilidad de experimentos académicos: al publicarse el checkpoint fairseq original y los configs en el repositorio de Aalto Speech, permite reproducir los resultados del artículo.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras el ajuste fino sobre el conjunto de 4.6K horas (Figura 1 del artículo). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificación de idioma | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| **Confianza, τ = −0.30 (este modelo)** | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, τ = −0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, τ = −0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, τ = −0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, τ = −0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~95M de parámetros, los pesos en fp32 ocupan aproximadamente 380 MB; en fp16, unos 190 MB. La VRAM total depende de la longitud del audio de entrada y del tamaño de batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia en fp32 con batches pequeños. Una RTX 3090 o RTX 4090 permite batches amplios y mayor throughput; A100/H100 no son necesarias para inferencia pero sí para entrenamiento a escala.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1060 6GB en adelante, RTX 20/30/40 series).
- Opciones de despliegue: transformers (`Wav2Vec2ForCTC` + `Wav2Vec2Processor`), fairseq (checkpoint original), y potencialmente ONNX Runtime o TorchScript para optimización. No se documenta soporte específico para vLLM, llama.cpp ni Ollama (no aplicables a modelos CTC de ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (CV fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (wav2vec2-base-fi conf τ=−0.30) | ~95M | no disponible | 12.92 | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi conf τ=−0.10 (mismo autor) | ~95M | no disponible | 11.70 | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi language-id filter (mismo autor) | ~95M | no disponible | 12.24 | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi sin filtrado (mismo autor) | ~95M | no disponible | 14.59 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos ASR en finés de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe finés; no soporta otros idiomas.
- Checkpoint de ablation: el autor recomienda usar los modelos principales del artículo para uso general, no este.
- Riesgo de alucinación en ASR: en audio con ruido, solapamiento de hablantes o acentos no representados, el modelo puede generar transcripciones incorrectas sin señal de confianza explícita.
- Sesgos de dominio: el preentrenamiento se centra en broadcast finlandés y corpus parlamentarios, lo que puede introducir sesgos hacia registros formales y variedades estándar del finés.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar las condiciones de los corpus subyacentes (KUVI, VoxPopuli, Lahjoita puhetta) si redistribuye derivados.
- Sin datos publicados sobre cuantización ni despliegue optimizado (ONNX, TensorRT); el rendimiento en producción debe validarse empíricamente.
- Requiere audio a 16 kHz mono con `do_normalize=False`; un preprocesado incorrecto degrada el WER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf030-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf030-filter
- Colección de modelos wav2vec2 en finés del autor: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Artículo (arXiv): https://arxiv.org/abs/2610.13102
- Repositorio de código y configs: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
