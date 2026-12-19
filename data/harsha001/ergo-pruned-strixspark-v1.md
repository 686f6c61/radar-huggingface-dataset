# Harsha001/Ergo-pruned-StrixSpark-v1

## Resumen

Ergo-pruned-StrixSpark-v1 es una version podada y cuantizada del modelo MoE Amazon Ergo (1,1 billones de parametros en MXFP4, 626 GB), publicada por el usuario Harsha001 como release no oficial. El objetivo es reducir el modelo a 106 GB para que quepa en una sola maquina con 128 GB de memoria unificada, como AMD Strix Halo o NVIDIA DGX Spark. Para lograrlo, cada capa MoE conserva 100 de sus 256 expertos enrutados (enrutamiento top-8, experto compartido, atencion y tokenizador sin cambios) y los expertos conservados se cuantizan a unos 1,56 bits por peso.

La seleccion de expertos se hizo exclusivamente con datos de codigo, tool calling y agentes, por lo que el modelo mantiene un comportamiento cercano al original en esas tareas (KL de 0,20 en codigo/tool use, 89,6% de coincidencia en el token top) pero degrada gravemente el conocimiento general (perplejidad en Wikipedia de 2,06 a ~16). Es una version de prueba temprana (V1) pensada para validar el despliegue en hardware de 128 GB y recoger feedback para una V2.

Su relevancia actual radica en que demuestra que un MoE de escala billonaria puede ejecutarse en equipos de escritorio con memoria unificada mediante poda agresiva de expertos e imatrix, a costa de sacrificar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, top-8 routing con experto compartido; 100 de 256 expertos enrutados por capa tras la poda |
| Parametros totales | 445.843.999.188 (metadatos del Hub); el modelo base Amazon Ergo tiene ~1,1 billones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ1_S y ROCmIQ1_S (expertos, ~1,56 bits/peso); Q8_0 (atencion y experto compartido); Q6_K (embeddings y salida) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (con Acceptable Use Policy) |
| Formato de pesos | GGUF (3 shards, 106 GB) |

## Arquitectura y entrenamiento

El modelo base Amazon Ergo es un transformer MoE de 1,1 billones de parametros con 256 expertos enrutados por capa, enrutamiento top-8 y un experto compartido. El proceso de construccion de esta variante consistio en: conversion del checkpoint MXFP4 a GGUF; recogida de estadisticas de expertos (numero de llamadas y tamano de salida ponderado por la puerta) sobre datos de codigo y agentes; retencion de los 100 expertos por capa con mayor contribucion acumulada; y cuantizacion con una importance matrix generada con los mismos datos. Seleccionar por contribucion acumulada resulto ligeramente mejor que seleccionar por numero de llamadas (KL 0,130 frente a 0,136 antes de cuantizar).

No se realizo ningun fine-tuning ni entrenamiento de seguridad tras la poda. La atencion, el experto compartido y el tokenizador permanecen intactos respecto al modelo original. La variante ROCmIQ usa un formato de cuantizacion propio para AMD (ROCmIQ1_S) que requiere la rama `ergo` de HV3002/ROCmFPX; la variante estandar IQ1_S funciona con llama.cpp con soporte de Ergo (integrado en upstream el 2 de diciembre de 2026).

## Capacidades

