# fnwbr/laya-german

## Resumen

laya-german V4 es un ajuste fino (fine-tune) independiente en aleman del modelo Laya Multilingual, desarrollado por el usuario fnwbr y publicado en Hugging Face. Se trata de un encoder de 322 millones de parametros con una cabeza de decision que puntua opciones dentro de un contexto, disenado para tareas de toma de decisiones, preguntas de opcion multiple y asignacion de puntuaciones ordenadas. No genera texto libre: su salida son probabilidades sobre un conjunto de respuestas suministradas por el usuario.

El modelo parte de la arquitectura y el runtime Laya (biblioteca `laya`), con un encoder derivado de mmBERT-base, y esta especializado en preguntas en aleman del tipo "que quiere hacer esta persona", juicios si/no y clasificacion de opciones. Su relevancia practica radica en el bajo coste de inferencia (un encoder de 322M corre en CPU) y en su calibracion de confianza, que conviene revisar antes de usarlo en produccion.

La licencia es Apache 2.0 sobre los pesos y configuraciones, aunque el tokenizer no se distribuye en el repositorio y depende de los terminos de Gemma de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base) con cabeza de decision Laya |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en total (hasta 256 para pregunta y opciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1.3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder de 322M de parametros basado en mmBERT-base (licencia MIT) al que se acopla una cabeza de decision propia del framework Laya. No es un modelo generativo: recibe un contexto y un conjunto de opciones, y devuelve puntuaciones probabilisticas sobre ellas. Para ejecutarlo se necesita el runtime `laya` (version 0.6.0) junto con `transformers` 5.27.1 y un tokenizer descargado por separado desde `convaiinnovations/laya-multilingual`.

El ajuste fino inicial utilizo 30.000 decisiones en aleman de los datasets `johannhartmann/decisions-de` y `eschatialabs/jevalt-data`. La version V4 continuo el entrenamiento con 44.947 filas: 20.947 ejemplos de replay, 15.000 nuevos ejemplos de eleccion de flujo de trabajo en aleman y 9.000 ejemplos sinteticos de la version V3. Se uso FP32 con AdamW, batch size 30, semilla 51239, learning rates maximos de 4e-6 para el encoder y 2e-5 para las cabezas, warmup del 6% y decaimiento coseno, con embeddings de token y cabeza de accion congelados. Se selecciono la epoca 2 de 2. La temperatura se recalibro sobre 1.164 filas legacy y 700 filas de calibracion V4, lo que redujo el error de calibracion esperado en diez bin sobre 880 casos si/no legacy del 16,13% al 4,60%.

## Capacidades

- Eleccion entre respuestas suministradas (multiple-choice) en contexto: el modelo puntua cada opcion y devuelve probabilidades.
- Juicio de preguntas si/no.
- Asignacion de puntuaciones ordenadas sobre opciones.
- Clasificacion de texto en aleman (pipeline `text-classification`).
- Toma de decisiones guiada por instrucciones y criterios definidos por el usuario (formato `choice` con `instructions` y `criteria`).
- No genera texto libre ni mantiene conversaciones abiertas.
- Sin soporte de tool calling ni de agentes multi-paso documentado.
- Capacidades multilingues no evaluadas (solo se evalua aleman).

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el modelo puede recibir un mensaje de un cliente junto con una lista de intenciones candidatas (por ejemplo, "cancelar contrato", "retirar cancelacion", "no claro") y devolver la probabilidad de cada una, con contexto de hasta 256 tokens para la pregunta y las opciones.
- Enrutado de tickets o solicitudes internas: con criterios de decision definidos por el equipo, el modelo puntua a que categoria o flujo de trabajo pertenece cada solicitud en aleman.
- Filtrado de revisiones y comentarios: para preguntas si/no sobre textos en aleman (por ejemplo, si un comentario cumple una politica), el modelo devuelve una probabilidad calibrada que puede combinarse con umbrales de revision humana.
- Evaluacion de formularios y encuestas: asignacion de puntuaciones ordenadas a respuestas abiertas segun criterios previos, util para encuestas de satisfaccion o estudios de investigacion social.
- Analisis de decisiones en ciencias sociales: el dataset de origen (`decisions-de`) apunta a preguntas del tipo "que quiere hacer esta persona", por lo que encaja en estudios sobre intenciones declaradas en aleman.
- Clasificacion en pipelines de datos con bajos recursos: al ser un encoder de 322M, puede ejecutarse en CPU con `laya` y servir como paso de etiquetado dentro de un pipeline batch.
- Moderacion asistida: juicios si/no sobre contenido en aleman con la advertencia expresa de no usar el modelo para decisiones autonomas de alto riesgo sin validacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (acuerdo top-1 con la opcion de mayor probabilidad, checkpoints nativos):

| Evaluacion en aleman | Casos | Laya Multilingual | V4 |
|---|---:|---:|---:|
| Test retenido de fuentes familiares | 2.335 | 48,01% | 69,89% |
| Circa, SpaceNLI, SpartQA, StepGame (transferencia) | 400 | 19,75% | 24,25% |
| ARC, BoolQ, DBpedia, SNLI (transferencia) | 400 | 61,00% | 63,00% |
| Test sintetico posterior al entrenamiento | 200 | no disponible | 141 correctas (+ 138 con opciones invertidas, 127 en ambos ordenes) |

Las dos suites de transferencia mantienen fuera configuraciones de origen del entrenamiento en aleman, pero ya eran conocidas durante el desarrollo, por lo que la evidencia sobre tareas nuevas es limitada. El test sintetico utilizo solo cuatro plantillas.

## Requisitos de hardware

- El modelo tiene 322M de parametros; la model card muestra un ejemplo de ejecucion con `device="cpu"`, por lo que la inferencia en CPU es viable.
- Repo de 1,3 GB en safetensors en FP32; en FP16/BF16 los pesos rondarian los 650 MB (estimacion, no confirmada en la documentacion).
- No se han publicado requisitos de VRAM ni throughputs especificos.
- No se especifican GPU recomendadas; al ser un encoder, cabe con holgura en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPUs modernas.
- Despliegue mediante la libreria `laya==0.6.0`, `transformers==5.27.1` y `huggingface_hub`; no se documenta integracion con vLLM, llama.cpp, Ollama o TGI.
- El primer uso requiere acceso a internet para descargar el tokenizer desde `convaiinnovations/laya-multilingual` (revision `d271d5625fc09acfb6e28398584275fdbec9134f`), con verificacion de hash SHA-256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| laya-german V4 | 321.908.998 | 512 tokens | Clasificacion y decision en aleman | Apache 2.0 (pesos) |
| Laya Multilingual | no disponible | no disponible | Decision multilingue | no disponible |
| mmBERT-base | no disponible | no disponible | Encoder base | MIT |
| Alternativas alemanas de clasificacion (p. ej. XLM-R, GBERT) | no disponible | no disponible | Clasificacion de texto | no disponible |

En la model card solo se compara V4 con Laya Multilingual en las tres suites de evaluacion anteriores (69,89% frente a 48,01% en el test retenido). No se proporcionan datos de modelos de clasificacion alemanes comparables.

## Limitaciones y advertencias

- No genera texto libre; cualquier uso que requiera respuestas abiertas no es adecuado.
- Los datos de entrenamiento incluyen traducciones, plantillas repetidas y distribuciones de profesor, lo que limita la representatividad del aleman natural.
- La confianza puede variar segun el dominio; la calibracion se valido sobre 880 casos si/no legacy y 700 filas V4, pero no es universal.
- Evitar decisiones autonomas de alto riesgo y politicas de escalado sin validar.
- Validar siempre con entradas nativas en aleman y comprobar el efecto del orden de las opciones antes de desplegar.
- El rendimiento en otros idiomas no se ha evaluado.
- Los ejemplos de entrenamiento pueden estar repletos de plantillas sinteticas; el test sintetico solo cubre cuatro plantillas.
- El repositorio no distribuye archivos de tokenizer ni registros de entrenamiento; el tokenizer proviene de mmBERT y esta sujeto a los terminos de Gemma de Google y su politica de uso prohibido. La licencia Apache 2.0 del repo no cubre esos activos.
- Es una adaptacion comunitaria no oficial.
- El modelo depende de versiones concretas de librerias (`laya==0.6.0`, `transformers==5.27.1`) y de un hash de tokenizer especifico, lo que puede romper la reproducibilidad si cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fnwbr/laya-german
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Encoder mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset decisions-de: https://huggingface.co/datasets/johannhartmann/decisions-de
- Dataset JevAlt: https://huggingface.co/datasets/eschatialabs/jevalt-data
- Terminos de Gemma (tokenizer): https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Licencia Apache 2.0: https://huggingface.co/fnwbr/laya-german/blob/main/LICENSE
- Atribuciones: https://huggingface.co/fnwbr/laya-german/blob/main/ATTRIBUTIONS.md
- Avisos upstream: https://huggingface.co/fnwbr/laya-german/blob/main/NOTICE
