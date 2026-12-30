# arianraje/kafka-205m-swa-loop-10b

## Resumen

`arianraje/kafka-205m-swa-loop-10b` es un repositorio de checkpoints intermedios y reanudables del modelo `kafka-205m-swa3to1-loop-fork10B`, un transformer en bucle (looped transformer) de arquitectura `ArchConv-400M` entrenado por el usuario arianraje como parte de la familia de experimentos Kafka de preentrenamiento. El modelo aplica un esquema de bucle con ventana deslizante de atencion (`swa3to1`) sobre 24 capas agrupadas en tres tramos de 8 (`8+8+8`), con dimension oculta `d=1024`, atencion GQA de 16 cabezas de consulta y 8 de clave/valor con `head_dim=128`, y FFN SwiGLU de intermedio 3328.

La relevancia de este repositorio no esta en un modelo listo para produccion, sino en su diseno para reproducibilidad distribuida: incluye estado completo reanudable (`full_state.pt` en FP32 con momentos AdamW, paso global, tokens vistos y estados RNG por rango), pesos BF16 portables, el manifiesto determinista de particion de Dolma-3 y registros de BPB por dominio. Esta pensado para reanudar un entrenamiento de 30B tokens desde el checkpoint de 10B (o ramificar desde el) en otro cluster sin perder exactitud numerica.

