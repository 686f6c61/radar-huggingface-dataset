# arianraje/kafka-archconv-400m-loop-scratch-120b

## Resumen

`arianraje/kafka-archconv-400m-loop-scratch-120b` es un conjunto de checkpoints de preentrenamiento reanudables y ramificables para el modelo `ArchConv-400M`, un transformer con bucles ("looped transformer") de 24 capas organizadas en tres bloques de 8 (`8+8+8`) y dimension oculta `d=1024`. Lo publica el usuario `arianraje` bajo licencia Apache 2.0 y corresponde a la ejecucion `loop-scratch-0B-to-120B`, que entrena desde cero hasta 120.000 millones de tokens sobre un reparto estratificado y determinista de Dolma-3 con un planificador de tasa de aprendizaje WSD.

El modelo tiene 396,5 millones de parametros no de embedding y 446,8 millones totales, con un vocabulario de 49.152 tokens tomado de `HuggingFaceTB/SmolLM2-360M`. La relevancia de esta publicacion no es tanto el modelo final como la infraestructura de entrenamiento: el repositorio incluye estado completo reanudable (pesos maestros en FP32, momentos de AdamW, paso global, tokens vistos y estados RNG por rango), manifiestos de datos para reconstruir el flujo de tokens y utilidades para bifurcar el entrenamiento o aplicar cirugia GQA.

El repositorio ocupa 7,1 GB y no registra descargas ni likes en el momento de la consulta. No se ha publicado informacion sobre benchmarks, idiomas soportados ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (ArchConv-400M), 24 capas en 3 bloques de 8, Wide-Q GQA 16Q/8KV con `head_dim=128`, SwiGLU `3328`, Peri-LN, QK-Norm compartida por cabeza, RoPE con `theta=500000` |
| Parametros totales | 446.798.848 (446,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 y FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y `full_state.pt` (FP32) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con repeticion de bloques (looped transformer) de 24 capas, estructuradas como tres bloques de 8 capas que se ejecutan en bucle. Usa atencion agrupada de consulta amplia (Wide-Q GQA) con 16 cabezas de consulta y 8 de clave/valor, `head_dim=128`, normalizacion Peri-LN, QK-Norm compartida por cabeza y RoPE con `theta=500000`. La capa MLP emplea SwiGLU con dimension intermedia de 3328. El vocabulario, de 49.152 tokens y con `eos_token_id=0`, esta tomado del tokenizador de `HuggingFaceTB/SmolLM2-360M`.

El entrenamiento parte de cero (`start_tokens=0`) y llega a 120.000 millones de tokens con un tamano de lote global de 1.048.576 tokens por paso y un pico de tasa de aprendizaje de 0,002, con planificador WSD. Los datos provienen de un reparto estratificado y determinista de Dolma-3 definido en `manifest_dolma3_6t.json`, reconstruible mediante `kafka_looped.data.prepare_dolma3`. El repositorio publica checkpoints intermedios en BF16 (`weights_<tokens>M/`) y estado completo reanudable (`full_<tokens>M/`), junto con `metrics.jsonl` con BPB por paso y por dominio de validacion.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y modelado de lenguaje general, sin ajuste de instrucciones publicado.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales: no se declaran vision, audio ni modo de pensamiento.
- Reanudacion determinista del entrenamiento y bifurcacion de checkpoints (capacidad de infraestructura, no de inferencia).

## Casos de uso

- Investigacion sobre transformers con bucles: el checkpoint permite estudiar como la repeticion de bloques afecta al rendimiento frente a profundidades equivalentes sin bucle, usando los checkpoints intermedios publicados.
- Reproduccion de preentrenamiento a escala media: el manifiesto determinista de Dolma-3 y los estados completos permiten reproducir exactamente el flujo de tokens y reanudar en otro cluster.
- Bifurcacion de experimentos: `fork_from_ckpt` permite ramificar desde un checkpoint intermedio para probar variantes de arquitectura o de datos sin reiniciar el entrenamiento.
- Cirugia GQA (`Kafka_Mitosis`): el repositorio esta preparado para modificar la configuracion de cabezas de consulta/clave y estudiar el efecto en el modelo.
- Modelo base para ajuste fino posterior: al ser un modelo de 446,8 M de parametros en BF16, cabe en GPUs de consumo y sirve como punto de partida para tareas de dominio especifico.
- Evaluacion de planes de tasa de aprendizaje WSD: los registros `metrics.jsonl` con BPB por dominio permiten analizar el comportamiento del planificador durante el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,9 GB en BF16 (446,8 M de parametros), aproximadamente 1,8 GB en FP32; no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en BF16; para reanudar el entrenamiento completo se necesita el estado FP32 con momentos de AdamW, lo que eleva el requisito muy por encima (el repositorio completo ocupa 7,1 GB).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores para inferencia.
- Opciones de despliegue: no se documentan; al publicar `model.safetensors` y `config.json` en formato Hugging Face, es compatible en principio con bibliotecas estandar de transformers, aunque no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `arianraje/kafka-archconv-400m-loop-scratch-120b` | 446,8 M totales (396,5 M no embedding) | no disponible | Apache 2.0 | Looped transformer, checkpoints reanudables |
| `HuggingFaceTB/SmolLM2-360M` | 360 M | 8192 tokens (segun documentacion publica del modelo) | Apache 2.0 | Transformer estandar; comparte tokenizador |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360 M | 8192 tokens (segun documentacion publica del modelo) | Apache 2.0 | Variante ajustada para instrucciones |

La comparativa con SmolLM2-360M es la mas directa por tamano y por compartir vocabulario; no se dispone de datos de rendimiento del modelo de `arianraje` para comparar metricas.

## Limitaciones y advertencias

- Es un modelo base de preentrenamiento sin ajuste de instrucciones ni de preferencias; no se espera que siga instrucciones de forma fiable.
- No se han publicado benchmarks, por lo que no hay evidencia publica de su calidad frente a alternativas.
- No se declaran idiomas soportados; el comportamiento multilingue es desconocido.
- La longitud de contexto no esta documentada.
- El modelo depende de una implementacion especifica (`kafka_looped`) para reanudar o bifurcar el entrenamiento; la inferencia con bibliotecas estandar no esta verificada.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no incluye garantias ni evaluaciones de seguridad.
- El repositorio no registra descargas ni likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/arianraje/kafka-archconv-400m-loop-scratch-120b
- WandB del entrenamiento: https://forge.coreweave.com/wandb/araje/Kafka_Pretraining/runs/loop-scratch-0B-to-120B
- Tokenizador de referencia: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
