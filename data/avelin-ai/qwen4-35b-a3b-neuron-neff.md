# avelin-ai/qwen4-35b-a3b-neuron-neff

## Resumen

`avelin-ai/qwen4-35b-a3b-neuron-neff` es un artefacto de grafos de ejecución precompilados (NEFF) para AWS Neuron, generados por AVELIN AI, que permiten ejecutar el modelo Mixture-of-Experts `Qwen/Qwen4-35B-A3B` (35.000 millones de parámetros totales, 3.000 millones activos) sobre NeuronCores de AWS Inferentia2 mediante el port de código abierto `avelin-ai/qwen4-neuron`. No es un modelo de pesos: el repositorio ocupa 0,3 GB y contiene cero pesos, que se inyectan en tiempo de ejecución directamente desde el repositorio base de Qwen.

La relevancia del artefacto está en el arranque sin compilación: al precargar la caché de compilación de Neuron se elimina la compilación HLO de primera ejecución. Según la model card, la ejecución de texto con MTP pasa de 49 a 31 minutos en `inf2.24xlarge` (12 NeuronCore-v2), y lo único que queda es cargar cada grafo en su core la primera vez. La versión v0.2 cubre texto, imágenes y vídeo, decodificación especulativa MTP y lotes de 4 u 8 peticiones.

