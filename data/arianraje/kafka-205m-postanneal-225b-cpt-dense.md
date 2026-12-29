# arianraje/kafka-205m-postanneal-225b-cpt-dense

## Resumen

Kafka-205m-postanneal-225B-cpt-dense es un checkpoint publico de entrenamiento continuado (CPT) de un modelo de lenguaje denso de la familia Kafka, publicado por el usuario arianraje. Se trata de un transformer "looped" de arquitectura denominada ArchConv-400M con 24 capas organizadas en tres bloques de 8, dimension oculta d=1024 y 16 cabezas de consulta frente a 8 de clave/valor (GQA Wide-Q con head_dim=128). El modelo tiene 205M parametros no-embedding y 254,9M totales segun los recuentos de parametros del run, con un vocabulario de 49.152 tokens tomado del tokenizer de SmolLM2-360M.

El checkpoint corresponde al tramo entre los 225.000 y los 245.000 millones de tokens de un entrenamiento con programacion de learning rate WSD (warmup-stable-decay) y un pico de LR de 2e-4, con un global batch de 1.048.576 tokens. Su interes practico no es tanto el modelo en si como el formato: incluye estado completo de reanudacion (pesos maestros FP32, momentos AdamW, paso global, tokens vistos y estados RNG por rango) junto a pesos BF16 portables en safetensors, lo que permite reanudar el entrenamiento exactamente o ramificar hacia variantes looped o cirugias GQA (Kafka_Mitosis) en otro cluster.

Es relevante ahora porque la mayoria de checkpoints abiertos solo publican pesos de inferencia, no estado de optimizador; este publica ambos y un manifiesto deterministico de shards de Dolma-3 para reconstruir el flujo de tokens. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "looped" (ArchConv-400M), 24 capas en 3 bloques de 8, d=1024, 16Q/8KV Wide-Q GQA con head_dim=128, SwiGLU con dimension intermedia 3328, Peri-LN y QK-Norm compartida por cabeza, RoPE con theta=500k |
| Parametros totales | 254.857.216 (embedding: 50.331.648; no-embedding: 204.525.568) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (RoPE con theta=500.000, sin valor de contexto maximo publicado) |
| Tipos de cuantizacion | No disponible (se publican pesos BF16 y maestros FP32; no se listan cuantizaciones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible (vocabulario de SmolLM2-360M, 49.152 tokens, eos_token_id=0) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y full_state.pt (pesos maestros FP32 + momentos AdamW + RNG) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con una particularidad de "looping": 24 capas dispuestas en tres bloques de 8 (8+8+8) que pueden reutilizarse en bucle, aunque en este run concreto el flag `loop_enabled` esta a `false`, por lo que se trata de un checkpoint denso convencional en cuanto a ejecucion. Usa GQA con 16 cabezas de consulta y 8 de clave/valor, QK-Norm compartida por cabeza, Peri-LN, SwiGLU con dimension intermedia 3328 y RoPE con theta de 500.000. El vocabulario es el de SmolLM2-360M (49.152 tokens), con embeddings atados (tied).

El entrenamiento parte de 225.000 millones de tokens y alcanza 245.000 millones, con un batch global de 1.048.576 tokens, pico de LR de 2e-4, programacion WSD y `s_eff` de 2684,36. Los datos provienen de Dolma-3, con un split estratificado deterministico documentado en `manifest_dolma3_6t.json`. El repositorio incluye `metrics.jsonl` con BPB por paso y por dominio de validacion, y checkpoints intermedios (`weights_<tokens>M`) e completos (`full_<tokens>M`). No se documenta RLHF ni DPO; es un checkpoint de preentrenamiento/CPT puro. El run se registro en W&B bajo el proyecto `araje/Kafka_Pretraining`.

## Capacidades

- Generacion de texto autoregresiva en ingles presumible (idiomas no declarados en la model card).
- Preentrenamiento base: no es un modelo instruido ni afinado con RLHF, por lo que no soporta de serie el formato conversacional.
- Reanudacion exacta de entrenamiento: estado FP32, momentos AdamW, paso global, tokens vistos y RNG por rango.
- Ramificacion de entrenamiento: permite continuar como modelo looped (`loop_enabled`) o aplicar cirugias GQA (Kafka_Mitosis).
- Reconstruccion determinista del flujo de tokens a partir del manifiesto de Dolma-3.
- Evaluacion portable mediante pesos BF16 en safetensors.
- No se documenta tool calling, function calling, modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre programacion WSD: el checkpoint incluye LR y metricas por paso, util para estudiar la fase post-anneal al reanudar desde 225.000 millones de tokens con un LR bajo.
- Estudios de escalado de datos: permite medir el efecto marginal de 20.000 millones de tokens adicionales sobre BPB por dominio usando `metrics.jsonl`.
- Ramificacion hacia arquitectura looped: activar `loop_enabled` y entrenar desde este punto para comparar coste y calidad frente al modelo denso.
- Cirugia GQA: aplicar Kafka_Mitosis para cambiar el ratio de cabezas Q/KV y evaluar el impacto en calidad y velocidad.
- Reproducibilidad entre clusters: el manifiesto determinista y los `sha256sums.json` permiten reanudar en un cluster distinto (por ejemplo CoreWeave frente a local) sin desviaciones de flujo de datos.
- Baseline de modelos pequenos para comparar con SmolLM2-135M/360M en tareas de perplejidad y generacion a contexto corto.
- Formacion tecnica: ejemplo practico de un pipeline completo de preentrenamiento con checkpoints resumibles y manifiestos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia metricas de BPB por dominio en `metrics.jsonl`, sin valores concretos publicados en la ficha.

## Requisitos de hardware

- Inferencia en BF16: ~0,5 GB solo de pesos (254,9M parametros x 2 bytes), mas overhead de KV cache y runtime; cabe con holgura en GPU consumer de 4-8 GB.
- Maestros FP32 + momentos AdamW para reanudar: ~3 GB por copia de estado (pesos FP32 + dos momentos), sin contar activaciones; recomendable GPU de 24 GB o mas para entrenamiento con optimizador AdamW y batch efectivo grande.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB en adelante) sirve para inferencia; para entrenamiento multinodo se apunta a A100/H100 segun el cluster original (CoreWeave/W&B).
- Despliegue: pesos en safetensors compatibles con vLLM, TGI y transformers; para CPU/edge se requeriria conversion a GGUF no publicada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Entrenamiento: el ejemplo de la model card usa `torchrun --nproc_per_node=4`, indicando 4 GPUs por nodo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kafka-205m-postanneal-225B-cpt-dense | 254,9M totales / 204,5M no-embed | No disponible | Apache 2.0 | Checkpoint CPT resumible con estado de optimizador y manifiesto de datos |
| SmolLM2-135M | 135M | 2.048 tokens (segun documentacion publica del modelo) | Apache 2.0 | Vocabulario identico (49.152); modelo base mas pequeno y afinado para instrucciones en variantes |
| SmolLM2-360M | 362M | 2.048 tokens (segun documentacion publica del modelo) | Apache 2.0 | Mismo tokenizer; mayor numero de parametros; referencia natural por compartir vocabulario |
| Pythia-160M | 162M | 2.048 tokens | Apache 2.0 | Base de investigacion clasica, sin estado de entrenamiento resumible publicado |

