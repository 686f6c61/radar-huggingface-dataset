# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF

## Resumen

`Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF` es una cuantización GGUF de precisión mixta del modelo abliterado `Jakevin/Qwen4-35B-A3B-uncensored-GGUF`, derivado a su vez de `Qwen/Qwen4-35B-A3B`. La variante "Speed-D3" combina una asignación MCKP para los expertos enrutados del MoE con una tabla PLE (per-layer token embedding) de aproximadamente 20B de parámetros comprimida en `Q1_0`, reduciendo el peso total de 39,60 GB a 19,52 GB (‑50,7%) manteniendo una perplejidad de 7,7869 en WikiText-2 frente a 7,4802 del `d3mckp` de referencia.

El modelo está orientado a inferencia en hardware con menos de 16 GB de memoria (Apple Silicon, GPUs de consumo), con soporte nativo de decodificación especulativa mediante la cabeza MTP NextN preservada en `blk.40`. La abliteración aplicada en la capa 20 con alpha 1,5 reduce la tasa de rechazo a 3/32 (9,4%) en una comprobación con 32 prompts dañinos. Se distribuye bajo licencia Apache-2.0 y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeltaNet, Hyper-Connections, QSA attention y MTP NextN (cabeza especulativa) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura comercial "35B-A3B" |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | Mezcla de `q1_0` (PLE), `q2_k`/`q3_k`/`q4_k` (expertos enrutados), `q4_k` (DeltaNet y shared experts), `q5_k` (QSA), `q6_k` (`output.weight`), `Q8_0` (`hc_*` y `ssm_beta_alpha`) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (sharded en 2 ficheros principales + `mmproj-BF16.gguf` para vision) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` emplea una arquitectura MoE con DeltaNet, Hyper-Connections y atención QSA, además de una tabla PLE (`per_layer_token_embd.weight`) de aproximadamente 20B de parámetros que en `Q8_0` ocupa 21,76 GB pese a leer solo 16 filas por token. Los expertos enrutados representan aproximadamente el 14,5% del tráfico de memoria por token en decodificación, mientras que el backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA y Shared Expert) consume más del 80%.

La cuantización Speed-D3 aplica una asignación MCKP a los expertos enrutados (combinando `q2_k`, `q3_k` y `q4_k`), mantiene `q4_k` para DeltaNet y shared experts, `q5_k` para QSA, `q6_k` para `output.weight`, y reserva `Q8_0` para las capas sensibles (`hc_*` y `ssm_beta_alpha`). La tabla PLE se comprime a `Q1_0` (`blck=128`, escala `mean(|x|)`, 1,125 bpw), lo que reduce su tamaño de 5,76 GB (`Q2_0`) a 2,88 GB. La cabeza MTP NextN en `blk.40` se conserva para decodificación especulativa de un solo modelo con `--spec-type draft-mtp --spec-draft-n-max 1`. Se desconoce el detalle del entrenamiento original (tokens, composición del dataset, RLHF/DPO); la model card no lo proporciona. La abliteración se aplicó en la capa 20 con alpha 1,5.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento de múltiples pasos con modo de etiquetas think opcional (activado automáticamente por el solver `--auto-gear` en el 6,3% de ítems disputados).
- Capacidad multimodal: el repositorio incluye `mmproj-BF16.gguf` como proyector de visión sin modificar.
- Soporte de tool calling y function calling (el solver `--auto-gear` está marcado como "tool-calling safe").
- Decodificación especulativa nativa mediante la cabeza MTP NextN preservada.
- Filtro de bloqueo de chino tradicional (`--tw-lock`) con 0,00% de fuga a simplificado según la model card.
- Modo "uncensored" (abliterated) que reduce rechazos en prompts dañinos (9,4% de tasa de rechazo en la comprobación citada).
- Solver adaptativo de 3 marchas (`--auto-gear`) para MMLU con permutación cíclica de opciones y escalado a CoT.

## Casos de uso

- Despliegue en equipos con menos de 16 GB de memoria: el modelo cabe en Apple Silicon (M4 Pro probado) y GPUs de consumo mediante `llama.cpp` b12973 o superior, con 19,52 GB de pesos totales repartidos en dos shards.
- Asistente conversacional local en inglés y chino: la ventana de contexto de 8K usada en los ejemplos permite conversaciones multi-turno sin salir del equipo.
- Generación de código asistida con tool calling: el soporte de function calling y la compatibilidad con la API de OpenAI (`http://127.0.0.1:8081/v1`) permiten integrarlo en pipelines locales de agentes.
- Investigación sobre cuantización extrema: la tabla PLE en `Q1_0` y los resultados de perplejidad y KL frente a `Q8_0` lo convierten en un caso de estudio reproducible para evaluar el impacto de cuantizar embeddings de n-gramas.
- Evaluación de seguridad y alineación: la variante abliterada permite estudiar tasas de rechazo y comportamiento en prompts dañinos en un entorno controlado (uso de investigación).
- Aplicaciones de visión en local: el proyector `mmproj-BF16.gguf` habilita tareas de descripción de imágenes y VQA dentro del mismo stack de `llama.cpp`.
- Servidor de inferencia personal con interfaz web: el lanzador `npx qwen4-gguf` incluye UI de control (`http://127.0.0.1:8081/_ui`) y detección automática de VRAM/RAM.

