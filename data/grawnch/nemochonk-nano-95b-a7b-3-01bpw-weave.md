# Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-3.01bpw-Weave es una cuantizacion de casi perdida (near-lossless) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, tambien conocido como Mistral 5 Nano, publicado por el usuario Grawnch. El modelo original es un MoE hibrido de 95B parametros totales con 7B activos, que combina Gated DeltaProduct, Sparse MQA, Shortcut MoE de 512 expertos y Wide Residual con `num_residuals=3`, ademas de torre de vision y soporte multimodal image-text-to-text.

Esta version aplica el esquema de cuantizacion propietario Weave `WV-v8.1`, que combina `QTIP-V3` (`V3_FROB_G256`, `cb_mode=2`, `L=16`) a 3.0124 bpw uniformes en los bloques MoE enrutados con una espina hibrida `SWZ8_G32` (~8.5 bpw) mediante Cholesky-GPTQ. El resultado ocupa 40.42 GiB en disco, frente a los 55.15 GiB de la referencia `MXFP8+MXFP4`, y requiere el runtime `wv_runtime >= v1.5.46` con soporte para CUDA, Vulkan, Metal, Apple Silicon y Blackwell `sm_120`.

Su relevancia practica es que permite ejecutar un MoE de 95B parametros con 7B activos en una unica GPU de 48 GB (RTX 6000, L40S) o en 2x24 GB (RTX 3090/4090) con 0% de offload de expertos, manteniendo una perplejidad practicamente identica a la del profesor BF16 nativo (`dPPL = -0.13%`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: Gated DeltaProduct + Sparse MQA + Shortcut MoE (512 expertos, top-10) + Wide Residual (`num_residuals=3`) + torre de vision |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | No disponible de forma explicita en la model card; se mencionan configuraciones de 8K y 32K KV en las mediciones de VRAM |
| Tipos de cuantizacion | Weave `WV-v8.1`: `QTIP-V3` 3.0124 bpw (`3b00`) en MoE enrutado, `SWZ8_G32` (~8.5 bpw) en espina hibrida y torre de vision, `SWZ4_G32` en el drafter `IsoWreath-Parallel`, KV en Q8/FP8 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | `.safetensors` (43 shards) + `isowreath_par/` + ficheros JSON; libreria `custom` |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido con componentes de estado recurrente: Gated DeltaProduct (GDP) con rank-3 Householder, atencion Sparse MQA, y una Shortcut MoE de 512 expertos con top-10 enrutamiento distribuida en 28 bloques. Ademas incorpora Wide Residual con `num_residuals=3`, una torre de vision para entradas image-text-to-text y un drafter MTP (Multi-Token Prediction) nativo de profundidad 3. La cuantizacion Weave `WV-v8.1` mantiene los logits y routers de Wide Residual en FP32/BF16 sin perdida, cuantiza la espina hibrida con Cholesky-GPTQ `SWZ8_G32` (GEMV Split-K coalescido a 128B) y aplica `QTIP-V3` uniforme a los expertos enrutados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original. La cuantizacion se valido contra los logits del profesor nativo en 40,920 posiciones de tokens held-out, con 0 solapamiento de 12-gramas con la calibracion, midiendo KLD y perplejidad en 4 dominios core y 6 dominios OOD (multilingue, codigo poliglota, JSON tool-call). El drafter `IsoWreath-Parallel` incluido es un modelo especulativo de 5 capas `SWZ4_G32` con shortlist de 64K ordenada por frecuencia, y el modelo soporta decodificacion especulativa con paridad greedy bit-exacta 5/5.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text mediante torre de vision (`vision_tower.safetensors`, carga perezosa en turnos con imagen).
- Generacion de codigo en multiples lenguajes (se miden rendimientos en python y rust en la model card).
- Soporte de tool calling / function calling (se reportan velocidades especificas para `tool_calls` en el modo especulativo).
- Modo de razonamiento con etiquetas think.
- Capacidades multilingues en 12 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso, chino, arabe e hindi.
- Decodificacion especulativa integrada mediante MTP nativo de profundidad 3 y drafter `IsoWreath-Parallel` auto-descubierto.
- Ejecucion en CUDA, Vulkan, Metal, Apple Silicon y Blackwell `sm_120`.

## Casos de uso

- Atencion al cliente automatizada multilingue: el modelo cubre 12 idiomas y soporta conversaciones multi-turno con KV en Q8/FP8; con 8K de contexto y `--embed-in-ram` cabe en una A100-40GB, lo que permite desplegar un asistente por GPU sin offload.
- Generacion de codigo en produccion: el soporte de tool calling y el rendimiento medido en python (222-226 tok/s) y rust (206-219 tok/s) con `IsoWreath-Parallel` lo hacen adecuado para asistentes de codigo integrados en pipelines de CI/CD con llamadas a funciones.
- Agentes multi-paso con function calling: el modo `tool_calls` alcanza 300-305 tok/s en vivo en Blackwell, lo que reduce la latencia por paso en bucles de agente que encadenan varias llamadas a herramientas.
- Procesamiento de documentos con imagenes: la torre de vision `SWZ8_G32` (1.65 GiB, carga perezosa) permite extraer informacion de capturas, formularios o diagramas en flujos image-text-to-text sin mantener la torre residente en VRAM.
- Servicio de inferencia por lotes de alta concurrencia: con `BS=64` se miden 1,105 tok/s agregados (64/64 OK), adecuado para backends de resumen o clasificacion masiva en una unica GPU de 48 GB.
- Despliegue en estaciones de trabajo Apple Silicon: el runtime soporta Metal y Apple Silicon, y el checkpoint de 40.42 GiB cabe en equipos de 48-64 GB de memoria unificada, habilitando inferencia local de un MoE de 95B.
- Razonamiento con modo think en entornos con presupuesto de VRAM ajustado: en 2x24 GB (RTX 3090/4090) con 0% de offload de expertos se obtienen 207-262 tok/s en tareas de razonamiento, viable para prototipado local.

## Benchmarks y rendimiento

Metricas de cuantizacion medidas contra los logits del profesor nativo `mistralai/NemoChonk-Nano-95B-A7B-Preview` en 40,920 posiciones held-out:

| Modelo / Tier | Tamano en disco | ALL-10 KLD | CORE-4 KLD | OOD-6 KLD | ALL-10 PPL (dPPL%) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Referencia nativa `MXFP8`-spine + `MXFP4`-experts | 55.15 GiB | 0.007981 | 0.004379 | 0.010382 | 3.8902 (-0.42%) | 97.43% | 99.96% |
| `WV-v8.1` `3.01bpw` R1 (esta release) | 40.42 GiB | 0.028783 | no disponible | no disponible | 3.9013 (-0.13%) | 94.50% | 99.83% |

Rendimiento medido en Blackwell (RTX PRO 6000 G4, `sm_120a`, `wv_runtime v1.5.46`):

| Escenario | Resultado |
|---|---|
| Prefill (4096 tokens, nsys) | 21,471 tok/s (190.8 ms) |
| Decode B=1 sin especulacion | 187.1 tok/s (nsys), 191.7-198.3 tok/s en `wv-serve` |
| Decode B=1 con `IsoWreath-Parallel` | 207-305 tok/s en HTTP segun dominio (tool_calls 300-305, think 253-262, python 222-226, rust 206-219, prose 198-207) |
| Decode B=1 con `IsoWreath-Parallel` (nsys) | 425.8 tok/s (M=4, tau=3.60) / 464.3 tok/s (M=8, tau=4.65) |
| Throughput por lotes | B=2: 356 tok/s; B=4: 512 tok/s; B=8: 697 tok/s; BS=64: 1,105 tok/s agregados (64/64 OK) |
| Contexto 66K con `--kv-offload ram` | 171 tok/s con paridad bit-exacta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico en vivo: 37.80 GiB con `--embed-in-ram`, `n_cold_in_ram=0`, KV Q8 a 8K, estados GDP y MTP; 42.9 GiB con embeddings en VRAM, KV FP8 a 32K y `IsoWreath-Parallel`.
- Cabe completo en GPU en A100-40GB, RTX 6000 48 GB, L40S o Apple Silicon de 48-64 GB, con 0% de offload de expertos.
- Tambien cabe en 2x24 GB (RTX 3090/4090) con 0% de offload.
- Desglose de VRAM: MoE enrutado 31.63 GiB, espina hibrida 4.42 GiB, MTP 1.13 GiB, drafter `IsoWreath-Parallel` 0.09 GiB, scratch + KV 8K + estados GDP 0.63 GiB; embeddings BF16 1.50 GiB en RAM; torre de vision 1.65 GiB con carga perezosa.
- Opciones de despliegue: runtime propietario `wv_runtime >= v1.5.46` (`wv-serve`), con backend CUDA, CPU, Vulkan y Metal; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia estimados: 21,471 tok/s de prefill y 187-305 tok/s de decode en RTX PRO 6000 G4; 1,105 tok/s agregados con batch 64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-3.01bpw-Weave | 95B totales / 7B activos | no disponible (mediciones a 8K y 32K KV) | 40.42 GiB | `mistral-5-ecosystem-open-weight-license` | ALL-10 KLD 0.028783, Top-1 94.50% |
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | no disponible | ~29.16 GiB VRAM | `mistral-5-ecosystem-open-weight-license` | Tier para RTX 5090 de 32 GB |
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave | 95B totales / 7B activos | no disponible | ~23.0 GiB VRAM | `mistral-5-ecosystem-open-weight-license` | Tier para RTX 4090/3090 de 24 GB |
| Referencia nativa `MXFP8+MXFP4` | 95B totales / 7B activos | no disponible | 55.15 GiB | `mistral-5-ecosystem-open-weight-license` | ALL-10 KLD 0.007981, Top-1 97.43% |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente `wv_runtime >= v1.5.46`; no es compatible con runtimes estandar como vLLM, llama.cpp u Ollama segun la model card.
- La licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) impone condiciones especificas de uso; debe revisarse el fichero `LICENSE.md` antes de cualquier despliegue comercial.
- La cuantizacion introduce una degradacion medible frente al profesor nativo: Top-1 baja de 97.43% a 94.50% y el KLD ALL-10 sube de 0.007981 a 0.028783, aunque la perplejidad se mantiene (`dPPL = -0.13%`).
- Los benchmarks de calidad reportados son de fidelidad de cuantizacion (KLD, PPL, Top-1/Top-5 contra el profesor), no de capacidades de tarea (razonamiento, codigo, matematicas); no hay datos publicados de MMLU, HumanEval o GSM8K.
- Las mediciones de rendimiento corresponden a una unica configuracion de hardware (RTX PRO 6000 G4, `sm_120a`); el rendimiento en otras GPU o en Apple Silicon no esta cuantificado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones idiomaticas especificas del modelo base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-22; es una publicacion muy reciente sin validacion comunitaria.
- El contexto maximo no se declara de forma explicita; las configuraciones documentadas llegan a 32K KV en VRAM completa y 66K con offload de KV a RAM.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-3.01bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Tier 2.25bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Tier 1.74bpw: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
