# arianraje/kafka-archconv-400m-loop-30b

## Resumen

`arianraje/kafka-archconv-400m-loop-30b` es un checkpoint de preentrenamiento de un transformer con pesos compartidos entre bloques (looped transformer) denominado ArchConv-400M, publicado por el usuario arianraje. No se trata de un modelo final alineado para instrucciones, sino de un estado de entrenamiento reanudable y ramificable: el repositorio contiene checkpoints completos (pesos maestros FP32, momentos de AdamW, RNG por rango) y checkpoints intermedios en BF16 para evaluación, junto con la configuración y el manifiesto del dataset.

El modelo tiene 446,8 millones de parámetros totales (396,5 millones no de embedding) y una arquitectura de 24 capas organizadas como tres tramos de 8 capas que se aplican en bucle, con dimensión oculta `d=1024`, atención GQA Wide-Q (16 cabezas de consulta, 8 de clave/valor, `head_dim=128`), SwiGLU con dimensión intermedia 3328, Peri-LN y QK-Norm compartida por cabeza, RoPE con `θ=500k` y vocabulario de 49.152 tokens tomado de SmolLM2-360M. El checkpoint corresponde a la ejecución `loop-fork30B-to-50B-ramp5B`, que parte de 30.000 millones de tokens vistos y llega a 50.000 millones, con un planificador de tasa de aprendizaje WSD y un pico de LR de 0,002.

Su relevancia es metodológica más que de producto: documenta de forma reproducible un flujo de reanudación exacta entre clústeres y de ramificación de experimentos (bifurcación del bucle o cirugía de GQA tipo Kafka_Mitosis) sobre un dataset estratificado determinista (Dolma-3). Es útil para investigadores que quieran reproducir curvas de escalado, estudiar transformers con capas repetidas o continuar el preentrenamiento desde un estado intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de capas (looped transformer), 24 capas en 3 tramos de 8 (`8+8+8`), `d=1024`, GQA Wide-Q 16Q/8KV con `head_dim=128`, SwiGLU `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE `θ=500k` |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | No aplica (no es MoE); 396.467.200 parámetros no de embedding |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos BF16 y estado FP32) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (BF16) y `full_state.pt` (FP32, estado completo de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura ArchConv-400M es un transformer denso con pesos compartidos entre bloques: 24 capas lógicas agrupadas en tres tramos de 8 que se ejecutan en bucle, lo que reduce el número de parámetros únicos frente a un transformer de 24 capas independientes. Usa atención con consultas agrupadas de configuración amplia (16 cabezas de consulta y 8 de clave/valor con `head_dim=128`), normalización Peri-LN, QK-Norm compartida por cabeza, activación SwiGLU con dimensión intermedia 3328 y RoPE con base `θ=500k`. El embedding y la cabeza de salida están atados (tied) y reutilizan el vocabulario de 49.152 tokens de `HuggingFaceTB/SmolLM2-360M`, con `eos_token_id = 0`.

El entrenamiento se realizó sobre Dolma-3 con un manifiesto de partición estratificada determinista (`manifest_dolma3_6t.json`) y un tamaño de lote global de 1.048.576 tokens. La ejecución `loop-fork30B-to-50B-ramp5B` arranca en 30.000 millones de tokens vistos y continúa hasta 50.000 millones, con planificador WSD y pico de LR de 0,002; el metadato `s_eff` es 2693,08. No se documenta en la información disponible si hubo fases de RLHF, DPO u otra alineación posterior: el repositorio contiene únicamente estados de preentrenamiento. Se registran métricas por paso y validación por dominio en BPB (`metrics.jsonl`).

## Capacidades

- Generación de texto autoregresiva en modo preentrenamiento (modelo base, sin ajuste de instrucciones documentado).
- Modelado de lenguaje y evaluación mediante perplejidad/BPB por dominio.
- Reanudación exacta de entrenamiento: el estado completo incluye pesos maestros FP32, momentos de AdamW, paso global, tokens vistos y estados RNG por rango.
- Ramificación de experimentos: el checkpoint está pensado para bifurcar el bucle (`fork_from_ckpt`) o aplicar cirugía de GQA (`Kafka_Mitosis`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de curvas de escalado en investigación: el repositorio permite reconstruir el flujo de tokens determinista con `python -m kafka_looped.data.prepare_dolma3` y reanudar desde 30.000 millones de tokens, lo que facilita comparar trayectorias de pérdida con otras configuraciones.
- Estudio de transformers con capas repetidas: al compartir pesos entre los tres tramos de 8 capas, sirve para analizar el efecto de la profundidad efectiva frente al número de parámetros únicos con un presupuesto de 446,8 millones de parámetros.
- Reanudación entre clústeres: los checkpoints `full_<tokens>M` incluyen `sha256sums.json` y estados RNG por rango, lo que permite migrar una ejecución de un clúster a otro sin desviaciones en el flujo de datos.
- Ramificación de experimentos de atención: la cirugía de GQA permite derivar variantes de la configuración 16Q/8KV sin reiniciar el preentrenamiento desde cero.
- Evaluación comparativa de tokenizadores y vocabularios: al reutilizar el tokenizador de SmolLM2-360M (49.152 tokens), el modelo sirve como referencia para medir el impacto del vocabulario en BPB por dominio.
- Base para ajuste posterior: los pesos BF16 en `model.safetensors` con `config.json` son portables y pueden cargarse en frameworks estándar para fine-tuning supervisado o experimentos de destilación, siempre que se acepte que no hay alineación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `metrics.jsonl` con pérdida de entrenamiento y BPB de validación por dominio, pero no se han proporcionado los valores concretos ni comparaciones con MMLU, HumanEval, GSM8K u otras pruebas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: con 446,8 millones de parámetros, en BF16 los pesos ocupan aproximadamente 0,9 GB; en FP32, unos 1,8 GB. Sumando caché KV y activaciones, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en BF16; para reanudar entrenamiento completo (estado FP32, momentos de AdamW y estados RNG) se necesita más memoria, y la configuración de referencia usa `torchrun --nproc_per_node=4`, es decir, cuatro GPUs por réplica.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores para inferencia; el entrenamiento completo requiere varias GPU o GPUs de mayor memoria.
- Opciones de despliegue: el repositorio publica `model.safetensors` y `config.json` compatibles con cargadores de Hugging Face; el entrenamiento y la reanudación usan el paquete `kafka_looped` con `torchrun`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-30b` | 446,8 M (396,5 M no embedding) | No disponible | Apache 2.0 | Transformer con bucle de capas, checkpoint de preentrenamiento reanudable |
| SmolLM2-360M | 360 M | 8.192 tokens | Apache 2.0 | Transformer estándar, modelo base e instruct; comparte tokenizador con este checkpoint |
| Qwen2.5-0.5B | 494 M | 32.768 tokens | Apache 2.0 | Transformer estándar con versión instruct y soporte de tool calling |
| Pythia-410M | 410 M | 2.048 tokens | Apache 2.0 | Transformer estándar de EleutherAI, ampliamente usado en estudios de escalado |

