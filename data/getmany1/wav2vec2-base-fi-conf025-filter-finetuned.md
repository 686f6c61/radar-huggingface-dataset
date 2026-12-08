# GetmanY1/wav2vec2-base-fi-conf025-filter-finetuned

## Resumen

wav2vec2-base-fi-conf025-filter-finetuned es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad de Aalto (autores del articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL"). Se trata de un checkpoint de wav2vec 2.0 Base (12 capas, 768 dimensiones de modelo, 95M parametros) preentrenado sobre un corpus masivo de audio de archivo de television y radio en finlandes y posteriormente ajustado con CTC sobre 4.600 horas de habla transcrita.

El modelo forma parte de un ablation study sobre tecnicas de filtrado de datos de preentrenamiento. En concreto, este checkpoint corresponde a la variante con filtrado por confianza de ASR con umbral tau = -0.25, que retiene el 76% de los datos tras la deduplicacion (670.000 horas). El modelo no esta pensado como modelo de produccion general, sino como punto de comparacion dentro del estudio; el propio autor recomienda usar los modelos principales del articulo para uso general.

Su relevancia es fundamentalmente metodologica: permite evaluar empiricamente como afecta el filtrado por confianza en los datos de preentrenamiento al rendimiento final en ASR, con resultados de WER medidos sobre cuatro conjuntos de validacion (Lahjoita puhetta, Finnish Parliament, Common Voice y FLEURS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer encoder, 12 capas, dimension 768, FFN 3072) |
| Parametros totales | 94.397.858 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; wav2vec 2.0 procesa ventanas de audio de duracion variable, tipicamente segmentos de pocos segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (checkpoint.pt) |

## Arquitectura y entrenamiento

La arquitectura es wav2vec 2.0 Base: un encoder convolucional de features que procesa audio mono a 16 kHz, seguido de un transformer de 12 capas con dimension oculta 768 y capa feed-forward de 3072. El preentrenamiento es auto-supervisado (self-supervised learning) con el objetivo de wav2vec 2.0, durante 125.000 actualizaciones con learning rate 6e-4 y aproximadamente 3 minutos de audio por GPU en 512 GPUs. Los datos de preentrenamiento proceden del archivo de television y radio de la Agencia Finlandesa de Arte y Cultura (KUVI, anteriormente KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el audio paso por deteccion de actividad de voz (VAD) y deduplicacion basada en transcripciones, y despues por un filtrado por confianza de ASR con umbral tau = -0.25, que retuvo 670.000 horas (76% del total deduplicado).

El ajuste fino se realizo con CTC sobre 4.600 horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16.000 actualizaciones, con el encoder convolucional de features congelado. La entrada es audio mono a 16 kHz con `do_normalize=False`. El codigo y las configuraciones estan disponibles en el repositorio aalto-speech/large-scale-monolingual-speech-foundation-models. La innovacion tecnica del trabajo es el estudio sistematico del filtrado de datos a escala masiva (2,1 millones de horas de audio bruto), comparando filtrado por identificacion de idioma frente a filtrado por confianza de ASR con distintos umbrales.

## Capacidades

- Reconocimiento automatico del habla (ASR) en finlandes con salida a nivel de caracter (CTC).
- Transcripcion de audio mono a 16 kHz, con normalizacion desactivada por defecto.
- Procesamiento de audio de television, radio y habla espontanea (dominio de entrenamiento).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al finlandes.
- Disponible en dos formatos: transformers (safetensors) y fairseq original.

## Casos de uso

- Transcripcion de archivos audiovisuales en finlandes: el modelo esta entrenado sobre audio de television y radio, por lo que es adecuado para digitalizar y transcribir fondos de archivo de medios publicos finlandeses.
- Investigacion en filtrado de datos para SSL de habla: sirve como punto de comparacion en experimentos de ablation sobre tecnicas de filtrado de preentrenamiento, junto con los otros checkpoints de la misma familia.
- Reproduccion de resultados academicos: permite replicar la Figura 1 del articulo y validar las conclusiones sobre el umbral de confianza optimo.
- Transcripcion de habla parlamentaria: el ajuste fino incluye el corpus del Parlamento finlandes, por lo que el modelo rinde especialmente bien en este dominio (WER 15,14% en el conjunto de validacion FP).
- Transcripcion de habla espontanea y donada: el ajuste fino incluye Lahjoita puhetta, lo que lo hace util para corpus de habla conversacional no guionizada.
- Baseline para modelos ASR finlandeses mas grandes: al ser un modelo de 95M parametros, sirve como referencia ligera en comparaciones de eficiencia frente a modelos de mayor tamano.
- Evaluacion comparativa de estrategias de filtrado: util para equipos que disenan pipelines de preentrenamiento y necesitan evidencia empirica sobre el impacto del filtrado por confianza.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras el ajuste fino sobre el conjunto de 4.600 horas transcritas (Figura 1 del articulo). LP = Lahjoita puhetta, FP = Finnish Parliament, CV = Common Voice.

| Filtro de datos de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificacion de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, tau = -0,30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, tau = -0,25 (este modelo) | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, tau = -0,20 | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| Confianza, tau = -0,15 | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, tau = -0,10 | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision fp32 para los 95M parametros (aproximadamente 0,4 GB de pesos); en fp16 aproximadamente 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en tarjetas con 4 GB o menos de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte CUDA de los ultimos anos.
- Opciones de despliegue: transformers (Wav2Vec2ForCTC + Wav2Vec2Processor), fairseq (checkpoint original), y potencialmente integracion en pipelines de Hugging Face Inference Endpoints (el modelo tiene el tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER (FLEURS fi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (conf025) | 95M | audio 16 kHz | 12,59 | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi-conf010 (tau = -0,10) | 95M | audio 16 kHz | 11,67 | Apache 2.0 | Hugging Face (misma coleccion) |
| wav2vec2-base-fi-langid | 95M | audio 16 kHz | 12,45 | Apache 2.0 | Hugging Face (misma coleccion) |
| wav2vec2-base-fi sin filtrar | 95M | audio 16 kHz | 13,65 | Apache 2.0 | Hugging Face (misma coleccion) |

## Limitaciones y advertencias

- Modelo de ablation: el propio autor indica que para uso general conviene emplear los modelos principales del articulo (coleccion wav2vec2-fi-471k), no este checkpoint.
- Solo soporta finlandes; no es multilingue.
- Entrenado sobre audio de television, radio, parlamento y habla donada; puede degradarse en dominios acusticos muy distintos (telefonia de banda estrecha, audio con ruido industrial, etc.).
- Riesgo de alucinacion en ASR: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en segmentos con ruido o habla solapada.
- Sesgos potenciales derivados del corpus de entrenamiento (registros formales de television y parlamento, posibles desequilibrios de hablantes y acentos).
- Requiere audio mono a 16 kHz y `do_normalize=False`; un preprocesado distinto puede degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y con fines principalmente de investigacion.
- El checkpoint fairseq requiere el diccionario `dict.ltr.txt` en la ruta de datos de la tarea para cargarse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf025-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf025-filter
- Coleccion de modelos principales: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Repositorio de codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
