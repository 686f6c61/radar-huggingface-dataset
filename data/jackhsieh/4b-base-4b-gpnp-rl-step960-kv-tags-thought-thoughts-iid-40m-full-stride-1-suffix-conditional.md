# JackHsieh/4B-base.4B-gpnp-rl-step960-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen

Este repositorio contiene un checkpoint de investigación derivado de Qwen3-4B-Base, desarrollado por el usuario JackHsieh en el contexto del proyecto TRIP (prestar). No es un modelo conversacional al uso: es el resultado de un experimento de continued pretraining sobre Qwen3-4B-Base en el que se antepone a cada fragmento de documento un "pensamiento" (thought) generado previamente, con el objetivo de estudiar si el modelo aprende a condicionar la predicción del siguiente token a una nota contextual prepended.

El modelo parte de Qwen3-4B-Base (4.022.468.096 parámetros según los safetensors) y se entrena sobre el dataset JackHsieh/statML-arxiv-iid-160M-20M, compuesto por documentos LaTeX de arXiv de la categoría stat.ML. Los pesos se exportan en fp32 sin casting y el repositorio ocupa 16,1 GB. La licencia es Apache 2.0.

Su relevancia es fundamentalmente metodológica: forma parte de una familia de checkpoints (terminal y no terminal) que documentan paso a paso un pipeline de RL y continued pretraining con thoughts inyectados, con evaluación en una rejilla de test iid stride-32. No está pensado como modelo de producción ni como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (longitud de entrenamiento; contexto nativo de Qwen3-4B no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (entrenado sobre LaTeX de arXiv stat.ML, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32, exportada sin casting) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base (transformer decoder-only denso). El cambio respecto al base no es arquitectónico sino de entrenamiento: cada documento se divide en fragmentos de 8 tokens (stride 1, r_train = 511/512) y a cada fragmento no inicial se le antepone un bloque con formato `<|note|>\nKEY:{los 8 tokens anteriores}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota proviene de un modelo "pensador" (JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.statML-arxiv) obtenido tras 960 pasos de RL sobre Qwen3-4B con el modelo stock como recompensador. Se añadieron dos tokens especiales: `<|note|>` (151669) y `<|/note|>` (151670), con inicialización gaussiana diagonal.

El entrenamiento usa el dataset statML-arxiv-iid-160M-20M (`train[:9728]`, 9728 documentos de 4096 tokens cada uno, sin held-out), con un 10 % de replay de dclm-replay.seq-4096.tokens-32B y reordenación aleatoria por época. La optimización emplea AdamW con lr 3e-6, schedule coseno con 5 % de warmup, grad clip 1.0, batch de 32 documentos, 2 épocas (676 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros fp32 y cómputo bf16, flash-attention-2, sobre 4 × GH200 en tres trabajos Slurm de 48 h con reanudación en los pasos 229 y 453. La innovación técnica principal es el condicionamiento por sufijo: todos los fragmentos no iniciales llevan thought, y la evaluación se hace sobre una rejilla iid stride-32 (r_val = 15/512) midiendo NLL por token con y sin thought.

## Capacidades

- Modelado de lenguaje causal sobre texto científico en LaTeX (stat.ML de arXiv).
- Predicción condicionada a notas de contexto inyectadas mediante los tokens especiales `<|note|>` y `<|/note|>`.
- Capacidad de "pensamiento" prepended: el modelo fue entrenado para aprovechar una nota sobre los próximos 8 tokens y reducir la NLL en el fragmento siguiente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso en formato conversacional.
- Capacidades multilingües no documentadas; el corpus de entrenamiento es esencialmente en inglés técnico.
- No se documenta modo thinking nativo, visión ni audio; las etiquetas think no forman parte del formato de este checkpoint.

## Casos de uso

- Investigación sobre continued pretraining con contexto inyectado: sirve como referencia reproducible para estudiar cómo un thought prepended afecta a la NLL en una rejilla iid, comparando el paso con thought (1.2196) frente al paso sin thought (1.2240).
- Estudio de esquemas de condicionamiento por sufijo: útil para analizar si el modelo explota la información de los 8 tokens anteriores (KEY) para predecir el fragmento actual, con stride 1 y k = 8.
- Reproducción de experimentos de RL y cadenas de pensamiento: el checkpoint documenta el pipeline completo (thinker, thoughts, terminal/no terminal) y permite repetir la evaluación en la rejilla stride-32.
- Base para fine-tuning posterior en dominios científicos: al ser una continuación de Qwen3-4B-Base sobre LaTeX de stat.ML, puede servir de inicialización para tareas de modelado de lenguaje en matemáticas y estadística.
- Análisis de eficiencia de tokens especiales: permite medir el impacto de añadir `<|note|>` y `<|/note|>` con inicialización gaussiana diagonal sobre el vocabulario y la pérdida.
- Docencia y divulgación: ejemplo concreto y documentado de un experimento de investigación con hiperparámetros, sistema y resultados de evaluación explícitos, útil para explicar pipelines de continued pretraining.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son de NLL en la rejilla de test iid stride-32 (paso 676):

| Metrica | Resultado |
|---|---|
| NLL/token con thought (fragmentos thoughtful) | 1.2196 |
| NLL/token sin thought (mismo modelo, fragmentos thoughtful) | 1.2240 |
| Win rate (thought vs. sin thought) | 53.8 % |
| NLL híbrida todos los fragmentos | 1.2447 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos (4.022 M parámetros × 4 bytes), más overhead de activaciones y KV cache; en bf16 bajaría a unos 8 GB de pesos.
- GPU recomendadas: el entrenamiento se realizó en 4 × GH200; para inferencia, una A100 40/80 GB o H100 son adecuadas, y una RTX 4090 (24 GB) podría alojar los pesos en bf16 con margen limitado.
- Cabe en GPU de consumo en bf16 (RTX 4090, RTX 3090 de 24 GB), aunque no se documentan cuantizaciones oficiales para reducir aún más el footprint.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un checkpoint de investigación en safetensors fp32, requeriría conversión y validación previas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (TRIP terminal predictor) | 4.022 M | 4096 (entrenamiento) | Continued pretraining con thoughts prepended sobre stat.ML | Apache 2.0 | Hugging Face |
| JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv | 4.022 M (presumible) | 4096 (entrenamiento) | Igual pero sin los últimos 256 documentos (658 pasos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4.022 M (presumible) | Contexto nativo de Qwen3 (no confirmado aquí) | Modelo base generalista | Apache 2.0 | Hugging Face |

No se dispone de comparativas de rendimiento frente a modelos generalistas en benchmarks estándar; la comparación solo es posible en términos de NLL dentro de la propia familia de checkpoints.

## Limitaciones y advertencias

- No es un modelo conversacional ni un asistente: no se ha ajustado con instrucciones ni con RLHF/DPO orientado a diálogo.
- Riesgo alto de alucinación fuera del dominio stat.ML en LaTeX; el entrenamiento se limita a 9728 documentos de arXiv.
- El formato de entrada requiere los tokens especiales `<|note|>` y `<|/note|>` y una estructura concreta; usarlo fuera de ese esquema puede degradar la perplejidad.
- Sesgos conocidos: no documentados, pero el corpus (arXiv stat.ML) sesga hacia inglés técnico, estilo LaTeX y terminología estadística.
- Limitaciones de idioma: no se declaran idiomas soportados; el entrenamiento es esencialmente monolingüe en inglés científico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint es un artefacto de investigación sin garantías de calidad para producción.
- Los pesos se exportan en fp32 sin casting, lo que duplica el footprint frente a bf16 y complica el despliegue en GPUs de consumo.
- No hay validación held-out en el entrenamiento (se usa `train[:9728]` completo); las métricas reportadas son de una rejilla de test iid stride-32, no de un conjunto independiente.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-rl-step960-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional
- Modelo no terminal relacionado: https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo pensador (thinker): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.statML-arxiv
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/vit63y1w
