# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv es un modelo derivado de Qwen3-4B-Base desarrollado por el usuario JackHsieh dentro de un experimento de investigación denominado TRIP (prestar). Se trata de la segunda ronda de continued pre-training (CPT) de una cadena de 80 millones de tokens sobre el subconjunto stat.ML de arXiv, en la que cada fragmento de documento se precede de una "nota de pensamiento" (thought) generada por un modelo previo. El objetivo es estudiar si la inserción de cadenas de razonamiento sintéticas antes del texto mejora la modelización del lenguaje sobre dominios científicos especializados.

El modelo no es un asistente conversacional ni un modelo instructivo: es un checkpoint base de 4.022 millones de parámetros, entrenado únicamente con objetivos de modelización del lenguaje, pensado para servir como componente en pipelines de investigación sobre chain-of-thought y continued pre-training. Su relevancia radica en que documenta de forma reproducible (con hiperparámetros completos y run de Weights & Biases) una receta de entrenamiento con pensamientos prefijados y evaluación condicional por sufijo.

La arquitectura subyacente es la de Qwen3-4B-Base, un transformer denso de la familia Qwen3, con licencia Apache 2.0 y pesos en safetensors en precisión fp32. El repositorio ocupa 16,1 GB y acumula 46 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base), atención con flash-attention-2 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; los documentos de entrenamiento se fragmentan en ventanas de 4.096 tokens |
| Tipos de cuantizacion | No disponible (los pesos se exportan en fp32 sin casting) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros. El continued pre-training se realizó sobre el dataset `statML-arxiv-iid-160M-20M`, usando `train[:19456]` (19.456 documentos de 4.096 tokens), con un 25 % de replay desde `dclm-replay.seq-4096.tokens-32B` y reordenación aleatoria del orden principal en cada época. La innovación central es la inserción de una nota de pensamiento antes de cada documento, envuelta en las etiquetas de control `<|note|>` (token 151669) y `<|/note|>` (token 151670), añadidas al tokenizador con inicialización gaussiana diagonal. La nota contiene los 8 tokens previos al fragmento y un texto generado por un modelo "thinker" que describe los siguientes 8 tokens, con un máximo de 1.152 tokens.

El condicionamiento es por sufijo: cada fragmento de 8 tokens no inicial de cada documento de entrenamiento va precedido de su pensamiento correspondiente (stride=1, k=8), y la evaluación se realiza sobre una rejilla de test iid con stride 32 (r_val = 15/512). Los pensamientos provienen de un generador entrenado con RL (1.472 pasos de prestar RL) cuyo rewarder fue el modelo de primera ronda `TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv`. La optimización usó AdamW con lr 7e-6, β 0.9/0.95, ε 1e-8, weight decay 0.01, schedule coseno con 5 % de warmup, grad clip 1.0, batch de 32 documentos y 2 épocas (1.622 pasos), semilla 0. El entrenamiento se ejecutó con FSDP2 full-shard, pesos maestros en fp32, cómputo en bf16 y flash-attention-2 sobre 8×H200, repartido en asignaciones Slurm interrumpidas y reanudadas desde el último checkpoint.

## Capacidades

- Modelización del lenguaje sobre texto científico en LaTeX del dominio stat.ML de arXiv.
- Generación de texto autoregresiva sin ajuste instructivo ni alineación conversacional.
- Razonamiento implícito mediante notas de pensamiento prefijadas (etiquetas think), entrenadas para predecir los siguientes 8 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de producto; el multi-paso se limita al mecanismo de notas internas del entrenamiento.
- Capacidades multilingües: no disponible; el entrenamiento se limita a documentos de arXiv en inglés científico.
- Capacidades especiales: tokenizador extendido con los tokens `<|note|>` y `<|/note|>`; evaluación condicional por sufijo con win rate del 54,3 % frente a la pasada sin pensamiento.

## Casos de uso