El target de compilación es muy específico (instancia, AMI, SDK de Neuron, revisión del modelo base y revisión del código del port), por lo que cualquier desviación provoca un fallo de caché y recompilación local, con ejecución funcionalmente idéntica pero con la latencia de compilación inicial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; ejecución `bf16` con router en `fp32`; grafos Neuron (NEFF) compilados para Inferentia2 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 32.768 tokens de caché KV (`Lmax ∈ {4096, 32768}`) |
| Tipos de cuantizacion | No disponible (el artefacto ejecuta el modelo base en `bf16`, router en `fp32`; no incluye pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Sin pesos: 212 grafos `.neff` compilados y 215 ficheros `.hint` de índice de caché, más `SHA256SUMS` (427 ficheros, 164.548.608 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un Mixture-of-Experts de 35B parámetros totales y 3B activos. Este repositorio no entrena ni afina el modelo: distribuye los grafos de ejecución compilados para Neuron con `neuronx-cc 2.29.16866.0` sobre `torch-neuronx 2.14.3.1`. El reparto en 12 cores es `4,4,4,4,3,3,3,3,3,3,3,3` capas por core, con el codificador de visión en el core 10 y el mixer final, `lm_head` y la cabeza MTP en el core 11.

Las formas compiladas son: chunks de tokens `T ∈ {1, 2, 512, 1024, 2048}` (donde `T = 2` corresponde a la comprobación de MTP), caché KV `Lmax ∈ {4096, 32768}`, lotes de 4 y 8 slots, parches de visión `{256, 1024, 2048, 4096}` y bloques MoE de 64 filas con 64 bloques por llamada. La revisión del modelo base es `Qwen/Qwen4-35B-A3B` en el commit `c93e56b88723044caa5fb44d752795e41f7a0cc8` (modelo de texto, codificador de visión y cabeza MTP). No se dispone de datos de entrenamiento, composición del dataset ni uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto sobre el modelo base Qwen4-35B-A3B en Inferentia2 mediante el port `qwen4-neuron`.
- Procesamiento de imágenes y vídeo (v0.2 incorpora el codificador de visión con buckets de parches `{256, 1024, 2048, 4096}`).
- Decodificación especulativa MTP (Multi-Token Prediction): reduce la latencia de 82,3 a 66,9 ms por token en contexto corto.
- Procesamiento por lotes: 4 u 8 slots simultáneos, con 11,9 a 23,1 tokens/s de generación con 8 slots (sin contar el primer token de cada respuesta).
- Caché KV configurable de hasta 32.768 tokens.
- Ejecución en 12 NeuronCore-v2 con el modelo distribuido por capas entre cores.
- Arranque sin compilación: las 212 gráficas están precompiladas y verificadas con SHA-256.
- Tool calling, agentes y capacidades multilingües: no disponibles en la información proporcionada (son capacidades del modelo base, no documentadas aquí).

## Casos de uso

- Servicio de generación de texto en producción sobre AWS Inferentia: desplegar el port `qwen4-neuron` con la caché de grafos precargada en `/tmp/neff_cache` elimina la espera de compilación inicial (49 a 31 minutos en el run de texto con MTP), lo que hace viable el arranque de instancias bajo demanda.
- Atención al cliente multi-turno: con hasta 32.768 tokens de caché KV, el modelo mantiene conversaciones largas y contexto acumulado sin reiniciar la sesión.
- Análisis de documentos e imágenes: el bucket de parches de visión hasta 4096 permite procesar imágenes en el mismo pipeline de texto, devolviendo descripciones o extracción de información.
- Procesamiento de vídeo con descripción textual: la v0.2 incluye el codificador de visión para vídeo con los mismos buckets de parches, útil para resumen y etiquetado automático.
- Batching de peticiones concurrentes: con 8 slots y 23,1 tokens/s de generación, es adecuado para servir varias consultas cortas en paralelo en una sola instancia `inf2.24xlarge`.
- Evaluación de coste en Inferentia frente a GPU: al no incluir pesos, el artefacto permite montar un banco de pruebas comparativo reutilizando los pesos de `Qwen/Qwen4-35B-A3B` sin duplicar almacenamiento (165 MB de grafos frente a decenas de GB de pesos).
- Pipelines de investigación reproducibles: las revisiones fijadas (base `c93e56b`, port `8d8efde`, SDK `2.34.0`) y los checksums SHA-256 permiten reproducir exactamente el entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento proporcionados son de infraestructura y latencia:

| Metrica | Valor |
|---|---|
| Tiempo de compilación primera ejecución (texto con MTP, `inf2.24xlarge`) | 31 min con caché precargada frente a 49 min sin ella |
| Latencia por token (contexto corto, con MTP) | 66,9 ms (antes 82,3 ms) |
| Throughput con 8 slots | 23,1 tokens/s de generación (antes 11,9 tokens/s) |
| Instancia de referencia | `inf2.24xlarge` (12x NeuronCore-v2) |

## Requisitos de hardware

- Instancia objetivo: `inf2.24xlarge` con 12 NeuronCore-v2. `trn1.32xlarge` comparte arquitectura de core, pero la reutilización de caché entre instancias no está probada.
- Entorno exacto: Deep Learning AMI Neuron `torch-neuronx 2.14.3.1` (Ubuntu 24.04), Neuron SDK `2.34.0` (2026-12-03), `torch 2.14.0`, `torch-neuronx 2.14.3.1` (`c2c62770`), `neuronx-cc 2.29.16866.0` (`afdc7c06`).
- No cabe en GPU de consumo: los grafos NEFF solo se ejecutan en NeuronCores (Inferentia2/Trainium); no hay soporte para RTX, A100 ni H100.
- Almacenamiento: 0,3 GB para el artefacto de grafos; los pesos del modelo base deben descargarse aparte de `Qwen/Qwen4-35B-A3B`.
- Despliegue: mediante el repositorio `avelin-ai/qwen4-neuron` en la release `v0.2` (commit `8d8efde`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 66,9 ms/token en contexto corto con MTP y 23,1 tokens/s con 8 slots.
- Se está trabajando en kernels NKI (delta rule, MoE, atención dispersa) y paralelismo tensorial entre cores, según la hoja de ruta del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion |
|---|---|---|---|---|
| `avelin-ai/qwen4-35b-a3b-neuron-neff` | 35B totales / 3B activos | Hasta 32.768 tokens de KV | Apache 2.0 | Solo AWS Inferentia2/Trainium vía port |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 | GPU / CPU con frameworks habituales |
| `avelin-ai/qwen4-35b-a3b-neuron-neff` (revision v0.1) | 35B totales / 3B activos | No disponible en la informacion | Apache 2.0 | Inferentia2; solo 135 grafos de texto (sin vision ni MTP) |

No se dispone de datos de rendimiento de los modelos base ni alternativas para comparar resultados de benchmarks.

## Limitaciones y advertencias

- No contiene pesos: sin descargar `Qwen/Qwen4-35B-A3B` en la revisión exacta `c93e56b88723044caa5fb44d752795e41f7a0cc8`, los grafos no pueden ejecutarse.
- Cualquier diferencia de entorno (SDK de Neuron más reciente, otro reparto de cores, ficheros de código modificados) invalida la caché y fuerza recompilación local. Neuron codifica `source_file` y `source_line` en el HLO, así que incluso cambios de comentarios que desplacen líneas provocan fallo de caché.
- La reutilización de caché entre `inf2.24xlarge` y `trn1.32xlarge` no está probada; el target del compilador puede formar parte de la clave de caché.
- Solo funciona en NeuronCores de AWS; no es desplegable en GPU, CPU de consumo ni entornos fuera de AWS.
- Los buckets de visión (parches 256, 1024, 2048, 4096) y los tamaños de lote (4 u 8) están fijos; peticiones fuera de esas formas requieren recompilación.
- El throughput de 23,1 tokens/s con 8 slots está documentado sin contar el primer token de cada respuesta; el rendimiento efectivo puede ser menor en prompts largos.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones de uso comercial más allá de la licencia Apache 2.0.
- El paralelismo tensorial entre cores y los kernels NKI optimizados no están disponibles todavía en v0.2, lo que limita el rendimiento máximo.

## Enlaces

- Repositorio del artefacto en Hugging Face: https://huggingface.co/avelin-ai/qwen4-35b-a3b-neuron-neff
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Port y código de ejecución: https://github.com/avelin-ai/qwen4-neuron
- Release v0.2 del port: https://github.com/avelin-ai/qwen4-neuron/tree/v0.2
- Hoja de ruta y limitaciones: https://github.com/avelin-ai/qwen4-neuron#limitations-and-roadmap
- Artículos de AVELIN AI Lab: https://avelin.ai/lab
- Sitio de AVELIN AI: https://avelin.ai
