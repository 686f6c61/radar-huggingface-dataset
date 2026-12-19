# Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por NVIDIA Labs y publicado bajo el identificador `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. La ficha que nos ocupa corresponde a una cuantizacion comunitaria en formato GGUF creada por el usuario Jpluethe, orientada a ejecucion local en CPU sobre portatiles ARM64 (concretamente Snapdragon X2 Elite Extreme). El modelo combina capas de atencion y capas Mamba (arquitectura hibrida Nemotron H) con 128 expertos enrutados por capa, de los que se activan seis por token.

El modelo original cuenta con aproximadamente 31.577.940.288 parametros totales (unos 31,6 mil millones), aunque solo una fraccion pequena (del orden de 3 mil millones, segun la nomenclatura A3B) se activa por token, lo que reduce el coste computacional de inferencia. La configuracion del modelo permite una longitud de contexto de hasta 1.048.576 tokens, segun indica la model card del repositorio.

La relevancia de esta ficha radica en que documenta una cuantizacion experimental mixta (Q4_0 para expertos enrutados, Q8_0 para proyecciones de atencion y Mamba, F32 para tensores pequenos) que reduce el tamano del archivo a 17,60 GiB frente a los 22,83 GiB del Q4_K_M convencional, con mejor concordancia con BF16 en las pruebas realizadas. Esta cuantizacion esta pensada para despliegues en hardware ARM64 de consumo, un nicho poco cubierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas Mamba (Nemotron H MoE) |
| Parametros totales | 31.577.940.288 (~31,6 mil millones) |
| Parametros activos | ~3 mil millones (segun nomenclatura A3B; selecciona 6 de 128 expertos por token) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion del modelo); probado con 8K y 32K |
| Tipos de cuantizacion | Q4_K_M (22,83 GiB, 6,21 bits/peso) y mixta experimental (Q4_0 expertos + Q8_0 + F32, 17,60 GiB, 4,79 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Nemotron H MoE, que combina capas de atencion con capas de tipo Mamba (state space model) en un diseno hibrido. La componente MoE dispone de 128 expertos enrutados por capa, de los que se seleccionan seis por token, lo que explica la diferencia entre los ~31,6 mil millones de parametros totales y los ~3 mil millones activos. La model card del repositorio de cuantizacion indica que el modelo se ejecuta con llama.cpp (build `59b7165` o superior, con soporte `nemotron_h_moe`) y que la configuracion admite hasta 1.048.576 tokens de contexto.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO, ya que la ficha del repositorio de cuantizacion no incluye esos datos y el modelo base no se describe en la informacion proporcionada. La cuantizacion comunitaria se genero a partir de un GGUF intermedio BF16, sin matriz de importancia (importance matrix). La cuantizacion mixta experimental asigna Q4_0 a los 46 tensores de expertos enrutados (que concentran aproximadamente el 93% de los pesos), Q8_0 a 118 tensores (proyecciones de atencion y Mamba, expertos compartidos, embeddings y pesos de salida) y F32 a 237 tensores pequenos (pesos de router, normalizacion y sesgos).

## Capacidades

- Generacion de texto conversacional y completado de prompts en formato chat.
- Razonamiento con modo de pensamiento (thinking) habilitado por defecto; la model card menciona etiquetas think internas.
- Seleccion automatica de herramientas (tool calling) cuando el modo thinking esta activado; en las pruebas del autor, desactivar el thinking provoco un fallo de llamada automatica.
- Capacidad de codigo: en diez preguntas cortas de Python con thinking activado, el modelo devolvio nueve respuestas correctas y una truncada (segun el autor).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Ejecucion local en portatiles ARM64: el modelo cuantizado en Q4_0 mixto (17,60 GiB) cabe en un portatil Snapdragon X2 Elite Extreme con 32 GiB de RAM, permitiendo inferencia offline sin GPU dedicada mediante llama.cpp.
- Asistente de codigo en estaciones de trabajo sin GPU: con 44-46 tokens/s de generacion en CPU ARM64 y un contexto de 8K, es viable para autocompletado y revision de codigo en entornos de desarrollo con recursos limitados.
- Chat conversacional multi-turno con contexto extendido: la configuracion admite hasta 1M de tokens teoricos, aunque las pruebas solo validaron 8K y 32K; adecuado para resumen de documentos largos en local.
- Pipelines de agentes con tool calling: el modelo soporta seleccion automatica de herramientas cuando el thinking esta activado, lo que permite integrarlo en flujos de agentes que consultan APIs o ejecutan funciones.
- Prototipado e investigacion en entornos con restricciones de red: al ser un GGUF ejecutable con llama-server, se puede desplegar en maquinas aisladas sin acceso a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye scripts y mediciones que permiten reproducir la comparativa entre Q4_K_M y la cuantizacion mixta, util para investigacion sobre tecnicas de cuantizacion MoE.
- Servicio local de generacion de texto via API HTTP: llama-server expone un endpoint compatible con OpenAI en `127.0.0.1:8093`, util para integrar el modelo en aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona mediciones de rendimiento en hardware concreto:

| Metrica | Q4_K_M | Mixta Q4_0/Q8_0 |
|---|---|---|
| Tamano del archivo | 22,83 GiB | 17,60 GiB |
| Bits por peso | 6,21 | 4,79 |
| Prompt throughput (Snapdragon b12973, CPU) | 126,80 tokens/s | 340,83 tokens/s |
| Generacion (Snapdragon b12973, CPU) | 46,49 tokens/s | 44,72 tokens/s |
| Prompt throughput (build nativo, 12 hilos) | 106,02 tokens/s | no disponible |
| Generacion (build nativo, 12 hilos) | 44,83 tokens/s | no disponible |
| Peak RSS (8K) | 30,53 GiB | 34,76 GiB |
| Peak RSS (32K) | no disponible | 34,89 GiB |

El autor indica una reduccion del 36% en tiempo estimado para 512 tokens de entrada y 128 de salida con la cuantizacion mixta en el build Snapdragon. Estas mediciones son sinteticas y no miden calidad de codigo.

## Requisitos de hardware

- VRAM/RAM estimada: 22,83 GiB para Q4_K_M y 17,60 GiB para la cuantizacion mixta, mas memoria adicional para contexto, buffers de runtime y repacking. Peak RSS medido: 30,53 GiB (Q4_K_M, 8K) y 34,76-34,89 GiB (mixta, 8K-32K).
- GPU recomendadas: no se proporcionan datos de ejecucion en GPU; las pruebas se realizaron en CPU ARM64 sin capas offload a GPU ni NPU (`-ngl 0`).
- Cabe en GPU de consumo: no disponible (no se probo en GPU).
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte `nemotron_h_moe` (build `59b7165` o posterior); tambien etiquetado como compatible con endpoints.
- Latencia y throughput estimados: 44-46 tokens/s de generacion y 106-340 tokens/s de prompt en CPU ARM64 de 12 hilos, segun build y cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF mixto) | 31,6B totales / ~3B activos | Hasta 1.048.576 (config.) | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M) | 31,6B totales / ~3B activos | Hasta 1.048.576 (config.) | openmdw-1.1 | Hugging Face |
| Modelo base BF16 (nvidia/Nemotron-Labs-Cascade-3-30B-A3B) | 31,6B totales / ~3B activos | Hasta 1.048.576 (config.) | openmdw-1.1 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion mixta es experimental y no se ha validado la calidad de codigo de forma separada; las comprobaciones solo miden concordancia con BF16 en muestras de Python y WikiText-2.
- El modo thinking esta activado por defecto; desactivarlo provoco fallos en la seleccion automatica de herramientas en las pruebas del autor.
- El contexto maximo configurado es de 1.048.576 tokens, pero solo se probaron peticiones cortas con 8K y 32K; no hay validacion de contextos largos.
- Requiere builds recientes de llama.cpp con soporte `nemotron_h_moe`; aplicaciones con builds anteriores pueden fallar.
- El consumo de memoria real (peak RSS de 30-35 GiB) supera ampliamente el tamano del archivo, por lo que se necesita hardware con al menos 36 GiB de RAM para contextos de 32K.
- La licencia openmdw-1.1 es una licencia "other" con terminos propios; conviene revisar las condiciones de uso comercial en el enlace oficial antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- El modelo se ha probado unicamente en CPU ARM64; no hay datos de rendimiento en GPU x86.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jpluethe/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Mediciones y limitaciones: https://github.com/JLuethe/nemotron-cascade-3-snapdragon/blob/main/SPEED.md
- Comparativas emparejadas: https://github.com/JLuethe/nemotron-cascade-3-snapdragon/blob/main/BUILDS.md
- Script de conversion: https://github.com/JLuethe/nemotron-cascade-3-snapdragon/blob/main/benchmarks/speed-quant.sh
- Inspeccion de tipos de tensor: https://github.com/JLuethe/nemotron-cascade-3-snapdragon#why-the-first-gguf-was-larger-than-expected