La comparación se limita a parámetros, contexto y licencia: no hay datos de benchmarks de este checkpoint que permitan contrastar rendimiento con las alternativas.

## Limitaciones y advertencias

- Es un checkpoint de preentrenamiento sin alineación documentada: no debe esperarse comportamiento de asistente, seguimiento de instrucciones ni formato conversacional.
- No se declaran idiomas soportados; el dataset Dolma-3 es mayoritariamente inglés, por lo que el rendimiento en castellano es incierto.
- La longitud de contexto no está especificada en la información disponible, aunque el uso de RoPE con `θ=500k` sugiere entrenamiento con ventanas largas; no hay valores confirmados.
- No hay resultados de benchmarks publicados, por lo que no es posible validar su calidad frente a modelos de tamaño similar.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: es un artefacto de investigación sin validación comunitaria.
- El estado de entrenamiento completo (`full_state.pt`) está acoplado al código `kafka_looped` y a la reconstrucción determinista del flujo de tokens; reanudar sin el manifiesto correcto produciría divergencias.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo base sin filtros de seguridad, cualquier despliegue en producción requeriría evaluación y moderación adicionales.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; son esperables los sesgos heredados del corpus Dolma-3.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-30b
- Tokenizador base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Panel de entrenamiento (W&B, CoreWeave): https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/loop-fork30B-to-50B-ramp5B
- Dataset Dolma-3: no se proporciona enlace en la información disponible
- Paper o blog del modelo: no disponible
