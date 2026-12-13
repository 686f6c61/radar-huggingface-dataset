# free-palestine/ivrit-ai-whisper-large-v3-turbo-coreml

## Resumen

Este repositorio contiene una conversion a Core ML del modelo de reconocimiento automatico del habla (ASR) `ivrit-ai/whisper-large-v3-turbo`, un ajuste fino en hebreo del Whisper large-v3 turbo de OpenAI. La conversion la ha realizado el usuario `free-palestine` utilizando las herramientas oficiales de Argmax (`whisperkittools`) y esta empaquetada en el formato que carga WhisperKit en iPhone, iPad y Mac. El resultado son tres submodelos Core ML (codificador de audio, decodificador de texto y espectrograma Mel) cuantizados a 4 bits mediante palettizacion, con un tamano en disco de aproximadamente 500 MB (495 MB medidos).

El modelo resuelve el problema de ejecutar un ASR de calidad para hebreo en hardware Apple Silicon, incluyendo dispositivos moviles, sin necesidad de GPU dedicada ni de conexion a servicios en la nube. Al reducir el modelo original de 1,5 GB (Core ML sin cuantizar) a 495 MB, se hace viable el despliegue en telefonos y tablets con memoria limitada, manteniendo una latencia compatible con subtitulado en tiempo real.

