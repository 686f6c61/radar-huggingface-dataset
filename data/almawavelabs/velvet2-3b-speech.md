# AlmawaveLabs/Velvet2-3B-Speech

## Resumen

Velvet2-3B-Speech es un modelo multimodal audio-texto desarrollado por AlmawaveLabs, el laboratorio de IA de la empresa italiana Almawave. Se construye mediante fine-tuning del modelo de lenguaje Velvet2-3B (3.000 millones de parametros nominales, 4.550 millones reales segun safetensors) para anadirle capacidad de procesar audio directamente, sin necesidad de un pipeline ASR separado. El resultado es un unico modelo capaz de transcribir voz, responder preguntas formuladas oralmente y resumir contenido hablado.

La relevancia del modelo esta en su enfoque de speech-native LLM: en lugar de encadenar un sistema de reconocimiento automatico del habla con un LLM de texto, Velvet2-3B-Speech integra ambas capacidades en una sola red, lo que reduce la latencia y los errores de propagacion entre etapas. Esta disenado principalmente para italiano e ingles, aunque declara soporte para portugues, espanol, aleman y frances.

Con licencia Apache 2.0 y pesos en safetensors, es un modelo atractivo para despliegues en produccion con requisitos de privacidad (inferencia local) y para investigacion en habla multilingue. El acceso esta restringido en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (fine-tuning de Velvet2-3B con encoder de audio; detalles exactos no disponibles) |
| Parametros totales | 4.553.887.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | en, it, pt, es, de, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-text-to-text |
| Modelo base | AlmawaveLabs/Velvet2-3B |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

Velvet2-3B-Speech parte de Velvet2-3B, un LLM transformer decoder-only de Almawave entrenado principalmente con datos en italiano e ingles. Sobre esa base se anade un modulo de procesamiento de audio y se realiza un fine-tuning supervisado para alinear representaciones acusticas con el espacio de tokens del LLM. El tag `velvet_speech` y la presencia de `custom_code` indican que el modelo requiere codigo propio del repositorio para cargarse con Transformers, probablemente para el encoder de audio y las capas de proyeccion.

No se dispone de informacion publica sobre el numero de tokens de audio utilizados, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si el encoder de audio es un modelo preentrenado (tipo Whisper o wav2vec2) o entrenado desde cero. El modelo se declara como `feature-extraction` y `audio-text-to-text`, lo que sugiere que puede usarse tanto para generar texto a partir de audio como para extraer representaciones internas.

## Capacidades

- Reconocimiento automatico del habla (ASR) en seis idiomas: ingles, italiano, portugues, espanol, aleman y frances.
- Respuesta a preguntas formuladas oralmente (spoken query question answering): el modelo recibe audio con una pregunta y genera la respuesta en texto.
- Resumen de contenido hablado (summarization de audio).
- Procesamiento audio-texto a texto en un unico paso, sin pipeline ASR + LLM separado.
- Extraccion de caracteristicas (feature extraction) del audio para tareas downstream.
- Capacidades de texto heredadas de Velvet2-3B (generacion, comprension lectora), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking o razonamiento explicito: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede convertir audio de reuniones en texto y, al estar integrado con el LLM base, generar directamente un resumen estructurado con acuerdos y tareas, sin necesidad de encadenar dos sistemas.
- Atencion al cliente por voz: integrado en un sistema telefonico, permite transcribir la consulta del usuario y generar una respuesta contextualizada en una sola pasada, reduciendo la latencia frente a pipelines ASR + LLM.
- Subtitulado y transcripcion multilingue: con soporte para seis idiomas, es util para generar subtitulos en contenido audiovisual europeo, especialmente en italiano, portugues y espanol.
- Asistentes de voz para dispositivos edge: con 4.550 millones de parametros, puede cuantizarse y desplegarse en GPUs de consumo o servidores modestos, lo que lo hace viable para asistentes locales con requisitos de privacidad.
- Analisis de llamadas en contact center: transcripcion y resumen automatico de llamadas para control de calidad, deteccion de intencion y generacion de informes, aprovechando el soporte multilingue.
- Accesibilidad: conversion de contenido hablado (podcasts, clases, audiolibros) en texto resumido para personas con discapacidad auditiva.
- Investigacion en speech LLMs: al ser Apache 2.0 y tener un tamano manejable, sirve como base para experimentos de fine-tuning en tareas de audio-texto en lenguas romanicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para los pesos (4.550 millones de parametros), mas el coste del encoder de audio y el KV cache; en la practica, se recomienda al menos 16 GB.
- Cuantizacion a 8 bits: en torno a 5-6 GB de pesos, viable en GPUs de 8-12 GB.
- Cuantizacion a 4 bits: en torno a 3 GB de pesos, aunque la disponibilidad de pesos cuantizados no esta confirmada.
- GPUs recomendadas: A100 40 GB o H100 para produccion de alto throughput; RTX 4090 (24 GB) o L4 (24 GB) para despliegues de una sola GPU; RTX 3090/4080 (16-24 GB) para desarrollo.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas en FP16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: Transformers con `custom_code` (requiere `trust_remote_code=True`); compatible con vLLM y TGI solo si el codigo custom lo permite (no confirmado); llama.cpp/Ollama no confirmado por falta de pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Velvet2-3B-Speech | 4.550 M | no disponible | en, it, pt, es, de, fr | Apache 2.0 | gated |
| Qwen2-Audio-7B-Instruct | 8.200 M aprox. | no disponible | multilingue (amplio) | Apache 2.0 (variante) | abierto |
| Whisper large-v3 | 1.550 M | 30 s por ventana | multilingue | MIT | abierto |
| SALMONN-7B | 7.000 M aprox. | no disponible | multilingue | no comercial | abierto |

Velvet2-3B-Speech se situa en un punto intermedio: mas pequeno que Qwen2-Audio o SALMONN, lo que facilita el despliegue en hardware modesto, pero con un enfoque mas centrado en lenguas europeas (italiano, portugues, espanol). Frente a Whisper, que solo transcribe, Velvet2-3B-Speech anade generacion de respuestas y resumenes en el mismo modelo. La comparacion directa de rendimiento no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar las condiciones del repositorio en Hugging Face antes de descargar los pesos, lo que puede complicar la automatizacion de despliegues.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de usarlo en produccion.
- No se han publicado benchmarks, por lo que el rendimiento real en ASR y QA oral es desconocido y debe validarse en el dominio de uso.
- Sesgos conocidos: no documentados; al entrenarse sobre datos de Almawave, es probable que tenga mejor cobertura del italiano que del resto de idiomas declarados.
- Riesgo de alucinacion: como todo LLM generativo, puede inventar contenido al resumir o responder preguntas sobre audio ambiguo o con ruido.
- Limitaciones de contexto: la longitud maxima de audio procesable no esta documentada; audios largos probablemente requieran segmentacion.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que conviene revisar.
- Soporte de tool calling y agentes no confirmado; no asumir su disponibilidad sin pruebas.
- El modelo base Velvet2-3B esta orientado a italiano e ingles; el soporte de aleman, frances y portugues puede ser limitado en comparacion.

## Enlaces

- Hugging Face: https://huggingface.co/AlmawaveLabs/Velvet2-3B-Speech
- Modelo base: https://huggingface.co/AlmawaveLabs/Velvet2-3B
- Organizacion AlmawaveLabs: https://huggingface.co/AlmawaveLabs
- Web de Almawave: https://www.almawave.com
