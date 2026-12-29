# arianraje/kafka-205m-postanneal-225b-cpt-loop

## Resumen

`arianraje/kafka-205m-postanneal-225b-cpt-loop` es un checkpoint de entrenamiento reanudable y ramificable del modelo `kafka-205m-postanneal-225B-cpt-loop`, una variante de la arquitectura `ArchConv-400M` con transformer en bucle (*looped transformer*) de 24 capas organizadas en tres bloques de 8 (`8+8+8`). Lo publica el usuario arianraje como material de *pretraining* intermedio, no como modelo final listo para producción: el repositorio contiene el estado completo de entrenamiento (pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango) junto con pesos de inferencia en BF16.

El modelo emplea una dimensión de modelo de 1024, atención GQA de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128` (Wide-Q GQA), FFN SwiGLU de 3328, Peri-LN con QK-Norm compartida por cabeza y RoPE con θ=500k. El vocabulario es el del tokenizador de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens, `eos_token_id` = 0) y los pesos de embedding están atados (*tied*). La model card declara 205M de parámetros no-embebidos y 254.857.216 totales en el bloque de metadatos de la ejecución, mientras que la descripción de arquitectura cita 396,5M no-embebidos y 446,8M totales; esta discrepancia entre ambas cifras debe tenerse en cuenta al evaluar el modelo.

Es relevante ahora por su enfoque en reproducibilidad y bifurcación de entrenamientos entre clústeres: el repositorio publica un manifiesto determinista de particiones de Dolma-3, sumas SHA-256 y checkpoints completos, de modo que otro equipo puede reanudar exactamente la ejecución o ramificarla (*fork*) sin reconstruir el flujo de tokens. Se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (`ArchConv-400M`), 24 capas en 3 bloques de 8 (`8+8+8`), Wide-Q GQA (16Q/8KV, `head_dim=128`), SwiGLU 3328, Peri-LN + QK-Norm compartida por cabeza, RoPE θ=500k |
| Parametros totales | 254.857.216 segun `param_counts` del run (embedding 50.331.648 + no-embedding 204.525.568); la descripcion de arquitectura cita 446,8M totales / 396,5M no-embebidos |
| Parametros activos | No es MoE; bucle activado (`loop_enabled: true`), sin dato de parametros efectivos por token |
| Longitud de contexto | No disponible (RoPE con θ=500k, sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible en el repositorio; pesos publicados en BF16 (inferencia) y FP32 (estado maestro) |
| Idiomas soportados | No disponibles (el vocabulario proviene de SmolLM2-360M, sin lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) + `full_state.pt` (FP32, pesos maestros y momentos AdamW); `config.json`, `meta.json`, `sha256sums.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer en bucle: 24 capas agrupadas en tres segmentos de 8 que se ejecutan de forma iterativa con `loop_enabled: true`, lo que aumenta la profundidad efectiva sin incrementar el número de parámetros. Incorpora attention GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, normalización Peri-LN y una QK-Norm compartida por cabeza, además de RoPE con base 500k. El vocabulario y tokenizador son los de `HuggingFaceTB/SmolLM2-360M` (49.152 tokens) con pesos de embedding atados. El factor `s_eff` declarado es 2684,36.

El entrenamiento se sitúa en la fase de *post-anneal* de un *continual pretraining* (CPT) sobre Dolma-3 desde `start_tokens` = 225.000.000.000 hasta `total_tokens` = 245.000.000.000 (20B tokens adicionales), con `global_batch_tokens` = 1.048.576, `peak_lr` = 0,0002 y un programador WSD (etiqueta `wsd`). El repositorio incluye `manifest_dolma3_6t.json` (partición determinista y estratificada de Dolma-3), `dataset_meta.json`, `val_meta.json`, `metrics.jsonl` con BPB por paso y por dominio, y checkpoints parciales en dos modalidades (`full_<tokens>M` con estado reanudable y `weights_<tokens>M` con pesos BF16 intermedios). No se documentan datos de alineación como RLHF o DPO.

## Capacidades

