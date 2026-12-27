# arianraje/kafka-205m-loop-300b-cd5b

## Resumen

`arianraje/kafka-205m-loop-300b-cd5b` es un repositorio de checkpoints intermedios de un transformer en bucle (looped transformer) denominado `kafka-205m-loop-fork300B-320B-cd5B`, perteneciente a la familia de arquitecturas `ArchConv-400M` y publicado por el usuario arianraje en Hugging Face el 26 de diciembre de 2026. Su propósito no es servir como modelo final de inferencia, sino facilitar la reanudación exacta del entrenamiento y la creación de ramas (branching) en otro clúster de cómputo.

El modelo base cuenta con 24 capas divididas en tres bloques de 8 (`8+8+8`), dimensión de modelo `d=1024`, atención GQA ampliada (16 cabezas de consulta, 8 de clave/valor, `head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario del tokenizer `HuggingFaceTB/SmolLM2-360M` (49.152 tokens). El recuento de parámetros varía según la fuente del README: 254.857.216 totales (50.331.648 de embeddings y 204.525.568 no-emb) según los metadatos de ejecución, frente a 446,8M totales / 396,5M no-emb indicados en la descripción de cabecera.

Es relevante ahora por su enfoque en reproducibilidad determinista: ofrece el estado completo de entrenamiento en FP32 (pesos maestros, momentos AdamW, RNG por rango y contadores globales de paso y tokens), manifiestos de shards de Dolma-3 y sumas SHA-256 para reanudar sin ambigüedad. Resulta de interés para investigadores que trabajan en transformers con pesos compartidos entre iteraciones y estrategias de programación de learning rate WSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (ArchConv-400M), 24 capas `8+8+8`, `d=1024`, 16Q/8KV Wide-Q GQA (`head_dim=128`), SwiGLU `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 254.857.216 (según `param_counts`: 50.331.648 embedding + 204.525.568 no-emb) / 446,8M totales según la descripción de la model card (dato inconsistente en la propia card) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors` (BF16 para inferencia/eval) y `full_state.pt` (estado FP32 completo de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con atención GQA ampliada (16 cabezas de consulta, 8 de clave/valor, `head_dim=128`) y bloque SwiGLU de dimensión 3328, con 24 capas organizadas en tres segmentos de 8 (`8+8+8`) y mecanismo de bucle activado (`loop_enabled: true`). Incluye Peri-LN, QK-Norm compartida por cabeza y RoPE con frecuencia base `θ=500k`. El vocabulario proviene del tokenizer `HuggingFaceTB/SmolLM2-360M` con 49.152 entradas y `eos_token_id = 0`.

El entrenamiento se realizó sobre shards estratificados de forma determinista de Dolma-3 (`manifest_dolma3_6t.json`), con un tamaño de lote global de 1.048.576 tokens por paso, `peak_lr = 0,002` y un esquema de programación WSD (warmup-stable-decay). La ejecución `kafka-205m-loop-fork300B-320B-cd5B` parte de `start_tokens = 320.000.000.000` y alcanza `total_tokens = 325.000.000.000` (un tramo de 5B tokens), con `s_eff = 2684.36`. Los checkpoints publicados incluyen estado completo reanudable (pesos FP32, momentos AdamW FP32, `step` y `tokens_seen` exactos, estados RNG por rango) y pesos BF16 intermedios. Los `metrics.jsonl` registran pérdida de entrenamiento y BPB de validación por dominio a nivel de paso.

## Capacidades

- Generación de texto autorregresiva en el idioma o idiomas cubiertos por el corpus Dolma-3 (no se indican los idiomas soportados explícitamente).
- Modelado de lenguaje base preentrenado (pretraining), no ajustado con instrucciones ni RLHF/DPO según la información disponible.
- Reanudación exacta del entrenamiento desde cualquier checkpoint `full_<tokens>M/` en otro clúster, verificando integridad con `sha256sums.json`.
- Ramificación (forking) del entrenamiento mediante `fork_from_ckpt`, incluida cirugía de atención tipo `Kafka_Mitosis` para modificar configuraciones GQA.
- Reconstrucción determinista del flujo de tokens mediante `python -m kafka_looped.data.prepare_dolma3` y `manifest_dolma3_6t.json`.
- Pesos portables BF16 en `model.safetensors` para evaluación o inferencia puntual.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Reanudación exacta en otro clúster: descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` con `checkpoints/rolling_latest` apuntando a la carpeta descargada; el estado RNG por rango y los contadores globales permiten continuar sin divergencia numérica.
- Ramificación experimental: usar `fork_from_ckpt` para iniciar un entrenamiento nuevo desde el estado de 320B tokens con hiperparámetros distintos (por ejemplo, otro `peak_lr` o distinta schedule WSD), manteniendo la misma trayectoria de datos del manifiesto Dolma-3.
- Cirugía de arquitectura GQA: aplicar `Kafka_Mitosis` sobre el checkpoint para modificar el ratio 16Q/8KV y estudiar el efecto de distintas configuraciones de atención con un prefijo de entrenamiento compartido y comparable.
- Investigación en transformers en bucle: comparar el comportamiento de un `looped-transformer` con 24 capas `8+8+8` frente a un transformer convencional de profundidad equivalente, aprovechando que el estado permite bifurcar el bucle en cualquier punto del entrenamiento.
- Evaluación de dominios con BPB: usar los `metrics.jsonl` per-domain BPB y los `val_meta.json` para analizar el efecto del tramo 320B→325B en distintos dominios del corpus Dolma-3 sin necesidad de reentrenar.
- Auditoría de reproducibilidad: reconstruir el flujo de tokens desde el manifiesto y validar los hashes SHA-256 de pesos y estados, útil en entornos con requisitos de trazabilidad (por ejemplo, revisiones internas de proyectos de investigación financiados).
- Evaluación offline de perplejidad: cargar `model.safetensors` (BF16) para medir pérdida en conjuntos de validación propios con el tokenizer SmolLM2-360M, siempre que el pipeline de evaluación sea compatible con la arquitectura `ArchConv-400M`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,5 GB para los pesos (254,9M parámetros según `param_counts`; cerca de 0,9 GB si se emplea el recuento de 446,8M indicado en la cabecera), más memoria de activaciones y KV cache dependiente de la longitud de contexto y del número de iteraciones del bucle, dato no disponible.
- Memoria de entrenamiento (resume): los `full_state.pt` almacenan pesos maestros FP32, momentos AdamW FP32 y estados RNG; para 254,9M parámetros esto supone del orden de 3 GB en disco y VRAM equivalente en un solo dispositivo, más el estado del optimizador en el caso de sharding (no especificado).
- GPU recomendadas: no disponible; la receta de ejemplo usa `torchrun --nproc_per_node=4`, lo que sugiere cuatro GPUs por nodo, sin que se especifique el modelo.
- Compatibilidad con GPU de consumo: probable en GPUs con al menos 4-6 GB de VRAM para inferencia BF16, aunque la arquitectura looped y el número de iteraciones del bucle pueden incrementar los requisitos de activaciones; dato no confirmado.
- Opciones de despliegue: el stack propio `kafka_looped` (`kafka_looped.train.trainer`), con `torchrun` para entrenamiento distribuido. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El hecho de que el bucle esté activado (`loop_enabled: true`) implica múltiples pasadas por los bloques por token, lo que reduce el throughput respecto a un transformer estándar de igual tamaño, aunque no se reportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-300b-cd5b` | 254,9M (según `param_counts`) o 446,8M totales (cabecera) | no disponible | Looped transformer, GQA 16Q/8KV, SwiGLU | Apache-2.0 | Hugging Face, 0 descargas |
| `HuggingFaceTB/SmolLM2-360M` | 360M | no disponible en la información proporcionada | Transformer estándar | Apache-2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints `ArchConv-400M` de arianraje | ~400M (`d=1024`, 24 capas) | no disponible | Looped transformer `8+8+8` | Apache-2.0 | Hugging Face (repositorios del mismo autor) |

Comparativa orientativa con alternativas no documentadas en la información: no disponible.

## Limitaciones y advertencias

- Inconsistencia interna en la model card: la cabecera declara `446,8M total / 396,5M no-emb`, mientras que `param_counts` en los metadatos de ejecución indica `254.857.216` totales y `204.525.568` no-emb. Conviene verificar el `config.json` y el recuento real antes de dimensionar memoria o cómputo.
- No es un modelo de producción ni ajustado con instrucciones: es un checkpoint intermedio de preentrenamiento (320B→325B tokens de un corpus de 6T), por lo que su calidad como generador conversacional o asistente no está garantizada.
- Riesgo de alucinación habitual en modelos base preentrenados sin RLHF/DPO.
- Idiomas soportados no declarados; el comportamiento fuera de los idiomas predominantes en Dolma-3 no ha sido evaluado.
- Longitud de contexto no documentada; el uso más allá del contexto de entrenamiento puede degradar la atención de forma no controlada, especialmente con arquitecturas en bucle.
- Licencia Apache-2.0: permite uso comercial, pero el corpus Dolma-3 y el tokenizer SmolLM2-360M tienen sus propias condiciones (consulta los repositorios de Ai2 y Hugging Face).
- Repositorio con 0 descargas y 0 likes en el momento de la ficha; el código `kafka_looped` no se enlaza en la model card, por lo que la reproducibilidad depende de localizarlo.
- La ruta de W&B (`forge.coreweave.com/wandb/...`) apunta a un servicio interno y podría no ser accesible públicamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-300b-cd5b
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Registro de entrenamiento en W&B (servicio interno CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork300B-320B-cd5B
- Corpus Dolma-3 (referencia del manifiesto de shards): no se proporciona enlace en la información disponible
- Repositorio de código `kafka_looped`: no se proporciona enlace en la información disponible
