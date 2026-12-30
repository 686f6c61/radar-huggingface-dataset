# arianraje/kafka-archconv-400m-trunk-220b-cd5b

## Resumen

`arianraje/kafka-archconv-400m-trunk-220b-cd5b` es un repositorio de checkpoints de entrenamiento reanudable y ramificable ("branching") de un transformer de tipo "looped" denominado `ArchConv-400M` (familia `archconv-400m-trunk-220B-cd5B`), publicado por el usuario de Hugging Face `arianraje` bajo licencia Apache 2.0. El checkpoint corresponde a un tramo intermedio de preentrenamiento: cubre el intervalo entre 220 000 millones y 225 000 millones de tokens consumidos sobre un flujo determinista derivado de Dolma-3 con particionado estratificado.

El modelo tiene 24 capas organizadas en 3 bloques de 8 (`8+8+8`), dimension oculta `d=1024`, atencion Wide-Q GQA con 16 cabezas de consulta y 8 de clave/valor (`head_dim=128`), MLP SwiGLU con dimension intermedia 3328, Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. Emplea el vocabulario de `HuggingFaceTB/SmolLM2-360M` (49 152 entradas), con 396,5 M de parametros no de embedding y 446,8 M totales (con embeddings ligados).

Su relevancia ahora es fundamentalmente de investigacion y reproducibilidad: no es un modelo listo para produccion en sentido convencional, sino un estado completo que permite reanudar el preentrenamiento exacto en otro cluster o ramificarlo (por ejemplo, activando el modo "looped" o aplicando cirugia GQA tipo `Kafka_Mitosis`). Incluye pesos maestros FP32, momentos AdamW, estado global de paso y tokens vistos, y estados RNG por rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (24 capas en 3 bloques de 8, `8+8+8`), Wide-Q GQA (16Q/8KV, `head_dim=128`), SwiGLU (dim. intermedia 3328), Peri-LN + shared per-head QK-Norm, RoPE (`θ=500k`) |
| Parametros totales | 446 798 848 (446,8 M); embeddings ligados: 50 331 648 |
| Parametros activos | no disponible (no es MoE; el modo loop esta desactivado, `loop_enabled: false`) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (se distribuyen pesos BF16 y FP32; no se documenta cuantizacion GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 en `model.safetensors`), PyTorch `.pt` (estado completo FP32: pesos maestros, momentos AdamW, RNG) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 24 capas agrupadas en tres bloques de 8 con dimension `d=1024`, atencion GQA wide-Q (16 cabezas de consulta y 8 de clave/valor con `head_dim=128`), MLP SwiGLU de dimension intermedia 3328, normalizacion Peri-LN, QK-Norm compartida por cabeza y RoPE con `θ=500k`. El vocabulario es el de `HuggingFaceTB/SmolLM2-360M` (49 152 entradas, `eos_token_id=0`) y los embeddings estan ligados (tied), lo que explica la diferencia entre 396,5 M de parametros no de embedding y 446,8 M totales. El tag `looped-transformer` y el campo `loop_enabled: false` indican que la infraestructura admite iteracion de bloques pero que este checkpoint se entreno en modo tronco sin bucle activo.

El entrenamiento aparece documentado como preentrenamiento de 220 a 225 mil millones de tokens (`start_tokens: 220000000000`, `total_tokens: 225000000000`) sobre un flujo de tokens determinista derivado de Dolma-3, con un manifiesto de particion estratificada (`manifest_dolma3_6t.json`) y un tamano de lote global de 1 048 576 tokens por paso. El pico de learning rate declarado es 0,002 y el esquema de decodificacion de LR es WSD (warmup-stable-decay, segun el tag `wsd`), con `s_eff: 2684.36` como metrica de pasos efectivos del tramo. Se registran metricas por paso y BPB de validacion por dominio en `metrics.jsonl`. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos de instruccion/alineacion.

## Capacidades

- Generacion autoregresiva de texto (modelo de lenguaje causal preentrenado en modo base).
- Uso como tronco reanudable de preentrenamiento: puntos de control con estado completo para continuar el entrenamiento en otro cluster.
- Ramificacion ("branching"): permite reiniciar desde un checkpoint hacia un modelo "looped" o tras cirugia GQA (`Kafka_Mitosis`) mediante `fork_from_ckpt`.
- Evaluacion consistente y reproducible: log de BPB por dominio (`metrics.jsonl`) y sumas SHA-256 de verificacion.
- Estudio de arquitectura: util como base experimental para comparar transformer convencional frente a configuraciones con Loop recurrente.
- Capacidades de instruccion, tool calling, agentes, matematicas, codigo, vision o audio: no disponible (no se documenta afinado para ello).

## Casos de uso

