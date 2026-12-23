# arianraje/kafka-205m-loop-100b-ramp1b

## Resumen

kafka-205m-loop-100b-ramp1b es un punto de control intermedio de preentrenamiento publicado por el usuario arianraje dentro de la familia ArchConv-400M (tag `kafka`). Se trata de un transformer con bucles (looped transformer) de 24 capas organizadas como 8+8+8, dimensión oculta d=1024, atencion GQA Wide-Q con 16 cabezas de query y 8 de key/value (head_dim=128), SwiGLU con dimensión intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con theta=500k.

El modelo usa el vocabulario y tokenizador de HuggingFaceTB/SmolLM2-360M (49.152 tokens, eos_token_id=0) y el run es una bifurcacion que arranca en 100.000 millones de tokens y se extiende hasta 120.000 millones con un decaimiento de learning rate (WSD) tipo ramp. El repo contiene el estado completo para reanudar o ramificar el entrenamiento en otro cluster: pesos maestros FP32, momentos AdamW, estado de step, RNG por rango, pesos BF16 de inferencia en safetensors, manifiestos del dataset Dolma-3 y métricas BPB por dominio.

Su relevancia es de investigación: documenta de forma reproducible el entrenamiento de un transformer con bucles a escala de 120B tokens, con un diseño de checkpoints que permite reanudacion exacta o cirugia arquitectonica (GQA). No es un modelo listo para producto: no hay evaluaciones de benchmarks publicadas y el pipeline no esta definido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (ArchConv-400M): 24 capas 8+8+8, d=1024, 16Q/8KV Wide-Q GQA (head_dim=128), SwiGLU 3328, Peri-LN, QK-Norm compartida por cabeza, RoPE theta=500k |
| Parametros totales | 254.857.216 (205M no-embedding + 50.331.648 de embedding); la model card cita tambien 396,5M no-emb / 446,8M totales, cifra discrepante que conviene verificar en `config.json` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no especifica ventana de contexto) |
| Tipos de cuantizacion | no disponible (solo se publican pesos BF16 y FP32; no hay GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), full_state.pt (FP32 master weights + momentos AdamW), config.json, meta.json, sha256sums.json |

## Arquitectura y entrenamiento

ArchConv-400M es un transformer con bucles: 24 capas organizadas en tres bloques de 8, lo que implica que la misma pila se ejecuta varias veces (loop_enabled=true). La atencion usa Wide-Q GQA con 16 cabezas de query y 8 de key/value de dimensión 128, atención normalizada con QK-Norm compartida por cabeza y RoPE con theta=500k. Cada bloque aplica Peri-LN y el bloque de alimentacion es SwiGLU con dimensión intermedia 3328. El embedding usa el tokenizador de SmolLM2-360M (49.152 tokens, eos=0), que aporta 50,3M parametros.

El run es un fork (`kafka-205m-loop-fork100B-to-120B-ramp1B`) que se reinicia a los 100.000 millones de tokens y continua hasta 120.000 millones con un schedule WSD de decaimiento lineal (ramp), batch global de 1.048.576 tokens por step y learning rate pico de 0,002. El dataset es Dolma-3 con un manifiesto determinista y estratificado de shards (`manifest_dolma3_6t.json`), lo que permite reconstruir el flujo exacto de tokens con `python -m kafka_looped.data.prepare_dolma3`. No se documenta la composicion porcentual del dataset en la informacion disponible.

La innovacion destacada es de ingenieria de entrenamiento: el repo incluye `checkpoints/full_<tokens>M/` con estado reanudable completo (pesos FP32, momentos AdamW, step y tokens vistos globales, RNG por rango) y `metrics.jsonl` con BPB de validacion por dominio a nivel de step. Esto habilita reanudacion exacta en otro cluster (`checkpoints/rolling_latest`) o bifurcacion (`fork_from_ckpt`), incluyendo cirugia GQA tipo Kafka_Mitosis.

## Capacidades

- Generacion de texto autoregresiva en el idioma de entrenamiento (no documentado).
- Modelo base de preentrenamiento: no se indica ajuste por instrucciones, RLHF ni DPO.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentado.
- Capacidad especial de investigacion: reanudacion exacta del entrenamiento y ramificacion (forks) desde checkpoints intermedios, con reconstruccion determinista del flujo de tokens.
- Pensamiento extendido / modo thinking: no disponible.

## Casos de uso