- Pretraining de modelo de lenguaje: generación de texto autoregresiva con tokenizador de vocabulario 49.152.
- Checkpoint reanudable de forma exacta: permite restaurar paso global, tokens vistos, momentos AdamW y RNG por rango para continuar el entrenamiento en otro clúster.
- Ramificación de entrenamiento (*fork*): admite `fork_from_ckpt` para crear ramas con bucle distinto o cirugía GQA (`Kafka_Mitosis`).
- Inferencia y evaluación portables mediante `model.safetensors` en BF16 y `config.json`.
- Registro de métricas de entrenamiento y validación por dominio en formato JSONL (BPB por paso).
- Tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (visión, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Reanudación de entrenamientos en otro clúster: descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json` y lanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` apuntando `checkpoints.rolling_latest` al directorio; es el caso de uso principal y está documentado paso a paso en la model card.
- Investigación sobre transformers en bucle: comparar la ejecución con `loop_enabled` activado y desactivado partiendo del mismo estado, para medir el efecto del bucle sobre BPB de validación usando `metrics.jsonl` por dominio.
- Cirugía arquitectónica y ramificación: usar `fork_from_ckpt` para crear una rama con configuración GQA distinta (`Kafka_Mitosis`) y evaluar el impacto de cambiar 16Q/8KV a otra proporción sin reiniciar el entrenamiento desde cero.
- Reproducción de experimentos de pretraining: reconstruir el flujo de tokens determinista a partir de `config/manifest_dolma3_6t.json` con `python -m kafka_looped.data.prepare_dolma3` para validar resultados de BPB por dominio y auditorías de contaminación.
- Ajuste fino posterior (*fine-tuning*) sobre un checkpoint intermedio: cargar `model.safetensors` en BF16 como base para tareas descendentes y comparar contra checkpoints de `weights_<tokens>M/` a distintos puntos de la fase de anneal.
- Evaluación comparativa de programadores LR: puesto que el run declara `peak_lr=0,0002` y programador WSD sobre 20B tokens, el estado completo permite extender el *anneal* o cambiar la política de decaimiento y medir BPB resultante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 0,5 GB de pesos para la cifra de 254,9M de parámetros y alrededor de 0,9 GB si se emplea la cifra de 446,8M; conviene añadir memoria para el KV cache, tamaño no disponible porque no se declara la longitud de contexto.
- VRAM para reanudar entrenamiento: el estado completo incluye pesos maestros FP32 y momentos AdamW FP32, más estados RNG por rango; el tamaño exacto no se publica.
- GPU recomendadas: el script de lanzamiento documentado usa 4 procesos (`torchrun --nproc_per_node=4`), compatible con configuraciones de 4 GPU; no se indican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Consumer GPU: sí, la inferencia en BF16 cabe en GPU de consumo con 8 GB o más, dado el tamaño de parámetros; no hay datos oficiales de compatibilidad con cuantización de 4 o 8 bits.
- Opciones de despliegue: el repositorio documenta `torchrun` con el paquete `kafka_looped`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los pesos publicados no están en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-postanneal-225b-cpt-loop` | 254,9M totales segun `param_counts` (446,8M segun arquitectura) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `HuggingFaceTB/SmolLM2-360M` | 360M (vocabulario y tokenizador compartidos con este modelo) | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de pretraining con estado reanudable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con `SmolLM2-360M` es pertinente porque este modelo reutiliza su tokenizador y vocabulario de 49.152 tokens, pero no se dispone de cifras de benchmarks del checkpoint de Kafka que permitan contrastar rendimiento.

## Limitaciones y advertencias

- Es un checkpoint de pretraining intermedio (*post-anneal* de CPT), no un modelo ajustado para instrucciones ni alineado; no se documenta RLHF o DPO.
- No hay benchmarks, evaluación downstream ni puntuaciones de validación publicados en la información disponible, por lo que el rendimiento real es desconocido.
- Discrepancia de cifras de parámetros entre la descripción de arquitectura (446,8M totales) y el bloque `param_counts` del run (254,9M totales); hay que verificar la configuración antes de planificar recursos.
- No se declara la longitud de contexto soportada ni los idiomas cubiertos, por lo que el comportamiento multilingüe y con contexto largo no está garantizado.
- Repositorio con 0 descargas y 0 likes y publicación reciente: no hay validación por parte de la comunidad.
- El vocabulario depende de los ficheros del tokenizador de `SmolLM2-360M` incluidos en `tokenizer/`; cualquier uso fuera de ese tokenizador produce resultados incorrectos.
- El lanzamiento de entrenamiento depende del paquete `kafka_looped` y de la reconstrucción determinista del flujo de tokens con `prepare_dolma3`; el código del paquete no se enlaza en la model card.
- La licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación, su empleo en producción requiere evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arianraje/kafka-205m-postanneal-225b-cpt-loop
- Ejecución de Weights & Biases: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-postanneal-225B-cpt-loop
- Tokenizador base referenciado: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