El conteo de parametros publica 254,857,216 totales (50,331,648 de embedding y 204,525,568 no-embedding) para la ejecucion `fork10B`, mientras que la cabecera describe la arquitectura base `ArchConv-400M` con 396.5M no-emb y 446.8M totales; ambos conjuntos de cifras aparecen en la model card y conviene tenerlos en cuenta al interpretar el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (`ArchConv-400M`, 24 capas en 3 tramos `8+8+8`, bucle con atencion de ventana deslizante `swa3to1`) |
| Parametros totales | 254,857,216 (cifra de la ejecucion `fork10B`); la cabecera de arquitectura declara 446.8M totales / 396.5M no-embed |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; usa RoPE con `θ=500k` y atencion de ventana deslizante |
| Tipos de cuantizacion | FP32 (estado maestro reanudable), BF16 (inferencia/evaluacion); no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | No disponibles (entrenado sobre Dolma-3; el tokenizador base es el de `HuggingFaceTB/SmolLM2-360M`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (BF16) y `.pt` (FP32 maestro con momentos AdamW) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo con pesos compartidos a traves de un bucle (`loop_enabled: true`) sobre 24 capas organizadas en tres bloques de 8, con atencion por grupos de consulta (`16Q/8KV`, `head_dim=128`), SwiGLU con dimension intermedia 3328, Peri-LN, normalizacion QK compartida por cabeza, RoPE con theta 500k y embeddings atados del tokenizador de SmolLM2-360M (vocabulario de 49,152 tokens, `eos_token_id = 0`). El sufijo `swa3to1` indica una configuracion de atencion de ventana deslizante 3 a 1, y `fork10B` senala que la ejecucion arranca el entrenamiento desde los 10B tokens consumidos.

El entrenamiento usa un dataset derivado de Dolma-3 con particion estratificada determinista (`manifest_dolma3_6t.json`), lote global de 1,048,576 tokens, pico de learning rate 0.002 y un total planificado de 30,000,000,000 tokens partiendo de `start_tokens: 10000000000`. Se registra la metrica `s_eff` con valor 2693.08 y un esquema de programacion WSD (warmup-stable-decay), ademas de BPB (bits por byte) por dominio en `metrics.jsonl`. No se documenta en la model card si hubo RLHF, DPO ni ajuste instructivo posterior: el repositorio es exclusivamente de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva en modelo base (sin ajuste instructivo documentado).
- Modelado de lenguaje de proposito general bajo preentrenamiento sobre Dolma-3.
- Reanudacion exacta de entrenamiento distribuido: el estado FP32 incluye pesos maestros, momentos AdamW, paso global, tokens vistos y RNG por rango.
- Ramificacion desde checkpoints (`fork_from_ckpt`) para experimentos de bucle o cirugia GQA tipo `Kafka_Mitosis`.
- Evaluacion con pesos BF16 portables (`model.safetensors` + `config.json`) y trazas de BPB por dominio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Reanudacion exacta de preentrenamiento en otro cluster: cargar `checkpoints/full_<tokens>M/full_state.pt` y verificar `sha256sums.json` para continuar desde el paso global y los tokens vistos sin deriva numerica.
- Reproduccion de la particion de datos: reconstruir el flujo de tokens determinista desde `manifest_dolma3_6t.json` con `python -m kafka_looped.data.prepare_dolma3` para garantizar que dos ejecuciones consumen la misma secuencia.
- Experimentos de ramificacion arquitectonica: usar `fork_from_ckpt` para bifurcar el entrenamiento con cambios de bucle o de atencion GQA a partir de los 10B tokens.
- Investigacion sobre transformers en bucle: evaluar el efecto de repetir bloques `8+8+8` y la atencion de ventana deslizante frente a transformers planos con el mismo presupuesto de tokens.
- Analisis de escalado de datos y programacion WSD: inspeccionar `metrics.jsonl` para comparar BPB por dominio y curva de perdida con `peak_lr=0.002` y lotes de 1,048,576 tokens.
- Punto de partida para fine-tuning posterior: usar los pesos BF16 de `checkpoints/weights_<tokens>M/` como inicializacion de modelos pequenos de menos de 255M parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia registros de entrenamiento y BPB por dominio en `metrics.jsonl`, sin metricas estandar (MMLU, HumanEval, GSM8K ni similares) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia BF16: alrededor de 0.5 GB para pesos (coherente con el tamano del repo, 0.5 GB), mas cache KV adicional segun longitud de secuencia y configuracion de ventana deslizante.
- El estado completo reanudable en FP32 (pesos maestros mas momentos AdamW) ocupa aproximadamente el triple de los pesos BF16 solo para el modelo; el repositorio, que contiene varios checkpoints, ocupa 0.5 GB en total.
- Cabe en cualquier GPU de consumo actual (RTX 3060, 4070, 4090) e incluso en CPU para inferencia con cuantizacion adicional, aunque no se publican pesos GGUF.
- El entrenamiento documentado usa `torchrun --nproc_per_node=4`, es decir, 4 procesos al lanzar el trainer; no se especifica el hardware GPU empleado.
- Opciones de despliegue: inferencia directa con `transformers` a partir de `model.safetensors` y `config.json`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| `arianraje/kafka-205m-swa-loop-10b` | 254.9M (segun metadata de la ejecucion) | No disponible (RoPE θ=500k, atencion SWA) | Looped transformer, 24 capas en 3x8 | Apache 2.0 | Repositorio de checkpoints reanudables de preentrenamiento, sin benchmarks publicados |
| `HuggingFaceTB/SmolLM2-135M` | 135M | 2,048 tokens | Transformer decoder estandar | Apache 2.0 | Base de tamano comparable de la que proviene el tokenizador en parte |
| `HuggingFaceTB/SmolLM2-360M` | 360M | 2,048 tokens | Transformer decoder estandar | Apache 2.0 | Tokenizador base del que este modelo reutiliza el vocabulario |

No se dispone de datos de rendimiento comparativo para establecer una comparacion cuantitativa; los modelos anteriores se listan por proximidad de tamano y relevancia del tokenizador compartido.

## Limitaciones y advertencias

- Modelo exclusivamente de preentrenamiento: no ha pasado por RLHF, DPO ni ajuste instructivo, por lo que la generacion puede ser incoherente y propensa a alucinar en tareas de instrucciones.
- No se documentan idiomas soportados ni evaluaciones multilingues; el uso en castellano no esta verificado.
- El contexto maximo efectivo no se declara; la atencion de ventana deslizante limita el alcance de dependencias largas aunque RoPE use theta 500k.
- Las cifras de parametros son inconsistentes entre la cabecera de arquitectura (446.8M totales) y la metadata de la ejecucion (254.9M totales): conviene verificar `config.json` y `meta.json` antes de asumir capacidades o recursos.
- El repositorio no contiene un modelo de inferencia final unico y limpio; contiene multiples checkpoints, manifiestos y estados de reanudacion, lo que complica su uso directo fuera del pipeline `kafka_looped`.
- La licencia Apache 2.0 permite uso comercial, pero el estado de reanudacion incluye estados RNG y datos de particion especificos del cluster original que pueden no ser portables sin verificacion.
- No se publican evaluaciones de seguridad, sesgos ni tasas de alucinacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arianraje/kafka-205m-swa-loop-10b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Ejecucion de entrenamiento en W&B: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/kafka-205m-swa3to1-loop-fork10B
- Dataset de referencia (Dolma-3): no se proporciona enlace directo en la model card.