- Reproduccion de experimentos de entrenamiento: cargar `checkpoints/full_*` y relanzar `torchrun --nproc_per_node=4 -m kafka_looped.train.trainer --config <yaml>` para continuar exactamente desde 100B o 120B tokens en otro cluster, gracias a los estados RNG, AdamW y step persistidos.
- Investigacion de transformers con bucles: comparar la variante con recirculacion (`loop_enabled=true`) frente a variantes sin bucle usando el mismo token stream determinista de Dolma-3 y las métricas BPB por dominio de `metrics.jsonl`.
- Estudio de schedules WSD: analizar la fase de ramp/decay entre 100B y 120B tokens con peak_lr=0,002 y un batch de 1M de tokens para medir impacto en BPB de validacion.
- Bifurcacion arquitectonica (fork): partir del checkpoint de 100B para cirugia GQA (Kafka_Mitosis) y comparar configuraciones de cabezas Q/KV sin reentrenar desde cero.
- Protocolo de custodia de checkpoints: usar `sha256sums.json` y los manifiestos para verificar integridad y trazabilidad del run antes de publicar resultados.
- Experimentos academicos de budget reducido: por su tamano (205M no-embedding) y su estado BF16 en safetensors, sirve como base para estudios de escalado y ablations con requisitos de hardware modestos.
- E-learning de infraestructura de preentrenamiento: ejemplo practico de pipeline reproducible (dataset, token stream, adversarial checks, resume multiplataforma) para formar equipos en entrenamiento a escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion es `metrics.jsonl` con BPB de validacion por dominio (valores no incluidos en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en BF16 para ~255M de parametros (o ~0,5-1,5 GB incluyendo activaciones y KV-cache de contexto corto). El repo pesa 0,5 GB, coherente con BF16 y un solo checkpoint.
- VRAM para entrenamiento/reanudacion: el estado completo FP32 (pesos + momentos AdamW) ocupa del orden de 3-4 GB; con el batch global de 1M de tokens hace falta paralelismo. El run documenta `torchrun --nproc_per_node=4`, es decir, 4 GPUs, tipo no especificado.
- GPU recomendadas: para inferencia sirve cualquier GPU consumer (RTX 3060/4060/4090) o incluso CPU. Para reanudar entrenamiento hace falta un nodo multi-GPU (4 x CUDA, modelo no indicado).
- Cabe en GPU consumer: si, en inferencia BF16.
- Opciones de despliegue: el pipeline no está definido en Hugging Face; hay pesos safetensors y config.json compatibles con transformers si se habilitan `trust_remote_code` o se define el arquitectura looped. No hay GGUF, llama.cpp, Ollama ni TGI verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| arianraje/kafka-205m-loop-100b-ramp1b | 254,9M totales (205M no-emb) | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| HuggingFaceTB/SmolLM2-360M | 362M | 8192 (segun documentacion del modelo base) | apache-2.0 | Hugging Face, ampliamente usado |
| Modelos tipo Pythia-160M/410M | 162M / 405M | 2048 | apache-2.0 | Hugging Face, referencia de preentrenamiento |
| Transformers con bucles (research) | variable | no disponible | variable | repos de investigacion; sin benchmark comun |

La comparativa directa no es posible: no hay benchmarks públicos de Kafka, y las cifras de parametros aparecen inconsistentes en la propia model card (254,9M en `param_counts` frente a 446,8M totales en la descripcion).

## Limitaciones y advertencias

- Modelo base de preentrenamiento sin alineacion: no se ha ajustado con SFT, RLHF ni DPO; no debe usarse como asistente conversacional directo.
- Riesgo de alucinacion alto y sin cuantificar: no hay evaluaciones de calidad, MMLU, HumanEval ni GSM8K.
- La model card contradice dos cifras de parametros (254,9M y 446,8M); verificar `config.json` y `meta.json` antes de usar.
- Longitud de contexto no declarada; asumir ventana corta hasta validar.
- Idiomas soportados no declarados; no asumir cobertura multilingue.
- Pipeline no definido en Hugging Face; es necesario cargar `model.safetensors` manualmente y definir la arquitectura looped.
- Los checkpoints `full_*` ocupan mucho mas que los 0,5 GB del repo si se incluyen FP32 y AdamW; verificar espacio antes de descargar.
- A pesar de la licencia Apache-2.0, no hay garantia de idoneidad en produccion: 0 descargas y 0 likes, sin revision externa conocida.
- El enlace de W&B apunta a un entorno de CoreWeave (`forge.coreweave.com`) y puede no ser accesible publicamente.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-loop-100b-ramp1b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Run W&B: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-loop-fork100B-to-120B-ramp1B
- Paper, blog y repositorio de codigo (`kafka_looped`): no disponibles en la informacion proporcionada.
