# arianraje/kafka-205m-swa-trunk-120b-cd5b

## Resumen

`arianraje/kafka-205m-swa-trunk-120b-cd5b` es un conjunto de checkpoints reanudables y ramificables de un modelo de lenguaje de tipo transformer con atención de ventana deslizante, publicado por el usuario arianraje en Hugging Face. Según la model card, el checkpoint corresponde a la ejecución `kafka-205m-swa3to1-trunk-120B-cd5B` del marco de trabajo `ArchConv-400M`, con una arquitectura de 24 capas dispuestas en tres bloques de 8 (`8+8+8`), dimensión oculta de 1024, GQA Wide-Q con 16 cabezas de consulta y 8 cabezas clave-valor de dimensión 128, SwiGLU de dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con theta 500k y tokenizador ligado al de `HuggingFaceTB/SmolLM2-360M` con vocabulario de 49 152 entradas.

El modelo cuenta con 50331648 parámetros en el Embedding, 204525568 parámetros no de embedding y 254857216 parámetros totales, es decir, en torno a 255M parámetros, lo que difiere de la nomenclatura "205m" del nombre del repositorio (que probablemente aluda a los parámetros no de embedding). Pretendido como modelo preentrenado de propósito general para experimentación e investigación en preentrenamiento de bajo coste, su valor radica en la trazabilidad: el repositorio incluye el estado completo reanudable (pesos maestros FP32, momentos AdamW, número de paso global, tokens vistos y estados RNG por rango), el manifiesto determinista para reconstruir el flujo de tokens de Dolma-3 y registros de métricas por dominio. Esto permite reanudar el entrenamiento en otro clúster o ramificar el entrenamiento de forma exacta, algo poco frecuente en modelos de este tamaño.

El checkpoint publicado corresponde al tramo entre 120 000 000 000 y 125 000 000 000 de tokens, con batch global de 1 048 576 tokens, pico de learning rate de 0,002 y s_eff de 2693,08, bajo una planificación WSD. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder con atención de ventana deslizante (SWA), 24 capas en configuración 8+8+8, GQA Wide-Q (16Q/8KV, head_dim=128), SwiGLU, Peri-LN, QK-Norm compartida por cabeza, RoPE theta=500k |
| Parametros totales | 254 857 216 (50 331 648 de embedding + 204 525 568 no de embedding) |
| Parametros activos | no disponible (no es un modelo MoE; `loop_enabled: false` en esta ejecución) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos BF16 y estado completo FP32) |
| Idiomas soportados | no disponibles (la model card no indica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32 master weights y momentos AdamW) |
| Tokenizador | `HuggingFaceTB/SmolLM2-360M`, vocabulario de 49 152 entradas, `eos_token_id = 0` |
| Dimension del modelo | 1024 |
| Capas | 24 (8+8+8) |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es un transformer decoder de 24 capas organizado en tres grupos de 8, con dimensión de modelo 1024 y atención de ventana deslizante. Emplea GQA en configuración "Wide-Q" con 16 cabezas de consulta y 8 de clave-valor, cada una con `head_dim=128`; la MLP es SwiGLU con dimensión intermedia 3328. Aplica Peri-LN y una QK-Norm compartida por cabeza, y utiliza RoPE con base 500 000. El vocabulario de 49 152 entradas y el tokenizador son los de SmolLM2-360M. En esta ejecución, el bucle de capas está desactivado (`loop_enabled: false`), por lo que el modelo se comporta como un transformer convencional de 24 capas y no como un "looped transformer" en el tramo publicado.

El entrenamiento se realizó sobre Dolma-3 con un manifiesto de particiones estratificado y determinista (`manifest_dolma3_6t.json`), batch global de 1 048 576 tokens, pico de LR 0,002 y planificación WSD (warmup-stable-decay), con un total declarado de 125 000 000 000 de tokens y reanudación desde 120 000 000 000 de tokens. No se detallan en la model card técnicas como RLHF, DPO, destilación o decodificación especulativa; los datos disponibles no permiten afirmar su uso.

## Capacidades

- Generación de texto autoregresiva en inglés presumiblemente, dado el vocabulario y el corpus Dolma; el autor no declara idiomas.
- Razonamiento y generación de código: no hay evidencia publicada en la model card; debe considerarse no disponible.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidad de reanudación exacta de entrenamiento y ramificación desde checkpoints intermedios (doctrina específica del repositorio).
- Registros de métricas por paso y validación por dominio en BPB (`metrics.jsonl`).

## Casos de uso

