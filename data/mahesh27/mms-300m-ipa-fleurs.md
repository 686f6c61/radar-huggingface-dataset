# mahesh27/mms-300m-ipa-fleurs

## Resumen

mms-300m-ipa-fleurs es un modelo de reconocimiento automatico del habla (ASR) especializado en transcripcion fonetica segun el Alfabeto Fonetica Internacional (IPA). Lo desarrolla el investigador V.S.D.S. Mahesh Akavarapu (usuario mahesh27 en Hugging Face) como parte de un trabajo presentado en Findings de EMNLP 2026, en colaboracion con Michael Daniel y Gerhard Jäger. El modelo parte de facebook/mms-300m, el modelo multilingue de Meta basado en wav2vec2, y lo reajusta sobre el corpus FLEURS para producir transcripciones foneticas en lugar de texto ortografico.

La relevancia del modelo reside en su enfoque: en lugar de transcribir palabras, genera la representacion fonetica de la senal de audio en 85 idiomas, lo que lo hace util para tareas de alineamiento forzado, evaluacion de sistemas de sintesis de voz, documentacion de lenguas y analisis linguistico. Cubre un rango amplio de idiomas, desde lenguas con muchos recursos como el ingles, el espanol o el aleman hasta lenguas con pocos recursos como el wolof, el luganda o el zulú.

El modelo tiene 316,5 millones de parametros, un tamano contenido que permite desplegarlo en hardware modesto, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. Su arquitectura es CTC sobre wav2vec2, con adaptadores por idioma que se cargan dinamicamente para cada codigo de lengua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 con cabecera CTC y adaptadores por idioma (base: facebook/mms-300m) |
| Parametros totales | 316.543.214 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la senal, sin contexto textual definido) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a fp16, int8 o int4 con herramientas genericas, pero el autor no documenta variantes) |
| Idiomas soportados | 85 idiomas (afr, amh, ara, ast, aze, bel, bul, ben, cat, ceb, ckb, cmn, ces, cym, dan, deu, ell, eng, spa, est, fas, ful, fin, fra, gle, glg, hau, heb, hin, hrv, hun, hye, ind, ita, jpn, jav, kat, kaz, khm, kan, kor, kir, lug, lao, lit, lav, mri, mkd, mal, mon, mar, msa, mlt, mya, nob, nep, nld, nya, orm, ori, pan, pol, pus, por, ron, rus, slv, sna, som, swe, swa, tam, tel, tgk, tha, tur, ukr, urd, uzb, vie, wol, xho, yor, yue, zul) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, un transformer convolucional y de autoatencion que procesa directamente la forma de onda de audio y produce una secuencia de estados ocultos. Sobre esa representacion se anade una cabecera CTC (Connectionist Temporal Classification) que emite simbolos IPA sin necesidad de alineamiento previo entre audio y transcripcion. El modelo base facebook/mms-300m aporta el preentrenamiento multilingue masivo de Meta sobre habla de cientos de idiomas.

El reajuste se realiza sobre el corpus google/fleurs, que contiene grabaciones de lectura en 102 idiomas, y sobre el dataset derivado mahesh27/fleurs-ipa, que proporciona las transcripciones foneticas de referencia en IPA y la segmentacion por palabras. El autor emplea adaptadores por idioma: el modelo principal se mantiene congelado y cada codigo de lengua (por ejemplo de_de para aleman) carga un adaptador especifico, lo que permite cubrir 85 idiomas con un unico checkpoint de 1,6 GB. No se documenta en la model card el numero exacto de horas de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable en un modelo discriminativo de ASR.

La innovacion principal es el objetivo de salida: en lugar de texto ortografico, el modelo emite fonemas IPA, lo que permite alineamientos foneticos directos mediante herramientas como ctc-segmentation. El ejemplo de la model card muestra una prediccion en aleman con errores acusticos localizados (por ejemplo, la confusion de consonantes en nombres propios como Hongkong o Kowloon), lo que indica que el modelo captura la estructura fonetica general pero no es perfecto en segmentos de baja frecuencia.

## Capacidades

- Reconocimiento automatico del habla con salida en alfabeto fonetico internacional (IPA) para 85 idiomas.
- Transcripcion fonetica a nivel de fonema, no de palabra, lo que permite analisis linguistico fino.
- Soporte multilingue mediante adaptadores por idioma cargados dinamicamente con load_adapter(codigo_de_lengua).
- Alineamiento forzado audio-fonema mediante CTC, compatible con la libreria ctc-segmentation.
- Generacion de segmentacion por palabras a partir de la salida fonetica (el dataset de referencia incluye word_segmented).
- Inferencia sobre audio en crudo con muestreo estandar de 16 kHz, sin necesidad de transcripcion previa.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente discriminativo de ASR.
- No dispone de modo thinking, vision ni audio generativo; solo entrada de audio y salida de secuencia de fonemas.

