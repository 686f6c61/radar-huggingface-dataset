# GetmanY1/wav2vec2-base-fi-lid-filter-finetuned

## Resumen

`GetmanY1/wav2vec2-base-fi-lid-filter-finetuned` es un modelo de reconocimiento automatico del habla (ASR) para finlandes, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en tecnologia del habla de la Universidad de Aalto. Se trata de un checkpoint wav2vec 2.0 Base (12 capas, 768 de dimension oculta, 95M parametros) preentrenado sobre un vasto archivo de audio de television y radio finlandesas y ajustado posteriormente con CTC para transcripcion.

El modelo forma parte de un ablation study sobre estrategias de filtrado de datos descrito en el articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL: Confidence Filtering and Architectural Analysis at Scale". En concreto, este checkpoint corresponde a la variante que aplica filtrado por identificacion de idioma (LID) sobre los datos de preentrenamiento, reteniendo el 73% de las horas deduplicadas (643K horas). Es relevante porque demuestra que un filtrado LID sencillo mejora el WER de forma consistente frente a no filtrar, y sirve como punto de comparacion frente a estrategias de filtrado por confianza mas agresivas.

El autor advierte explicitamente de que este checkpoint existe para comparacion experimental y que, para uso general, conviene emplear los modelos principales del articulo. La licencia es Apache 2.0 y los pesos estan disponibles en formato safetensors y como checkpoint original de fairseq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer encoder, 12 capas, 768 / 3072) |
| Parametros totales | 94.397.858 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un codificador convolucional de features seguido de un transformer de 12 capas con dimension oculta 768 y feed-forward de 3072, con un total de 95M parametros. El preentrenamiento es auto-supervisado (objetivo wav2vec 2.0 con enmascaramiento contrastivo) y se realizo durante 125K actualizaciones con learning rate 6e-4, procesando aproximadamente 3 minutos de audio por GPU en 512 GPUs. Los datos de preentrenamiento combinan el archivo de radio y television de la Agencia Finlandesa de Artes y Cultura (KUVI, antes KAVI) con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el audio paso por deteccion de actividad de voz (VAD) y deduplicacion basada en transcripciones.

La innovacion de este checkpoint concreto reside en el filtrado: se conservaron unicamente los segmentos en los que tanto un modelo LID de audio (ECAPA-TDNN, VoxLingua107) como fastText aplicado sobre la transcripcion ASR identificaban finlandes. Esto retuvo 643K horas, el 73% de los datos deduplicados. El ajuste fino se hizo con CTC sobre 4.6K horas de habla transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16K actualizaciones, congelando el codificador convolucional de features. La entrada es audio mono a 16 kHz con `do_normalize=False`.

## Capacidades

- Reconocimiento automatico del habla en finlandes con salida a nivel de caracter (CTC).
- Transcripcion de audio mono a 16 kHz, con normalizacion desactivada por configuracion.
- Modelo acustico puro: no incluye modelo de lenguaje externo ni puntuacion/capitalizacion integradas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidad multilingue limitada al finlandes (entrenado y evaluado solo en fi).
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.

## Casos de uso

