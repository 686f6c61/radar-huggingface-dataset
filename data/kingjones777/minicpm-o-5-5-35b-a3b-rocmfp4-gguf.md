# kingjones777/MiniCPM-o-5.5-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-o 5.5 35B-A3B en formato ROCmFP4 GGUF es una cuantizacion de un modelo omni (any-to-any) de arquitectura Mixture-of-Experts desarrollado originalmente por OpenBMB, publicada por el usuario kingjones777. El modelo base, openbmb/MiniCPM-o-5_5, combina texto, razonamiento, llamadas a herramientas, vision, escucha de audio y sintesis de voz (TTS) en un unico modelo, y esta cuantizacion lo adapta para ejecutarse en GPUs AMD con arquitectura gfx1151 (Strix Halo).

La relevancia de esta publicacion radica en su enfoque de despliegue local: el archivo FAST ocupa 20,2 GB y esta pensado para ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada mediante el runtime Super Roc, con modulos auxiliares (audio, vision, voces y un draft model para decodificacion especulativa) empaquetados en el mismo repositorio para simplificar la descarga. El autor reporta hasta 2.852 tok/s de lectura y 114 tok/s de generacion en codigo, con latencias de primera respuesta hablada de aproximadamente 0,7 segundos.

El modelo se distribuye con licencia Apache-2.0, la misma del modelo original, e incluye cuatro voces sinteticas inventadas creadas con Qwen3-TTS VoiceDesign.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer, segun el modelo base MiniCPM-o 5.5) |
| Parametros totales | 35B (segun la nomenclatura 35B-A3B del nombre del modelo; el conteo exacto no esta verificado en el repo) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | 131.072 tokens (segun el ejemplo de arranque de la model card) |
| Tipos de cuantizacion | ROCmFP4 (FAST, 20,2 GB); F16 para modulos de audio y vision; Q8_0 para el draft model |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas archivo `.recipe.json` para el runtime Super Roc) |

## Arquitectura y entrenamiento

El modelo base MiniCPM-o 5.5 de OpenBMB es una arquitectura Mixture-of-Experts orientada a procesamiento any-to-any: recibe y produce texto, imagenes y audio. Incluye modulos separados para audicion (`MiniCPM-o-5_5-audio-F16.gguf`, 0,6 GB) y vision (`MiniCPM-o-5_5-vision-F16.gguf`, 1,1 GB), ambos tomados sin cambios del repositorio oficial de OpenBMB.

Esta publicacion concreta aplica una cuantizacion ROCmFP4 sobre los pesos del modelo principal, generando el archivo FAST de 20,2 GB, y anade un draft model en Q8_0 (`dspark-MiniCPM-o-5_5-VL-only-Q8_0.gguf`, 0,4 GB) del repositorio openbmb/MiniCPM-o-5_5-VL-only-DSpark-gguf para decodificacion especulativa. El runtime Super Roc, version 0.29.0 o superior, gestiona la carga de los modulos y la ejecucion en hardware AMD gfx1151.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el procedimiento de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think activables mediante `reasoning_effort: "high"`).
- Soporte de tool calling segun el autor: 96 de 96 pruebas superadas con thinking activado.
- Tareas cortas de codigo: 60 de 60 segun el autor (15 tareas, dos rondas con thinking on y off).
- Capacidad de vision: procesamiento de imagenes mediante `image_url`.
- Capacidad de audio de entrada: transcripcion de audio WAV mono a 16 kHz enviado como `input_audio`.
- Sintesis de voz (TTS): generacion de audio hablado con voces intercambiables (maya, james, zoe, marcus y la voz por defecto de OpenBMB).
- Endpoint compatible con `/v1/chat/completions` con modalidades `text` y `audio`, y endpoint `/v1/audio/speech`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional por voz en local: el modelo puede recibir audio WAV como entrada y responder con audio sintetizado, con una latencia de primera respuesta hablada de alrededor de 0,7 segundos en Ryzen AI Max+ 395, lo que permite construir asistentes de voz sin depender de APIs externas.
- Generacion de codigo asistida en el editor: el modelo reporta 60 de 60 en tareas cortas de codigo y tasas de generacion de hasta 114 tok/s en codigo a 4K y 93,3 tok/s a 32K, adecuado para autocompletado y refactorizaciones pequeñas integradas en flujos de desarrollo.
- Automatizacion con llamadas a herramientas: el soporte de tool calling (96 de 96 pruebas segun el autor) permite construir agentes que consulten APIs, ejecuten funciones o encadenen pasos con intervencion de herramientas.
- Lectura de documentos con imagenes: el modulo de vision de 1,1 GB permite extraer informacion de capturas, documentos escaneados o diagramas enviados como `image_url`.
- Narracion de texto a audio: el endpoint `/v1/audio/speech` permite generar locuciones con cuatro voces sinteticas para audiolibros, avisos o contenido accesible.
- Despliegue todo-en-uno en estaciones con GPU AMD: el repositorio empaqueta pesos, modulos de audio/vision, voces y draft model para ejecutar el stack completo en una maquina con Ryzen AI Max+ 395 y 128 GB de memoria unificada mediante Super Roc.
- Prototipado de aplicaciones any-to-any: la API compatible con OpenAI permite sustituir servicios en la nube por un modelo local con licencia Apache-2.0 en entornos de pruebas.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). La model card incluye unicamente metricas propias de velocidad en Super Roc 0.29.0 con el draft model activado, sobre Ryzen AI Max+ 395 (gfx1151) con 128 GB, una peticion a la vez y cache vacia:

| Prompt / generacion (tok/s) | Prosa, 4K | Codigo, 4K | Prosa, 32K | Codigo, 32K |
|---|---:|---:|---:|---:|
| FAST | 2.852 / 65,1 | 2.744 / 114,0 | 2.469 / 60,4 | 2.335 / 93,3 |

El autor tambien reporta 96/96 en tool calls (thinking on) y 60/60 en tareas cortas de codigo, sin detallar el conjunto de pruebas.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo FAST ocupa 20,2 GB; sumando modulos de audio (0,6 GB), vision (1,1 GB), habla (1,8 GB), voces (aproximadamente 0,5 GB cada una) y draft model (0,4 GB), el total ronda los 25 GB.
- Hardware de referencia: Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada, ejecutando Super Roc 0.29.0 o superior.
- GPU compatibles: el runtime esta orientado a ROCm/gfx1151; no se indica compatibilidad con GPUs NVIDIA ni con otras arquitecturas AMD en la informacion proporcionada.
- Opciones de despliegue: Super Roc (`superroc serve ... llm`), con parametro `--context 131072` y `--recipe`. El formato GGUF abre la posibilidad de otros runtimes GGUF, pero no se documenta su uso en esta model card.
- Latencia y rendimiento: lectura de hasta 2.852 tok/s y generacion de 60-114 tok/s en la maquina de referencia; primera respuesta hablada en aproximadamente 0,7 segundos, salvo la primera peticion, que carga la voz y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 35B-A3B ROCmFP4 (este) | 35B totales, 3B activos (no verificado) | 131.072 | Texto, vision, audio in/out, tool calling | Apache-2.0 | GGUF para Super Roc / gfx1151 |
| openbmb/MiniCPM-o-5_5 (base) | 35B-A3B | no disponible | Texto, vision, audio in/out | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B ROCmFP4 | 35B-A3B | no disponible | Orientado a tareas de agente largas segun el autor | no disponible | GGUF para Super Roc |
| openbmb/MiniCPM-o-5_5-gguf | 35B-A3B | no disponible | Texto, vision, audio | Apache-2.0 | GGUF oficial |

Datos de benchmarks comparativos entre estos modelos: no se han publicado resultados de benchmarks en la informacion disponible.

## Limitaciones y advertencias

- Exactitud de parametros: la informacion advierte de que el alcance del recuento de parametros (35B-A3B) no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- Idiomas: la model card no declara idiomas soportados; el rendimiento en castellano u otros idiomas distintos del ingles no esta documentado.
- Rendimiento dependiente del hardware: las cifras de velocidad se midieron exclusivamente en Ryzen AI Max+ 395 con Super Roc; en otro hardware ROCm o en otros runtimes GGUF el rendimiento puede variar sustancialmente.
- Compatibilidad limitada: el flujo de despliegue documentado exige Super Roc 0.29.0 o superior y GPU gfx1151; no se indica soporte para CUDA ni para otras arquitecturas.
- Riesgo de alucinacion: no se documenta; como en cualquier modelo de lenguaje, no hay garantia de exactitud factual.
- Voces sinteticas: las cuatro voces adicionales son inventadas, diseñadas con Qwen3-TTS VoiceDesign; no corresponden a personas reales.
- Escasez de evaluacion externa: el repositorio tiene 0 descargas y 0 likes, y las evaluaciones (tool calls, codigo, velocidad) son autocontenidas del autor y no se han validado por terceros.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de los archivos derivados de OpenBMB y del runtime Super Roc empleado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiniCPM-o-5.5-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF oficial de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Draft model oficial: https://huggingface.co/openbmb/MiniCPM-o-5_5-VL-only-DSpark-gguf
- Runtime Super Roc: https://github.com/kingjones30/superroc/releases/tag/v0.29.0
- Qwen3-TTS VoiceDesign (usado para crear las voces): https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Qwen4 35B ROCmFP4 (modelo hermano del autor): https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