Es relevante ahora porque el ecosistema WhisperKit esta madurando y permite inferencia local de Whisper en dispositivos Apple con aceleracion por Neural Engine. Sin embargo, se trata de un lanzamiento preliminar: las cifras de precision y velocidad provienen de una unica grabacion de 92 segundos en un solo Mac y contra una referencia no verificada por humanos, por lo que deben interpretarse como una primera aproximacion y no como un benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 turbo), convertido a Core ML en tres submodelos: AudioEncoder, TextDecoder y MelSpectrogram |
| Parametros totales | no disponible (el modelo base Whisper large-v3 turbo tiene 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por pasada, segun la arquitectura estandar de Whisper) |
| Tipos de cuantizacion | 4 bits con palettizacion (`--allowed-nbits 4 --force-recipe-nbits`); existe tambien una version Core ML sin cuantizar de 1,5 GB |
| Idiomas soportados | hebreo unicamente (el idioma debe fijarse explicitamente; la deteccion de idioma esta degradada y la tarea de traduccion ya no funciona) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlpackage` / `.mlmodelc`), estructura de carpetas compatible con WhisperKit |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3 turbo de OpenAI, un transformer encoder-decoder entrenado para transcripcion y traduccion de voz. El modelo original fue sometido a un entrenamiento continuado (continued training) por parte de ivrit-ai para especializarlo en hebreo, partiendo de los pesos de OpenAI. Este repositorio no reentrena ni ajusta el modelo: unicamente convierte los pesos publicados por ivrit-ai de PyTorch a Core ML y los comprime a 4 bits mediante palettizacion. Los ficheros `config.json` y `generation_config.json` se copian sin modificar del repositorio fuente.

La conversion se realizo con `whisperkittools` (commit `84f77a8`) sobre Python 3.12, torch 2.5.0, transformers 4.53.0, coremltools 9.0 y argmaxtools 0.1.23. El comando empleado fue `whisperkit-generate-model` con `--generate-quantized-variants --allowed-nbits 4 --force-recipe-nbits`. El tokenizador es el estandar multilingue de Whisper large-v3, que WhisperKit descarga del Hub si no esta presente en la carpeta. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset, que se describen en la model card del modelo original de ivrit-ai.

## Capacidades

- Transcripcion de voz a texto en hebreo, con salida de marcas de tiempo a nivel de palabra.
- Reconocimiento en tiempo real mediante el decodificador de streaming de WhisperKit (modo `eager`).
- Inferencia local en Apple Silicon con aceleracion por CPU y Neural Engine.
- Ejecucion en iPhone, iPad y Mac mediante WhisperKit.
- No soporta deteccion automatica de idioma fiable (debe fijarse `language: "he"` y `detectLanguage: false`).
- No soporta la tarea de traduccion (se degradó durante el entrenamiento del modelo base).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento ni de vision.

## Casos de uso

- Subtitulado en directo de reuniones y webinars en hebreo: el modelo procesa audio en streaming con una latencia media de 0,92 s y p95 de 2,12 s en un M4, lo que permite mostrar subtitulos sincronizados durante una conferencia o clase.
- Transcripcion de reuniones grabadas en Mac: se puede ejecutar por lotes en local con WhisperKit, sin enviar audio a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Accesibilidad en dispositivos iOS: integracion en aplicaciones de iPhone o iPad para generar subtitulos en tiempo real de conversaciones presenciales o contenido multimedia en hebreo, aprovechando el tamano reducido de 495 MB.
- Notas de voz transcritas en apps de productividad: conversion de grabaciones de audio a texto en hebreo dentro de una app macOS o iOS, con marcas de tiempo para navegar por la transcripcion.
- Archivado y busqueda de contenido audiovisual en hebreo: transcripcion masiva de podcasts o videos para indexacion y busqueda textual, ejecutada en un Mac sin GPU dedicada.
- Investigacion en ASR para hebreo: punto de partida para comparar el rendimiento de variantes cuantizadas frente al modelo sin cuantizar en hardware Apple, aunque con la cautela de que las mediciones publicadas son preliminares.
- Prototipado de asistentes de voz locales: integracion del modelo como componente ASR en un pipeline on-device que combine reconocimiento de voz y procesamiento de lenguaje, sin dependencia de la nube.

## Benchmarks y rendimiento

Los datos disponibles provienen de una unica grabacion de 92 segundos (extracto de un webinar, un hablante masculino), reproducida en streaming en tiempo real con el decodificador `eager` de WhisperKit sobre un Apple M4 con 16 GB y macOS 27.2, usando CPU y Neural Engine. La referencia es un borrador sin verificar hecho con Whisper large-v3, no una transcripcion humana.

| Modelo | WER vs. referencia borrador | Tiempo de decodificacion por pasada (media / p95) | Porcentaje de tiempo real decodificando | Retardo de subtitulo (media / p95) | Memoria pico |
|---|---|---|---|---|---|
| Este modelo (4 bits, 495 MB) | 16,9 % | 0,54 / 0,90 s | 51 % | 0,92 / 2,12 s | 743 MB |
| Mismo modelo, Core ML sin cuantizar (1,5 GB) | 16,9 % | 0,64 / 0,73 s | 59 % | 0,71 / 1,18 s | 1.901 MB |
| Whisper large-v3 turbo, build de Argmax de 632 MB | 12,6 % | 0,63 / 0,77 s | 59 % | 0,71 / 1,25 s | 889 MB |
| Whisper small | 26,8 % | 0,47 / 0,73 s | 44 % | 0,61 / 1,19 s | 683 MB |

Advertencias del propio autor: la referencia favorece al Whisper turbo estandar y penaliza a este ajuste fino, ya que en muchas discrepancias este modelo escribe la ortografia hebrea estandar y el borrador no. Ademas, los resultados corresponden a un solo hablante, una sola maquina y no se han probado otros acentos, ruido ni iPhone/iPad. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM/memoria: 743 MB de memoria pico medida en el M4 para la version de 4 bits; 1.901 MB para la version sin cuantizar.
- GPU/dispositivos recomendados: Apple Silicon (M1 o superior; probado en M4). No se ha probado en M1, iPhone ni iPad, aunque el formato WhisperKit esta disenado para esos dispositivos.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles con Core ML; no aplica a GPU NVIDIA porque el formato es Core ML.
- Opciones de despliegue: WhisperKit (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan Core ML.
- Latencia y throughput: 0,54 s de media por pasada de decodificacion (p95 0,90 s) en el M4, con un 51 % del tiempo real dedicado a decodificar en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (referencia borrador) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ivrit-ai whisper-large-v3-turbo Core ML 4 bits) | no disponible | 30 s por pasada | 16,9 % | Apache-2.0 | Hugging Face, formato Core ML |
| Whisper large-v3 turbo (build de Argmax, 632 MB) | no disponible | 30 s por pasada | 12,6 % | MIT (modelo original OpenAI) | Hugging Face, formato Core ML |
| Whisper small | no disponible | 30 s por pasada | 26,8 % | MIT | Hugging Face, multiples formatos |
| ivrit-ai/whisper-large-v3-turbo (original PyTorch) | no disponible | 30 s por pasada | no disponible | Apache-2.0 | Hugging Face, formato PyTorch |

La comparativa se limita a los modelos medidos en la model card. No se dispone de datos de otros ASR en hebreo (por ejemplo, variantes de ivrit-ai de mayor tamano o modelos comerciales) en la informacion proporcionada.

## Limitaciones y advertencias

- Lanzamiento preliminar: las cifras de precision y velocidad provienen de una unica grabacion de 92 segundos, un solo hablante y una sola maquina; no constituyen un benchmark.
- La referencia de WER es un borrador sin verificar hecho con Whisper large-v3, lo que sesga la comparacion a favor del modelo estandar.
- Solo soporta hebreo; la deteccion de idioma esta degradada y la traduccion no funciona, por lo que hay que fijar el idioma explicitamente.
- No probado en otros hablantes, acentos, condiciones de ruido, M1, iPhone ni iPad.
- El retardo de subtitulo en el percentil 95 (2,12 s) es mayor que en la version sin cuantizar; no se ha determinado si se debe a la compresion o a ruido entre ejecuciones.
- La prueba de paridad del decodificador de texto de `whisperkittools` fallo para este modelo (PSNR de logits de 17,5 dB, coincidencia de argmax del 0 %), lo que indica una discrepancia entre la reimplementacion del decodificador en WhisperKit y el decodificador de Hugging Face sobre entradas sinteticas; conviene validar la calidad de transcripcion en produccion.
- El repositorio no es una publicacion oficial de ivrit-ai, OpenAI ni Argmax; las preguntas sobre el comportamiento del modelo deben dirigirse a la model card original.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y del tokenizador de Whisper.
- Riesgo de alucinacion y errores en terminos tecnicos extranjeros (el autor documenta un fallo con el termino "kinesiology").

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/free-palestine/ivrit-ai-whisper-large-v3-turbo-coreml
- Modelo base (ivrit-ai): https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Codigo de entrenamiento de ivrit-ai: https://github.com/ivrit-ai/asr-training
- Herramienta de conversion (Argmax): https://github.com/argmaxinc/whisperkittools
- WhisperKit: https://github.com/argmaxinc/WhisperKit
