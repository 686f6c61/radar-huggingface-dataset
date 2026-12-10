# DamiaPoquet/Qwen4-35B-A3B-RDNA3-W4g128-W8g32

## Resumen

Qwen4-35B-A3B-RDNA3-W4g128-W8g32 es una cuantizacion optimizada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario DamiaPoquet. Se trata de una variante basada en `compressed-tensors` disenada especificamente para ejecutarse en GPUs AMD Radeon RX 7900 XTX (arquitectura RDNA 3, `gfx1100`, 24 GiB de VRAM) usando kernels HIP/WMMA nativos de vLLM ROCm nightly. El objetivo es hacer viable un modelo MoE de gran tamano y capacidad multimodal en hardware de consumo AMD, algo historicamente complicado por la falta de kernels cuantizados bien soportados en ROCm.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades de imagen-texto. Esta version cuantizada emplea una mezcla de precisiones: expertos enrutados en W4A16 g128, proyecciones Gated DeltaNet y atencion en W4/W8 segun el componente, `lm_head` en W8A16 g32, torre de vision preservada en BF16 y una tabla PLE (N-gram) mantenida en FP8 E4M3 en RAM del host. El resultado ocupa unos 18,9 GiB de VRAM en modo solo lenguaje, dejando margen en una unica RX 7900 XTX.

La relevancia actual radica en que demuestra que un MoE multimodal de ~57 mil millones de parametros totales puede servirse en una GPU de consumo AMD con vLLM, decodificacion especulativa MTP y compresion de KV cache ROCM_OCTAVE. Ademas, al usar `compressed-tensors` simetrico, mantiene compatibilidad nativa con NVIDIA Ampere (Marlin y Humming) en TP=1, TP=2 y TP=4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, QSA y torre de vision (base Qwen4-35B-A3B) |
| Parametros totales | 57.074.920.083 |
| Parametros activos | no disponible (modelo base A3B, ~3B activos segun nomenclatura; cifra exacta no confirmada en la informacion) |
| Longitud de contexto | no disponible (depende de la configuracion de KV cache; ROCM_OCTAVE permite compresion 5,2x vs FP16) |
| Tipos de cuantizacion | W4A16 g128 simetrico (expertos, atencion), W8A16 g32 (lm_head, GDN out_proj), BF16 (vision, capas no cuantizadas), FP8 E4M3 (tabla PLE) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de mezcla de expertos (40 capas con 256 expertos enrutados por capa) con componentes de atencion lineal tipo Gated DeltaNet (GDN) y QSA. Esta cuantizacion preserva la torre de vision en BF16 y mantiene sin cuantizar un "suelo obligatorio" en BF16 (servido como FP16): `embed_tokens`, `hyper_connection`, routers, `qsa_indexer`, `in_proj_a/b`, proyeccion PLE y normas. La tabla N-gram PLE de 20,5B parametros se conserva en FP8 E4M3 oficial de Qwen y se descarga a RAM del host mediante `Qwen4ExpPLEPinnedHostEmbedding`.

