# jucee/Mistral-5-Nano-95B-GGUF

## Resumen

Mistral 5 Nano 95B es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 98.492.739.295 parámetros totales y 7.000 millones de parámetros activos por token, desarrollado por Mistral AI y distribuido en formato GGUF por el usuario jucee para su ejecución en Apple Silicon mediante la aplicación Jucee. El modelo base es `mistralai/NemoChonk-Nano-95B-A7B-Preview`, y esta ficha corresponde a la cuantización MXFP4 optimizada para Metal y Apple Silicon.

La relevancia de esta versión radica en que permite ejecutar un modelo de casi 100.000 millones de parámetros en un solo Mac de gama alta (Mac Studio M5 Ultra con 256 GB o MacBook Pro M5 Max con 128 GB), e incluso repartirlo entre varios Macs mediante Thunderbolt 5 RDMA en modos de tensor parallel o pipeline. Incluye un drafter de Multi-Token Prediction (MTP) integrado en el propio GGUF, lo que acelera la decodificación sin necesidad de descargar un modelo auxiliar.

El modelo es text-only en Jucee (sin codificador de visión separado) y aplica por defecto unos parámetros de muestreo y razonamiento oficiales: temperature 1.0, top_p 1.0, top_k 0, min_p 0.005 y `reasoning_effort` en nivel alto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, con 512 expertos enrutados y 10 activos por token en 40 capas, más una capa MTP integrada (`blk.40`) |
| Parametros totales | 98.492.739.295 |
| Parametros activos | 7.000 millones (7,00 B) por token |
| Longitud de contexto | No disponible de forma explícita; se han medido pruebas con prompts de 4K y 32K tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, repack sin pérdida desde safetensors MXFP4 nativos), Q8_0 (proyecciones densas, embeddings, output head, capa MTP), F32 (layer norms, wide residual gates, routers) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (dos shards que se unen en un único archivo de 55.176.462.336 bytes) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 512 expertos enrutados por capa, de los cuales 10 se activan por token, distribuidos en 40 capas más una capa adicional (`blk.40`) que implementa el drafter de Multi-Token Prediction. La cuantización MXFP4 de esta versión se obtiene mediante un repack sin pérdida de los pesos MXFP4 nativos de Mistral AI, sin dequantizar ni recuantizar; las proyecciones densas (GDP, MQA, sparse indexer, expertos compartidos, embeddings de tokens, output head y capa MTP) usan Q8_0, mientras que las layer norms, wide residual gates y routers permanecen en F32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la inclusión del drafter MTP dentro del propio GGUF, que permite decodificación especulativa sin un modelo auxiliar externo, y el soporte de ejecución distribuida entre varios Macs con tensor parallel asimétrico, pipeline y co-prefill bit-exacto.

## Capacidades

- Generación de texto conversacional y no conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con niveles configurables de esfuerzo (`reasoning_effort`: `low`, `medium`, `high`; `none` se mapea a `low`).
- Decodificación especulativa mediante MTP integrado, con aceleraciones medidas de hasta el 29,3 % en tensor parallel.
- Ejecución en un solo Mac o repartida entre varios Macs (tensor parallel con `N >= 2` Macs, pipeline y co-prefill).
- Batching multi-sesión nativo en Metal (medido con `C8`, 1.288 prompt / 512 output).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de visión: no, el modelo es text-only en Jucee.
- Soporte de audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: el modelo permite ejecutar un MoE de ~98B parámetros con 7B activos en un MacBook Pro M5 Max de 128 GB, con decodificación de 120-185 tok/s según prompt, adecuado para tareas de análisis y razonamiento sin enviar datos a la nube.
- Generación y revisión de código en prompts largos: con prompts de 32K tokens se midieron 6.355-6.437 tok/s de prefill y 156-159 tok/s de decodificación con MTP, lo que lo hace viable para revisar repositorios o ficheros extensos en local.
- Clúster de Macs para inferencia de mayor rendimiento: combinando un Mac Studio M5 Ultra y un MacBook Pro M5 Max por Thunderbolt 5 RDMA se obtienen 4.022-4.511 tok/s de prefill y hasta 149,7 tok/s con MTP, útil para equipos que quieran escalar capacidad sin GPUs dedicadas.
- Servicio de chat con múltiples sesiones concurrentes: el batching nativo en Metal (`C8`) ofrece 795-807 tok/s agregados, adecuado para servir a varios usuarios simultáneos desde un solo Mac Studio.
- Despliegue con streaming desde SSD: la tier Pure requiere 96/128 GB residentes o 64 GB con streaming desde SSD, lo que permite ejecutar el modelo en equipos con menos RAM a costa de latencia adicional.
- Evaluación y benchmarking reproducible: el modelo incluye una suite oficial (`mistral5-official`, 100 prompts, 6.305 tokens) con NLL medio de 0,30329 nats/tok, útil para verificar la calidad de la cuantización frente a llama.cpp sin parchear.

## Benchmarks y rendimiento

Rendimiento medido en Mac Studio M5 Ultra (256 GB) con `Mistral-5-Nano-95B-MXFP4.gguf` (pesos activos 5,65 GB/tok, 7,00 B parámetros activos, KV cache en frío, drafter MTP activado salvo indicación):

