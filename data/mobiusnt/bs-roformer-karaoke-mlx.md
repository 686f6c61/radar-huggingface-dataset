# mobiusNT/bs-roformer-karaoke-mlx

## Resumen

`mobiusNT/bs-roformer-karaoke-mlx` es una conversión sin pérdida a formato MLX (`.safetensors`) del modelo de separación de fuentes musicales `becruily/bs-roformer-karaoke`, orientada a la extracción de voz principal y pista de karaoke (eliminación de voz) en equipos Apple Silicon. El modelo deriva de la arquitectura BS-RoFormer, una red transformer con atención de banda espectral diseñada específicamente para separación de fuentes (music source separation), y se distribuye a través de la librería `mlx-audio-separator`.

La relevancia de esta publicación es de infraestructura más que de investigación: permite ejecutar el checkpoint original en Macs con chip Apple (M1/M2/M3/M4) mediante MLX, sin necesidad de PyTorch en tiempo de ejecución, manteniendo los pesos en precisión original (sin cuantización ni downcasting). El repositorio ocupa aproximadamente 0,2 GB y está etiquetado con pipeline `audio-to-audio`.

Se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado por un usuario individual (`mobiusNT`) y sujeto a la licencia del repositorio original (`other`), que debe consultarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BS-RoFormer (transformer con atencion de banda espectral para separacion de fuentes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | ninguno: conversion sin perdida, sin cuantizacion ni downcasting |
| Idiomas soportados | no disponible (modelo de audio; no depende de idioma) |
| Licencia | other (heredada de `becruily/bs-roformer-karaoke`) |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | ~0,2 GB |
| Libreria | mlx-audio-separator |
| Pipeline | audio-to-audio |
| Modelo base | becruily/bs-roformer-karaoke (finetune) |

## Arquitectura y entrenamiento

El modelo subyacente es BS-RoFormer, una arquitectura basada en transformer que aplica atención sobre bandas de frecuencia del espectrograma para separar fuentes musicales. En este caso, la tarea concreta es la separación de voz principal frente al resto de la mezcla (lead vocals / karaoke). El checkpoint original proviene de `becruily/bs-roformer-karaoke` (fichero `bs_roformer_karaoke_frazer_becruily.ckpt`), que a su vez parece derivar de un ajuste fino sobre un modelo BS-RoFormer previo, según la etiqueta `base_model:finetune`.

La contribución de este repositorio es exclusivamente la conversión: los pesos se han transformado a `.safetensors` compatibles con MLX mediante la opción `--save_converted_safetensors --preconvert_only` de `mlx-audio-separator`, de forma sin pérdida. No se ha realizado cuantización, poda ni reentrenamiento. No hay información disponible sobre el número de tokens, composición del dataset de entrenamiento, ni si se emplearon técnicas de refinamiento (RLHF, DPO u otras), ya que la model card no documenta el proceso de entrenamiento del modelo original.

## Capacidades

- Separación de voz principal (lead vocals) y generación de pista de karaoke a partir de una mezcla musical.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Ejecución nativa en Apple Silicon mediante MLX, sin PyTorch en tiempo de ejecución.
- Carga directa de la carpeta local del modelo mediante Python (`mlx_audio_separator.core.Separator`), ya que el checkpoint no está en el catálogo `models.json` por defecto de `audio-separator`.
- Conversión sin pérdida: los pesos mantienen la precisión original del checkpoint fuente.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo exclusivamente de separación de audio.

## Casos de uso

- Generación de pistas de karaoke: el modelo separa la voz principal del resto de la instrumentación, permitiendo producir versiones instrumentales para karaoke a partir de canciones en bruto.
- Aislamiento de voz para transcripción: extraer la voz principal antes de pasar el audio por un sistema ASR (Whisper, etc.) mejora la precisión en mezclas con música de fondo.
- Producción musical y remezclas: obtener stems de voz limpios para reutilizarlos en remezclas, mashups o edición de directos.
- Limpieza de grabaciones para podcast o vídeo: separar voces de música de fondo o ambientes en contenido grabado.
- Investigación en procesamiento de audio: banco de pruebas para evaluar modelos BS-RoFormer en entorno MLX frente a implementaciones PyTorch.
- Flujos de trabajo locales en Mac: procesar audio de forma privada en un Mac con Apple Silicon sin depender de servicios en la nube ni de GPUs NVIDIA.
- Preprocesado para datasets de música: generar pares voz/acompañamiento para entrenar o evaluar otros modelos de separación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas (SDR, SIR, SAR u otras) ni comparaciones cuantitativas con otros modelos de separación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa ~0,2 GB, por lo que el modelo es ligero y cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPUs NVIDIA ni AMD.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon; no aplica a GPUs de consumo convencionales.
- Opciones de despliegue: `mlx-audio-separator` (librería específica para MLX). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobiusNT/bs-roformer-karaoke-mlx | Separación voz/karaoke (BS-RoFormer) | safetensors MLX / Apple Silicon | other | Hugging Face (0 descargas) |
| becruily/bs-roformer-karaoke | Separación voz/karaoke (BS-RoFormer) | checkpoint original (`.ckpt`) | other | Hugging Face (modelo base) |
| Modelos BS-RoFormer de `audio-separator` | Separación de fuentes musicales | safetensors / PyTorch (CPU, CUDA, MPS) | variable según checkpoint | Catálogo `models.json` de audio-separator |

La diferencia principal frente al modelo base es el formato y el runtime: este repositorio permite ejecución nativa en MLX, mientras que el original requiere PyTorch. No se dispone de datos comparativos de rendimiento (SDR u otras métricas) entre estas variantes.

## Limitaciones y advertencias

- Licencia `other`: es obligatorio revisar la licencia del repositorio original `becruily/bs-roformer-karaoke` antes de cualquier uso comercial o redistribución.
- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia comunitaria de validación ni soporte.
- No hay métricas publicadas de calidad de separación; el rendimiento real frente al checkpoint original no está documentado.
- La conversión es sin pérdida, pero no se garantiza equivalencia numérica exacta con la implementación PyTorch original.
- Requiere carga manual mediante un parche (`patch.object` sobre `download_model_files`) porque el checkpoint no está en el catálogo por defecto; esto es frágil ante cambios de API en `mlx-audio-separator`.
- Exclusivo para Apple Silicon: no es ejecutable en GPUs NVIDIA/AMD ni en CPU convencional sin adaptación.
- La model card no documenta sesgos, limitaciones de idioma ni comportamiento en géneros musicales concretos; el modelo de audio no depende del idioma, pero la calidad puede variar según la mezcla.
- Riesgo de artefactos o residuos de voz en la pista instrumental (y viceversa) no cuantificado en la documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobiusNT/bs-roformer-karaoke-mlx
- Modelo base: https://huggingface.co/becruily/bs-roformer-karaoke
- Librería `mlx-audio-separator`: https://github.com/ssmall256/mlx-audio-separator
