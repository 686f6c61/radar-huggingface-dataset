# GetmanY1/wav2vec2-base-fi-conf015-filter-finetuned

## Resumen

Wav2vec2-base-fi-conf015-filter-finetuned es un modelo de reconocimiento automatico del habla (ASR) para fines, desarrollado por Yaroslav Getman y colaboradores del grupo de investigacion en voz de la Universidad Aalto (autores del articulo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL"). Se trata de un checkpoint de ablacion dentro de un estudio mas amplio sobre filtrado de datos de preentrenamiento a gran escala: parte de un wav2vec 2.0 Base preentrenado con 588.000 horas de audio finlandes (el 66% del corpus deduplicado) tras aplicar un filtro de confianza ASR con umbral tau = -0,15, y posteriormente se ajusta con CTC sobre 4.600 horas de voz transcrita.

El modelo resuelve la transcripcion de voz finlandesa a texto en audio de 16 kHz mono, con un tamano compacto de 94,4 millones de parametros que lo hace viable en hardware modesto. Su relevancia es principalmente metodologica: sirve como punto de comparacion dentro de la ablacion de filtrado del articulo, y el propio autor advierte que para uso general conviene emplear los modelos principales del paper, no este checkpoint.

La arquitectura es un transformer wav2vec 2.0 Base estandar (12 capas, dimension oculta 768, feed-forward 3072), con licencia Apache 2.0 y pesos en safetensors y fairseq. La ficha se completa a partir de la model card y los metadatos disponibles; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 Base (transformer, 12 capas, 768 / 3072) |
| Parametros totales | 94.397.858 (95M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz mono; ventana efectiva dependiente de la implementacion) |
| Tipos de cuantizacion | no disponible en la model card (pesos safetensors en fp32; cuantizacion a int8 posible via herramientas estandar, no documentada por el autor) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq (`fairseq/checkpoint.pt` con `dict.ltr.txt`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec 2.0 Base: un codificador convolucional de caracteristicas que procesa audio de 16 kHz mono, seguido de un transformer de 12 capas con dimension oculta 768 y capa feed-forward de 3072, preentrenado con el objetivo auto-supervisado de enmascaramiento contrastivo de wav2vec 2.0. El preentrenamiento se realizo durante 125.000 actualizaciones con learning rate 6e-4 sobre 512 GPU, con aproximadamente 3 minutos de audio por GPU.

Los datos de preentrenamiento proceden del archivo de radio y television de la agencia finlandesa de artes y cultura KUVI (antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandes y Lahjoita puhetta. Todo el material paso por deteccion de actividad de voz (VAD) y deduplicacion basada en transcripciones, y despues por un filtro de confianza ASR con umbral tau = -0,15, que retuvo 588.000 horas (66% del corpus deduplicado). El ajuste fino se hizo con CTC sobre 4.600 horas de voz transcrita (Parlamento finlandes y Lahjoita puhetta) durante 16.000 actualizaciones, con el codificador convolucional de caracteristicas congelado. La entrada se normaliza con `do_normalize=False`.

La innovacion tecnica del trabajo no reside en el modelo en si, sino en el estudio sistematico del efecto del filtrado de datos (identificacion de idioma frente a confianza ASR con distintos umbrales) sobre el WER final, a escala de cientos de miles de horas.

## Capacidades

- Reconocimiento automatico del habla (ASR) en finlandes con salida de caracteres via CTC.
- Transcripcion de audio de 16 kHz mono, con decodificacion greedy mediante `argmax` sobre los logits.
- Modelo unicamente de ASR: no genera texto libre, no razona, no es conversacional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al finlandes; no se documenta transferencia a otros idiomas.
- No dispone de modo thinking, vision ni audio generativo.
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints de Hugging Face.

## Casos de uso

- Transcripcion de archivos de radio y television finlandeses: el modelo se preentreno precisamente con el archivo KUVI, por lo que su dominio acustico encaja con locucion broadcast; util para digitalizar y buscar en archivos audiovisuales.
- Subtitulado automatico de contenido en finlandes: con 94M de parametros y salida CTC, puede ejecutarse en tiempo casi real sobre CPU o GPU modesta para generar subtitulos preliminares que luego se revisan.
- Investigacion sobre filtrado de datos SSL: este checkpoint es un punto de la ablacion de umbral de confianza, adecuado para reproducir la Figura 1 del articulo y comparar curvas de WER frente a horas retenidas.
- Transcripcion de sesiones parlamentarias: el ajuste fino uso el corpus del Parlamento finlandes, por lo que el registro formal y los turnos de debate son un escenario natural.
- Prototipado de asistentes de voz en finlandes: al ser un modelo pequeno y con licencia Apache 2.0, sirve para validar pipelines ASR antes de invertir en modelos mayores.
- Analisis de corpus de habla espontanea (Lahjoita puhetta): util para minería de datos en entrevistas y grabaciones informales, con la advertencia de que el WER en este dominio es el mas alto de la tabla (19,94%).
- Baseline para comparaciones academicas: referencia reproducible para nuevos metodos de filtrado o de ajuste fino en fines.

## Benchmarks y rendimiento

Resultados de WER (%) en validacion tras el ajuste fino sobre 4.600 horas, segun la Figura 1 del articulo. LP = Lahjoita puhetta, FP = Parlamento finlandes, CV = Common Voice. En negrita, el mejor resultado de la ablacion.

| Filtro de preentrenamiento | Retenido | LP | FP | CV | FLEURS |
|---|---|---|---|---|---|
| Ninguno (VAD + deduplicacion) | 100% | 22,57 | 16,19 | 14,59 | 13,65 |
| Identificacion de idioma | 73% | 20,49 | 15,49 | 12,24 | 12,45 |
| Confianza, tau = -0,30 | 78% | 21,52 | 18,75 | 12,92 | 13,00 |
| Confianza, tau = -0,25 | 76% | 20,50 | 15,14 | 12,70 | 12,59 |
| Confianza, tau = -0,20 | 72% | 20,00 | 15,37 | 12,00 | 12,64 |
| **Confianza, tau = -0,15 (este modelo)** | 66% | 19,94 | 14,89 | 11,78 | 11,81 |
| Confianza, tau = -0,10 | 53% | 19,92 | 14,34 | 11,70 | 11,67 |

Este checkpoint queda a 0,02-0,55 puntos porcentuales de WER del mejor umbral (-0,10) reteniendo 13 puntos mas de datos, lo que lo convierte en un punto de compromiso razonable dentro de la ablacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,4 GB para los pesos (94,4M parametros), mas activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: RTX 3060/4060 o superiores para procesamiento por lotes; A100/H100 solo si se procesan grandes volumenes en paralelo.
- Cabe en GPU consumer (GTX 1650, RTX 3050, etc.) e incluso en CPU para audio de duracion moderada.
- Opciones de despliegue: transformers (`Wav2Vec2ForCTC` + `Wav2Vec2Processor`), pipeline `automatic-speech-recognition`, endpoints de Hugging Face y fairseq con el checkpoint original. No se documenta soporte especifico en vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM; para ASR se usaria transformers o un servidor de inferencia generico).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Idiomas | Licencia | WER FLEURS (fi) |
|---|---|---|---|---|---|
| Este modelo (wav2vec2-base-fi, tau=-0,15) | 94,4M | audio 16 kHz | fi | Apache 2.0 | 11,81 |
| wav2vec2-base-fi, tau=-0,10 (misma familia) | 94,4M | audio 16 kHz | fi | Apache 2.0 | 11,67 |
| wav2vec2-base-fi, sin filtro (misma familia) | 94,4M | audio 16 kHz | fi | Apache 2.0 | 13,65 |
| Whisper (variante base/multilingue) | no disponible en la informacion | audio 16 kHz | multilingue | MIT (segun conocimiento general, no verificado en esta busqueda) | no disponible |

La comparacion mas directa es con los otros checkpoints de la misma ablacion; frente a modelos multilingues como Whisper no hay datos de WER en finlandes en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El propio autor recomienda no usar este checkpoint para uso general y preferir los modelos principales del paper (coleccion `GetmanY1/wav2vec2-fi-471k`).
- Sesgos de dominio: el preentrenamiento se basa en archivos de radio y television, el Parlamento y Lahjoita puhetta; el rendimiento puede degradarse en acentos, ruido o registros no representados.
- Riesgo de alucinacion en ASR: la decodificacion CTC greedy puede producir transcripciones plausibles pero incorrectas en segmentos ruidosos o con habla solapada; se recomienda revision humana en produccion.
- Limitacion idiomatica: solo finlandes; no se documenta capacidad multilingue.
- El WER mas alto de la tabla se da en Lahjoita puhetta (19,94%), habla espontanea, lo que limita su uso directo en dominios conversacionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los corpus de origen (KUVI, VoxPopuli, Parlamento, Lahjoita puhetta) si se redistribuyen derivados.
- No se documentan procesos de RLHF ni ajuste de sesgos; el modelo no tiene salvaguardas conversacionales porque no es un LLM.
- El checkpoint fairseq requiere el diccionario `dict.ltr.txt` en la ruta de datos de la tarea; un uso incorrecto produce errores de decodificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf015-filter-finetuned
- Modelo base: https://huggingface.co/GetmanY1/wav2vec2-base-fi-conf015-filter
- Coleccion de modelos principales del paper: https://huggingface.co/collections/GetmanY1/wav2vec2-fi-471k
- Articulo: https://arxiv.org/abs/2610.13102
- Codigo y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
