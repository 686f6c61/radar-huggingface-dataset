# AndreasHolm/edda-v1.0-duo

## Resumen

Edda v1.0 duo es un modelo de reconocimiento automatico del habla (ASR) para danes, publicado por AndreasHolm en Hugging Face. Se trata de un ensemble construido sobre dos modelos base de OpenAI: `openai/whisper-large-v3` y `openai/whisper-large-v3-turbo`, segun indican las etiquetas y los metadatos de modelo base del Hub. El modelo declara la arquitectura personalizada `edda_duo` y requiere `custom_code` para cargarse con Transformers.

El repositorio ocupa 4,7 GB y los metadatos del Hub registran 2.352.368.640 parametros en los pesos completos. La model card es practicamente un marcador de posicion ("Coming soon"), por lo que no hay informacion publicada sobre datos de entrenamiento, proceso de ensemble, metricas ni condiciones de licencia. Es relevante para desarrolladores que necesiten transcripcion de audio en danes y quieran evaluar alternativas ajustadas al idioma, pero debe tratarse como un modelo sin documentacion tecnica verificable en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble basado en Whisper (`edda_duo`, codigo personalizado); modelos base `openai/whisper-large-v3` y `openai/whisper-large-v3-turbo` |
| Parametros totales | 2.352.368.640 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper large-v3 trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Danes (`da`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (libreria `transformers`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo se presenta como un ensemble de dos variantes de Whisper: `whisper-large-v3` y `whisper-large-v3-turbo`. Whisper es un transformer encoder-decoder para ASR que procesa audio en ventanas de 30 segundos y genera transcripciones token a token. El tag `custom_code` y el identificador de arquitectura `edda_duo` indican que la combinacion de ambos modelos se implementa mediante codigo propio incluido en el repositorio, no mediante una clase estandar de Transformers.

No hay informacion publicada sobre el numero de tokens o horas de audio utilizadas, la composicion del dataset, el metodo de fusion de salidas del ensemble ni si hubo ajuste fino supervisado adicional. La unica referencia a datos es el credito a MOSEL (`FBK-MT/mosel`, CC BY 4.0) por la puntuacion y las mayusculas de parte de las transcripciones de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en danes (`automatic-speech-recognition`).
- Transcripcion de audio con puntuacion y mayusculas, segun la referencia al dataset MOSEL en la model card.
- Combinacion de dos modelos Whisper (large-v3 y large-v3-turbo) mediante un esquema de ensemble definido por el autor.
- Soporte de carga via `transformers` con `trust_remote_code=True`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y llamadas en danes: el modelo puede convertir audio de reuniones en texto con puntuacion, aprovechando que el ensemble combina un modelo grande y una variante turbo para equilibrar calidad y coste computacional.
- Subtitulado de contenido audiovisual en danes: generacion de subtitulos a partir de videos o podcasts en danes, con un pipeline de ASR estandar de Hugging Face.
- Actas automaticas de servicios publicos o atencion ciudadana: transcripcion de grabaciones de llamadas o sesiones en danes para su posterior indexacion y busqueda.
- Investigacion linguistica sobre danes hablado: generacion de corpus transcritos a partir de grabaciones para analisis fonetico, lexico o de variacion dialectal.
- Accesibilidad: conversion de audio en danes a texto para personas con discapacidad auditiva en entornos donde el danes es la lengua principal.
- Prototipado de asistentes de voz en danes: uso del modelo como componente ASR en un pipeline de reconocimiento de intenciones, siempre que se valide su latencia y precision antes de produccion.
- Evaluacion comparativa de ensembles ASR: el repositorio sirve como referencia para estudiar como combinar Whisper large-v3 con la variante turbo en un idioma de bajos recursos relativos como el danes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, los pesos suman 2.352.368.640 parametros; en precision FP16 el peso bruto ronda los 4,7 GB, a lo que hay que sumar la memoria de activaciones y el coste de ejecutar dos modelos Whisper en el ensemble.
- GPU recomendadas: no especificadas por el autor. Por el tamano de los modelos base (Whisper large-v3, ~1.550 M de parametros; large-v3-turbo, ~809 M), se necesita al menos una GPU con 8-16 GB de VRAM para inferencia en FP16, y mas si se cargan ambos modelos simultaneamente.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090), aunque no hay datos confirmados por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al ser un modelo de audio, los backends habituales de LLM no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edda v1.0 duo | 2.352.368.640 (ensemble) | No disponible (Whisper: ventanas de 30 s) | Danes | No disponible | Hugging Face, requiere `custom_code` |
| openai/whisper-large-v3 | ~1.550 M | Ventanas de 30 s | Multilingue (incluye danes) | MIT (segun el repositorio de OpenAI) | Hugging Face, transformers |
| openai/whisper-large-v3-turbo | ~809 M | Ventanas de 30 s | Multilingue (incluye danes) | MIT (segun el repositorio de OpenAI) | Hugging Face, transformers |
| Modelos ASR especificos para danes | No disponible | No disponible | Danes | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La model card solo contiene el texto "Coming soon", por lo que no hay documentacion de entrenamiento, evaluacion ni uso previsto.
- La licencia no esta declarada; no se puede asumir uso comercial sin consultar al autor.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Es un ensemble de dos modelos, por lo que el coste de inferencia y la memoria necesaria son mayores que los de un unico Whisper large-v3-turbo.
- Solo declara soporte para danes; no hay evidencia de comportamiento en otros idiomas.
- No hay datos de sesgos, tasas de alucinacion ni robustez frente a ruido o acentos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion registrada en el Hub (2026-12-16) es posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AndreasHolm/edda-v1.0-duo
- Modelo base 1: https://huggingface.co/openai/whisper-large-v3
- Modelo base 2: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset citado (MOSEL): https://huggingface.co/datasets/FBK-MT/mosel