La comparativa de rendimiento (BPB, perplejidad, benchmarks) no esta disponible porque el autor no publica numeros en la model card.

## Limitaciones y advertencias

- Modelo base sin RLHF ni DPO: no sigue instrucciones ni mantiene formatos conversacionales de forma fiable.
- Riesgo de alucinacion alto y esperable en un modelo de 205M parametros no-embedding entrenado solo con preentrenamiento y CPT.
- Idiomas soportados no declarados; el tokenizer de SmolLM2 esta orientado a ingles y codigo, por lo que el rendimiento multilingue sera limitado.
- Contexto maximo no documentado pese a usar RoPE con theta=500.000; no se garantiza comportamiento estable mas alla del contexto de entrenamiento.
- Datos de benchmarks ausentes: no hay evidencia publicada de calidad frente a SmolLM2 u otros modelos del mismo tamano.
- El nombre del repo (`205m`) no coincide con los parametros totales reales (254,9M); hay que tenerlo en cuenta al comparar.
- Al ser un checkpoint de CPT intermedio, el modelo puede estar en un punto del program de LR no optimo para inferencia si no se completa el anneal.
- No hay cuantizaciones listas para consumo (GGUF, AWQ, GPTQ); el uso en consumer GPU requiere convertir manualmente.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad.
- Si se reanuda el entrenamiento, hay que verificar `sha256sums.json` y usar el manifiesto de Dolma-3 exacto; cualquier desviacion invalida la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-205m-postanneal-225b-cpt-dense
- Run en W&B (CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-postanneal-225B-cpt-dense
- Tokenizer base de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper: no disponible
- Repositorio de codigo del proyecto (`kafka_looped`): no disponible como enlace directo en la informacion proporcionada
- Demo: no disponible
