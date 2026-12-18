# jc-914/Qwen4-35B-A3B-abliterated-W4A16-INT4

## Resumen

`jc-914/Qwen4-35B-A3B-abliterated-W4A16-INT4` es una cuantizacion W4A16 INT4 simetrica en formato `compressed-tensors` (`pack-quantized`) del modelo Qwen4-35B-A3B en su variante "abliterated", publicada por el usuario jc-914. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura del identificador. La cuantizacion se ha realizado con Intel AutoRound (200 iteraciones, 128 muestras, longitud de secuencia 2048) y esta disenada especificamente para los kernels Marlin W4A16 INT4 nativos de vLLM.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35B en GPUs de gama media con 16 GB de VRAM por tarjeta (verificado en 2x NVIDIA A2, Ampere SM 8.6), con los pesos del modelo residentes en GPU y solo la tabla `ngram_embedding` de PLE (FP8, 20,48 GB) descargada a RAM del host. Incluye soporte nativo de Multi-Token Prediction (MTP) para decodificacion especulativa y parsers de razonamiento y tool calling de Qwen4.

El checkpoint ocupa 42,31 GB en disco (10 shards safetensors, 96.109 tensores) y la variante "abliterated" implica que se ha eliminado o reducido la direccion de rechazo en el modelo base, lo que afecta a su comportamiento en contenidos sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`), con atencion lineal y atencion estandar, segun los modulos citados en la model card |
| Parametros totales | 35B (segun el identificador del modelo; no verificado en la model card) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el identificador; no verificado) |
| Longitud de contexto | Hasta 1.048.576 tokens (configuracion recomendada en vLLM con VRAM suficiente); 65.536 tokens en el ejemplo verificado con 2x A2 |
| Tipos de cuantizacion | W4A16 INT4 simetrica (`compressed-tensors`, `pack-quantized`, `group_size=128` en capas principales; `group_size=32` en expertos MTP enrutados); capas sensibles en BF16; tabla PLE en FP8 (`float8_e4m3fn`) |
| Idiomas soportados | No disponible (el campo de idiomas de la model card esta vacio) |
| Licencia | Apache-2.0 (derivada de `Qwen/Qwen4-35B-A3B`) |
| Formato de pesos | Safetensors (`compressed-tensors`), 10 shards, 96.109 tensores; incluye `model-mtp.safetensors` y `model-fp8-ple-00001..00005.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B, un Mixture-of-Experts con 40 capas de decodificador. Segun la model card, se han cuantizado 30.850 capas en total, con `group_size=128` en las capas principales de transformer y MoE, dejando 585 capas sensibles en BF16: `lm_head`, `embed_tokens`, `hyper_connection`, `ple.key_proj`, `ple.value_proj`, `linear_attn.in_proj_a`, `linear_attn.in_proj_b`, `shared_expert.*`, `shared_expert_gate`, `self_attn.indexer.index_qk_proj` y `visual.*`. La presencia de modulos `linear_attn` y `visual` sugiere atencion lineal hibrida y componentes de vision, aunque la model card no detalla la arquitectura completa.

El proceso de cuantizacion usa Intel AutoRound con 200 iteraciones, 128 muestras de calibracion, longitud de secuencia 2048, batch size 2 y acumulacion de gradiente 2. El checkpoint incluye Multi-Token Prediction (MTP) en `model-mtp.safetensors`, con expertos enrutados en INT4 simetrico (`group_size=32`) y capas de atencion, compartidas y de proyeccion en BF16. La tabla PLE `ngram_embedding` se mantiene en FP8 y esta disenada para descargarse a RAM del host mediante `--engram-config '{"cpu_offload": true}'`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con soporte de razonamiento y modo de pensamiento (etiquetas think), segun el parser `--reasoning-parser qwen4`.
- Tool calling y function calling nativos mediante `--enable-auto-tool-choice` y `--tool-call-parser qwen4`.
- Decodificacion especulativa con Multi-Token Prediction (MTP) nativo, configurable con `--speculative-config`.
- Capacidades de vision, inferidas por la preservacion en BF16 de los modulos `visual.*` y la opcion `--language-model-only` que permite desactivarlas.
- Capacidades multilingues no documentadas; el campo de idiomas esta vacio en la model card.
- Comportamiento "abliterated" (sin rechazo) en el modelo base, lo que amplia el rango de respuestas generadas.
- Compatibilidad con `vllm` como libreria nativa y con los kernels Marlin W4A16 INT4 en GPUs Ampere (SM 8.0/8.6), Ada (SM 8.9), Hopper (SM 9.0) y Blackwell (SM 10.0+).

## Casos de uso