## Casos de uso

- Documentacion de lenguas con pocos recursos: el modelo cubre idiomas como wolof, luganda, zulu o xhosa, y permite obtener transcripciones foneticas de grabaciones de campo para trabajos de linguistica descriptiva sin necesidad de un fonetista presente en cada sesion.
- Alineamiento forzado en corpus de habla: usando la salida CTC y ctc-segmentation se pueden obtener limites temporales por fonema, utiles para construir corpus alineados para entrenar sistemas de sintesis de voz (TTS) o reconocedores acusticos.
- Evaluacion de sistemas TTS: comparar la transcripcion fonetica del audio sintetizado con la del audio de referencia permite medir la fidelidad fonetica de un sintetizador de forma objetiva.
- Investigacion en fonetica comparada: el modelo permite procesar grandes volumenes de audio en 85 idiomas y extraer inventarios foneticos observados, lo que facilita estudios tipologicos a escala.
- Preprocesamiento para pipelines de ASR ortografico: la salida IPA puede servir como representacion intermedia para normalizar pronunciaciones y mejorar el reconocimiento en lenguas con ortografia irregular.
- Analisis de acento y pronunciacion: en aplicaciones de aprendizaje de idiomas, el modelo puede comparar la produccion fonetica del estudiante con la referencia y senalar desviaciones concretas.
- Investigacion en traduccion automatica del habla: la representacion fonetica intermedia compartida entre idiomas puede alimentar sistemas de traduccion speech-to-speech con menos dependencia de la ortografia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de fonemas (PER), tasas de error de palabras (WER) ni comparaciones cuantitativas con otros modelos. El unico ejemplo cualitativo es una prediccion en aleman sobre una muestra de FLEURS, que presenta errores en segmentos especificos pero reproduce la estructura fonetica general de la frase.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 (316 millones de parametros), alrededor de 0,7 GB en fp16 y menos de 0,5 GB en int8. El checkpoint completo ocupa 1,6 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque las GPU de gama alta no aportan ventajas significativas dado el tamano reducido del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers con AutoModelForCTC y AutoProcessor, exportacion a ONNX, y potencialmente llama.cpp no aplica por ser un modelo de audio; vLLM y TGI no estan orientados a wav2vec2, por lo que la via practica es transformers o un servidor propio con ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en tiempo real o mas rapida en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mahesh27/mms-300m-ipa-fleurs | 316,5 M | 85 | Fonemas IPA | Apache 2.0 | Hugging Face |
| facebook/mms-300m | 316,5 M | 100+ | Texto ortografico | Apache 2.0 | Hugging Face |
| facebook/wav2vec2-large-xlsr-53 | 317 M | 53 (fine-tuning) | Texto ortografico | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | 99 | Texto ortografico | MIT | Hugging Face |

La diferencia clave frente a estos modelos es el tipo de salida: mms-300m-ipa-fleurs produce fonemas IPA, mientras que mms-300m, XLSR-53 y Whisper producen texto ortografico. Para tareas de transcripcion convencional, Whisper o mms-300m son opciones mas directas; para alineamiento fonetico y analisis linguistico, este modelo cubre una necesidad que los otros no abordan. No se dispone de comparaciones de rendimiento cuantitativas entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado con metricas publicas de error fonetico (PER) en la model card, por lo que su calidad real por idioma es desconocida.
- El ejemplo de la model card muestra errores evidentes en nombres propios y segmentos de baja frecuencia (Hongkong transcrito como ʁonkoŋɡ, Kowloon como koflun), lo que sugiere fragilidad ante vocabulario poco comun.
- La cobertura de 85 idiomas no implica calidad uniforme: los idiomas con menos datos en FLEURS probablemente rinden peor que los mayoritarios.
- Requiere cargar el adaptador correcto por idioma con load_adapter; usar el codigo equivocado degrada la salida sin aviso explicito.
- No es un modelo generativo ni conversacional: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el rendimiento en el dominio concreto antes de produccion.
- El modelo base facebook/mms-300m puede arrastrar sesgos de los datos de preentrenamiento de Meta, especialmente en la representacion de variedades dialectales no presentes en FLEURS.
- No se documentan limitaciones de contexto textual porque el modelo no procesa texto, pero la ventana de audio efectiva de wav2vec2 limita la duracion de las muestras procesables en una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahesh27/mms-300m-ipa-fleurs
- Modelo base: https://huggingface.co/facebook/mms-300m
- Dataset de referencia: https://huggingface.co/datasets/mahesh27/fleurs-ipa
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper (Findings EMNLP 2026): https://aclanthology.org/2026.findings-emnlp.279/
- Libreria ctc-segmentation: https://github.com/lumaku/ctc-segmentation
