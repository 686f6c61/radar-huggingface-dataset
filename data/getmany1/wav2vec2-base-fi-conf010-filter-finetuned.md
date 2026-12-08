# GetmanY1/wav2vec2-base-fi-conf010-filter-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-base-fi-conf010-filter-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto (proyecto aalto-speech). Se trata de un wav2vec 2.0 Base de 12 capas y 95 millones de parámetros, preentrenado sobre 471.000 horas de audio de archivo de radio y televisión finlandesa y ajustado posteriormente con CTC sobre 4.600 horas de habla transcrita.

El checkpoint concreto es uno de los modelos de la ablación de filtrado de datos del artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", correspondiente al filtro por confianza ASR con umbral τ = −0.10, que retiene el 53% del material deduplicado y obtiene los mejores resultados de la ablación. No es el modelo principal recomendado por los autores para uso general, sino una variante de comparación.

Su relevancia radica en que documenta empíricamente cómo el filtrado por confianza del corpus de preentrenamiento mejora el WER en cuatro conjuntos de validación distintos (LP, FP, Common Voice y FLEURS) frente al modelo sin filtrar, en un idioma con recursos limitados como el finlandés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer convolucional + encoder transformer, preentrenamiento auto-supervisado) |
| Parametros totales | 94.397.858 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint fairseq original) |
| Idiomas soportados | finlandés (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

La arquitectura es wav2vec 2.0 Base: 12 capas transformer con dimensión de modelo 768 y dimensión de feed-forward 3072, sobre un encoder convolucional de características que procesa audio mono a 16 kHz. El preentrenamiento se realizó durante 125.000 actualizaciones con tasa de aprendizaje 6e-4 sobre 512 GPU, consumiendo aproximadamente 3 minutos de audio por GPU. Los datos de preentrenamiento provienen del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. Todo el material pasó por detección de actividad de voz y deduplicación basada en transcripciones antes del filtrado por confianza ASR con umbral τ = −0.10, que retuvo 471.000 horas (53% del total deduplicado).

El ajuste fino se hizo con pérdida CTC sobre 4.600 horas de habla transcrita (Parlamento finlandés y Lahjoita puhetta) durante 16.000 actualizaciones, con el encoder convolucional de características congelado. La entrada debe normalizarse manualmente (`do_normalize=False`). El repositorio incluye además el checkpoint fairseq original con el diccionario de caracteres en `fairseq/dict.ltr.txt`, lo que permite reproducir el entrenamiento fuera del ecosistema transformers.

## Capacidades

- Reconocimiento automático del habla en finlandés a partir de audio mono a 16 kHz.
- Decodificación CTC greedy (argmax sobre logits) con el procesador `Wav2Vec2Processor`.
- Transcripción de habla espontánea y de dominio parlamentario, gracias al ajuste fino sobre esos corpus.
- Manejo de audio de difusión (radio y televisión) por el dominio del preentrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acústico-a-texto.
- No tiene capacidades multimodales más allá del audio de entrada ni generación de texto libre.
- Capacidad monolingüe: únicamente finlandés.

## Casos de uso

- Transcripción de archivos audiovisuales: el modelo puede procesar grabaciones de radio y televisión finlandesas, su dominio de preentrenamiento, para generar subtítulos o índices de búsqueda con WER en torno al 12-14% en los conjuntos de validación del artículo.
- Subtitulado automático de contenido parlamentario: el ajuste fino sobre el corpus del Parlamento finlandés lo hace adecuado para transcribir sesiones y debates con un WER de validación del 14,34% en FP.
- Investigación en ASR de bajos recursos: sirve como línea base reproducible para estudiar el efecto del filtrado de datos, ya que el artículo documenta la ablación completa de umbrales.
- Evaluación comparativa de pipelines de filtrado: al ser un checkpoint de ablación, permite reproducir la Figura 1 del artículo y comparar estrategias de selección de datos.
- Prototipado de asistentes de voz en finlandés: con 95 millones de parámetros, se puede desplegar en infraestructura modesta para pruebas de concepto de dictado o comandos de voz.
- Análisis de corpus orales: transcripción masiva de entrevistas o archivos etnográficos en finlandés para su posterior procesamiento lingüístico.
- Ajuste fino adicional en dominios específicos: al ser un modelo base pequeño y con licencia Apache 2.0, es viable reentrenarlo con CTC sobre datos propios de un dominio concreto.

## Benchmarks y rendimiento

Resultados de WER (%) en validación tras el ajuste fino sobre 4.600 horas, según la Figura 1 del artículo. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicación) | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificación de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, τ = −0,30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, τ = −0,25 | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, τ = −0,20 | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| Confianza, τ = −0,15 | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, τ = −0,10 (este modelo) | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

Este checkpoint obtiene el mejor WER en las cuatro columnas de la ablación, con una mejora de 2,65 puntos en LP, 1,85 en FP, 2,89 en CV y 1,98 en FLEURS respecto al modelo sin filtrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (95M parámetros), menos de 0,2 GB en fp16; el repositorio completo ocupa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para audio corto.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con `Wav2Vec2ForCTC`, fairseq con el checkpoint original, y exportación a ONNX o a formatos compatibles con llama.cpp (aunque este último no es el camino natural para wav2vec 2.0). No se documenta soporte específico de vLLM o TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño, se espera procesamiento en tiempo real o más rápido en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER (CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (wav2vec 2.0 Base fi, τ = −0,10) | 94,4M | audio 16 kHz | 11,70 | Apache 2.0 | Hugging Face |
| wav2vec 2.0 Base fi sin filtrado (ablación) | 94,4M | audio 16 kHz | 14,59 | Apache 2.0 | Hugging Face |
| wav2vec 2.0 Base fi con filtro de idioma | 94,4M | audio 16 kHz | 12,24 | Apache 2.0 | Hugging Face |
| Modelos principales de la colección wav2vec2-fi-471k | no disponible | audio 16 kHz | no disponible | Apache 2.0 | Hugging Face |

La comparación directa con otros modelos ASR finlandeses de terceros (por ejemplo, variantes de Whisper) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de ablación: los propios autores recomiendan usar los modelos principales de la colección wav2vec2-fi-471k para uso general; este checkpoint existe para comparación.
- Monolingüe: solo transcribe finlandés; el rendimiento en otros idiomas no está evaluado.
- Sesgos de dominio: el preentrenamiento procede de archivos de radio y televisión, por lo que puede degradarse en audio telefónico, ruido de fondo intenso o acentos no representados.
- Riesgo de alucinación: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en segmentos ruidosos o silencios.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías de exactitud ni de cumplimiento normativo en aplicaciones críticas.
- Sin datos publicados de latencia, throughput ni consumo en producción; conviene medirlos antes de desplegar.
- El repositorio incluye un checkpoint fairseq que requiere el diccionario `dict.ltr.txt` en la ruta de datos de la tarea; un uso incorrecto produce errores de decodificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf010-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf010-filter
- Colección de modelos principales: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Artículo: https://arxiv.org/abs/2610.13102
- Código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
