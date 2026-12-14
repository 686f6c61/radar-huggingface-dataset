# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B en MLX de 5 bits es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) de NVIDIA, adaptada para ejecutarse sobre Apple MLX, el framework de computacion tensorial de Apple para silicio propio (M-series y A-series). El modelo original, publicado por NVIDIA bajo licencia OpenMDW-1.1, esta disenado para transcripcion de voz en tiempo real (streaming), con deteccion automatica de idioma y puntuacion, y cubre 34 idiomas. Esta version concreta la mantiene el usuario cagataydev y reduce el peso a 547 MB mediante cuantizacion de 5 bits.

La relevancia de esta ficha radica en que permite ejecutar un sistema ASR multilingue en dispositivos Apple, incluidos iPhone y iPad, sin conexion a la nube. El modelo base tiene 0.6B de parametros (segun el nombre), lo que lo situa en la categoria de modelos ligeros aptos para inferencia en el borde. La cuantizacion a 5 bits con grupo de 64 sobre 223 capas lineales y de embedding mantiene convoluciones y normalizaciones en bf16, un compromiso habitual para preservar calidad en tareas acusticas.

El modelo esta pensado para flujos de voz en vivo: recibe audio mono a 16 kHz por fragmentos y va emitiendo texto de forma incremental. No se han publicado aun mediciones de precision para estos archivos cuantizados, por lo que las cifras de calidad deben tomarse del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de tipo nemotron_asr; detalles en la model card de NVIDIA) |
| Parametros totales | 0.6B (segun denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits, group size 64 (223 capas lineales y de embedding); convoluciones y normalizaciones en bf16 |
| Idiomas soportados | 34: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su identificador de tipo (`nemotron_asr`) y de que se trata de un modelo de ASR en streaming. La model card del autor de la cuantizacion indica que el proceso de conversion parte de la version bf16 publicada por mlx-community (`mlx-community/nemotron-3.5-asr-streaming-0.6b`) y aplica cuantizacion de 5 bits con tamano de grupo 64 a 223 capas lineales y de embedding, dejando convoluciones y capas de normalizacion en bf16. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino supervisado.

La innovacion principal de esta version es la propia cuantizacion para MLX, que permite ejecutar el modelo en GPU de Apple con un peso de 547 MB, habilitando inferencia en el dispositivo (incluido iPhone). El modelo original esta optimizado para streaming, es decir, procesa audio por fragmentos y emite texto de forma incremental, con deteccion automatica de idioma y puntuacion integradas. La model card advierte que algunos idiomas de la lista requieren ajuste fino antes de ser utilizables en produccion.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) en modo streaming, procesando audio mono a 16 kHz por fragmentos.
- Deteccion automatica del idioma de entrada, con opcion de forzar un idioma concreto (por ejemplo, `tr-TR`).
- Puntuacion automatica del texto transcrito.
- Soporte multilingue de 34 idiomas, con distintos niveles de calidad segun el idioma.
- Ejecucion en dispositivo sobre Apple MLX, tanto en Python (mlx-audio) como en Swift (mlx-audio-swift) para iOS.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion en vivo en aplicaciones iOS: el modelo puede integrarse en apps de notas de voz o reuniones que transcriben mientras el usuario habla, gracias a su modo streaming y a su peso de 547 MB, que cabe en el dispositivo sin conexion.
- Subtitulado en tiempo real de contenido audiovisual: al procesar audio por fragmentos y emitir texto incremental, es adecuado para generar subtitulos de baja latencia en reproductores o emisiones.
- Asistentes de voz sin conexion: la deteccion automatica de idioma y la puntuacion permiten construir asistentes que funcionan offline en Mac, iPad o iPhone, preservando la privacidad del audio.
- Actas de reuniones multilingues: con soporte para 34 idiomas, puede transcribir conversaciones donde se alternan idiomas, dejando que el modelo detecte el idioma de cada fragmento.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en entornos sin conectividad, ejecutandose localmente en hardware Apple.
- Investigacion en ASR en el borde: sirve como base para experimentar con cuantizacion y despliegue en dispositivos, comparando variantes de 4, 5, 6 y 8 bits publicadas por el mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para estos archivos cuantizados. La model card del autor indica explicitamente que la precision aun no se ha medido para estas variantes y que las cifras del modelo original de NVIDIA deben consultarse en su model card.

## Requisitos de hardware

- Peso del repo: 0,5 GB; el archivo de 5 bits ocupa 547 MB, por lo que la VRAM/unified memory necesaria es del orden de ese tamano mas el overhead de ejecucion.
- Hardware objetivo: Apple Silicon (M-series) y chips A-series de iPhone/iPad mediante MLX.
- Cabe en GPU de consumo de Apple; no esta pensado para GPU NVIDIA ni para despliegue en servidores x86 con CUDA.
- Opciones de despliegue: mlx-audio (Python) y mlx-audio-swift (Swift/iOS).
- En iPhone, MLX ejecuta en la GPU, pero iOS no permite trabajo de GPU con la app en segundo plano, lo que limita el streaming continuo en background.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit | 0.6B | no disponible | 34 | OpenMDW-1.1 | MLX (Apple) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit | 0.6B | no disponible | 34 | OpenMDW-1.1 | MLX (756 MB) |
| cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit | 0.6B | no disponible | 34 | OpenMDW-1.1 | MLX (478 MB) |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0.6B | no disponible | 34 | OpenMDW-1.1 | Formato original de NVIDIA |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a otros modelos ASR de la misma categoria.

## Limitaciones y advertencias

- La precision de estas variantes cuantizadas no se ha medido; la cuantizacion a 5 bits puede degradar la calidad respecto al modelo bf16 original.
- Algunos de los 34 idiomas listados requieren ajuste fino antes de ser utilizables, segun advierte la model card del modelo base.
- El modelo esta orientado a MLX y hardware Apple; no es directamente desplegable en CUDA, vLLM ni llama.cpp.
- En iOS no es posible ejecutar inferencia en GPU con la app en segundo plano, lo que restringe escenarios de grabacion continua.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia OpenMDW-1.1: debe revisarse el texto completo para confirmar condiciones de uso comercial y obligaciones de atribucion antes de un despliegue en produccion.
- El autor de la cuantizacion es un tercero (cagataydev), no NVIDIA; la responsabilidad sobre la calidad de esta version recae en el publicador de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversion bf16 de mlx-community: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b
- Variante 8 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Variante 6 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Variante 4 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Libreria mlx-audio: https://github.com/Blaizzy/mlx-audio
- Libreria mlx-audio-swift: https://github.com/Blaizzy/mlx-audio-swift
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