- Generacion de texto orientada a codigo y flujos agenticos.
- Tool calling y function calling (el autor indica que los expertos se seleccionaron con datos de tool-calling).
- Razonamiento multi-paso para bucles de agentes.
- Escritura y asistencia de codigo en contexto de desarrollo.
- Capacidades multilingues: no disponibles / no documentadas.
- Capacidades generales de conocimiento factual: gravemente degradadas por la poda (el autor lo desaconseja explicitamente para hechos).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de codigo en local sobre Strix Halo o DGX Spark: el modelo conserva los expertos relevantes para programacion y puede ejecutarse con llama-server en una maquina de 128 GB de memoria unificada, sin GPU dedicada de datacenter.
- Agentes autonomos con tool calling: al mantener el comportamiento en tool use (89,6% de coincidencia en token top frente al original), es adecuado para bucles de agente que invocan APIs y ejecutan herramientas en local.
- Automatizacion de tareas de refactorizacion y generacion de tests: el modelo mantiene calidad cercana al original en codigo, por lo que puede integrarse en pipelines de CI/CD como generador de parches o tests.
- Prototipado de agentes de desarrollo en estaciones de trabajo con memoria unificada: permite probar arquitecturas agenticas con un modelo de escala billonaria sin infraestructura cloud.
- Evaluacion de tecnicas de poda de MoE: el repo incluye metricas de KL y perplejidad que lo convierten en un caso de estudio replicable para investigacion sobre seleccion de expertos.
- Despliegue en DGX Spark con llama.cpp estandar: la variante IQ1_S funciona con el soporte upstream de Ergo, lo que facilita entornos reproducibles en NVIDIA, Apple u otra memoria unificada de 128 GB.
- No es adecuado para atencion al cliente general, QA factual ni asistentes conversacionales, segun las advertencias del propio autor.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo completo sin podar, sobre el mismo texto:

| Metrica | Modelo completo | Ergo-E100-IQ1_S_ROCMIQ | Ergo-E100-IQ1_S |
|---|---:|---:|---:|
| KL en codigo / tool-use | 0 | 0,203 | 0,200 |
| Coincidencia token top (codigo / tool use) | 100% | 89,6% | 89,6% |
| Perplejidad en Wikipedia | 2,06 | 17,6 | 15,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 106 GB de pesos en GGUF; requiere una maquina con 128 GB de memoria unificada.
- AMD Strix Halo: usar la variante ROCmIQ (ROCm o Vulkan) y elevar el limite de memoria GPU por encima de los 96 GB por defecto (por ejemplo `amdgpu.gttsize` / `ttm.pages_limit` en Linux).
- NVIDIA DGX Spark: usar la variante IQ1_S con llama.cpp con soporte de Ergo.
- Apple Silicon u otras plataformas con 128 GB de memoria unificada: variante IQ1_S con llama.cpp.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en A100/H100 de 80 GB individuales.
- Despliegue: llama.cpp (`llama-server -m ... -c 16384 -ngl 99 -fa on --jinja`); la variante ROCmIQ requiere HV3002/ROCmFPX, rama `ergo`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-pruned-StrixSpark-v1 | 445,8 B en GGUF (base ~1,1 T) | no disponible | KL 0,20 en codigo/tool use; PPL Wikipedia 15,9-17,6 | amazon-ergo-open-weight-license | Hugging Face (no oficial) |
| Amazon Ergo (completo) | ~1,1 T, 626 GB MXFP4 | no disponible | Referencia (KL 0, PPL 2,06) | amazon-ergo-open-weight-license | Hugging Face (oficial) |
| Otros prunes de Ergo (168-192 expertos) | no disponible | no disponible | no disponible; requieren 200 GB o mas | amazon-ergo-open-weight-license | no disponible |

## Limitaciones y advertencias

- Version de prueba temprana (V1): el autor advierte de que la calidad sera mala en algunos puntos y que se publica para recoger feedback.
- Conocimiento general gravemente degradado: la perplejidad en Wikipedia pasa de 2,06 a ~16 y el autor reporta fallos factuales evidentes (por ejemplo, responder "Berlin, Hamburg y London" como las tres ciudades mas grandes de Alemania).
- No usar como asistente general ni para hechos; solo para codigo y agentes.
- Sin fine-tuning ni entrenamiento de seguridad tras la poda.
- Licencia amazon-ergo-open-weight-license con Acceptable Use Policy: revisar restricciones de uso comercial en `LICENSE.md`.
- Repo no oficial: no es un release de Amazon.
- Requiere hardware con 128 GB de memoria unificada y, en Strix Halo, ajustar los limites de memoria GPU del kernel.
- La variante ROCmIQ depende de un fork especifico (HV3002/ROCmFPX, rama `ergo`).
- Idiomas soportados y longitud de contexto no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1
- Modelo base Amazon Ergo: https://huggingface.co/Amazon-FMR/Ergo
- ROCmFPX (fork para AMD): https://github.com/HV3002/ROCmFPX
- Release relacionado del autor: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
