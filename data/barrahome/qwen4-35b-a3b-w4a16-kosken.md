# BarraHome/Qwen4-35B-A3B-W4A16-Kosken

## Resumen

Qwen4-35B-A3B-W4A16-Kosken es una cuantizacion del modelo Qwen4-35B-A3B desarrollada por el usuario BarraHome, orientada a ejecutar un modelo MoE de gran tamano en una unica GPU de 32 GB. El checkpoint combina expertos enrutados en INT4 (AutoRound) con capas densas y LM head en INT8, lo que permite servir el modelo con vLLM sobre hardware AMD RDNA4 (Radeon AI PRO R9700, gfx1201) ocupando aproximadamente 21,47 GiB de VRAM en pesos.

El modelo base Qwen4-35B-A3B es un transformer MoE desarrollado por el equipo Qwen, con arquitectura que incluye atencion hibrida (DeltaNet y QSA), expertos compartidos y una capa MTP (multi-token prediction) para decodificacion especulativa. Esta cuantizacion preserva esa estructura y anade una tabla n-gram PLE en FP8 E4M3 en lugar de BF16, reduciendo el peso total del checkpoint a 42,3 GB en disco.

La relevancia de esta ficha radica en que demuestra la viabilidad de servir un MoE de ~35B parametros totales en una GPU de consumo profesional de 32 GB con vLLM y ROCm, con velocidades de decodificacion de 86,8 a 100,3 tok/s en una sola peticion y una cache KV de hasta 276.889 tokens con FP8 KV. Es un checkpoint experimental, sin descargas ni likes, publicado el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + QSA), expertos compartidos, capa MTP y tabla n-gram PLE |
| Parametros totales | 6.115.851.145 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 131.072 tokens configurados en el comando de servicio (`--max-model-len 131072`) |
| Tipos de cuantizacion | INT4 group 128 simetrico (expertos enrutados, AutoRound 200 iteraciones); INT8 por canal (capas densas, shared experts, lm_head); FP8 E4M3 (tabla n-gram PLE); BF16 (routers, gates, indexer, embeddings, resto de MTP); INT4 group 32 (expertos MTP) |
| Idiomas soportados | no disponible en la model card; los textos de evaluacion NLL incluyen espanol e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinando atencion DeltaNet (con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`) y un indexador QSA. Incluye expertos compartidos, gates de mezcla hyper-connection y proyecciones PLE. La capa MTP procede de la actualizacion de Qwen del 7 de diciembre de 2026 y se usa para decodificacion especulativa.

La cuantizacion se realizo con AutoRound 0.17.0 sobre transformers 5.27.0, partiendo del checkpoint BF16 de Qwen/Qwen4-35B-A3B. El conjunto de calibracion fueron 128 muestras de 2.048 tokens de NeelNanda/pile-10k con 200 iteraciones. El proceso lee la tabla n-gram de 41 GB mediante mmap en CPU y tardo 3,7 horas en una R9700 con 122 GB de RAM de host (83 GB de pico). Posteriormente, un script de empalme (`splice_kosken.py`) anade la tabla n-gram FP8 y la capa MTP, y corrige el indice y la configuracion de cuantizacion. Dos detalles tecnicos relevantes: se elimino `shared_expert` de la lista de ignorados predefinida de AutoRound para Qwen4, y en ROCm es necesario definir `CT_ENFORCE_EAGER=1` porque compressed-tensors usa un kernel Triton que invoca una funcion `libdevice` solo disponible en CUDA.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general con modo de razonamiento (el comando de servicio incluye `--reasoning-parser qwen4`).
- Generacion de codigo: los textos de evaluacion incluyen archivos fuente en Go y Python, con NLL de 0,5816 y 0,4634 respectivamente.
- Tool calling / function calling: soportado mediante `--tool-call-parser qwen4 --enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y agentes: la configuracion de servicio incluye decodificacion especulativa MTP y prefix caching, adecuada para flujos agenticos.
- Capacidades multilingues: la model card no detalla idiomas; los textos de evaluacion incluyen documentacion en espanol e ingles.
- Vision: la torre de vision existe en el checkpoint en BF16 pero no se ha probado; se recomienda servir con `--language-model-only`.
- Decodificacion especulativa: capa MTP con `num_speculative_tokens: 1` y `index_share_for_mtp_iteration: true`.

## Casos de uso

- Servicio de LLM en una unica GPU de 32 GB: el checkpoint ocupa 21,47 GiB en pesos, dejando espacio para cache KV FP8 de hasta 276.889 tokens con `--gpu-memory-utilization 0.9`. Adecuado para equipos con una Radeon AI PRO R9700 que quieran servir un MoE de ~35B sin multi-GPU.
- Generacion de codigo en produccion: el modelo soporta tool calling y parser de razonamiento en vLLM, lo que permite integrarlo en pipelines de CI/CD o asistentes de codigo con contexto largo (131.072 tokens) para repositorios completos.
- Atencion al cliente automatizada: la ventana de contexto de 131.072 tokens y la cache KV de hasta 276.889 tokens permiten conversaciones multi-turno con historial extenso y documentos de referencia.
- Procesamiento de documentacion tecnica en espanol e ingles: los resultados NLL en documentacion de producto (1,9522 en espanol, 1,6239 en ingles) indican un comportamiento razonable para resumen y extraccion sobre textos corporativos.
- Agentes autonomos con razonamiento multi-paso: la combinacion de modo de razonamiento, tool calling y decodificacion especulativa MTP (86,8 a 100,3 tok/s) lo hace viable para bucles agenticos con latencia interactiva.
- Despliegue en infraestructura AMD ROCm: es uno de los pocos checkpoints documentados y probados en gfx1201 (RDNA4) con vLLM 0.35, util para entornos que no disponen de GPUs NVIDIA.
- Evaluacion e investigacion de cuantizacion: los scripts de cuantizacion y empalme estan incluidos en el repositorio, lo que facilita reproducir el proceso o adaptarlo a otros tamanos de grupo.

## Benchmarks y rendimiento

Los datos disponibles son de perplejidad (NLL) y rendimiento de servicio, comparados con el checkpoint ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound usando la misma imagen de vLLM y los mismos flags:

| Metrica | ultimaterex | Este checkpoint |
|---|---|---|
| NLL medio por token (24.632 tokens) | 1,0596 | 1,0465 |
| Documentacion en espanol (5.735 tokens) | 1,9729 | 1,9522 |
| Documentacion en ingles (4.201 tokens) | 1,6544 | 1,6239 |
| Codigo Go (8.034 tokens) | 0,5856 | 0,5816 |
| Codigo Python (6.662 tokens) | 0,4699 | 0,4634 |
| Pesos en memoria GPU | 21,97 GiB | 21,47 GiB |
| Cache KV con FP8 KV y 0,9 de utilizacion | 240.844 tokens | 255.590 a 276.889 tokens |
| Decodificacion, una peticion, MTP 1, greedy | 86,5 a 97,4 tok/s | 86,8 a 100,3 tok/s |
| Aceptacion MTP, greedy | 0,777 | 0,736 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La velocidad de decodificacion en la maquina de prueba tiene dos estados (aproximadamente 63-72 tok/s y 87-100 tok/s); la tabla recoge el estado rapido. La menor aceptacion MTP con los pesos del 7 de diciembre de 2026 no se debe a la cuantizacion INT4, ya que con la capa MTP en BF16 la aceptacion es 0,740.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,47 GiB de pesos en GPU; con cache KV FP8 y 0,9 de utilizacion de memoria se alcanzan 255.590 a 276.889 tokens de cache en una GPU de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, gfx1201, RDNA4), unica configuracion probada. No se han probado GPUs NVIDIA ni CDNA.
- Cabe en GPU de consumo: si, en GPUs de 32 GB; no se ha verificado en GPUs de 24 GB.
- Opciones de despliegue: vLLM 0.35 (imagen ROCm, torch 2.14.0+rocm10.1.0, modelo Qwen4Exp AMD) con `--trust-remote-code`, `--language-model-only`, `--kv-cache-dtype fp8`, `--enable-chunked-prefill`, `--enable-prefix-caching` y configuracion especulativa MTP.
- Latencia y throughput: 86,8 a 100,3 tok/s en decodificacion con una peticion y MTP 1 en estado rapido; 63 a 72 tok/s en estado lento. No se proporcionan datos de throughput agregado con `--max-num-seqs 16`.
- RAM de host: el proceso de cuantizacion requirio 122 GB (83 GB de pico); para inferencia no se especifica.
- Limitaciones de despliegue: no probado con tensor parallelism; la torre de vision no esta probada y debe desactivarse con `--language-model-only`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BarraHome/Qwen4-35B-A3B-W4A16-Kosken | 6.115.851.145 en safetensors; base 35B-A3B | 131.072 tokens configurados | INT4/INT8/FP8/BF16 mixta | Apache-2.0 | Hugging Face, 0 descargas |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | mismo modelo base | no disponible | INT4 densas, BF16 LM head y shared experts | Apache-2.0 (presumible, no confirmado) | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | BF16 | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental con 0 descargas y 0 likes; no ha pasado por validacion de la comunidad.
- Solo probado en una AMD Radeon AI PRO R9700 (gfx1201); no probado en GPUs NVIDIA, CDNA ni con tensor parallelism.
- La torre de vision no esta probada; debe servirse con `--language-model-only`.
- La aceptacion MTP es inferior (0,736 frente a 0,777 del checkpoint de referencia), lo que reduce la ganancia de la decodificacion especulativa.
- La velocidad de decodificacion tiene dos estados en la maquina de prueba (63-72 tok/s y 87-100 tok/s) y puede cambiar durante una ejecucion; los datos de la tabla corresponden al estado rapido.
- Riesgo de alucinacion inherente a los LLM; no se han publicado evaluaciones de sesgo, toxicidad o robustez.
- Idiomas soportados no documentados; la evaluacion se limita a textos en espanol e ingles.
- Requiere `--trust-remote-code` y `CT_ENFORCE_EAGER=1` en ROCm; el kernel Triton de compressed-tensors invoca una funcion `libdevice` solo disponible en CUDA.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado.
- El nombre del modelo base indica 35B-A3B, pero el recuento real de parametros en safetensors es de 6.115.851.145; conviene verificar el numero de parametros activos antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/BarraHome/Qwen4-35B-A3B-W4A16-Kosken
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
