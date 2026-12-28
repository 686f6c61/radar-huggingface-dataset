# arianraje/kafka-205m-loop-10b-learned-alpha

## Resumen

`arianraje/kafka-205m-loop-10b-learned-alpha` es un repositorio de checkpoints de entrenamiento reanudable y ramificable (branching) para el modelo `kafka-205m-loop-fork10B-learned-alpha`, un transformer con bucles (*looped transformer*) de la familia interna ArchConv-400M del autor. No es un modelo listo para usar como asistente conversacional, sino material de continuidad de entrenamiento: pesos maestros FP32, momentos de AdamW, estado global de paso y tokens vistos, y estados RNG por rango, empaquetados junto a pesos BF16 portables en `safetensors`.

El checkpoint corresponde a una instantanea tomada a los 10.000 millones de tokens de un run planificado de 30.000 millones (`start_tokens: 10000000000`, `total_tokens: 30000000000`), con un schedule WSD (warmup-stable-decay) y pico de learning rate de 0,002. La arquitectura declarada es un transformer de 24 capas organizadas en tres bloques de 8 (`8+8+8`) con bucle activado, dimensión de modelo 1024, atención GQA Wide-Q con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), SwiGLU de dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con theta 500k.

Su relevancia es acotada y metodológica: sirve para demostrar que una ejecución de preentrenamiento de miles de millones de tokens puede reanudarse de forma determinista en otro cluster a partir de un manifiesto de shards estratificado de Dolma-3 y de un estado completo de optimizador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (*looped transformer*), 24 capas en tres bloques de 8, decoder-only estilo SmolLM2 |
| Parametros totales | 254.857.217 (446,8 M total / 396,5 M no-embedding segun la model card) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos FP32 y BF16) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `safetensors` (BF16) y `full_state.pt` (FP32, estado completo de entrenamiento) |

Detalles adicionales de configuracion: dimensión `d=1024`, 16 cabezas Q / 8 KV con Wide-Q GQA y `head_dim=128`, SwiGLU de 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE con theta 500.000, embeddings atados, vocabulario de 49.152 tomas prestado de `HuggingFaceTB/SmolLM2-360M`, `eos_token_id = 0`, batch global de 1.048.576 tokens por paso, `loop_enabled: true`, `s_eff: 2693.08`.

## Arquitectura y entrenamiento

Arquitectura decoder-only de 24 capas agrupadas en tres segmentos de 8 que se reutilizan en un bucle, con atención GQA de relación 16:8 y `head_dim=128`. Se aplican Peri-LN (normalizacion fuera de la capa residual), QK-Norm compartida por cabeza y RoPE con theta alto (500.000), lo que sugiere vocacion de contexto largo aunque no se declare la ventana máxima. El vocabulario y el tokenizador se heredan de SmolLM2-360M (49.152 entradas), lo que permite reutilizar su tokenizer sin entrenar uno nuevo.

El entrenamiento usa un manifiesto determinista y estratificado de Dolma-3 (`config/manifest_dolma3_6t.json`, reproducido con `python -m kafka_looped.data.prepare_dolma3`), batch global de 1.048.576 tokens por paso y un schedule WSD con pico de LR 0,002. El checkpoint publicado arranca en `start_tokens: 10000000000` con objetivo de 30.000 millones de tokens; los pesos corresponden a los 10.000 millones. El estado guardado incluye pesos maestros FP32, momentos AdamW en FP32, `step` y `tokens_seen` exactos, y estados RNG por rango, lo que permite reanudacion bit a bit o ramificacion (`fork_from_ckpt`) para cirugia GQA denominada `Kafka_Mitosis`. No se documenta RLHF, DPO ni ajuste por preferencias: se trata de un run de preentrenamiento base.

## Capacidades

- Generacion de texto autoregresiva y modelado de secuencias (preentrenamiento puro).
- Razonamiento iterativo habilitado por la reutilizacion de bloques (*loop*), con `s_eff` de 2693,08 como metrica declarada del run.
- Capacidades multilingues: no disponibles; los idiomas no figuran en la metadata del repo.
- Tool calling o function calling: no disponible ni documentado.
- Uso como agente o razonamiento multi-paso: no disponible ni documentado.
- Vision, audio u otras modalidades: no disponible; el repositorio solo contiene pesos de texto.
- Capacidad operativa destacada: reanudacion exacta de entrenamiento entre clusters y ramificacion de checkpoints con verificacion `sha256sums.json`.
- Trazabilidad: `metrics.jsonl` con log por paso de entrenamiento y BPB de validacion por dominio.

## Casos de uso

