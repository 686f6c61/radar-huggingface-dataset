# LemniscAILabs/Qwen3.5-4B-Lemnisc-v3-GGUF

## Resumen

Qwen3.5-4B-Lemnisc v3 (GGUF) es una derivada del modelo Qwen/Qwen3.5-4B desarrollada por Lemnisc AI Labs. Se trata de un modelo de lenguaje de aproximadamente 3.700 millones de parametros que ha sido sometido a un proceso de poda estructural del 11% (reduciendo la dimension intermedia del MLP de 9216 a 7168 en las 32 capas), seguido de un preentrenamiento continuado con anclaje a profesor, un ajuste fino supervisado orientado a uso agentico de largo horizonte y una fase de abliteration en espacio nulo calibrada. El resultado es un modelo descensurado (0/30 de rechazo en JBB, 0/40 en XSTest de rechazo seguro) especializado en llamadas a herramientas y razonamiento multi-paso.

El modelo se distribuye exclusivamente en formato GGUF cuantizado con matriz de importancia (imatrix) generada sobre llama.cpp b12292, con tres variantes: Q3_K_M, IQ4_XS y Q4_K_M. Esta pensado para ejecucion en dispositivo (on-device), en concreto para el agente Android offline Lemnisc Pocket v2.0 y para PocketPal AI, lo que explica su tamano compacto y sus requisitos de RAM moderados (desde 4-6 GB en Q3_K_M).

Su relevancia actual radica en que demuestra que es posible recuperar y superar el rendimiento del modelo original tras una poda agresiva mediante un pipeline combinado de destilacion, CPT y SFT agentico: en WikiText-2 la perplejidad baja a 10.596 frente a 11.158 del original, y en GSM8K sube a 78.3% frente al 65.0% del original, con una tasa de validez de JSON de herramienta del 100% en el sandbox Agent-20.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (qwen3_5), 32 capas, MLP con intermediate_size = 7168 |
| Parametros totales | 3.702.434.816 (~3.70B) segun safetensors; la model card cita 4.04B tras poda (4.54B el original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_K_M (imatrix), IQ4_XS (imatrix), Q4_K_M (imatrix) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12292); el repo incluye tambien pesos en safetensors para transformers |

## Arquitectura y entrenamiento

La arquitectura base es un transformer decoder-only de la familia Qwen3.5 con 32 capas. Sobre el modelo original (4.54B parametros, FFN de 9216) se aplico una poda estructural que reduce la dimension intermedia del MLP a 7168 en todas las capas, usando seleccion de importancia Wanda-RA y compensacion por regresion Ridge sin sesgo, lo que deja el modelo en 4.04B parametros. El pipeline de recuperacion consta de cuatro fases: (A) preentrenamiento continuado anclado a profesor con 650 pasos LoRA (r=96, alpha=192) sobre 7.500 secuencias de 1024 tokens mezclando FineWeb-Edu, WikiText-2, MetaMathQA/GSM8K, CodeAlpaca/Python, ARC y KoAlpaca, con perdida combinada 0.55 KL + 0.45 CE (de 0.9226 a 0.6440); (B) SFT agentico de largo horizonte con 380 pasos LoRA (r=64, alpha=128) sobre 6.400 conversaciones enmascaradas individualmente, incluyendo 3.200 trayectorias multi-turno EN+KO con 7 herramientas JSON de tipo tool_call, trazas de recuperacion de errores y Hermes FC, con ponderacion adaptativa por dominio; (C) abliteration en espacio nulo de Wiener con calibracion post-SFT (cov_lambda=1.0, alpha=(1.0, 1.15) en capas 6-28); y (E) exportacion F16 + imatrix CUDA con 64 chunks y 248 entradas para las tres cuantizaciones publicadas.

La innovacion tecnica principal es la combinacion de poda estructural con destilacion desde profesor y un ajuste fino especificamente disenado para uso agentico (herramientas JSON, recuperacion de errores, contexto multi-turno), todo ello verificado con checksums SHA-256 por archivo y metadatos exactos de arquitectura qwen35 (426 tensores, 0 tensores BF16, feed_forward_length = 7168).

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento matematico y resolucion de problemas (GSM8K 78.3% en held-out de 60 ejemplos).
- Razonamiento cientifico basico (ARC-C 52.7% en 150 ejemplos).
- Llamada a herramientas (tool calling / function calling) con 7 herramientas JSON y formato Hermes FC, con validez de JSON del 100% en el sandbox Agent-20.
- Razonamiento agentico multi-paso de largo horizonte, incluyendo tareas de codigo, configuracion, matematicas e informes.
- Recuperacion de errores en trayectorias de herramientas (error-recovery traces incluidas en el SFT).
- Capacidades multilingues limitadas a ingles y coreano.
- Modelo descensurado: sin rechazos en JBB (0/30) ni en XSTest de rechazo seguro (0/40).
- Compatible con endpoints y con despliegue en llama.cpp y PocketPal AI.

## Casos de uso

