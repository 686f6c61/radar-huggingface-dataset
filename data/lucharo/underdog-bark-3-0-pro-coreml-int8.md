# lucharo/underdog-bark-3.0-pro-coreml-int8

## Resumen

Underdog Bark 3.0 Pro Core ML INT8 es una conversion a Core ML en precision de 8 bits del modelo de reconocimiento automatico del habla (ASR) Underdog Bark 3.0 Pro, desarrollado originalmente por Conway Research. La version publicada por el usuario lucharo reduce el tamano del encoder de 1.197 MB a 600 MB mediante cuantizacion simetrica por canal en 8 bits y compila los cuatro submodelos a formato `.mlmodelc`, sin reentrenamiento alguno.

El modelo resuelve transcripcion de voz a texto en ingles sobre macOS, pensado para integrarse en la aplicacion de dictado v2t. Su relevancia practica radica en que permite ejecutar un ASR de calidad en hardware Apple sin depender de la nube, manteniendo una tasa de error de palabra (WER) del 8,6 % identica a la de la version de 16 bits en una evaluacion de 120 clips en ingles.

La arquitectura sigue el esquema de los modelos TDT (Token-and-Duration Transducer) empleados en Parakeet, con preprocesador, encoder, decoder y joint decision como componentes separados. El modelo base esta publicado bajo CC BY 4.0 en la revision `4b5c51e` (15 de octubre de 2026), aunque revisiones posteriores del original pasan a CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), segun la estructura de componentes preprocesador, encoder, decoder y joint decision |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de hasta 15 s y hasta 8 s segun la funcion del encoder) |
| Tipos de cuantizacion | INT8 simetrica por canal en el encoder; el resto de componentes sin cuantizacion documentada |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`) |

## Arquitectura y entrenamiento

El modelo es una conversion, no un entrenamiento nuevo: se parte de la revision `4b5c51e` de ConwayResearch/Underdog-Bark-3.0-Pro y se cuantiza unicamente el encoder a 8 bits por canal en modo simetrico, pasando de 1.197 MB a 600 MB, y se compilan los cuatro componentes (`Preprocessor`, `Encoder_v2`, `Decoder`, `JointDecisionv3`) a `.mlmodelc`. El encoder expone dos funciones: `full15` para audio de hasta 15 segundos y `short8` para hasta 8 segundos. La interfaz de entradas y salidas replica la de Parakeet v3 de FluidInference.

No hay informacion disponible sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas del modelo original mas alla de la propia arquitectura TDT. La model card indica que el modelo base se construyo a partir de modelos de NVIDIA y Moondream, segun el fichero NOTICE.

## Capacidades

- Reconocimiento automatico del habla en ingles (pipeline `automatic-speech-recognition`).
- Transcripcion de clips de audio de hasta 15 segundos con la funcion `full15` del encoder, y de hasta 8 segundos con `short8`.
- Ejecucion local en macOS 15 o posterior mediante Core ML, sin conexion a la nube.
- Integracion en aplicaciones de dictado, como la app v2t del propio autor.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo.
- Soporte multilingue: solo ingles.

## Casos de uso

- Dictado en macOS: la aplicacion v2t usa el modelo para transcribir voz a texto en local, aprovechando la compilacion Core ML para ejecutar en el Neural Engine o GPU de Apple sin enviar audio a servidores externos.
- Transcripcion de notas de voz cortas: la funcion `short8` permite transcribir mensajes de hasta 8 segundos con baja latencia, adecuada para dictado rapido y comandos de voz.
- Accesibilidad: conversion de voz a texto para usuarios con dificultades motoras en aplicaciones de escritorio, con la ventaja de que el modelo cabe en 0,6 GB de disco.
- Procesamiento de reuniones por segmentos: dividiendo el audio en bloques de hasta 15 segundos, se puede encadenar la funcion `full15` para transcribir grabaciones largas en local.
- Pipelines de subtitulado offline: generacion de subtitulos en ingles para videos sin depender de servicios de terceros, ejecutando el modelo en equipos Apple.
- Prototipado de asistentes de voz: base para experimentar con reconocimiento de voz en aplicaciones macOS antes de escalar a modelos mayores o servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| WER en ingles (encoder INT8) | 8,6 % | 120 clips en ingles, medido con v2t |
| WER en ingles (encoder 16 bits) | 8,6 % | Mismos 120 clips, segun la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 0,6 GB, con el encoder cuantizado a 8 bits ocupando 600 MB.
- Requiere macOS 15 o posterior; el modelo esta compilado a `.mlmodelc` para ejecutarse en hardware Apple.
- No se especifican GPU recomendadas ni VRAM estimada, ya que el despliegue es via Core ML en Apple Silicon o Intel con Neural Engine.
- Opciones de despliegue: Core ML (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Underdog Bark 3.0 Pro Core ML INT8 | no disponible | Ventanas de 8 s y 15 s | WER 8,6 % en 120 clips en ingles | CC BY 4.0 | Hugging Face, formato Core ML |
| Underdog Bark 3.0 Pro (original) | no disponible | no disponible | no disponible | CC BY 4.0 en la revision `4b5c51e`; CC BY-NC 4.0 en revisiones posteriores | Hugging Face, ConwayResearch |
| Parakeet v3 (FluidInference) | no disponible | no disponible | no disponible | no disponible | Hugging Face, Core ML; misma interfaz de entrada y salida |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- La ventana de audio esta limitada a 15 segundos por pasada (`full15`) y 8 segundos (`short8`), por lo que audios largos deben segmentarse.
- Es una conversion no oficial: no ha sido publicada por Conway Research, y el autor lo indica explicitamente.
- La licencia CC BY 4.0 del modelo base aplica solo a la revision `4b5c51e`; revisiones posteriores del original son CC BY-NC 4.0, con implicaciones para uso comercial si se parte de esas versiones.
- Al estar compilado a `.mlmodelc`, requiere macOS 15 o posterior y no es portable a Linux ni Windows.
- La evaluacion de calidad se limita a 120 clips en ingles con WER del 8,6 %; no hay datos sobre sesgos, ruido de fondo, acentos o dominios especificos.
- Riesgo de alucinacion en transcripcion: no se documenta comportamiento en audio ininteligible o silencioso.

## Enlaces

- Hugging Face: https://huggingface.co/lucharo/underdog-bark-3.0-pro-coreml-int8
- Modelo base: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro
- Revision del modelo base: https://huggingface.co/ConwayResearch/Underdog-Bark-3.0-Pro/tree/4b5c51e04aa8d16dda9ecdff71bc29f7360149e4
- Aplicacion v2t: https://github.com/lucharo/voice2text
- Parakeet v3 Core ML (referencia de interfaz): https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