El proceso de cuantizacion usa AutoRound con calibracion extremo a extremo y escalas nativas en `float16`. Destaca el uso de Gram-SignRound analitico sobre un corpus de 512 x 2048 dominios, y el ajuste de `mtp.layers.0` sobre estados ocultos reales cuantizados (no RTN). Incluye el drafter MTP multi-paso de Qwen del 2026-12-07. No se dispone de informacion sobre el dataset de preentrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`), con torre de vision preservada en BF16.
- Soporte de tool calling / function calling (`--enable-auto-tool-choice`, `--tool-call-parser=qwen4`).
- Soporte de parser de razonamiento (`--reasoning-parser=qwen4`), con modo de razonamiento.
- Decodificacion especulativa MTP con `num_speculative_tokens=3` para acelerar inferencia.
- Capacidades multilingues: no disponible en detalle.
- Compatibilidad con backends `rdna3_int4_int8`, `rdna3`, `marlin` y `humming` en vLLM.

## Casos de uso

- Inferencia local en GPU AMD de consumo: servir un MoE multimodal de 57B totales en una unica RX 7900 XTX (24 GiB) gracias al footprint de 18,9 GiB en modo solo lenguaje, ideal para desarrolladores con hardware RDNA 3.
- Asistente multimodal con imagenes: al preservar la torre de vision en BF16 y usar `TP=2`, permite tareas de descripcion de imagenes, VQA y extraccion de informacion visual en un cluster de dos 7900 XTX.
- Agentes con tool calling: la configuracion incluye `--enable-auto-tool-choice` y parser `qwen4`, lo que permite integrar el modelo en pipelines de agentes que invocan funciones externas y APIs.
- Razonamiento multi-paso: el modo de razonamiento con parser dedicado y decodificacion especulativa MTP lo hace adecuado para tareas de razonamiento encadenado donde importa la latencia.
- Despliegue en infraestructura NVIDIA Ampere: al ser `compressed-tensors` simetrico, es compatible con Marlin y Humming en TP=1/2/4, permitiendo reutilizar el mismo checkpoint en A100 u otras GPUs Ampere.
- Servicio con contexto largo: usando `--kv-cache-dtype=octave_k3v3_compact` (5,2x de compresion frente a FP16) se puede maximizar la longitud de contexto en una sola GPU para procesamiento de documentos largos.
- Evaluacion e investigacion de cuantizacion: sirve como referencia reproducible de un pipeline AutoRound con calibracion KL y analisis de divergencia frente al profesor BF16.

## Benchmarks y rendimiento

| Metrica | Profesor BF16 | Cuantizado (FP16) | Cuantizado (BF16) |
|---|---:|---:|---:|
| NLL medio teacher-forced (nats/tok) | 1,07123 | 1,11005 | 1,11694 |
| Perplejidad media | 2,919 | 3,0345 | 3,0555 |
| KL media vs. BF16 | 0,00000 | 0,06853 | 0,08225 |
| Acuerdo Top-1 vs. BF16 | 100,00% | 92,56% | 91,59% |
| Logits finitos (0 NaN/Inf) | True | True | True |

Pruebas de arranque en vLLM nightly:

| Backend | Dtype | Cuant. activacion | Vision | Arranque | Codigo de muestra (tok/s) |
|---|---|---|---:|---:|---:|
| `marlin` | bfloat16 | WNA16 | False | True | 42,84 |
| `humming` | bfloat16 | WNA16 | False | True | 62,78 |
| `humming` | bfloat16 | INT8 (W4A8) | False | True | 59,57 |
| `humming` | bfloat16 | WNA16 | True | True | no disponible |

## Requisitos de hardware

- VRAM estimada (solo lenguaje): 18,918 GiB de pesos en GPU, con ~5,08 GiB libres en una RX 7900 XTX de 24 GiB.
- VRAM estimada (vision activada): 19,749 GiB, aproximadamente 10,37 GiB por GPU con TP=2.
- RAM del host: minimo 32 GB (idealmente 64 GB) para la tabla PLE FP8 fijada en RAM (19,074 GiB, 0 GiB de VRAM).
- GPU principal recomendada: AMD Radeon RX 7900 XTX (`gfx1100`, RDNA 3). Tambien compatible con NVIDIA Ampere (SM86) via Marlin/Humming en TP=1, TP=2 y TP=4.
- Cabe en GPU de consumo AMD (RX 7900 XTX). En NVIDIA, requiere Ampere o superior; el footprint condiciona el uso en consumer NVIDIA segun VRAM.
- Despliegue: vLLM ROCm nightly (`vllm/vllm-openai-rocm:nightly` o `:qwen4`) compilado despues del 7 de diciembre de 2026; no compatible con `v0.35.0`.
- Throughput de referencia: 42,84 tok/s (Marlin) y 62,78 tok/s (Humming) en generacion de codigo de muestra.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-RDNA3-W4g128-W8g32 (este) | 57.074.920.083 | no disponible | Apache 2.0 | Hugging Face (vLLM) |
| Qwen/Qwen4-35B-A3B (base) | 57.074.920.083 (mismo) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo frente a otras cuantizaciones del mismo modelo base (por ejemplo, GPTQ, AWQ o variantes FP8), por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Requiere una version concreta de vLLM ROCm nightly (posterior al 7 de diciembre de 2026); no funciona con versiones estables como `v0.35.0`.
- Dependencia fuerte de hardware AMD RDNA 3 (`gfx1100`); el rendimiento optimo esta ligado a kernels HIP/WMMA especificos.
- Necesita al menos 32 GB de RAM del host (ideal 64 GB) para la tabla PLE en RAM; sin esto el modelo no puede servirse correctamente.
- Perdida de calidad respecto al profesor BF16: 92,56% de acuerdo Top-1 y KL media de 0,06853, lo que implica divergencias en la distribucion de salida.
- Riesgo de alucinacion inherente al modelo base; no se aportan datos especificos de sesgos en la informacion disponible.
- Idiomas soportados no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B enlazados en la model card.
- El modelo tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad; usar en produccion requiere pruebas propias.
- El modo multimodal con vision requiere configuracion adicional (TP=2 o mayor VRAM) y no esta disponible en el modo `--language-model-only`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DamiaPoquet/Qwen4-35B-A3B-RDNA3-W4g128-W8g32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio vLLM (ROCm): https://github.com/vllm-project/vllm