## Benchmarks y rendimiento

Evaluados en Apple M4 Pro con `llama.cpp` b12973 sobre WikiText-2 (chunks 0–19, `-c 512`) frente a la referencia abliterada `Q8_0` (PPL 7,2751):

| Métrica | `d3mckp` (39,60 GB) | `SpeedD3-Q2PLE` (22,40 GB) | `SpeedD3-Q1PLE` (19,52 GB) |
|---|---|---|---|
| Shard PLE (`00002`) | 21,76 GB (`Q8_0`) | 5,76 GB (`Q2_0`) | 2,88 GB (`Q1_0`) |
| PPL (WT-2, 20 chunks) | 7,4802 | 7,8961 | 7,7869 |
| KL medio vs `Q8_0` | 0,1312 | 0,2450 | 0,2443 |
| Same Top-1 | 86,26% | 81,72% | 81,59% |
| `llama-bench` `pp512` / `tg128` | 564,94 / 43,34 tok/s | 557,46 / 48,75 tok/s | 589,79 / 48,35 tok/s |
| `llama-server` decode (sin MTP) | 43,19 tok/s | 48,57 tok/s | 48,39 tok/s (+12,0%) |
| `llama-server` decode (MTP, `n-max 1`) | 55,57 tok/s (86,8% aceptación) | 55,49 tok/s (84,6% aceptación) | 55,63 tok/s (84,9% aceptación) |
| Rechazo en prompts dañinos (32) | — | — | 3/32 (9,4%) |

Resultados del solver adaptativo `--auto-gear` reportados en la model card (no verificados de forma independiente):

| Configuración | MMLU-570 | Hard-8 STEM |
|---|---|---|
| GGUF v2 base (<16 GB) | 75,09% | 57,5% |
| GGUF v2 + permutación cíclica 4 vías | 81,23% (+6,14 pp) | — |
| GGUF v2 + escalado a CoT/think en 6,3% disputados | 88,95% (+13,86 pp, McNemar p<1e-6) | 93,8% |
| MLX v2 base (<16 GB) | 78,60% | 62,5% |
| MLX v2 + auto-gear | 87,02% (+8,42 pp) | 92,5% |

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 19,52 GB de pesos (16,64 GB shard principal + 2,88 GB shard PLE) más overhead de contexto y KV cache; el proyector de visión añade 0,9 GB.
- GPU recomendadas: Apple Silicon (M4 Pro validado, 48,35 tok/s en decode sin MTP, 55,63 tok/s con MTP); GPUs con al menos 24 GB de VRAM para margen cómodo.
- GPUs de consumo: cabe en RTX 4090 (24 GB) y en configuraciones Apple Silicon con 24 GB o más de memoria unificada; el modelo está optimizado para el tramo "menos de 16 GB" con offload parcial.
- Opciones de despliegue: `llama.cpp` b12973 o superior (rama `qwen4exp`), `llama-server` con MTP, lanzador `npx qwen4-gguf` (Node.js ≥ 18, sin dependencia de Python), API compatible con OpenAI en `http://127.0.0.1:8081/v1`.
- Latencia y throughput: 589,79 tok/s en prefill (`pp512`) y 48,35 tok/s en decodificación (`tg128`) sin MTP; 55,63 tok/s con MTP y 84,9% de aceptación en M4 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL WT-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SpeedD3-Q1PLE` (este) | 56,38B totales (A3B activos) | no disponible (ejemplo 8K) | 7,7869 | Apache-2.0 | GGUF, 19,52 GB |
| `SpeedD3-Q2PLE` | 56,38B totales (A3B activos) | no disponible | 7,8961 | Apache-2.0 | GGUF, 22,40 GB |
| `d3mckp` | 56,38B totales (A3B activos) | no disponible | 7,4802 | Apache-2.0 | GGUF, 39,60 GB |
| Referencia `Q8_0` abliterada | 56,38B totales (A3B activos) | no disponible | 7,2751 | Apache-2.0 | GGUF |

No se dispone de comparativa con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteración reduce rechazos (3/32 = 9,4% en la comprobación citada), lo que implica que el modelo puede generar contenido dañino; la model card lo marca como "research use only".
- La cuantización `Q1_0` de la tabla PLE introduce degradación medible: KL medio de 0,2443 frente a 0,1312 del `d3mckp` y caída de Same Top-1 de 86,26% a 81,59%.
- Los resultados de MMLU-570 con `--auto-gear` (88,95%) provienen de la model card y no de una evaluación independiente; dependen de un solver externo y del modo think.
- Solo se soportan inglés y chino; no hay información sobre otros idiomas.
- La longitud de contexto no está documentada en la información disponible; el ejemplo de lanzamiento usa 8K.
- Requiere `llama.cpp` b12973 o superior (rama `qwen4exp`), lo que limita la compatibilidad con versiones antiguas y con otros motores (vLLM, TGI, Ollama no están mencionados).
- El sharding en dos ficheros GGUF y el proyector de visión separado complican el despliegue manual.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño; no se han publicado evaluaciones de factualidad en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo base GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete npm del lanzador: https://www.npmjs.com/package/qwen4-gguf
