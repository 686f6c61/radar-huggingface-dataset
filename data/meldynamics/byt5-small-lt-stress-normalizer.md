# meldynamics/byt5-small-lt-stress-normalizer

## Resumen

byt5-small-lt-stress-normalizer es un modelo de generacion de texto especializado en la normalizacion de acentos y estrés del lituano, desarrollado por meldynamics. Se trata de un ajuste fino (fine-tune) de google/byt5-small, un transformer encoder-decoder byte-level de 299,6 millones de parametros, orientado a resolver un problema muy concreto: anadir marcas de acento y estrés a texto lituano plano para su uso en sistemas de sintesis de voz (TTS) y normalizacion de texto.

El modelo no es un asistente generalista: su unico cometido es transformar texto lituano sin acentuacion en su forma acentuada correcta, ademas de realizar normalizacion inversa de texto (conversion de numeros escritos a su lectura con estrés). Es relevante porque el lituano es un idioma con escasos recursos para este tipo de tarea, y un modelo dedicado de tamano pequeno (3,6 GB en el repositorio) permite despliegues locales economicos.

El autor lo describe explicitamente como un proyecto de sandbox y no como un normalizador listo para produccion. Las metricas publicadas corresponden a concordancia con etiquetas automaticas del corpus, no a precision verificada por humanos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, byte-level T5) |
| Parametros totales | 299.637.760 (~300 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion GGUF no declarada) |
| Idiomas soportados | Lituano (lt) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta caracteristica es especialmente adecuada para el lituano, ya que el vocabulario de bytes cubre sin fragmentaciones inesperadas los caracteres diacriticos lituanos (ą, ę, į, ų, č, š, ž y las marcas de acento). Al ser un modelo encoder-decoder, la tarea se formula como texto a texto: se introduce la frase sin acentos y se obtiene la frase acentuada.

El ajuste fino se realizo sobre dos datasets del mismo autor: meldynamics/lt-stress-normalization-corpus y meldynamics/lt-stressed-corpus. Segun la model card, parte de los datos de entrenamiento son pasajes y frases reales ajenos al corpus, revisados por un asistente LLM (algunos solo por muestreo), y 1.897 frases fueron escritas directamente por dicho asistente. No se documentan datos sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO.

## Capacidades

- Normalizacion de estrés y acentuacion en lituano: anade marcas de acento a palabras lituanas sin acentuar.
- Normalizacion inversa de texto (ITN): convierte numeros escritos en su lectura oral con estrés (cantidades, fechas, precios, numeros grandes, numeros medicos).
- Generacion de texto a texto con ByT5 byte-level, lo que le permite procesar cualquier cadena de bytes lituanos sin errores de tokenizacion.
- Orientado a pipelines de TTS: prepara texto lituano para sintesis de voz con pronunciacion correcta.
- Procesamiento de frases legales, parlamentarias, medicas y de nombres propios (segun los conjuntos de evaluacion publicados).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- No soporta otros idiomas distintos del lituano.

## Casos de uso

- Sintesis de voz (TTS) en lituano: el modelo acentua el texto plano antes de enviarlo al motor TTS, permitiendo que el sintetizador coloque el estrés en la silaba correcta y mejore la inteligibilidad. Apto por su especializacion y su bajo coste de despliegue.
- Normalizacion de contenido editorial para lectura: conversion de articulos, noticias o libros electronicos lituanos sin acentos a la forma acentuada antes de su publicacion en formatos accesibles o para lectores de pantalla.
- Preprocesado de expedientes legales: la evaluacion sobre pares legales (94,25 % de coincidencia exacta en frases reales) indica que el modelo puede usarse como ayuda en la preparacion de textos legales lituanos para su lectura en voz alta, con revision humana posterior.
- Lectura de documentos parlamentarios y fechas: el modelo convierte fechas y cifras en su lectura oral lituana con estrés, util en sistemas de archivo o de accesibilidad para actas parlamentarias.
- Normalizacion de cantidades y precios en comercio electronico: conversion de importes escritos ("apie" amounts, precios de relojes) a su lectura hablada, para asistentes de voz o catalogos leidos.
- Preparacion de contenido medico para lectura: la evaluacion sobre numeros medicos (96,95 % de coincidencia exacta) sugiere utilidad como paso previo en la conversion de registros medicos a voz, siempre con supervision humana.
- Investigacion sobre modelos byte-level especializados: por su tamano reducido y su foco en una tarea concreta, sirve como referencia para estudiar fine-tuning de ByT5 en idiomas con recursos limitados.

