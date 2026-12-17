# arianraje/kafka-archconv-400m-loop-10b

## Resumen

`arianraje/kafka-archconv-400m-loop-10b` es un punto de control intermedio de entrenamiento de un transformer "looped" (con reutilizacion de bloques de capas) de aproximadamente 447 millones de parametros totales (396,5 M no-embedding), publicado por el usuario `arianraje` dentro del proyecto Kafka. El modelo forma parte de una ejecucion de preentrenamiento denominada `loop-fork10B-to-30B-ramp5B`, que parte de los 10 000 millones de tokens ya procesados y extiende el entrenamiento hasta 30 000 millones de tokens sobre un reparto estratificado y determinista del dataset Dolma-3.

La arquitectura `ArchConv-400M` se organiza en 24 capas dispuestas como `8+8+8` (tres bloques de ocho capas que se ejecutan en bucle), con dimension de modelo `d=1024`, atencion GQA Wide-Q de 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), FFN SwiGLU de dimension intermedia 3328, Peri-LN con QK-Norm compartida por cabeza, RoPE con `theta=500k` y vocabulario de 49 152 tokens heredado del tokenizador de `HuggingFaceTB/SmolLM2-360M` (con embeddings atados). El objetivo del repositorio no es tanto la inferencia final como la reproducibilidad: almacena estado completo reanudable (pesos maestros FP32, momentos AdamW, contador global de step y tokens vistos, estados RNG por rango) para poder reanudar o ramificar el entrenamiento en otro cluster.