- Despliegue de un MoE de 35B en infraestructura de gama media: con 10,01 GiB de pesos por GPU en `tp=2`, el modelo cabe en 2x 16 GB (por ejemplo, 2x NVIDIA A2 o 2x RTX 4060 Ti 16 GB), permitiendo servir un modelo de gran tamano sin GPUs de datacenter.
- Atencion al cliente automatizada con contexto largo: la ventana de hasta 1.048.576 tokens (65.536 en el ejemplo verificado) permite gestionar conversaciones multi-turno con historial extenso y documentos de referencia, usando `--enable-prefix-caching` para reutilizar prefijos.
- Agentes con tool calling en pipelines de automatizacion: los parsers `qwen4` de razonamiento y herramientas permiten integrar el modelo en flujos de agentes que invocan APIs externas, con modo de pensamiento para tareas de varios pasos.
- Generacion de codigo asistida en entornos con GPU limitada: el modelo puede servir como backend de autocompletado o generacion de codigo en un servidor con 2x 16 GB, con decodificacion especulativa MTP para reducir latencia cuando hay VRAM disponible.
- Procesamiento de documentos largos con vision: los modulos `visual.*` preservados en BF16 permiten tareas de comprension de imagenes y documentos, utiles para extraccion de informacion de facturas, formularios o capturas.
- Investigacion sobre seguridad y alineacion: la variante "abliterated" es util para estudiar el comportamiento del modelo sin direccion de rechazo, comparando respuestas frente al modelo base en tareas de evaluacion de sesgos y filtros.
- Servicio de inferencia de alto rendimiento con vLLM: los kernels Marlin W4A16 INT4 y el MTP nativo ofrecen 58,38 tok/s de decodificacion en 2x A2, adecuado para aplicaciones interactivas con latencia moderada.

## Benchmarks y rendimiento

La model card incluye un benchmark de hardware verificado en 2x NVIDIA A2 (15 GB VRAM cada una, Ampere SM 8.6), no de calidad del modelo:

| Metrica | Resultado medido |
|---|---|
| Kernels | `MarlinLinearKernel` (80 capas) + `MarlinExperts [w=int4, a=none]` (40 capas MoE) |
| Pesos del modelo por GPU (`tp=2`, solo texto) | 10,01 GiB (0 GB de offload de pesos a CPU) |
| Tiempo de carga del modelo (NVMe) | 11,1 s |
| KV cache disponible por GPU (`gpu_util=0.95`) | 3,02 GiB (capacidad de 92.990 tokens) |
| Throughput de decodificacion (streaming, CUDA graphs) | 58,38 tok/s (TTFT en caliente de 0,067 s) |
| Razonamiento y tool calls nativos de `qwen4` | Verificado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 10,01 GiB de pesos por GPU con `tp=2` (20,0 GiB en total) segun la medicion del autor; el checkpoint completo en disco ocupa 42,31 GB.
- GPU recomendadas: el autor ha verificado 2x NVIDIA A2 (15 GB, Ampere SM 8.6). El modelo soporta Ampere (SM 8.0/8.6), Ada (SM 8.9), Hopper (SM 9.0) y Blackwell (SM 10.0+).
- Cabe en GPU de consumo: si, en configuraciones de 2x 16 GB (por ejemplo, 2x RTX 4060 Ti 16 GB o 2x RTX 4080) con `tp=2`; en una sola GPU se necesitarian al menos 32 GB de VRAM para los pesos mas KV cache, segun la nota del autor ("1x 32+ GB").
- RAM del host: aproximadamente 20,5 GB para alojar la tabla PLE en FP8 con `--engram-config '{"cpu_offload": true}'`.
- Opciones de despliegue: vLLM es la unica libreria soportada de forma nativa (`library_name: vllm`, kernels Marlin). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 58,38 tok/s de decodificacion y TTFT en caliente de 0,067 s en 2x A2 con CUDA graphs; tiempo de carga de 11,1 s desde NVMe.
- Con VRAM adicional (2x 24 GB o 1x 32+ GB) se puede aumentar `--max-model-len` hasta 1.048.576 y activar decodificacion especulativa MTP con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3, "index_share_for_mtp_iteration": true}'`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de calidad del modelo, por lo que la comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (MoE de ~35B en cuantizacion INT4 para vLLM):

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `jc-914/Qwen4-35B-A3B-abliterated-W4A16-INT4` | 35B totales / ~3B activos (segun identificador) | Hasta 1.048.576 tokens | `compressed-tensors` W4A16 INT4 + MTP | Apache-2.0 | Variante abliterated; kernels Marlin; verificado en 2x A2 |
| `Qwen/Qwen4-35B-A3B` (modelo base) | 35B totales / ~3B activos (segun identificador) | No disponible | BF16 safetensors | Apache-2.0 | Sin cuantizar; requiere mucha mas VRAM; con filtros de seguridad intactos |
| Checkpoints NVFP4 de Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | NVFP4 | Apache-2.0 | Requieren tensor cores Blackwell o dequantizacion lenta en GPUs anteriores |

No se dispone de datos comparativos de benchmarks entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina o reduce la direccion de rechazo del modelo base, lo que puede producir respuestas inapropiadas o daninas en contenidos sensibles; no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- No hay datos de benchmarks de calidad ni de evaluacion de sesgos en la informacion disponible.
- El campo de idiomas esta vacio en la model card; no se puede confirmar el soporte multilingue real.
- La cuantizacion W4A16 INT4 introduce perdida de precision frente al modelo base en BF16; las capas sensibles se preservan en BF16, pero el impacto en tareas de razonamiento y codigo no esta medido.
- La tabla PLE en FP8 requiere 20,5 GB de RAM del host y la opcion `--engram-config '{"cpu_offload": true}'`; sin ella, el modelo no cabe en GPUs de 16 GB.
- El despliegue depende de vLLM y de kernels Marlin; no hay soporte documentado para llama.cpp, Ollama o TGI, lo que limita las opciones de inferencia en CPU o en entornos sin vLLM.
- El alcance del recuento de parametros no esta verificado; el tamano de pesos y la VRAM no deben inferirse solo del identificador.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento derivado de la ablacion puede requerir revision legal y de politica de contenido antes de produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jc-914/Qwen4-35B-A3B-abliterated-W4A16-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
