# Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct

## Resumen

`Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct` es una version podada fisicamente del modelo `moonshotai/Kimi-Linear-48B-A3B-Instruct` de Moonshot AI, publicada por Atlas 3D bajo licencia MIT heredada. El autor ha recortado el numero de expertos enrutados de 256 a 128 en las 26 capas MoE del modelo, manteniendo intactas las capas densas, las 20 capas de Kimi Delta Attention (KDA), las 7 capas NoPE-MLA, los embeddings, el LM head y el experto compartido. El resultado es un checkpoint en BF16 de 25.559.799.424 parametros (unos 47,61 GiB en 20 shards safetensors) que reduce el almacenamiento un 47,97 % respecto al modelo base.

La motivacion declarada es especializar el modelo en tareas de codigo y matematicas mediante una seleccion de expertos guiada por "energia" en esos dominios (`strategy: low_total_cm`), sin dequantizacion ni fine-tuning posterior. El modelo conserva la arquitectura hibrida de Kimi Linear (KDA + NoPE-MLA) con 27 capas, `hidden_size = 2304`, `num_experts_per_token = 8`, `num_shared_experts = 1` y un contexto maximo declarado de 1.048.576 tokens.

Es relevante porque demuestra una tecnica de compresion estructural (poda fisica de expertos MoE) que permite desplegar un modelo de esta familia en GPUs de 64-96 GB en lugar de requerir 96 GB o mas, aunque el propio autor advierte de que la mayoria de las validaciones son proxies y que el rendimiento en prosa general degrada notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KimiLinearForCausalLM (hibrida: 20 capas KDA + 7 capas NoPE-MLA; 1 capa densa + 26 capas MoE) |
| Parametros totales | 25.559.799.424 (segun metadatos del Hub) |
| Parametros activos | No disponible (el nombre "A3B" sugiere ~3B activos en el modelo base, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | 1.048.576 tokens (declarado, no verificado) |
| Tipos de cuantizacion | BF16 nativo; no se aplica cuantizacion en el checkpoint |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT (declarada en frontmatter YAML; no hay archivo LICENSE independiente en el repo) |
| Formato de pesos | safetensors (20 shards, 51.121.135.024 bytes / 47,61 GiB) |

## Arquitectura y entrenamiento

El modelo base `Kimi-Linear-48B-A3B-Instruct` emplea una arquitectura hibrida que combina capas de Kimi Delta Attention (KDA) con capas NoPE-MLA (Multi-head Latent Attention sin positional encoding). En concreto, el checkpoint contiene 27 capas: 20 KDA y 7 NoPE-MLA, con una capa densa (L0) y 26 capas MoE (L1 a L26). Cada capa MoE usa 128 expertos enrutados tras la poda, 8 expertos activos por token y 1 experto compartido. El vocabulario es de 163.840 tokens y el modelo se distribuye en `bfloat16` nativo.

La derivacion de este checkpoint se realizo mediante una poda fisica ("cleave") de los pesos de los expertos enrutados (`w1`, `w2`, `w3`) y de las filas y biases del router, seleccionando los indices a conservar por capa segun un ranking de "energia" en codigo y matematicas (`keep_indices_by_layer` en `cleave_manifest.json`). No hubo dequantizacion ni fine-tuning posterior: `config.json` difiere del modelo base unicamente en `"num_experts": 128`. Se eliminaron 3.328 expertos y 9.984 tensores, conservando 10.509 tensores. El modelo base procede de la revision `e1df551a447157d4658b573f9a695d57658590e9`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Enrutamiento MoE con 128 expertos, 8 activos por token y 1 experto compartido.
- Capacidad de codigo y matematicas como dominio objetivo de la poda (segun los proxies reportados por el autor).
- Soporte de contexto largo declarado (1.048.576 tokens), aunque no verificado en este checkpoint.
- Compatibilidad con el ecosistema `transformers >= 4.56.0` y `fla-core`, con `trust_remote_code=True`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de poda MoE: este checkpoint sirve como banco de pruebas para medir el impacto de reducir a la mitad los expertos enrutados sobre la calidad de generacion, comparando con el modelo base.
- Despliegue en GPUs de 64-96 GB: al reducir el peso BF16 a 47,61 GiB, permite cargar el modelo en una unica GPU de 64 GB (A100 80GB, H100 80GB, RTX 6000 Ada 48GB no alcanza) donde el modelo base de 91,50 GiB no cabria.
- Generacion de codigo en pipelines internos: el autor reporta especializacion en Code+Math (0,07915 KLD en held-out Code+Math), lo que lo hace candidato para autocompletado y generacion de fragmentos de codigo en entornos controlados.
- Investigacion sobre especializacion de expertos: permite analizar si la seleccion de expertos por dominio (Code+Math) preserva capacidades sin fine-tuning adicional.
- Experimentos de inferencia con `transformers` y `fla-core`: util para validar la integracion de KDA y NoPE-MLA en entornos de investigacion.
- Comparativas de eficiencia memoria/calidad: util para estudiar el trade-off entre reduccion de VRAM y degradacion en tareas de proposito general (prosa).
- No se recomienda para atencion al cliente, agentes multi-turno, ni produccion en chino o contexto largo, dado que esas capacidades estan explicitamente sin medir.

## Benchmarks y rendimiento

Datos reportados por el autor (medidos como proxies con `mask_router` sobre el checkpoint base, no con inferencia end-to-end de 27 capas):

| Metrica | Valor reportado | Notas |
|---|---|---|
| KLD Code+Math (held-out) | 0,07915 | Proxy via `mask_router` |
| KLD Prose (held-out) | 1,61568 | Degradacion notable en prosa |
| Next-token accuracy | 0,5645 (vs 0,5706 del base) | Proxy |
| MICRO_EVAL_24 Code+Math | 12/12 | Proxy |
| MICRO_EVAL_24 Prose | 7/12 | Degradacion en prosa |
| Paridad de recarga de shards | 16/16 top-k exacto, 0,0 diff max abs FP32 | Solo capa MoE 13, 16 tokens de prueba |

No se han publicado resultados de benchmarks externos (HumanEval, MBPP, SWE-bench, MATH) en la informacion disponible. El autor declara explicitamente `certifies_zero_unknowns: false`.

## Requisitos de hardware

- Almacenamiento en disco: >= 48 GiB (51,13 GB) para los 20 shards BF16 y 14 archivos de metadatos, tokenizer, codigo y documentacion.
- VRAM para inferencia: el peso BF16 ocupa 47,61 GiB; el pico de VRAM en carga (activaciones, estado recurrente KDA, KV cache MLA) no esta medido.
- GPU recomendadas: una unica GPU de 64-96 GB (A100 80GB, H100 80GB, H200, RTX 6000 Ada 48GB queda justa y no se garantiza). El modelo base requeria >= 96 GB con margen KV ajustado.
- No cabe en GPUs consumer (RTX 4090 24GB, RTX 3090 24GB) en BF16; no se proporcionan versiones cuantizadas.
- Opciones de despliegue: `transformers >= 4.56.0` con `fla-core` y `trust_remote_code=True`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct` | 25,56B (128 expertos) | 1.048.576 (declarado) | MIT | Hugging Face | Podado, BF16, 47,61 GiB |
| `moonshotai/Kimi-Linear-48B-A3B-Instruct` | No disponible en la informacion (modelo base, 256 expertos) | 1.048.576 (declarado) | MIT | Hugging Face | Modelo base, 91,50 GiB en BF16 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se proporcionan alternativas en la informacion |

## Limitaciones y advertencias

- La mayoria de las metricas (KLD, next-token accuracy, MICRO_EVAL_24) son proxies medidos con `mask_router` sobre el checkpoint base, no inferencia end-to-end de las 27 capas fisicas.
- La paridad de recarga de shards solo se ha verificado en la capa MoE 13 con 16 tokens de prueba; las capas 1-12 y 14-26 no estan verificadas.
- La degradacion en prosa general es significativa (KLD 1,61568; 7/12 en MICRO_EVAL_24 Prose) y no hay fine-tuning posterior que la compense.
- No se han medido benchmarks externos (HumanEval, MBPP, SWE-bench, MATH), ni el comportamiento en chino, multi-turno, contexto de 1.048.576 tokens o seguridad.
- El pico de VRAM en carga, el throughput de decodificacion y los limites de OOM en GPUs de 64-96 GB no estan medidos.
- El archivo de ranking de energia de expertos (`atlas_sha256: b8e6583e...`), los splits KLD held-out y los prompts/grader de MICRO_EVAL_24 no estan incluidos en el repositorio.
- No hay archivo LICENSE independiente en el repo; la licencia MIT solo se declara en el frontmatter YAML y en el texto de atribucion.
- El autor declara `certifies_zero_unknowns: false`, lo que implica que no garantiza la ausencia de problemas no documentados.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Kimi-Linear-48B-A3B-Instruct-Cleaved-50pct
- Modelo base: https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- Paper (arXiv referenciado en tags): arxiv:2510.26692