## Benchmarks y rendimiento

Datos declarados por el autor (concordancia con etiquetas automaticas del corpus; ninguna cifra verificada por humanos):

| Tarea / conjunto | Filas | Coincidencia exacta por frase (%) | Precision por palabra con estrés y ortografia correctos (%) |
|---|---|---|---|
| Corpus test split | No disponible | 95,42 | 99,61 |
| Numeros escritos (itn_eval) | No disponible | 78,65 | 98,67 |
| Frases reales: apie amounts | 14 | 92,86 | No disponible |
| Frases reales: cc0 sentences | 193 | 85,49 | No disponible |
| Frases reales: clock price | 511 | 92,37 | No disponible |
| Frases reales: legal pairs | 174 | 94,25 | No disponible |
| Frases reales: large quantity | 274 | 80,29 | No disponible |
| Frases reales: liepa numbers | 197 | 93,40 | No disponible |
| Frases reales: medical numbers | 197 | 96,95 | No disponible |
| Frases reales: parliament dates | 140 | 75,00 | No disponible |
| Frases reales: surname passages | 150 | 94,67 | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,2-2,5 GB en punto flotante de 16 bits segun el tamano de los pesos (299,6 M de parametros) y el overhead de activaciones; menor con cuantizacion en 8 o 4 bits.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM resulta suficiente; modelos como GTX 1660, RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), Text Generation Inference (tags de inference endpoints compatibles); llama.cpp u Ollama no estan verificados para este modelo, ya que no se distribuyen pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| byt5-small-lt-stress-normalizer | 299,6 M | No disponible | Estrés y normalizacion lituana | CC-BY-SA-4.0 |
| google/byt5-small (base) | 299,6 M | No disponible | T5 multilingue byte-level generico | Apache 2.0 (modelo base) |
| Otros modelos lituanos de TTS/acentuacion | No disponible | No disponible | No disponible | No disponible |

No hay modelos comparables directamente documentados en la informacion proporcionada; el autor no publica comparativa frente a alternativas.

## Limitaciones y advertencias

- Proyecto de sandbox: el autor advierte explicitamente de que no es un normalizador listo para produccion.
- Metricas no verificadas: todas las puntuaciones corresponden a concordancia con etiquetas automaticas, no a precision revisada por humanos. Los mapeos numericos del corpus de entrenamiento no han pasado una auditoria completa de publicacion.
- Datos de entrenamiento parcialmente sinteticos: parte de las frases fueron generadas o revisadas por un asistente LLM (1.897 escritas por el propio LLM) y muchas no fueron comprobadas por personas. Existe riesgo de sesgo y de propagacion de errores.
- Riesgo de alucinacion y de acentuacion incorrecta: en numeros complejos, fechas parlamentarias (75 % de coincidencia) y cantidades grandes (80,29 %), la tasa de fallo exacto por frase es apreciable.
- Cobertura limitada a un idioma: solo lituano; no debe emplearse en otros idiomas.
- Restriccion de licencia: CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia; puede ser un obstaculo para su integracion en productos propietarios.
- Contexto y cuantizaciones no documentados: se desconoce la longitud maxima de contexto soportada con fiabilidad y no hay pesos cuantizados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
- Corpus de normalizacion de estrés lituano: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Corpus acentuado lituano: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