- Investigacion de preentrenamiento reanudable: descargar `checkpoints/full_10000M/`, verificar `sha256sums.json` y retomar el run exacto desde el paso 10.000 millones con `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer`.
- Estudios de *looped transformers*: comparar la variante con bucle frente a la variante sin bucle manteniendo el mismo stream de datos determinista y el mismo schedule WSD.
- Experimentos de cirugia arquitectonica: usar `fork_from_ckpt` para aplicar la variante `Kafka_Mitosis` (reconfiguracion GQA) partiendo de un estado de entrenamiento conocido en lugar de inicializar desde cero.
- Evaluacion de BPB por dominio: aprovechar `metrics.jsonl` y los ficheros `val_meta.json` para analizar la curva de validacion por subconjunto de Dolma-3 sin relanzar el entrenamiento.
- Reproduccion cientifica entre clusters: reconstruir el stream de tokens con `manifest_dolma3_6t.json` y comparar las metricas obtenidas con las registradas en el proyecto W&B del autor.
- Base para ajuste posterior (SFT) en tareas concretas: el checkpoint BF16 de 254,8 M parametros y vocabulario de 49.152 es manejable en una GPU consumer para experimentos de continua adaptacion, siempre que se asuma que el modelo base no tiene capacidades alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas de entrenamiento: `s_eff: 2693.08`, batch global de 1.048.576 tokens, pico de LR 0,002 y un log `metrics.jsonl` con BPB por dominio que no se reproduce en el texto del README.

## Requisitos de hardware

- Inferencia en BF16: con 254,8 M de parametros (446,8 M segun la model card) la huella de pesos es de aproximadamente 0,5-0,9 GB, mas cache KV; cabe en cualquier GPU consumer reciente con 4 GB o mas (RTX 3050, RTX 3060, RTX 4060, RTX 4090).
- Inferencia en FP32: alrededor de 1,0-1,8 GB de pesos, tambien asequible en GPUs de 8 GB.
- Reanudacion completa del entrenamiento: el estado `full_state.pt` incluye pesos maestros FP32, momentos AdamW FP32 y estados RNG; se necesita memoria de GPU y de cluster considerable, y el README indica `torchrun --nproc_per_node=4`, es decir, un minimo de 4 procesos en GPU.
- GPU recomendadas: ninguna especificada por el autor; para el checkpoint completo de entrenamiento se asume un nodo multi-GPU (A100/H100 o equivalente) y para inferencia cualquier GPU con 8 GB o mas.
- Opciones de despliegue: el repo no publica pesos en GGUF ni configuracion para vLLM, llama.cpp, Ollama o TGI; solo `model.safetensors` en BF16 y `full_state.pt`. Cualquier despliegue estandar requeriria convertir o cargar manualmente los pesos safetensors.
- Latencia y throughput: no disponibles, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-loop-10b-learned-alpha` | 254,9 M (446,8 M declarados) | No disponible | Looped transformer, 24 capas `8+8+8` | Apache-2.0 | Repo de checkpoints de entrenamiento, 0 descargas |
| `HuggingFaceTB/SmolLM2-360M` | 360 M (185 M en la variante 135M) | 8192 tokens | Transformer decoder-only | Apache-2.0 | Pesos finales publicados y ampliamente descargados |
| Modelos de la misma familia ArchConv-400M (`320M` / `360M` / `400M`) | Entre 300 y 450 M | No disponible | Transformer con variantes de capas y bucle | Apache-2.0 (segun el autor) | Repositorios del autor, uso experimental |

La comparativa mas directa es frente a SmolLM2-360M, del que este modelo hereda tokenizador y vocabulario (49.152 tomas), pero difiere en el objetivo: SmolLM2-360M es un modelo final entrenado y alineado para inferencia, mientras que este repo publica un estado intermedio a 10.000 millones de tokens dentro de un run planificado de 30.000 millones y con arquitectura de bucle. No hay datos publicados de benchmarks que permitan una comparacion cuantitativa de calidad.

## Limitaciones y advertencias

- El modelo es un checkpoint intermedio (10.000 de 30.000 millones de tokens) sin post-entrenamiento: no se ha alineado con instrucciones ni con preferencias humanas, por lo que no es apto como asistente de usuario final.
- Riesgo de alucinacion elevado para un modelo de este tamano y con entrenamiento parcial; se recomienda no usarlo en produccion orientada a usuarios sin evaluacion previa.
- Longitud de contexto no documentada: no se debe asumir la ventana de SmolLM2 pese a compartir tokenizador.
- Idiomas soportados no declarados; la composicion de Dolma-3 es mayoritariamente inglesa, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar los terminos de Dolma-3 y del tokenizer heredado de SmolLM2-360M antes de distribuir derivados.
- No se publican configuracion de `pipeline_tag`, datos de evaluacion ni codigo de inferencia en el repo; el codigo de entrenamiento referenciado (`kafka_looped`) no aparece enlazado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes: no existe validacion externa de reproducibilidad de los checkpoints.
- El tamano del repo (1,0 GB) y la presencia de `full_state.pt` indican que el articulo no esta pensado para inferencia ligera; los pesos de inferencia hay que extraerlos de `checkpoints/weights_<tokens>M/`.
- Las cifras de parametros son inconsistentes en la propia model card (396,5 M no-embedding / 446,8 M total frente a 204,5 M / 254,9 M en `param_counts`), lo que exige verificacion antes de planificar memoria de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-10b-learned-alpha
- Run W&B del autor: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork10B-learned-alpha
- Tokenizer base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada.