- Investigacion de preentrenamiento reproducible: restaurar el estado completo (`full_state.pt` con pesos FP32, momentos AdamW, `step`, `tokens_seen` y RNG por rango) en un cluster distinto para continuar desde los 225 mil millones de tokens sin desviaciones del flujo de datos, verificando previamente `sha256sums.json`.
- Experimentos de ablation sobre la arquitectura: usar `fork_from_ckpt` para derivar variantes (activar el modo loop o aplicar la cirugia GQA) desde el mismo tramo base y comparar curvas de BPB de validacion por dominio.
- Reproduccion de resultados academicos: reconstruir el flujo deterministico de Dolma-3 con `manifest_dolma3_6t.json` y `python -m kafka_looped.data.prepare_dolma3` para garantizar identidad exacta de muestras entre ejecuciones.
- Estudio de esquemas de LR WSD: el intervalo 220B-225B cae en la fase de decay, por lo que estos checkpoints sirven para analizar el comportamiento de la perdida y del BPB durante dicha fase.
- Analisis de eficiencia de parametros: con 396,5 M no de embedding y embeddings ligados de 49 152 entradas, es una base concreta para medir impacto del vocabulario y del tying en modelos de alrededor de 400 M.
- Evaluacion de bifurcaciones y continuacion parcial: tomar varios checkpoints intermedios (`weights_<tokens>M`) para trazar una linea de base de la evolucion del modelo antes de lanzar una rama especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia metrics.jsonl como registro de perdida por paso y BPB de validacion por dominio, sin cifras concretas de MMLU, HumanEval, GSM8K ni evaluaciones comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1 GB para un postentrenamiento en BF16 (446,8 M de parametros x 2 bytes), 328 MB adicionales de embeddings si se cargan por separado y se evita el tying, y del orden de 1,8 GB en FP32. Para reanudar el entrenamiento completo con estados AdamW FP32, pesos maestros FP32, estados RNG y estados de optimizador se requiere bastante mas memoria y depender del checkpoint gestionado.
- GPU recomendadas: el lanzamiento documentado usa `torchrun --nproc_per_node=4`, lo que indica entrenamiento en 4 GPU. Para inferencia unica, cualquier GPU con 2-4 GB de VRAM libre es suficiente; para reanudar el entrenamiento se recomienda hardware de centro de datos (A100/H100) con `global_batch_tokens` de 1 048 576.
- Cabe en GPU consumer: si, en tarjetas con >= 2 GB de VRAM (GTX 1660 6 GB, RTX 3050 8 GB, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB) en BF16 o FP16; usar FP32 en 4 GB o menos requiere gestion por capas o cuantizacion no documentada.
- Opciones de despliegue: el repo esta orientado al pipeline propio `kafka_looped` (`python -m kafka_looped.train.trainer --config <yaml>`, `python -m kafka_looped.data.prepare_dolma3`). No se documenta integracion con vLLM, llama.cpp, Ollama, TGI ni GGUF; el formato `model.safetensors` con `config.json` es compatible con carga tipica en transformers siempre que la arquitectura "looped" este soportada o implementada externamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: cada carpeta `full_<tokens>M` contiene pesos FP32, momentos AdamW FP32, pesos BF16, configuracion, metadatos y hashes; es de esperar un footprint del orden de varios GB por checkpoint completo, aunque no se proporciona cifra exacta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado / disponibilidad |
|---|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-trunk-220b-cd5b` | 446,8 M total (396,5 M no de embedding) | no disponible | Transformer 24 capas en 3 bloques de 8, Wide-Q GQA 16Q/8KV, SwiGLU 3328, Peri-LN, QK-Norm, RoPE theta 500k | Apache 2.0 | Checkpoint de preentrenamiento (220B-225B tokens), 0 descargas, 0 likes |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | no disponible en esta ficha | Transformer convencional, unico bloque de capas | Apache 2.0 | Modelo publicado y entrenado; compartido solo como origen del tokenizador |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360 M | no disponible en esta ficha | Transformer convencional con afinado de instrucciones | Apache 2.0 | Modelo afinado para instrucciones, no equivalente a un tronco de preentrenamiento |

La comparativa con SmolLM2 se justifica por compartir tokenizador (`49 152` entradas, `eos_token_id=0`); las diferencias de arquitectura (capas en bloques, GQA wide-Q, Peri-LN, QK-Norm compartida, RoPE theta 500k) y de proposito (checkpoint reanudable frente a modelo final) son sustanciales. No hay datos de benchmark comparativos en la informacion disponible.

## Limitaciones y advertencias

- Modelo base en preentrenamiento: no esta afinado para instrucciones, dialogo, tool calling ni formato conversacional; su salida esperada es continuacion de texto, con riesgo alto de alucinacion si se usa como asistente.
- No es un modelo final: el repositorio corresponde al tramo 220B-225B con `loop_enabled: false`; usar sus pesos como el estado definitivo del proyecto mezclaria una fase intermedia de decay con el objetivo final.
- Sin informacion de idiomas ni evaluaciones: no hay datos publicados sobre calidad multilingue, sesgos ni comportamiento de seguridad.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta; el valor de RoPE 500k no implica por si solo una longitud efectiva.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no obstante, los terminos del dataset Dolma-3 usados para reconstruir el flujo de entrenamiento son independientes y deben revisarse por separado.
- Dependencia de codigo propio: la reanudacion exacta exige `kafka_looped` y el manifiesto de shards de Dolma-3; el repo no documenta compatibilidad directa con `transformers`, vLLM, llama.cpp u Ollama, por lo que la carga en produccion puede requerir implementar la arquitectura a mano.
- Verificacion obligatoria de integridad: debe comprobarse `sha256sums.json` antes de usar cualquier `full_<tokens>M`, y regenerar exactamente el flujo determinista para evitar desviaciones en la reanudacion.
- Cero traccion publica: 0 descargas y 0 likes en el momento de la consulta; ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/arianraje/kafka-archconv-400m-trunk-220b-cd5b
- Panel de entrenamiento (WandB): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/archconv-400m-trunk-220B-cd5B
- Tokenizador de origen: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
