# arianraje/kafka-archconv-400m-loop-100b

## Resumen

`arianraje/kafka-archconv-400m-loop-100b` es un checkpoint de entrenamiento (no un modelo final afinado) de la arquitectura **ArchConv-400M**, un transformer con bucles (*looped transformer*) de 24 capas organizadas en tres bloques de 8 (`8+8+8`), dimensión de modelo `d=1024` y atención Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`). Lo publica el usuario `arianraje` bajo el proyecto de preentrenamiento "Kafka" y corresponde a un punto intermedio de una ejecución de 120.000 millones de tokens sobre Dolma-3, concretamente al estado en 100.000 millones de tokens de la rama `loop-fork100B-to-120B-ramp5B`.

El valor de este repositorio no es la inferencia de un modelo conversacional, sino la **reanudación exacta y la ramificación de entrenamientos** en otro clúster: incluye pesos maestros en FP32, momentos de AdamW, estado global de paso y tokens vistos, estados RNG por rango, un manifiesto determinista de partición de shards de Dolma-3 y sumas de verificación SHA-256. Con 446,8 millones de parámetros totales (396,5 millones no de embedding) y un vocabulario de 49.152 tokens heredado de `HuggingFaceTB/SmolLM2-360M`, es un modelo de escala pequeña pensado para investigación en arquitecturas con bucles y en estrategias de entrenamiento WSD (warmup-stable-decay).

Su relevancia actual es metodológica: documenta de forma reproducible cómo bifurcar un preentrenamiento a mitad de camino (por ejemplo, para activar el bucle o hacer cirugía GQA tipo *Kafka_Mitosis*) sin perder la trayectoria exacta del flujo de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), 24 capas en 3 bloques de 8 (`8+8+8`), Wide-Q GQA 16Q/8KV, `head_dim=128`, SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con theta 500k, embeddings atados |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (RoPE theta=500k sugiere ventanas largas, pero no se declara longitud de entrenamiento) |
| Tipos de cuantizacion | No disponible (se publican pesos BF16 y estado FP32; no hay GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No disponible (el corpus Dolma-3 es mayoritariamente inglés, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16 para inferencia/evaluación) y `full_state.pt` (FP32 con pesos maestros, momentos AdamW y estados RNG) |

## Arquitectura y entrenamiento

La arquitectura ArchConv-400M emplea un diseño de **transformer con bucles**: 24 capas agrupadas en tres segmentos de 8 que se recorren de forma iterativa, lo que permite aumentar la profundidad efectiva sin incrementar el número de parámetros. La atención usa Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor de dimensión 128, normalización Peri-LN, QK-Norm compartida por cabeza y RoPE con theta 500.000. El MLP es SwiGLU con dimensión intermedia 3328 y los embeddings están atados con el vocabulario de 49.152 tokens de SmolLM2-360M (`eos_token_id = 0`).

El entrenamiento se realizó sobre **Dolma-3** con una partición estratificada determinista de shards (`manifest_dolma3_6t.json`), lote global de 1.048.576 tokens, LR máximo de 0,002 y un presupuesto total de 120.000 millones de tokens, de los cuales este repositorio captura el estado en 100.000 millones. El esquema de programación es **WSD** (warmup-stable-decay) con un `s_eff` de 2693,08. El bucle está activado (`loop_enabled: true`). El repositorio incluye checkpoints completos reanudables (`checkpoints/full_<tokens>M/`) y checkpoints intermedios solo de pesos (`checkpoints/weights_<tokens>M/`), además de `metrics.jsonl` con BPB por paso y por dominio de validación. La reanudación se hace con `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>`.

## Capacidades

- Generación de texto autoregresiva como modelo base de lenguaje (preentrenamiento, sin ajuste instructivo declarado).
- Razonamiento y modelado de lenguaje general en el dominio del corpus Dolma-3 (mayoritariamente inglés).
- Capacidad de **reanudación exacta** de entrenamiento: pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango.
- **Ramificación** de entrenamientos: permite bifurcar desde este checkpoint hacia una rama con bucle activado o aplicar cirugía GQA (`Kafka_Mitosis`) mediante `fork_from_ckpt`.
- Evaluación reproducible mediante BPB por dominio registrada en `metrics.jsonl`.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento explícito: no disponible (no se declara ninguno).

## Casos de uso

- **Investigación en transformers con bucles**: reanudar la rama `loop-fork100B-to-120B-ramp5B` desde los 100.000 millones de tokens para estudiar el efecto del bucle sobre la pérdida de validación (BPB) en los 20.000 millones restantes, comparando contra la trayectoria sin bucle.
- **Reproducibilidad de preentrenamientos a gran escala**: usar `manifest_dolma3_6t.json` y `sha256sums.json` para reconstruir el flujo exacto de tokens con `python -m kafka_looped.data.prepare_dolma3` y verificar la integridad del estado antes de continuar en otro clúster.
- **Cirugía arquitectónica y ramificación**: aplicar `fork_from_ckpt` para derivar una rama con modificación GQA (`Kafka_Mitosis`) o cambio de configuración de bucle sin reiniciar el entrenamiento desde cero.
- **Estudio de estrategias WSD**: analizar la fase de decaimiento a partir del LR máximo 0,002 y el `s_eff` registrado, comparando curvas de BPB por dominio en `metrics.jsonl`.
- **Modelo base pequeño para experimentación de bajo coste**: con 446,8 M de parámetros y pesos BF16 portables, sirve como banco de pruebas para técnicas de atención (GQA, QK-Norm, RoPE de theta alto) antes de escalar a modelos mayores.
- **Evaluación de eficiencia de contexto largo**: el RoPE con theta 500.000 permite experimentar con extrapolación de contexto en un modelo pequeño, aunque la longitud de entrenamiento no está declarada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye métricas de entrenamiento y validación en formato BPB (`metrics.jsonl`), sin valores concretos en la model card.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 446,8 M de parámetros en BF16, aproximadamente 0,9 GB de pesos; en FP32, unos 1,8 GB. El repositorio completo ocupa 0,9 GB.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en BF16; para reanudar entrenamiento con estado completo (pesos maestros FP32, momentos AdamW y estados RNG) se necesita más memoria, y el comando de referencia usa 4 procesos (`torchrun --nproc_per_node=4`).
- **Consumer GPU**: sí, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores para inferencia; el entrenamiento reanudado requiere varias GPU o una GPU con suficiente VRAM para el estado FP32 más optimizador.
- **Opciones de despliegue**: PyTorch (formato `safetensors` y `full_state.pt`); no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-100b` | 446,8 M (396,5 M no embedding) | No disponible | Apache-2.0 | Hugging Face, checkpoint de preentrenamiento |
| `HuggingFaceTB/SmolLM2-360M` | 362 M | 8192 tokens (según su model card pública) | Apache-2.0 | Hugging Face, modelo base e instruct |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 362 M | 8192 tokens | Apache-2.0 | Hugging Face, afinado para instrucciones |