- Transcripcion de archivos de radio y television finlandeses: el modelo fue preentrenado precisamente sobre ese dominio (KUVI), por lo que es adecuado para digitalizar y transcribir fondos audiovisuales institucionales.
- Subtitulado automatico de contenido en finlandes: al operar sobre audio a 16 kHz y producir salida CTC por caracter, encaja en pipelines de generacion de subtitulos que luego aplican un modelo de lenguaje para puntuacion.
- Investigacion en filtrado de datos para SSL de voz: este checkpoint es la referencia de la variante LID del ablation, util para reproducir la Figura 1 del articulo y comparar estrategias de filtrado.
- Transcripcion de sesiones parlamentarias: el ajuste fino uso el corpus del Parlamento finlandes, lo que lo hace apropiado para habla formal y debates legislativos.
- Analisis de corpus orales en linguistica: permite transcribir entrevistas y grabaciones de Lahjoita puhetta para estudios de habla espontanea.
- Baseline para experimentos de ASR en finlandes: sirve como punto de partida para fine-tuning adicional sobre dominios especificos o para comparar con los modelos principales del articulo.
- Evaluacion comparativa de WER en Common Voice y FLEURS: util para validar pipelines de evaluacion en finlandes con un modelo ligero de 95M parametros.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras el ajuste fino sobre 4.6K horas transcritas (Figura 1 del articulo). LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22.57 | 16.19 | 14.59 | 13.65 |
| Identificacion de idioma (este modelo) | 73% | 20.49 | 15.49 | 12.24 | 12.45 |
| Confianza, tau = -0.30 | 78% | 21.52 | 18.75 | 12.92 | 13.00 |
| Confianza, tau = -0.25 | 76% | 20.50 | 15.14 | 12.70 | 12.59 |
| Confianza, tau = -0.20 | 72% | 20.00 | 15.37 | 12.00 | 12.64 |
| Confianza, tau = -0.15 | 66% | 19.94 | 14.89 | 11.78 | 11.81 |
| Confianza, tau = -0.10 | 53% | 19.92 | 14.34 | 11.70 | 11.67 |

El filtrado LID mejora el WER respecto a no filtrar en los cuatro conjuntos (entre 1.2 y 2.4 puntos absolutos), pero queda por detras de los filtrados por confianza mas agresivos (tau = -0.10), que retienen solo el 53% de los datos y obtienen el mejor WER en todas las metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 94M parametros ocupan aproximadamente 0.4 GB; con overhead de activaciones y procesador, cabe holgadamente en menos de 2 GB. En fp16, alrededor de 0.2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente. Funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso GPUs de gama de entrada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) y en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (`Wav2Vec2ForCTC` + `Wav2Vec2Processor`), pipeline de ASR de transformers, endpoints compatibles, y fairseq con el checkpoint original. No se documenta soporte para vLLM, llama.cpp ni Ollama (orientados a LLMs, no aplicables).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (wav2vec2-base-fi, filtro LID) | 95M | no disponible | 12.45 | Apache 2.0 | Hugging Face |
| wav2vec2-base-fi, sin filtro | 95M | no disponible | 13.65 | Apache 2.0 (mismo proyecto) | Hugging Face |
| wav2vec2-base-fi, filtro confianza tau = -0.10 | 95M | no disponible | 11.67 | Apache 2.0 (mismo proyecto) | Hugging Face |
| Modelos principales del articulo (coleccion wav2vec2-fi-471k) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Los tres primeros son variantes del mismo ablation y comparten arquitectura; las diferencias de WER reflejan unicamente la estrategia de filtrado de datos de preentrenamiento. No se dispone de datos de benchmarks de modelos externos (por ejemplo, Whisper en finlandes) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de ablation: el propio autor recomienda usar los modelos principales del articulo para uso general; este checkpoint existe para comparacion experimental.
- Solo finlandes: no soporta otros idiomas y su rendimiento fuera de fi no esta evaluado.
- Sin modelo de lenguaje: la salida CTC por caracter carece de puntuacion, capitalizacion y correccion contextual; requiere post-procesado.
- Riesgo de alucinacion y errores en audio ruidoso, con acentos no vistos o con solapamiento de hablantes; el WER en FLEURS (12.45%) y Lahjoita puhetta (20.49%) indica margen de error considerable en habla espontanea.
- Sesgos potenciales derivados del corpus: predominio de habla de medios publicos, parlamentaria y de donaciones, lo que puede infrarepresentar variedades dialectales o hablantes de determinados perfiles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo se publica con fines de investigacion.
- Requiere audio mono a 16 kHz y `do_normalize=False`; un preprocesado incorrecto degrada la transcripcion.
- No dispone de cuantizaciones publicadas ni de soporte documentado en runtimes de inferencia de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-lid-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-lid-filter
- Coleccion de modelos principales del articulo: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