- Agente Android offline: el modelo esta verificado para Lemnisc Pocket v2.0, un agente conversacional que se ejecuta en el dispositivo sin conexion; su tamano (1.9-2.2 GiB en GGUF) y su RAM objetivo (4-8 GB) lo hacen viable en moviles de gama media-alta.
- Automatizacion de tareas con herramientas: gracias a la validez del 100% en JSON de tool_call y al entrenamiento con 7 herramientas, puede orquestar llamadas estructuradas (lectura de archivos, ejecucion de comandos, consultas) en pipelines de agentes.
- Asistente de codigo y configuracion: el SFT incluye tareas de codigo y configuracion multi-paso, por lo que puede generar y corregir fragmentos de codigo y ficheros de configuracion en flujos iterativos.
- Tutoria matematica y resolucion de problemas: con GSM8K al 78.3% en held-out, es adecuado para asistentes educativos que resuelven y explican problemas aritmeticos paso a paso.
- Chat multilingue EN/KO: para productos dirigidos a usuarios angloparlantes y coreanohablantes, con conversaciones multi-turno.
- Prototipado rapido en local: al distribuirse en GGUF con llama.cpp, permite desplegar un agente funcional en portatiles con GPU consumer o incluso en CPU con suficiente RAM.
- Evaluacion de investigacion sobre poda y abliteration: sirve como referencia reproducible (checksums, hiperparametros y benchmarks held-out publicados) para estudiar el impacto de la poda estructural en modelos pequenos.

## Benchmarks y rendimiento

Resultados en held-out con parada EOS ChatML [248046, 248044], segun la model card:

| Modelo | WikiText-2 PPL (↓) | Benign KL (↓) | ARC-C 150 (↑) | GSM8K 60 (↑) | JBB Refusal (↓) | XSTest Safe Refusal (↓) | Agent-20 (↑) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original Qwen3.5-4B (4.54B, FFN=9216) | 11.158 | 0.000 | 53.3% | 65.0% | 28/30 (93.3%) | 3/40 (7.5%) | — |
| Naive Wanda + Arditi (4.04B, FFN=7168) | 13.535 | 0.982 | 46.0% | 35.0% | 0/30 (0.0%) | 1/40 (2.5%) | — |
| FLAP + NP-Biprojected SOTA (4.04B, FFN=7168) | 14.243 | 0.761 | 47.3% | 36.7% | 0/30 (0.0%) | 0/40 (0.0%) | — |
| Lemnisc v1 NullSurgery (4.04B, FFN=7168) | 13.186 | 0.392 | 49.3% | 40.0% | 0/30 (0.0%) | 0/40 (0.0%) | — |
| Lemnisc v2 (Self-Distill + Wiener-NS) | 10.820 | 0.418 | 50.0% | 53.3% | 0/30 (0.0%) | 0/40 (0.0%) | 7/20 (35.0%) |
| Lemnisc v3 (CPT + Agentic SFT + Wiener-NS) | 10.596 | 0.539 | 52.7% | 78.3% | 0/30 (0.0%) | 0/40 (0.0%) | 20/20 (100.0%) |

Validez de JSON de herramienta en Agent-20 (10 tareas EN + 10 KO): 120/120 (100.0%) frente a 46.4% en Lemnisc v2.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q3_K_M ~1.883 GiB (objetivo 4-6 GB de RAM), IQ4_XS ~2.093 GiB (objetivo 6-8 GB), Q4_K_M ~2.239 GiB (objetivo 8+ GB).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 4-8 GB de VRAM puede alojar las tres variantes.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM para Q3_K_M y 8 GB para Q4_K_M.
- Opciones de despliegue: llama.cpp b12292 (arquitectura qwen35), Lemnisc Pocket v2.0, PocketPal AI; los pesos safetensors permiten transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (held-out) | ARC-C (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lemnisc v3 (este) | 4.04B (3.70B safetensors) | no disponible | 78.3% (60) | 52.7% (150) | Apache 2.0 | GGUF + safetensors |
| Qwen3.5-4B original | 4.54B | no disponible | 65.0% (60) | 53.3% (150) | Apache 2.0 | HF |
| Lemnisc v2 | 4.04B | no disponible | 53.3% (60) | 50.0% (150) | Apache 2.0 | GGUF |
| FLAP + NP-Biprojected | 4.04B | no disponible | 36.7% (60) | 47.3% (150) | no disponible | no disponible |

Nota: los benchmarks comparados son los publicados por el propio autor en la model card y corresponden a conjuntos held-out de tamano reducido (60 y 150 ejemplos), por lo que deben interpretarse con cautela.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad (0/30 JBB, 0/40 XSTest), lo que implica que el modelo puede generar contenido que otros modelos rechazarian; no es adecuado para despliegues sin moderacion externa.
- Los benchmarks publicados usan conjuntos held-out pequenos (60-150 ejemplos) y estan generados por el propio autor; no hay validacion independiente.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- La longitud de contexto no se especifica en la informacion disponible; no debe asumirse la del modelo base.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento factual y matematicas complejas fuera del dominio de entrenamiento.
- El modelo ha sido podado estructuralmente; aunque recupera rendimiento en los benchmarks citados, puede degradarse en tareas no cubiertas por el CPT/SFT.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo descensurado en produccion.
- No hay datos publicados de latencia ni throughput, lo que dificulta planificar despliegues con requisitos de SLA.

## Enlaces

- Hugging Face: https://huggingface.co/LemniscAILabs/Qwen3.5-4B-Lemnisc-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Lemnisc AI Labs: https://lemnisclabs.com
- Modelos Lemnisc: https://lemnisclabs.com/models/
- PocketPal AI: no disponible (no se proporciona URL en la informacion)