Es relevante ahora porque ejemplifica una practica creciente en IA abierta: publicar checkpoints intermedios con estado completo de optimizador y manifiestos de datos deterministas para permitir bifurcaciones experimentales (por ejemplo, cirugia GQA tipo `Kafka_Mitosis` o ramas con bucle activado/desactivado) sin reiniciar el preentrenamiento. El checkpoint corresponde a 10 000 millones de tokens vistos y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (24 capas en 3 bloques `8+8+8`), GQA Wide-Q (16Q/8KV, `head_dim=128`), SwiGLU 3328, Peri-LN + QK-Norm compartida por cabeza, RoPE `theta=500k` |
| Parametros totales | 446 798 848 (447 M): 50 331 648 de embedding + 396 467 200 no-embedding |
| Parametros activos | No es MoE; no aplica (el bucle reutiliza bloques, no enruta expertos) |
| Longitud de contexto | No disponible (RoPE con `theta=500k` sugiere extension de contexto, pero no se especifica la ventana de entrenamiento) |
| Tipos de cuantizacion | No disponible en la model card; los pesos de inferencia se publican en BF16 (`model.safetensors`) y los maestros en FP32 (`full_state.pt`) |
| Idiomas soportados | No disponibles (el tokenizador base es el de SmolLM2-360M, pero no se declara cobertura idiomatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) para inferencia/evaluacion; `full_state.pt` (PyTorch, FP32 con momentos AdamW) para reanudacion; `config.json`, `meta.json`, `sha256sums.json` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer con reutilizacion de bloques ("looped transformer"): 24 capas nominales organizadas en tres grupos de 8 (`8+8+8`) que se ejecutan en bucle, de modo que el coste computacional efectivo supera al de un transformer de 24 capas convencional sin aumentar el numero de parametros unicos. La atencion usa GQA con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128` y RoPE con base `theta=500k`. La normalizacion combina Peri-LN con QK-Norm compartida por cabeza, y el FFN es SwiGLU con dimension intermedia 3328. Los embeddings estan atados (tied) y usan el vocabulario de 49 152 tokens de `HuggingFaceTB/SmolLM2-360M`, con `eos_token_id = 0`.

El entrenamiento se ejecuta con `torchrun --nproc_per_node=4` y un `global_batch_tokens` de 1 048 576. El checkpoint publicado corresponde a 10 000 millones de tokens vistos dentro de una ejecucion que va de 10 B a 30 B con un `peak_lr` de 0,002 y una rampa de 5 B (`ramp5B`). El plan de datos se apoya en `manifest_dolma3_6t.json`, un reparto estratificado y determinista de shards de Dolma-3 (6 T) que permite reconstruir exactamente el flujo de tokens con `python -m kafka_looped.data.prepare_dolma3`. El esquema de learning rate es WSD (warmup-stable-decay), segun las etiquetas del repositorio. El repositorio guarda tanto checkpoints `weights_<tokens>M` (BF16, solo pesos) como `full_<tokens>M` (estado completo reanudable), ademas de un `metrics.jsonl` con BPB por paso y validacion por dominio.

## Capacidades

- Generacion de texto autoregresiva (modelo base de preentrenamiento, sin ajuste instruccional declarado).
- Modelado de lenguaje y evaluacion por perplejidad/BPB por dominio, gracias al `metrics.jsonl` incluido.
- Reanudacion exacta de entrenamiento y ramificacion experimental desde checkpoints intermedios (estado FP32, momentos AdamW, RNG por rango, contador de tokens).
- Soporte de experimentos de cirugia arquitectonica sobre GQA (`Kafka_Mitosis`) y de ramas con bucle activado o desactivado.
- Capacidades multilingues: no disponibles (no se declara cobertura idiomatica).
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponibles; es un checkpoint base de preentrenamiento, no un modelo ajustado para esas tareas.

## Casos de uso

- Reanudacion de preentrenamiento en otro cluster: descargar `checkpoints/full_<tokens>M/`, verificar `sha256sums.json`, apuntar `checkpoints/rolling_latest` a esa carpeta y relanzar el trainer con `torchrun --nproc_per_node=4`. Es el caso principal declarado por el autor y el motivo de publicar estado completo de optimizador.
- Ramificacion experimental con bucle: usar `fork_from_ckpt` sobre el checkpoint de 10 B para lanzar una rama con `loop_enabled` distinto y comparar curvas de BPB frente al tronco principal.
- Cirugia GQA (`Kafka_Mitosis`): partir del checkpoint para probar variantes de configuracion de cabezas (por ejemplo, cambiar el ratio 16Q/8KV) sin reentrenar desde cero.
- Investigacion sobre transformers con reutilizacion de bloques: el checkpoint permite estudiar como evoluciona el rendimiento de una arquitectura `8+8+8` looped a lo largo de 10 B a 30 B de tokens, con metricas por dominio ya registradas.
- Reproducibilidad de pipelines de datos: reconstruir el flujo determinista de Dolma-3 a partir de `manifest_dolma3_6t.json` para auditar la composicion del entrenamiento o replicar exactamente las condiciones en otra infraestructura.
- Evaluacion intermedia de modelos base: cargar `model.safetensors` en BF16 con `config.json` y medir perplejidad o BPB en dominios concretos para decidir si merece la pena continuar el entrenamiento hasta 30 B.
- Estudio de esquemas WSD: el `peak_lr=0.002` y la rampa de 5 B permiten analizar el comportamiento de la fase de decaimiento en modelos de ~447 M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye `metrics.jsonl` con BPB de entrenamiento y validacion por dominio, pero no se han facilitado valores concretos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 447 M de parametros en BF16, los pesos ocupan aproximadamente 0,9 GB; en FP16/BF16 el pico de memoria con cache KV para contexto moderado se situa en torno a 1,5-2,5 GB, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM sirve para inferencia en BF16; para reanudar entrenamiento con estado completo (FP32 + momentos AdamW + RNG) se necesita bastante mas memoria, y el autor entrena con `torchrun --nproc_per_node=4`, es decir, al menos 4 GPU.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, para inferencia en BF16 o cuantizacion a 8/4 bits.
- Opciones de despliegue: no se documentan en la model card; al ser pesos `safetensors` con `config.json` compatible con la arquitectura Hugging Face, deberia poder cargarse con `transformers`, y potencialmente convertirse a GGUF para `llama.cpp` u Ollama, aunque no hay confirmacion del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado comparativas oficiales. Como referencia de categoria (modelos base de ~350-450 M de parametros con tokenizador SmolLM2), se pueden considerar los siguientes, aunque la comparacion no esta respaldada por datos del autor:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-10b` | 446,8 M (396,5 M no-embed) | No disponible | Apache 2.0 | Transformer looped `8+8+8`, checkpoint intermedio de preentrenamiento |
| `HuggingFaceTB/SmolLM2-360M` | ~362 M | 8 192 tokens (segun su model card publica) | Apache 2.0 | Base densa convencional, mismo tokenizador |
| `Qwen/Qwen2.5-0.5B` | ~494 M | 32 768 tokens (segun su model card publica) | Apache 2.0 | Base densa, contexto mas largo |
| `TinyLlama/TinyLlama-1.1B` | ~1,1 B | 2 048 tokens (segun su model card publica) | Apache 2.0 | Base densa de mayor tamano |

Los datos de los modelos alternativos provienen de sus model cards publicas y no de la informacion proporcionada en esta busqueda; deben verificarse antes de usarse en una comparacion formal.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento (10 B de tokens de un plan de 30 B), no un modelo final ni ajustado por instrucciones; su calidad esperada es inferior a la del modelo al completar el entrenamiento.
- No se declara cobertura idiomatica ni evaluaciones por idioma; el rendimiento en castellano es desconocido.
- No hay resultados de benchmarks publicados, por lo que no se puede afirmar su rendimiento relativo frente a modelos de tamano similar.
- Riesgo de alucinacion y sesgos: inherentes a un modelo base preentrenado sobre Dolma-3; no se documentan analisis de sesgo ni filtros de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad para produccion.
- El repositorio esta pensado para reanudacion de entrenamiento; cargar `full_state.pt` requiere conocer el formato interno (`kafka_looped`) y no es un checkpoint de inferencia directa.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La longitud de contexto de entrenamiento no se especifica; `theta=500k` sugiere extension, pero no hay confirmacion de la ventana efectiva.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-10b
- Run de Weights & Biases (segun la model card): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/loop-fork10B-to-30B-ramp5B
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