La comparación directa con SmolLM2-360M es pertinente porque este checkpoint reutiliza su tokenizador (49.152 tokens) y su escala de parámetros es cercana, aunque ArchConv-400M introduce el diseño con bucles, GQA amplio y RoPE de theta 500k. No hay datos de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- **Es un checkpoint de preentrenamiento intermedio**, no un modelo afinado ni listo para producción: no se declara ajuste instructivo, RLHF ni DPO.
- **Sin benchmarks publicados**: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni tareas similares.
- **Idiomas no declarados**: el corpus Dolma-3 es mayoritariamente inglés; no se garantiza calidad multilingüe.
- **Longitud de contexto no declarada**: aunque RoPE theta=500k sugiere capacidad de contexto largo, no se especifica la ventana de entrenamiento.
- **Sin cuantizaciones ni formatos de despliegue estándar**: no hay GGUF, ni integración declarada con vLLM, llama.cpp u Ollama.
- **Riesgo de alucinación y sesgos**: inherentes a un modelo base de 446,8 M entrenado sobre un corpus web; no hay análisis publicado.
- **Licencia Apache-2.0**: permite uso comercial, pero el estado de entrenamiento y los datos de Dolma-3 pueden tener sus propias condiciones que conviene revisar.
- **Repositorio con 0 descargas y 0 likes**: no hay validación comunitaria ni soporte; el código de entrenamiento (`kafka_looped`) no se enlaza en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-100b
- Panel de entrenamiento (W&B, CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/loop-fork100B-to-120B-ramp5B
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
