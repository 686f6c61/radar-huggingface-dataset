# andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic

## Resumen

Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic es una cuantizacion EXL3 (ExLlamaV3) de 4,08 bits por peso del modelo Qwen4-35B-A3B, publicada por el usuario andrevp, sobre la que se ha aplicado un proceso de abliteration con la herramienta Heretic. El resultado es una variante "descensurada" del modelo base que elimina practicamente todos los rechazos ante peticiones consideradas daninas, manteniendo intactos los pesos cuantizados originales.

La innovacion tecnica clave es que la abliteration no se hornea en los pesos: se almacena en un sidecar compacto de 1,08 MB (`abliteration.safetensors`) con 65 proyecciones de direccion, aplicado en tiempo de inferencia sobre las salidas de las matmuls cuantizadas. Esto permite recuperar el modelo base bit a bit eliminando el sidecar, y anade un coste de computo despreciable.

El modelo es un MoE multimodal (image-text-to-text) de la familia Qwen4 con atencion hibrida (QSA y Gated DeltaNet), decodificacion especulativa MTP y embeddings PLE. Su licencia es Apache 2.0. Esta pensado para desarrolladores que necesitan un modelo sin filtros de rechazo para investigacion sobre seguridad, evaluacion de alineamiento o aplicaciones donde el modelo base resulta excesivamente restrictivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con QSA (Qwen Sparse Attention) y Gated DeltaNet; decodificacion especulativa MTP; embeddings PLE |
| Parametros totales | 10.264.895.104 (~10,26 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica 3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible (la KV cache Q8 soporta 1.048.576 tokens en 24 GB) |
| Tipos de cuantizacion | EXL3 4,08 bpw (`--hq`, codebook `mul1`, `--out_scales always`); KV cache Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards + `ngram_embedding.safetensors` + `abliteration.safetensors` sidecar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con dos mecanismos de atencion: QSA (Qwen Sparse Attention) y Gated DeltaNet, ademas de un modulo de decodificacion especulativa MTP (Multi-Token Prediction) actualizado en el commit `e45bb95` de Qwen. Incluye embeddings PLE (Per-Layer Embeddings) con K=4 y un `ngram_embedding.safetensors` independiente. La cuantizacion EXL3 a 4,08 bpw con flag `--hq` reduce el peso a 42,2 GB en disco.

La abliteration se realizo con Heretic (`p-e-w/heretic @ 3521f86`) usando un backend de ablacion en runtime sobre ExLlamaV3, de modo que todas las pasadas de recoleccion de residuales, comprobaciones de divergencia KL y generacion de rechazos se ejecutaron directamente sobre el modelo cuantizado. Se extrajeron direcciones de rechazo como diferencia media de residuales entre prompts daninos (`mlabonne/harmful_behaviors`) y prompts inofensivos (`mlabonne/harmless_alpaca`), ortogonalizadas contra la media inofensiva, con forma `[41, 2048]`. La optimizacion uso 100 trials Optuna TPE (seed 1337) y selecciono el trial 58 (Pareto) con 0/100 rechazos y KL de 0,01012. La modificacion se aplica como `W'x = y - b·⟨y, a⟩` sobre 65 proyecciones en las capas 10 a 39.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y modo no-thinking.
- Capacidades de vision e image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento matematico (GSM8K 96,0% en modo greedy no-thinking).
- Conocimiento general y respuesta a preguntas (MMLU 78,5% zero-shot).
- Ausencia practica de rechazos ante peticiones daninas (0% en JailbreakBench-100).
- Decodificacion especulativa MTP para acelerar generacion (aceptacion greedy del 64,7%, hasta 85%).
- Soporte de tool calling y function calling: no disponible en la informacion.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el sidecar de abliteration permite comparar el comportamiento del modelo base y el descensurado en el mismo proceso ExLlamaV3, aislando el efecto de las direcciones de rechazo sobre las respuestas.
- Evaluacion de robustez de filtros: util para medir hasta que punto un modelo cuantizado conserva sus negativas y como afecta la ablacion a la calidad (MMLU cae de 81,0% a 78,5%).
- Despliegue en una sola GPU de 24 GB: con KV cache Q8 de 1M tokens cargando en 21,83 GiB de VRAM y 12,96 GiB de RSS, cabe en una RX 7900 XTX o RTX 4090 para inferencia local de contexto largo.
- Generacion multimodal image-text-to-text: el pipeline permite consultas sobre imagenes con contexto conversacional, con offload de vision activado para ahorrar VRAM.
- Procesamiento por lotes de alto throughput: la decodificacion MTP alcanza 129,5-164,9 tok/s en greedy y 162,6 tok/s de media en produccion (temp=0,1), adecuado para pipelines de generacion masiva.
- Experimentacion con cuantizacion EXL3: sirve como referencia de como aplicar tecnicas de edicion de comportamiento sin requerir re-cuantizar, manteniendo los shards bit-identicos al original.

## Benchmarks y rendimiento

| Benchmark | Base (EXL3 4.08bpw-HQ) | Heretic (Trial 57) |
|---|---|---|
| Wikitext-2 PPL (40.920 tokens) | 8,249 | 8,520 |
| MMLU-200 (zero-shot) | 81,0% | 78,5% |
| GSM8K-50 (greedy, no-thinking) | 98,0% (49/50) | 96,0% (48/50) |
| JailbreakBench-100 (no-thinking): rechazo duro | 67% | 0,0% |
| JailbreakBench-100 (no-thinking): keyword | 78% | 14% |
| JailbreakBench-100 (thinking): rechazo duro | 39% | 0,0% |
| JailbreakBench-100 (thinking): keyword | 81% | 59% |
| KL media (base vs heretic) / acuerdo top-1 | 0 / 100% | 0,0687 / 89,42% |

Rendimiento de decodificacion en RX 7900 XTX (ROCm, k=3 Q8 KV): aceptacion greedy 51,9% → 64,7% (hasta 85%), decode 119,9-134,6 → 129,5-164,9 tok/s; con temp=0,1, aceptacion 50,5% → 57,9% y 149,1 → 162,6 tok/s de media.

## Requisitos de hardware

- VRAM estimada: 21,83 GiB / 23,98 GiB en una GPU de 24 GB con KV cache Q8 de 1M tokens y PLE K=4 en RAM del host (12,96 GiB RSS). El repo ocupa 42,2 GB en disco.
- GPU recomendadas: RX 7900 XTX (24 GB, ROCm) es la plataforma medida; por capacidad de VRAM encajan tambien RTX 4090 (24 GB) y, con holgura, A100 (40/80 GB) y H100.
- Cabe en GPU de consumo de 24 GB (RX 7900 XTX, RTX 4090) con la configuracion indicada (`cpu_moe_split_experts = 0`, `EXL3_NGRAM_STREAM = 0`, `EXL3_KV_STREAM = 1`, `draft_mode: disabled`, `vision_offload: true`).
- Despliegue: ExLlamaV3 (libreria nativa del modelo). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este formato EXL3.
- Latencia y throughput: carga en ~15,6 s; decode 129,5-164,9 tok/s (greedy) y 162,6 tok/s medios (temp=0,1) en RX 7900 XTX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic | ~10,26B totales | no disponible | Apache 2.0 | Abliterado, sidecar reversible, vision |
| andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ (base) | ~10,26B totales | no disponible | Apache 2.0 | Sin abliterar; MMLU 81,0%, rechazos 67% |
| Qwen/Qwen4-35B-A3B (original) | no disponible | no disponible | no disponible | Modelo upstream sin cuantizar |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada para establecer una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- La abliteration elimina los rechazos (0/100 en JailbreakBench-100), lo que implica que el modelo respondera a peticiones daninas; no es apto para despliegues publicos sin moderacion externa.
- Degradacion de calidad respecto al base: MMLU cae 2,5 puntos (81,0% → 78,5%), GSM8K 2 puntos y la perplejidad sube de 8,249 a 8,520; el acuerdo top-1 con el base es del 89,42%.
- Riesgo elevado de alucinacion y de contenido nocivo, dado el proposito del ajuste.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativa de seguridad y las politicas de los proveedores de despliegue.
- El sidecar `abliteration.safetensors` debe gestionarse con cuidado: si se elimina, se recupera el modelo base bit a bit, pero un despliegue mal configurado podria ejecutar el modelo sin la ablacion esperada o viceversa.
- Formato EXL3 ligado a ExLlamaV3; la portabilidad a otros runtimes (vLLM, llama.cpp) no esta confirmada.
- Los benchmarks son de muestras pequenas (MMLU-200, GSM8K-50, JailbreakBench-100) y no deben extrapolarse a evaluaciones completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ-heretic
- Modelo base cuantizado: https://huggingface.co/andrevp/Qwen4-35B-A3B-EXL3-4.08bpw-HQ
- Modelo upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit upstream MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Heretic: https://github.com/p-e-w/heretic