- Investigación sobre chain-of-thought en pre-training: sirve como checkpoint de referencia para reproducir la receta TRIP y comparar el efecto de pensamientos prefijados frente a modelos base sin ellos, usando la métrica de NLL por token y el win rate condicional.
- Modelización de literatura científica: puede emplearse para calcular verosimilitudes y detectar anomalías en corpus de stat.ML, gracias a su entrenamiento específico sobre LaTeX de arXiv con ventanas de 4.096 tokens.
- Base para fine-tuning posterior en dominios científicos: al ser un checkpoint base con licencia Apache 2.0, puede partirse de él para ajustes supervisados en tareas de matemáticas o estadística aplicada.
- Generación de notas de pensamiento sintéticas: el modelo puede usarse como generador o evaluador en pipelines que producen anotaciones de razonamiento para otros modelos, replicando el rol del "thinker" en la cadena TRIP.
- Estudio de dinámicas de RL sobre modelos de lenguaje: la cadena de tres modelos (warmstart, thinker, terminal) permite analizar cómo evoluciona la calidad de los pensamientos cuando el rewarder es un modelo entrenado con la misma receta.
- Evaluación de continued pre-training con replay: útil para investigadores que quieran medir el impacto del 25 % de replay de DCLM en la retención de capacidades generales frente a la especialización en stat.ML.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL/token con pensamiento (chunks thoughtful, step 1622) | 1,2138 |
| NLL/token sin pensamiento (misma pasada, chunks thoughtful) | 1,2207 |
| Win rate condicional | 54,3 % |
| NLL híbrida en todos los chunks | 1,2411 |
| Comparación con modelo de primera ronda (step 1600) | 1,2171 vs 1,2201, win rate 52,5 %, híbrida 1,2405 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en bf16: alrededor de 8 GB para pesos, más overhead; viable en GPUs consumer de 16 GB o superiores.
- GPU recomendadas: H200 (usadas en entrenamiento), A100 80 GB, H100 80 GB para despliegues de referencia; RTX 4090 (24 GB) suficiente para inferencia en bf16 o cuantización.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más en bf16; en cuantización de 8 bits cabría en 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para inferencia local; el tokenizador extendido con `<|note|>` y `<|/note|>` requiere verificar que el runtime cargue correctamente los tokens añadidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv | 4.022 M | 4.096 tokens (ventanas de entrenamiento) | Apache 2.0 | Hugging Face | CPT con pensamientos prefijados sobre stat.ML |
| Qwen/Qwen3-4B-Base | 4.022 M | No disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base generalista |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv | 4.022 M | 4.096 tokens (ventanas de entrenamiento) | Apache 2.0 | Hugging Face | Primera ronda de la cadena TRIP |
| JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv | 4.022 M | No disponible | Apache 2.0 | Hugging Face | Generador de pensamientos entrenado con RL |

## Limitaciones y advertencias

- No es un modelo instructivo ni conversacional: no ha pasado por RLHF ni DPO, por lo que no debe usarse directamente como asistente.
- Riesgo de alucinación elevado en generación libre, ya que solo se ha optimizado para modelización del lenguaje sobre stat.ML.
- Dominio muy restringido: el entrenamiento se limita a documentos de arXiv del subconjunto stat.ML y a un 25 % de replay de DCLM; el rendimiento fuera de ese dominio no está caracterizado.
- Idiomas: no hay información sobre capacidades multilingües; el corpus es fundamentalmente inglés científico.
- Los tokens `<|note|>` y `<|/note|>` son específicos de este modelo; usarlos con tokenizadores estándar de Qwen3 producirá resultados incorrectos.
- La evaluación se realizó sobre una rejilla iid con stride 32 y no sobre benchmarks estándar, por lo que las cifras no son comparables con las de otros modelos publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con pesos en fp32 que incrementan los requisitos de almacenamiento y memoria.
- El entrenamiento se repartió en asignaciones Slurm interrumpidas; aunque se reanudó desde checkpoints, no se documentan posibles efectos de las interrupciones en la estabilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/lbc1gn9c
- Modelo de primera ronda (warmstart): https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Generador de pensamientos (thinker): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.80M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
