# Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF

## Resumen

Qwen4-35B-A3B-SpeedD3-GGUF es una cuantizacion GGUF de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Jakevin. Se trata de una distribucion derivada (no oficial de Qwen) que combina la receta de precision "Speed-D3" para el backbone denso con una compresion agresiva en `Q1_0` (1.125 bits por peso) de la tabla PLE (per-layer embedding) de n-gramas de 20B, reduciendo el peso del modelo a 19,52 GB frente a los 21,76 GB que ocuparia esa misma tabla en `Q8_0`.

El modelo base Qwen4-35B-A3B es un transformer MoE con capacidades multimodales (image-text-to-text) y una arquitectura hibrida que incluye DeltaNet, Hyper-Connections y QSA attention. Esta version cuantizada preserva la cabeza MTP (Multi-Token Prediction) nativa para decodificacion especulativa y el proyector de vision BF16, lo que la hace adecuada para despliegue en hardware con ancho de banda de memoria limitado, como Apple Silicon o GPUs de consumo.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion no trivial: la asignacion diferenciada de tipos de cuantizacion por tensor segun su contribucion al trafico de memoria por token, con mediciones empiricas de perplejidad y velocidad en Apple M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (DeltaNet, Hyper-Connections, QSA attention, MTP NextN) |
| Parametros totales | 56.376.690.560 (dato real de safetensors del modelo base) |
| Parametros activos | 35B-A3B implica aproximadamente 3B activos (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | `q2_k`, `q3_k`, `q4_k`, `q5_k`, `q6_k`, `Q8_0`, `Q1_0` (precision mixta por tensor) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multishard: `00001-of-00002`, `00002-of-00002`) + `mmproj-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con componentes hibridos: DeltaNet (capas con atencion lineal/SSM en los tensores `attn_qkv_gate` y `ssm_out`), Hyper-Connections (`hc_*`), QSA attention y un shared expert. Incluye una cabeza MTP NextN en `blk.40` que permite decodificacion especulativa con un unico modelo. La tabla `per_layer_token_embd.weight` es un embedding PLE de n-gramas de 20B parametros que solo lee 16 filas por token.

La receta Speed-D3 asigna cuantizaciones segun el coste de memoria por token: los expertos enrutados (aproximadamente 14,5% del trafico de decodificacion) usan `q2_k`/`q3_k`/`q4_k`; DeltaNet y shared experts usan `q4_k`; QSA usa `q5_k`; `output.weight` usa `q6_k`; y los tensores sensibles (`hc_*`, `ssm_beta_alpha`) se mantienen en `Q8_0`. La tabla PLE se comprime a `Q1_0` (bloque de 128, escala `mean(|x|)`, 1.125 bpw), argumentando que preserva mejor las estadisticas de magnitud que `Q2_0` con la mitad de huella. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y respuesta a instrucciones (pipeline `image-text-to-text`).
- Entrada multimodal de imagen mediante el proyector `mmproj-BF16.gguf`.
- Decodificacion especulativa nativa mediante la cabeza MTP (`--spec-type draft-mtp`).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en Apple Silicon: el modelo esta medido en Apple M4 Pro con 48,23 tok/s en `tg128` y 55,83 tok/s con MTP, lo que lo hace viable para asistentes locales en portatiles de gama alta con memoria unificada.
- Inferencia multimodal local: con el proyector BF16 incluido se pueden procesar imagenes junto a texto en entornos sin GPU dedicada, usando llama.cpp con `--mmproj`.
- Servicio de chat con latencia contenida: `llama-server` con MTP alcanza 55,83 tok/s con 86,1% de aceptacion especulativa, adecuado para interfaces conversacionales interactivas.
- Experimentacion con cuantizacion extrema: la receta Speed-D3 y el uso de `Q1_0` en la tabla PLE sirven como referencia para investigar el impacto de la compresion por tensor en la perplejidad (PPL 7,8069 frente a 7,2608 en `Q8_0`).
- Prototipado de pipelines de vision-lenguaje: el pipeline `image-text-to-text` permite construir demos de descripcion de imagenes o VQA en ingles y chino.
- Evaluacion de decodificacion especulativa: la cabeza MTP preservada permite comparar rendimiento con y sin `--spec-type draft-mtp` en distintos hardware.

## Benchmarks y rendimiento

Medidos por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 (chunks 0-19, `-c 512`) frente a la referencia `Q8_0` (PPL 7,2608):

| Metrica | Valor |
|---|---|
| Tamano del modelo principal (`00001`+`00002`) | 19,52 GB (19.516.116.224 bytes) |
| Shard PLE (`00002`, `Q1_0`) | 2,88 GB (2.880.064.704 bytes) |
| PPL (WT-2, 20 chunks) | 7,8069 |
| KL medio frente a `Q8_0` | 0,2433 |
| Same Top-1 | 82,43% |
| `llama-bench` `pp512` / `tg128` | 587,26 / 48,23 tok/s |
| `llama-server` decode (sin MTP, 4 prompts) | 48,50 tok/s |
| `llama-server` decode (con MTP) | 55,83 tok/s (86,1% accept) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 19,52 GB para el modelo principal mas 0,90 GB del proyector de vision; en total unos 20,4 GB, mas overhead de contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, encaja en GPUs con 24 GB o mas (RTX 4090, RTX 3090) y en Apple Silicon con memoria unificada de 24 GB o superior.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB de VRAM o mas, y en equipos Apple con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp b12973 o superior (rama `qwen4exp`), con `llama-server` o `llama-bench`. No se documenta compatibilidad con vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: 587,26 tok/s en prefill (`pp512`) y 48,23 tok/s en generacion (`tg128`) en Apple M4 Pro; 55,83 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | 56,4B totales (3B activos aprox.) | no disponible | GGUF precision mixta, 19,52 GB | Apache-2.0 | Esta ficha; MTP y vision incluidos |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales | no disponible | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar |
| Referencia `Q8_0` del mismo modelo | 56,4B totales | no disponible | `Q8_0` | Apache-2.0 | PPL 7,2608; tabla PLE en `Q8_0` ocupa 21,76 GB |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `Q1_0` en la tabla PLE introduce degradacion medible: PPL 7,8069 frente a 7,2608 en `Q8_0` y solo 82,43% de coincidencia en Top-1.
- El KL medio de 0,2433 frente a `Q8_0` indica divergencia en la distribucion de probabilidades, relevante para tareas sensibles a calibracion.
- Soporte de idiomas limitado a ingles y chino; no se documenta castellano.
- Requiere llama.cpp b12973 o superior (rama `qwen4exp`); versiones anteriores pueden no cargar el modelo.
- El modelo es una publicacion de un tercero (Jakevin), no oficial de Qwen; no hay garantias de mantenimiento ni de soporte.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Uso comercial permitido por Apache-2.0, pero conviene verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (requerido, b12973 o superior): no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