- Reanudación exacta de entrenamiento en otro clúster: descargar `checkpoints/full_120M/` o superior, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` con `checkpoints.rolling_latest` apuntando a esa carpeta; el estado FP32 y los momentos AdamW permiten continuar sin deriva numérica.
- Ramificación de experimentos ("fork"): usar `fork_from_ckpt` para continuar desde el checkpoint de 120B con otro LR, otro plan WSD o con el bucle activado, comparando contra la ejecución original de forma reproducible.
- Cirugía arquitectónica con `Kafka_Mitosis` (GQA surgery): partir del checkpoint y modificar la configuración de cabezas GQA para estudiar el efecto en la pérdida de validación, sin reentrenar desde cero.
- Investigación en planificadores de LR (WSD): el modelo y el log `metrics.jsonl` permiten analizar la transición warmup-stable-decay y validar curvas de escalado a 120-125B tokens con un presupuesto de cómputo relativamente bajo.
- Fine-tuning ligero sobre tareas downstream en un entorno de 4 GPU: con ~255M parámetros en BF16 y pesos safetensors, cabe en GPUs de consumo o en nodos de 4 GPU para trabajos de evaluación de técnicas de ajuste.
- Evaluación de tokenizadores y manifiestos de datos: comparar el efecto de distintas particiones de Dolma-3 usando el manifiesto determinista proporcionada por el autor.
- Estudio de la atención de ventana deslizante: el prefijo `swa3to1` sugiere una proporción 3:1 entre capas con ventana deslizante y capas con atención completa; el checkpoint permite investigar el compromiso entre coste y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta métricas de entrenamiento (pérdida por paso y validación por dominio en BPB) en `metrics.jsonl`, sin valores tabulados ni comparativas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~254,8M parámetros, en BF16 los pesos ocupan aproximadamente 0,51 GB; en FP32, en torno a 1,02 GB. Con overhead de activaciones, KV cache y batch moderado, se puede ejecutar en GPUs de 4–8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia puntual (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para reanudar entrenamiento con estado FP32 y momentos AdamW (que suman del orden de 3× el tamaño en BF16) se recomienda al menos 24 GB por dispositivo; el autor usa `torchrun --nproc_per_node=4`.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores para inferencia; para entrenamiento multi-GPU son aconsejables GPUs de 24 GB o más.
- Opciones de despliegue: `safetensors` compatible con `transformers`, `vLLM` y `TGI` una vez convertido a las configuraciones que soporten; `llama.cpp` y `Ollama` no están confirmados para esta arquitectura (no disponible). Para entrenamiento, el repositorio usa `torchrun` y el paquete `kafka_looped`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-swa-trunk-120b-cd5b` | ~254,8M (no emb. ~204,5M) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| `HuggingFaceTB/SmolLM2-360M` | 360M | 8192 tokens | benchmarks publicados por HuggingFace | Apache 2.0 | Hugging Face |
| `HuggingFaceTB/SmolLM2-135M` | 135M | 8192 tokens | benchmarks publicados por HuggingFace | Apache 2.0 | Hugging Face |
| `Qwen2.5-0.5B` | 500M | 32 768 tokens | benchmarks publicados por Qwen | Apache 2.0 | Hugging Face |

La comparativa de rendimiento con estos modelos no puede establecerse con rigor porque el checkpoint de Kafka no publica resultados de benchmarks ni configuración de contexto; su interés es principalmente como artefacto reproducible de entrenamiento, no como modelo de referencia para producción.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; no hay evidencia de rendimiento en tareas downstream (MMLU, HumanEval, GSM8K, etc.).
- La longitud de contexto efectiva no se documenta; la atención de ventana deslizante (SWA) implica un alcance limitado por ventana y no se especifica cuál es.
- El modelo está preentrenado sin fases posteriores documentadas (sin SFT, RLHF ni DPO); es esperable que su comportamiento como asistente sea limitado y requiera ajuste.
- No se han documentado sesgos, composición demográfica del corpus ni filtrados aplicados a Dolma-3 en la model card; el riesgo de alucinación es alto y no evaluado.
- El número "205M" del nombre del repo no coincide con el total de 254,8M parámetros; hay que interpretar las cifras con cuidado.
- Repositorio con 0 descargas y 0 likes en la fecha de consulta; no hay evidencia de uso comunitario ni de mantenimiento activo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte y la documentación es escasa.
- La reanudación exacta requiere reproducir el flujo de tokens con `manifest_dolma3_6t.json` y el paquete `kafka_looped`; cualquier desviación en el manifiesto o en la versión del paquete invalida la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-swa-trunk-120b-cd5b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Run de entrenamiento (W&B, CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-swa3to1-trunk-120B-cd5B
- Repositorio del paquete `kafka_looped`: no disponible
- Paper o blog del autor: no disponible
