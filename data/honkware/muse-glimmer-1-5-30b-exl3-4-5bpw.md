# Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.5bpw es una cuantizacion EXL3 a 4,5 bits por peso (bpw) del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario Honkware. El modelo base lo desarrolla meta-models y esta orientado a tareas de imagen-texto-a-texto (image-text-to-text), es decir, comprension y generacion de texto a partir de imagenes y texto. La cuantizacion ocupa aproximadamente 18,4 GB en disco y reduce el peso del modelo lo suficiente para ejecutarlo en GPUs de consumo de gama alta.

La relevancia de esta ficha radica en que permite desplegar localmente un modelo denso de 30.000 millones de parametros con capacidades de vision usando ExLlamaV3, sin necesidad de infraestructura de centro de datos. La arquitectura del modelo base es densa con 52 capas, y la cuantizacion emplea un codebook `mul1` con torre de vision a 6 bits. El repositorio se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (segun la model card) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,5 bpw; existen variantes en la coleccion del autor a 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 52 capas con 30.000 millones de parametros, orientado a tareas multimodales de imagen-texto-a-texto. La cuantizacion EXL3 reduce los pesos a 4,5 bits por peso con cabezas de atencion a 6 bits y la torre de vision tambien a 6 bits, lo que da un tamano total de aproximadamente 18,4 GB. El proceso de calibracion emplea 128 filas y 2048 columnas con una mezcla de datos que incluye `c4`, codigo, multilingue, tecnico, `tiny` y `wiki`. El codebook utilizado es `mul1` y el modo paralelo esta habilitado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal a partir de entradas de imagen y texto.
- Capacidades de vision integradas mediante torre de vision cuantizada a 6 bits.
- No se especifica soporte de tool calling o function calling en la informacion disponible.
- No se especifica soporte de agentes o razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: no disponible.
- No se mencionan capacidades especiales como modo thinking, audio o video.

## Casos de uso

- Descripcion automatica de imagenes en local: el modelo puede generar descripciones textuales de imagenes en un entorno sin conexion gracias a su torre de vision y a un tamano de 18,4 GB que cabe en GPUs de consumo.
- Asistencia visual para accesibilidad: conversion de capturas o fotografias en texto estructurado para lectores de pantalla, ejecutandose mediante TabbyAPI con API compatible con OpenAI.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, graficos o diagramas combinando entrada visual y textual en un pipeline de Python con la API directa de ExLlamaV3.
- Prototipado de aplicaciones multimodales: integracion en cuadernos o scripts de investigacion mediante la API de Python de ExLlamaV3 para experimentar con modelos de vision sin depender de servicios en la nube.
- Chat local con soporte de imagenes: uso en text-generation-webui seleccionando el loader ExLlamaV3 para conversaciones que incluyan imagenes adjuntas.
- Evaluacion comparativa de cuantizaciones: el repositorio forma parte de una coleccion con multiples niveles de bpw (2,5 a 6,0), lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,4 GB solo para los pesos en EXL3 a 4,5 bpw, mas overhead de contexto y cache KV; se recomienda al menos 24 GB de VRAM para un uso comodo.
- GPU recomendadas: RTX 3090, RTX 4090 (24 GB) para ejecucion local; A100 40/80 GB y H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores con cuantizacion a 4,5 bpw; las variantes de 3,0 bpw (~13 GB) y 2,5 bpw (~11 GB) amplian el rango a GPUs de 16 GB.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API de Python de ExLlamaV3. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para formato EXL3.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-4.5bpw | 30B | no disponible | EXL3 4,5 bpw (~18,4 GB) | Apache 2.0 | Hugging Face (Honkware) |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | pesos originales | Apache 2.0 | Hugging Face (meta-models) |
| Variantes EXL3 de la coleccion Honkware | 30B | no disponible | EXL3 2,5 a 6,0 bpw | Apache 2.0 | Hugging Face (Honkware) |

No se dispone de datos de rendimiento para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; se remite a la documentacion de seguridad del modelo base.
- Riesgo de alucinacion: no se documenta en la model card; como modelo generativo de texto, existe riesgo inherente de alucinacion.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; la cuantizacion no anade restricciones adicionales.
- Caveat importante: el campo `inference: false` en los metadatos indica que el repositorio no esta pensado para inferencia con librerias estandar de Hugging Face; requiere ExLlamaV3 o cargadores compatibles (TabbyAPI, text-generation-webui).
- El modelo lleva pocas descargas y likes (0 en el momento de la consulta), por lo que no hay validacion comunitaria extensa.
- La cuantizacion a 4,5 bpw puede introducir degradacion de calidad frente al modelo base en tareas sensibles; no se han publicado evaluaciones comparativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant (herramienta de cuantizacion): https://github.com/Honkware/blockquant