| Prueba | Prefill | Decode plano | Decode con MTP | BW efectivo / pico |
|---|---|---|---|---|
| Speed Gate (48 textos, 128 tok out) | 6.371 tok/s (89,2 TFLOPS) | - | 181,5 tok/s medio | 1.028,0 GB/s (83,7 % de 1.228,8 GB/s) |
| Prompt 4K (prosa / código, 256 tok out) | 6.430 / 6.484 tok/s | 128,9 / 129,0 tok/s | 145,7 / 185,4 tok/s | 823,2 a 1.047,5 GB/s (67,0 % a 85,2 %) |
| Prompt 32K (prosa / código, 256 tok out) | 6.355 / 6.437 tok/s | 120,5 / 120,8 tok/s | 156,6 / 159,0 tok/s | 884,8 a 898,3 GB/s (72,0 % a 73,1 %) |
| Batching multi-sesión nativo (`C8`, 1.288 prompt / 512 out) | - | 807,7 tok/s agregado | 795,4 tok/s agregado | Decode Metal batcheado (`C1` a `C8`) |

Clúster multi-Mac (Mac Studio M5 Ultra + MacBook Pro M5 Max, Thunderbolt 5 RDMA):

| Modo | Prefill | Decode plano | Decode con MTP | Notas |
|---|---|---|---|---|
| Tensor Parallel (4K, prosa / código) | 4.408 / 4.511 tok/s | 107,9 / 107,8 tok/s | 121,0 / 149,7 tok/s | 4/4 coincidencia greedy bit-exacta vs plano (+29,3 % medio con MTP) |
| Tensor Parallel (32K, prosa / código) | 4.022 / 4.286 tok/s | 101,2 / 101,2 tok/s | 127,0 / 143,0 tok/s | Soporta `N >= 2` Macs con splits asimétricos de expertos y cabezas |
| Pipeline (`0:26 \| 27:output`) + MTP | - | - | 91,1 tok/s | NLL bit-exacto (0,61668 vs 0,61668 en solitario) |
| Co-Prefill (MBP helper `0:12` + Studio) | 368,7 / 461,7 ms/chunk | - | 179,7 tok/s | NLL bit-exacto (0,61668 vs 0,61668), 82,6 % del pico de BW del Ultra |

Verificación de calidad: suite oficial `mistral5-official` (100 prompts, 6.305 tokens) con NLL medio de 0,30329 nats/tok (SE 0,006883) frente a continuaciones greedy independientes de `ggml-org/llama.cpp` sin parchear (`5c9cd370b`) sirviendo `ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF` (`f3fb9c7ea`).

## Requisitos de hardware

- VRAM/memoria: 51,39 GiB de pesos en memoria (tier Pure, dos shards que se unen en un GGUF de 55.176.462.336 bytes). Recomendado 96/128 GB residentes, o 64 GB con streaming desde SSD.
- GPU recomendadas: Mac Studio M5 Ultra (256 GB) y MacBook Pro M5 Max (128 GB) son los equipos medidos; cualquier Apple Silicon con macOS 15 o posterior y memoria suficiente.
- Cabe en GPU de consumo: no aplica a GPUs NVIDIA/AMD convencionales; está optimizado para Apple Silicon con Metal. No hay datos de ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: aplicación Jucee (macOS, Apple Silicon) con descarga, verificación, unión de shards y lanzamiento automáticos; también es posible usar el checkout de código fuente con `./download_model.sh mistral5-mxfp4 --dir ~/Models` y `jucee-gguf-join`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización concreta.
- Latencia y throughput: ver tabla de benchmarks (hasta 181,5 tok/s con MTP en un Mac Studio M5 Ultra; 795-807 tok/s agregados en batching `C8`; 121-149,7 tok/s con MTP en tensor parallel de dos Macs).
- Almacenamiento: 51,39 GiB de descarga más 26 GiB adicionales de espacio libre durante la unión de shards.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B (esta ficha, GGUF MXFP4) | 98,49 B | 7,00 B | No disponible (probado hasta 32K) | mistral-5-ecosystem-open-weight-license | Hugging Face (jucee/Mistral-5-Nano-95B-GGUF) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95 B (aprox.) | 7 B (aprox.) | No disponible | No disponible | Hugging Face (modelo base) |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95 B (aprox.) | 7 B (aprox.) | No disponible | No disponible | Hugging Face (referencia de calidad) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; el NLL medio de 0,30329 nats/tok es una métrica de calidad de cuantización, no de veracidad.
- El modelo es text-only en Jucee: no hay codificador de visión ni capacidades de audio.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- La licencia `mistral-5-ecosystem-open-weight-license` está etiquetada como "other" en el Hub; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El modelo está optimizado para Apple Silicon con Metal; no hay datos de ejecución en GPUs NVIDIA/AMD ni de integración con vLLM, TGI, Ollama o llama.cpp.
- Requiere macOS 15 o posterior y Apple Silicon; la unión de shards necesita 26 GiB de espacio libre adicional y, para compilar `jucee-gguf-join`, Xcode Command Line Tools (o bien `python3` para el script alternativo).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-23; es una cuantización reciente y poco validada por la comunidad.
- No se han publicado datos de contexto máximo oficial ni de soporte de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/jucee/Mistral-5-Nano-95B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Aplicación Jucee: https://jucee.ai
- Repositorio Jucee: https://github.com/bitnautlabs/jucee
- Releases de Jucee: https://github.com/bitnautlabs/jucee/releases/latest
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
