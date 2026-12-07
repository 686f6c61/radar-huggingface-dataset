# Hebrish/Parakeet-TDT-0.6B-v2-Tech-And-Accent

## Resumen

Parakeet-TDT-0.6B-v2-Tech-And-Accent es un ajuste fino (fine-tune) del modelo de reconocimiento automatico del habla NVIDIA Parakeet-TDT-0.6B-v2, publicado por el usuario Hebrish en Hugging Face. El modelo parte de la arquitectura FastConformer-TDT de NVIDIA, con aproximadamente 618 millones de parametros, y esta especializado en la transcripcion de dictado en ingles con vocabulario tecnico y adaptacion a acentos, incluyendo el ingles irlandes. Se distribuye tanto en formato NeMo nativo como en ONNX y GGUF, lo que facilita su despliegue en distintos entornos de inferencia.

La relevancia de este ajuste radica en su enfoque practico: mejora la transcripcion de terminos tecnicos y de nombres propios que los modelos ASR generalistas suelen deformar, y refuerza el rendimiento sobre acentos no estadounidenses. El entrenamiento se realizo sobre un dataset propio (Parakeet-V2-Blend-No-Hebrew) combinado con corpus publicos como LibriSpeech y un conjunto de frases leidas de dominio publico.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es CC-BY-4.0, lo que permite uso comercial con atribucion. El modelo solo declara soporte para ingles y esta pensado para dictado y transcripcion, no como un sistema ASR multilingue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | 617.869.958 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y GGUF, sin detalle de variantes) |
| Idiomas soportados | Ingles (en), con enfasis en acentos y vocabulario tecnico |
| Licencia | CC-BY-4.0 |
| Formato de pesos | NeMo nativo, ONNX, GGUF |
| Tamano del repositorio | 5,6 GB |
| Modelo base | nvidia/parakeet-tdt-0.6b-v2 |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura FastConformer de NVIDIA, un encoder convolucional-aumentado de tipo transformer optimizado para audio, combinado con un decodificador TDT (Token-and-Duration Transducer). La decodificacion TDT predice conjuntamente el token emitido y su duracion, lo que reduce el numero de pasos de decodificacion y mejora la eficiencia frente a los transductores clasicos. El modelo base Parakeet-TDT-0.6B-v2 es un sistema ASR en ingles de ~0,6 mil millones de parametros entrenado por NVIDIA sobre grandes volumenes de audio.

El ajuste fino se realizo sobre el dataset Hebrish/Parakeet-V2-Blend-No-Hebrew, una mezcla propia orientada a vocabulario tecnico y adaptacion de acentos, complementada con danielrosehill/Read-Aloud-Voice-Sentences y openslr/librispeech_asr. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta de la mezcla ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en ASR). Tampoco se detallan innovaciones adicionales mas alla de las propias del modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles con salida de transcripcion.
- Mejora en vocabulario tecnico: terminos de ingenieria, informatica y nombres propios.
- Adaptacion a acentos, con mencion explicita al ingles irlandes.
- Orientado a dictado: transcripcion de voz a texto en flujos de escritura.
- Exportacion a ONNX y GGUF para inferencia en distintos runtimes.
- No se declara soporte de tool calling, function calling ni comportamiento agentico.
- No se declara capacidad multilingue mas alla del ingles.
- No se declara vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Dictado tecnico para desarrolladores: transcripcion de notas de voz con terminologia de programacion, nombres de librerias y comandos, donde el ajuste sobre vocabulario tecnico reduce errores frente a modelos generalistas.
- Documentacion por voz en entornos de ingenieria: conversion de explicaciones habladas en borradores de documentacion o tickets, aprovechando la adaptacion al lexico especializado.
- Subtitulado de reuniones tecnicas en ingles: transcripcion de sesiones de arquitectura o retrospectivas donde aparecen siglas y terminos de dominio.
- Atencion al cliente con agentes irlandeses o acentos no estadounidenses: el ajuste de acento mejora la tasa de acierto en centros de contacto con plantillas de habla no estandar.
- Investigacion en ASR: modelo de referencia para experimentos de adaptacion de hablante y evaluacion de fine-tuning sobre FastConformer-TDT.
- Despliegue ligero en local: los formatos ONNX y GGUF permiten integrar el modelo en aplicaciones de escritorio o servidores modestos sin depender de la pila NeMo completa.
- Evaluacion comparativa de acentos: banco de pruebas para medir degradacion de WER entre acentos britanicos, irlandeses y estadounidenses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~618 millones de parametros, la inferencia en precision completa requiere del orden de 2,5 a 3 GB; en cuantizaciones de 8 bits o inferiores puede situarse por debajo de 1,5 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o L40S para despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes.
- Opciones de despliegue: NeMo Toolkit (ruta nativa), ONNX Runtime para los pesos ONNX, llama.cpp u otros runtimes compatibles con GGUF para los pesos GGUF. No se confirma soporte especifico de vLLM o TGI, orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formatos | Licencia | Acceso |
|---|---|---|---|---|---|
| Hebrish/Parakeet-TDT-0.6B-v2-Tech-And-Accent | ~618 M | Ingles (acentos) | NeMo, ONNX, GGUF | CC-BY-4.0 | Restringido (gated) |
| nvidia/parakeet-tdt-0.6b-v2 | ~600 M | Ingles | NeMo | CC-BY-4.0 | Publico |
| OpenAI Whisper large-v3 | ~1550 M | Multilingue | PyTorch, ONNX, GGUF | MIT | Publico |
| Distil-Whisper large-v3 | ~756 M | Multilingue (subconjunto) | PyTorch, ONNX | MIT | Publico |

El ajuste de Hebrish se diferencia del modelo base de NVIDIA por su especializacion en vocabulario tecnico y acentos, a costa de un acceso restringido y una licencia con atribucion. Frente a Whisper, ofrece menor tamano y una arquitectura transducer mas adecuada para streaming, pero pierde cobertura multilingue.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion en castellano u otros idiomas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face y disponer de cuenta autenticada.
- Licencia CC-BY-4.0: el uso comercial es posible, pero exige atribucion al autor y al modelo base.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comun en modelos transducer.
- El ajuste sobre un dataset propio y de dominio especifico puede degradar el rendimiento en dominios alejados del tecnico o del dictado.
- No se documentan sesgos demograficos ni de acento mas alla de la mencion al ingles irlandes; conviene evaluar con muestras propias antes de produccion.
- No hay datos publicados de WER ni de benchmarks que permitan validar las mejoras declaradas.
- La ventana de contexto de audio no esta documentada; para audios largos sera necesario segmentar.
- El repositorio tiene muy pocas descargas y ningun like, lo que sugiere escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Hebrish/Parakeet-TDT-0.6B-v2-Tech-And-Accent
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset de ajuste: https://huggingface.co/datasets/Hebrish/Parakeet-V2-Blend-No-Hebrew
- Dataset complementario: https://huggingface.co/datasets/danielrosehill/Read-Aloud-Voice-Sentences
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- DOI: https://doi.org/10.57967/hf/11115
