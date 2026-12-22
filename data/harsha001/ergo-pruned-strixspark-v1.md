# Harsha001/Ergo-pruned-StrixSpark-v1

## Resumen

Ergo-pruned-StrixSpark-v1 es una version podada y cuantizada del modelo Ergo de Amazon, un mixture-of-experts de 1,1 billones de parametros (626 GB en MXFP4), reducida a 106 GB para que quepa en una sola maquina con 128 GB de memoria unificada, como un AMD Strix Halo o un NVIDIA DGX Spark. El autor es Harsha001 y no se trata de una publicacion oficial de Amazon.

El podado se hace a nivel de expertos: cada capa MoE conserva 100 de sus 256 expertos enrutados, seleccionados por su contribucion en datos de codigo, tool calling y agentes, y los expertos conservados se cuantizan a unos 1,56 bits por peso. El resultado mantiene un 89,6% de coincidencia en el token mas probable frente al modelo completo en codigo y uso de herramientas, pero degrada gravemente el conocimiento general.

Es relevante ahora porque demuestra que un MoE de escala billonaria puede ejecutarse en hardware de escritorio con memoria unificada de 128 GB, a costa de sacrificar conocimiento factual. El autor lo etiqueta explicitamente como version de prueba temprana (V1) y advierte de que la calidad sera mala en segun que areas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, top-8 routing con experto compartido |
| Parametros totales | 445.843.999.188 segun metadatos del Hub (el modelo base Ergo se describe como de 1,1 billones de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 16384`) |
| Tipos de cuantizacion | Expertos en IQ1_S o ROCmIQ1_S (formato AMD propio), atencion y experto compartido en Q8_0, embeddings y salida en Q6_K |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (con Acceptable Use Policy en LICENSE.md) |
| Formato de pesos | GGUF (3 shards, 106 GB) |

## Arquitectura y entrenamiento

Modelo base: Amazon-FMR/Ergo, un MoE de 1,1 billones de parametros distribuido en MXFP4 (626 GB). La version podada mantiene sin cambios el top-8 routing, el experto compartido, la atencion y el tokenizer, y reduce cada capa MoE de 256 a 100 expertos enrutados. Los expertos se eligen por su contribucion sumada (llamadas ponderadas por la puerta) sobre datos de codigo, tool calling y agentes; seleccionar por numero de llamadas dio un resultado ligeramente peor (KL 0,136 frente a 0,130 antes de cuantizar).

El proceso de construccion fue: conversion del checkpoint MXFP4 a GGUF, recogida de estadisticas de expertos sobre datos de codigo y agentes, podado a los 100 expertos con mayor contribucion por capa, y cuantizacion con una importance matrix derivada de los mismos datos. No se realizo fine-tuning ni entrenamiento de seguridad tras el podado. Existen dos variantes de archivo con los mismos 100 expertos por capa: una con expertos en ROCmIQ1_S (formato AMD) y otra con IQ1_S estandar.

## Capacidades

- Generacion de texto orientada a codigo, tool calling y bucles de agentes.
- Soporte de tool calling / function calling (es uno de los dominios para los que se conservaron los expertos).
- Razonamiento multi-paso y flujos agenticos.
- Conversacion multi-turno (etiqueta `conversational`).
- Capacidades multilingues: no disponible.
- Conocimiento general y respuesta factual: muy degradados por el podado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistencia de codigo en local: el modelo conserva un 89,6% de coincidencia en el token mas probable frente al original en tareas de codigo, por lo que es util para autocompletado, refactorizacion y generacion de funciones en un equipo con una maquina de 128 GB de memoria unificada.
- Agentes autonomos con tool calling: los expertos se seleccionaron sobre datos de agentes y tool use, de modo que el modelo puede encadenar llamadas a herramientas en bucles multi-paso dentro de un flujo de trabajo local.
- Automatizacion de pipelines de CI/CD: integrado via `llama-server` con `--jinja`, puede generar parches, revisar diffs o producir scripts en un runner con GPU AMD Strix Halo o DGX Spark.
- Prototipado de agentes de codigo en estaciones de trabajo: permite probar arquitecturas agenticas de gran escala sin depender de la nube, a cambio de aceptar menor fiabilidad factual.
- Evaluacion de tecnicas de podado y cuantizacion: el repositorio esta pensado para que la comunidad pruebe el modelo en sus propias maquinas y reporte resultados que alimenten la V2.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local, evita enviar codigo propietario a servicios externos, siempre que se asuma la licencia y su politica de uso aceptable.

## Benchmarks y rendimiento

Metricas publicadas por el autor frente al modelo completo sin podar, sobre el mismo texto:

| Archivo | KL en codigo / tool use | Coincidencia en token mas probable (codigo / tool use) | Perplejidad en texto general (Wikipedia) |
|---|---:|---:|---:|
| Modelo completo | 0 | 100% | 2,06 |
| Ergo-E100-IQ1_S_ROCMIQ | 0,203 | 89,6% | 17,6 |
| Ergo-E100-IQ1_S | 0,200 | 89,6% | 15,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 106 GB de pesos en GGUF; requiere una maquina con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (ROCm o Vulkan) y NVIDIA DGX Spark; tambien Apple u otros equipos con 128 GB de memoria unificada usando el archivo IQ1_S estandar.
- En Strix Halo es necesario elevar el limite de memoria GPU por encima de los 96 GB por defecto (por ejemplo `amdgpu.gttsize` / `ttm.pages_limit` en Linux).
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) ni en configuraciones de menos de 128 GB.
- Despliegue: llama.cpp (soporte de Ergo fusionado upstream el 2 de diciembre de 2026) o HV3002/ROCmFPX `main` desde el 19 de diciembre de 2026 para la variante ROCmIQ. Arranque de ejemplo: `llama-server -m Ergo-E100-IQ1_S-00001-of-00003.gguf -c 16384 -ngl 99 -fa on --jinja`.
- Latencia y throughput para este modelo: no disponibles. Como referencia, el autor menciona unos 21 tokens por segundo en un Strix Halo de 128 GB para otro modelo distinto (DeepSeek-V4.1-Flash-1214).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo-pruned-StrixSpark-v1 | 445.843.999.188 (metadatos Hub) | no disponible | amazon-ergo-open-weight-license | Hugging Face, GGUF 106 GB | Podado a 100/256 expertos, enfocado a codigo y agentes |
| Amazon-FMR/Ergo (original) | 1,1 billones (MoE) | no disponible | amazon-ergo-open-weight-license | Hugging Face, 626 GB MXFP4 | Modelo completo, requiere mucha mas memoria |
| Otros podados de Ergo (168-192 expertos) | no disponible | no disponible | amazon-ergo-open-weight-license | no disponible | Necesitan 200 GB o mas; menos agresivos que este podado |
| DeepSeek-V4.1-Flash-1214 (Strix Halo) | no disponible | no disponible | no disponible | Hugging Face | Mencionado por el autor como alternativa con vision y MTP, ~21 tok/s en Strix Halo |

## Limitaciones y advertencias

- Version de prueba temprana (V1): el propio autor advierte de que la calidad sera mala en segun que areas.
- Conocimiento general gravemente degradado: la perplejidad en Wikipedia pasa de 2,06 a unos 16, y el modelo puede fallar en hechos basicos (el ejemplo del autor responde que las tres mayores ciudades de Alemania son Berlin, Hamburgo y Londres).
- No debe usarse como asistente general ni como fuente de datos factuales.
- Riesgo de alucinacion elevado fuera de codigo y tool calling.
- No se realizo fine-tuning ni entrenamiento de seguridad tras el podado.
- Licencia amazon-ergo-open-weight-license con politica de uso aceptable: revisar restricciones antes de uso comercial.
- Repositorio no oficial: no es una publicacion de Amazon.
- Requiere hardware de 128 GB de memoria unificada; en Strix Halo hay que ajustar limites de memoria del driver.
- Idiomas soportados no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Harsha001/Ergo-pruned-StrixSpark-v1
- Modelo base Amazon-FMR/Ergo: https://huggingface.co/Amazon-FMR/Ergo
- HV3002/ROCmFPX: https://github.com/HV3002/ROCmFPX
- DeepSeek-V4.1-Flash-1214 para Strix Halo (mencionado por el autor): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
