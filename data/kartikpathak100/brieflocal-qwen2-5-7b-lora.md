# kartikpathak100/brieflocal-qwen2.5-7b-lora

## Resumen

BriefLocal Qwen2.5-7B LoRA es un adaptador QLoRA publicado por el desarrollador kartikpathak100 sobre el modelo base Qwen/Qwen2.5-7B-Instruct. Su proposito concreto es la destilacion de reuniones (meeting distillation) de forma 100 % offline y segura para acuerdos de confidencialidad (NDA-safe), pensada para ejecutarse en Apple Silicon mediante MLX. El adaptador forma parte del proyecto BriefLocal, disponible en GitHub, y se distribuye bajo licencia Apache 2.0.

Tecnicamente se trata de un adaptador PEFT (LoRA con r=16 y alpha=32) entrenado mediante QLoRA en cuantizacion 4-bit NF4 sobre una A100-SXM4-40GB de Google Colab. El repositorio ocupa aproximadamente 0,1 GB, lo que corresponde unicamente a los pesos del adaptador y no al modelo completo, que debe descargarse por separado desde el repositorio del modelo base.

La version publicada es la v2, que incorpora un curriculum de hard-negatives (Round-1 + Round-2) y mejora los resultados de la primera iteracion: la perdida de evaluacion en held-out baja de 2,0230 a 1,7924 y la precision de tokens en held-out sube del 59,50 % al 63,29 %. Es relevante para desarrolladores que necesiten resumir reuniones localmente sin enviar datos a la nube, aunque el conjunto de datos de entrenamiento es muy reducido (52 ejemplos de entrenamiento en v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-7B-Instruct tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 QLoRA; conversion documentada a MLX 4-bit con group-size 64 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); convertible a MLX cuantizado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7,6 mil millones de parametros. El entrenamiento utiliza QLoRA con cuantizacion 4-bit NF4 del modelo base y un adaptador LoRA de rango 16 y alpha 32. El hardware empleado fue una NVIDIA A100-SXM4-40GB en Google Colab.

El dataset consiste en extraccion de reuniones en dos pasadas con grounding y divisiones de resumen TL;DR en prosa plana: 48 ejemplos de entrenamiento en v1, 52 en v2, 8 de validacion y 8 de test. La v2 incorpora un curriculum de hard-negatives en dos rondas. Los resultados de entrenamiento son: Round 1 con perdida de entrenamiento 2,2756, perdida de evaluacion 2,0230 y precision de tokens 59,50 %; Round 2 con perdida de entrenamiento 1,8485, perdida de evaluacion 1,7924 y precision de tokens 63,29 %. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Destilacion de reuniones: extraccion estructurada en dos pasadas con grounding y generacion de resumenes TL;DR en prosa plana.
- Generacion de texto y resumen heredados del modelo base Qwen2.5-7B-Instruct.
- Ejecucion 100 % offline en Apple Silicon mediante conversion a MLX 4-bit, orientada a entornos con requisitos de confidencialidad.
- Soporte de tool calling y function calling: no documentado especificamente para el adaptador (heredado potencialmente del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (etiquetas think), vision o audio: no documentados.

## Casos de uso

- Resumen de reuniones confidenciales en local: el adaptador genera TL;DR en prosa plana a partir de transcripciones, ejecutandose integramente en un Mac con MLX y sin enviar datos a servicios externos, lo que lo hace apto para entornos con NDA.
- Extraccion estructurada de acuerdos y acciones: la pasada de extraccion con grounding permite obtener elementos concretos de la reunion (decisiones, responsables) apoyandose en el texto fuente.
- Despliegue en portatiles Apple Silicon: la conversion documentada a MLX 4-bit con group-size 64 permite ejecutar el modelo en hardware de consumo de Apple sin GPU dedicada.
- Pipeline interno de actas: integracion del adaptador en un flujo que recibe transcripciones y produce resumenes normalizados, aprovechando el formato de salida entrenado (prosa plana).
- Prototipado de asistentes de reunion: base para experimentar con destilacion de reuniones en entornos de investigacion, dado el bajo coste del adaptador (0,1 GB) y su licencia permisiva.
- Evaluacion de tecnicas QLoRA con hard-negatives: el repositorio documenta dos rondas de entrenamiento con metricas, util como referencia para experimentos de ajuste fino con datasets pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de evaluacion son las metricas de entrenamiento del adaptador:

| Ronda | Perdida de entrenamiento | Perdida de evaluacion (held-out) | Precision de tokens (held-out) |
|---|---|---|---|
| Round 1 (v1) | 2,2756 | 2,0230 | 59,50 % |
| Round 2 (v2, hard-negative) | 1,8485 | 1,7924 | 63,29 % |

## Requisitos de hardware

- Entrenamiento: NVIDIA A100-SXM4-40GB (documentado en la model card, Google Colab).
- Inferencia del adaptador: requiere cargar el modelo base Qwen2.5-7B-Instruct; en precision completa necesita del orden de 15-16 GB de VRAM, reducible con cuantizacion 4-bit a aproximadamente 4-5 GB.
- GPU recomendadas: A100 o H100 para servicio de alta concurrencia; RTX 4090 (24 GB) suficiente para el modelo base en 4-bit o 8-bit.
- Apple Silicon: conversion documentada a MLX 4-bit con group-size 64, apta para Macs con memoria unificada suficiente (orientativo: 8 GB o mas para 4-bit).
- Opciones de despliegue: PEFT + transformers (documentado), MLX (documentado); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador, aunque podrian usarse tras fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BriefLocal Qwen2.5-7B LoRA (este) | Adaptador sobre 7,6 B | No disponible | Destilacion de reuniones offline | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7,6 B | No disponible en esta ficha | Instruccion general | Apache 2.0 | Ampliamente disponible |
| Alternativas especializadas en resumen de reuniones | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables especificos de destilacion de reuniones en la documentacion proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido: 52 ejemplos de entrenamiento y 8 de validacion/test, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al formato de las reuniones de entrenamiento.
- Precision de tokens en held-out del 63,29 %, lo que implica una tasa de error considerable en la generacion; no debe usarse sin revision humana en produccion.
- Riesgo de alucinacion: aunque el entrenamiento usa extraccion con grounding, el modelo base puede generar contenido no presente en la transcripcion; conviene validar las salidas contra la fuente.
- Idiomas soportados no documentados: no se especifica si el adaptador funciona correctamente fuera del ingles.
- Sesgos: no documentados; hereda los del modelo base Qwen2.5-7B-Instruct.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen2.5-7B-Instruct por separado y respetar su licencia (Apache 2.0).
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion en dominios distintos al de entrenamiento desaconseja su uso directo en produccion sin pruebas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kartikpathak100/brieflocal-qwen2.5-7b-lora
- Proyecto BriefLocal en GitHub: https://github.com/kartikpathak100/brieflocal
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
