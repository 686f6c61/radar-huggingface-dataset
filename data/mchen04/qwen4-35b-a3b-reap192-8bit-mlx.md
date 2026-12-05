# mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX

## Resumen

Qwen4-35B-A3B-REAP192-8bit-MLX es una derivación del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario mchen04 en Hugging Face. Se trata de una poda REAP (Router-weighted Expert Activation Pruning) que reduce los expertos por capa de 256 a 192 (75% de retención) sobre la arquitectura MoE original, seguida de una cuantización afín de 8 bits en formato MLX para ejecución en Apple Silicon. El resultado conserva el pipeline image-text-to-text del modelo base, pero con un peso en disco de 52,6 GB y un tamaño de parámetros de 27.425.871.763 según los safetensors del repo.

La relevancia de esta ficha es doble. Por un lado, demuestra que es posible ejecutar un MoE multimodal de la familia Qwen4 con 8 expertos activos por token en hardware de consumo Apple, concretamente un Mac mini M4 con 24 GiB de RAM unificada, tal como reporta el autor con resultados medidos. Por otro, introduce un loader de memoria acotada (`run_bounded.py`) con almacenamiento PLE respaldado por mmap, lo que permite cargar porciones del modelo bajo demanda en lugar de residentes en memoria.

El modelo se distribuye bajo licencia Apache-2.0, mantiene el commit inmutable del upstream (`849378c8db0d4537b7c6731738147378729d8920`) y está pensado para experimentación e inferencia local en el ecosistema MLX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni información sobre idiomas soportados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (qwen4_moe) con vision tower; transformer con expertos dispersos |
| Parámetros totales | 27.425.871.763 (según safetensors del repo) |
| Parámetros activos | 8 expertos por token (configuración `num_experts_per_tok=8`); parámetros activos no disponibles |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín, `group_size=64` en lineales, `switch_mlp` y router gates; 8-bit afín `group_size=32` en PLE (mmap); vision tower/norms/biases/conv1d en bfloat16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `ple-store.json`, `reap_manifest.json` y `run_bounded.py` incluidos |
| Bits efectivos | 8.616 residentes / 8.780 totales |
| Tamaño en disco | 52,6 GB (repo); 27,51 GiB residentes, 49,02 GiB totales |
| Expertos por capa | 192 de 256 (75% retención tras poda REAP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de la familia Qwen4, con una torre de visión y una arquitectura de mezcla de expertos dispersa. Esta derivación aplica una poda REAP capa por capa: se calculó la saliencia por experto con la fórmula `s_j = mean_x(g_j(x) * ||E_j(x)||_2)` sobre 96 muestras multidominio, y se retuvieron los 192 expertos más salientes de cada capa (de 256 originales), con los índices exactos documentados en `reap_manifest.json`. El gate router se mantiene con 8 expertos activos por token, coherente con el modelo base.

La cuantización es afín de 8 bits con `group_size=64` para las capas lineales, `switch_mlp` y los gates del router, y `group_size=32` para el PLE almacenado en mmap (`ple-store.json`, 21,46 GiB). La torre de visión, normas, biases y conv1d permanecen en bfloat16 sin cuantizar. El autor incluye un loader reproducible de memoria acotada (`run_bounded.py`) que permite fijar un presupuesto de caché (por ejemplo, 6,0 GiB) y cargar expertos bajo demanda desde el almacén mmap. No hay información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Procesamiento de imágenes mediante la torre de visión en bfloat16.
- Mezcla de expertos con 8 expertos activos por token, lo que reduce el cómputo por token frente a un modelo denso del mismo tamaño total.
- Inferencia local en Apple Silicon mediante MLX 0.32.5 y mlx-vlm (commit fijado).
- Ejecución con presupuesto de memoria acotado mediante `run_bounded.py` y almacenamiento PLE en mmap.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de consumo: el modelo está verificado en un Mac mini M4 con 24 GiB de RAM unificada, con un pico de memoria Metal de 7,95 a 9,35 GiB según contexto, lo que lo hace adecuado para desarrolladores que quieran probar un MoE multimodal sin GPU dedicada.
- Prototipado de asistentes imagen-texto: al aceptar pares imagen-texto, sirve para construir demos de descripción de imágenes, respuesta a preguntas visuales o extracción de información de capturas y documentos escaneados en local.
- Evaluación de técnicas de poda y cuantización: los ficheros `reap_manifest.json`, `quantize_report.json`, `parity_summary.json` y `release_matrix.json` permiten reproducir y auditar el pipeline REAP y la cuantización 8-bit, útil para investigadores que estudien compresión de MoE.
- Experimentación con loaders de memoria acotada: `run_bounded.py` con `--cache-gib` permite medir el impacto del presupuesto de caché en latencia y memoria, un caso práctico para quien diseñe sistemas de inferencia en hardware con RAM limitada.
- Tareas de QA textual de baja latencia en local: el autor reporta 9/10 en QA textual retenida y perplejidad de 3,2814 sobre 543 tokens, lo que sugiere utilidad para asistentes de preguntas y respuestas de dominio acotado en entornos sin conectividad.
- Investigación en eficiencia de decodificación: con velocidades de decodificación de 1,68 a 2,31 tok/s en M4, el modelo es útil como banco de pruebas para estudiar el cuello de botella de memoria en MoE cuantizados, más que para producción de alto throughput.
- Despliegue educativo y de auditoría de licencias: al ser Apache-2.0 y con linaje fijado a un commit inmutable, encaja en entornos docentes o de auditoría que requieran trazabilidad completa del modelo.

## Benchmarks y rendimiento

El autor publica resultados medidos en un Mac mini M4 con 24 GiB de RAM, con `qwen4_mlx.bench --bounded-cache-gib 6.0`, calentado, 3 repeticiones por contexto, 64 tokens de salida y 0 errores:

| Contexto | Prompt tok/s (mediana) | Decode tok/s (mediana) | Pico memoria Metal | Errores |
|---|---|---|---|---|
| 128 | 3,80 (3,76–3,87) | 2,31 (2,14–2,34) | 7,95 GiB | 0 |
| 1024 | 15,17 (15,17–15,18) | 1,88 (1,80–1,90) | 8,59 GiB | 0 |
| 4096 | 27,82 (27,77–27,92) | 1,68 (1,67–1,71) | 9,35 GiB | 0 |

Métricas de calidad retenida reportadas por el autor:

| Métrica | Valor |
|---|---|
| Perplejidad retenida (543 tokens) | 3,2814 (mean_nll = 1,1883) |
| QA textual retenida | 9/10 (90%) |
| QA visual retenida | 3/4 (75%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 27,51 GiB residentes y 49,02 GiB totales en disco; el pico de memoria Metal medido en M4 con caché de 6 GiB oscila entre 7,95 y 9,35 GiB según contexto.
- Hardware verificado: Mac mini M4 con 24 GiB de RAM unificada, con 0 errores en las pruebas.
- GPU dedicadas: no se han publicado pruebas en A100, H100 ni RTX 4090; el formato MLX está orientado a Apple Silicon, por lo que el despliegue en CUDA requeriría conversión y no está documentado.
- ¿Cabe en GPU de consumo? En Apple Silicon sí, según el autor; en GPU NVIDIA de consumo no hay datos disponibles.
- Opciones de despliegue: MLX 0.32.5 con mlx-vlm (commit `f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d`), `run_bounded.py` y `reproduce.py`. vLLM, llama.cpp, Ollama y TGI no están documentados para este repo.
- Latencia y throughput: 1,68–2,31 tok/s de decodificación y 3,80–27,82 tok/s de prompt según contexto en M4; no hay datos para otro hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-REAP192-8bit-MLX (este) | 27,43 B (repo) | no disponible | Apache-2.0 | Hugging Face, MLX | Poda REAP 75%, 8-bit, multimodal, verificado en M4 |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo original sin poda ni cuantización; referencia de linaje |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con otras alternativas de poda REAP o cuantizaciones MLX de la misma familia.

## Limitaciones y advertencias

- El modelo es una poda del 25% de expertos por capa; puede degradar capacidades respecto al base en tareas que dependan de expertos podados, aunque el autor reporta perplejidad y QA retenidas razonables.
- El throughput es bajo: 1,68–2,31 tok/s de decodificación en M4, insuficiente para producción interactiva de alta demanda.
- No hay información sobre sesgos, idiomas soportados ni evaluación de alucinación en la información proporcionada.
- El pipeline es image-text-to-text, pero solo se reportan 4 muestras de QA visual (3/4 correctas), una muestra pequeña para extraer conclusiones robustas.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías; conviene verificar el linaje del commit upstream antes de desplegar.
- El despliegue está atado a versiones fijadas (MLX 0.32.5, transformers 5.26.0, huggingface_hub 2.5.0, commit concreto de mlx-vlm); cambios de versión pueden romper la reproducibilidad.
- El formato MLX limita el uso a Apple Silicon; no hay soporte documentado para CUDA, ROCm ni CPU genérica.
- El almacenamiento PLE en mmap requiere gestionar el presupuesto de caché (`--cache-gib`); un valor mal ajustado puede provocar swapping o errores de memoria.
- No se han publicado benchmarks estándar, por lo que la comparación con otros modelos de la misma categoría queda pendiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mchen04/Qwen4-35B-A3B-REAP192-8bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream fijado: `849378c8db0d4537b7c6731738147378729d8920`
- Repositorio mlx-vlm (commit fijado): https://github.com/Blaizzy/mlx-vlm/tree/f7fcdbe30c6258aee2c4cc0455f61ecfa0bd3c0d
- Ficheros de evidencia incluidos en el repo: `eval_receipt.json`, `reap_manifest.json`, `quantize_report.json`, `parity_summary.json`, `release_matrix.json`, `run_bounded.py`, `reproduce.py`
- Paper o blog de REAP: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
