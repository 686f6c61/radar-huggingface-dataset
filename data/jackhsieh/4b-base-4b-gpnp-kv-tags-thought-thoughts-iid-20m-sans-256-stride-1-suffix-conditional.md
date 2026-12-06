# JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-20M-sans-256.stride-1.suffix-conditional

## Resumen

El modelo `4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-20M-sans-256.stride-1.suffix-conditional` es un checkpoint experimental publicado por el usuario JackHsieh, consistente en un continued-pretraining de Qwen/Qwen3-4B-Base sobre texto LaTeX de arXiv del area stat.ML. No es un modelo instructivo ni un asistente conversacional: es una pieza de investigacion sobre "thoughts" prepensados, es decir, notas generadas por el propio Qwen3-4B que se anteponen a cada fragmento de documento durante el entrenamiento.

La innovacion central es el formato de nota `<|note|>...<|/note|>` con un campo KEY (los 8 tokens previos al fragmento) y un campo THOUGHT (una nota de hasta 576 tokens que describe los siguientes 8 tokens), generada por el modelo base con el modo thinking desactivado. El entrenamiento aplica estas notas a cada chunk de 8 tokens (stride 1) salvo el primero de cada documento, y reserva los ultimos 256 documentos del conjunto para evaluacion o RL.

Con 4.022.468.096 parametros y licencia Apache 2.0, el modelo esta pensado para investigacion en decodificacion condicionada por sufijo y en el uso de pensamientos latentes como contexto auxiliar. Su relevancia es metodologica, no de producto: demuestra que un prefijo de pensamiento puede reducir marginalmente la NLL en los chunks anotados (1.2247 frente a 1.2253), aunque la mejora es muy pequena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con tokens especiales `<|note|>` y `<|/note|>` |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Base soporta contextos largos, pero no se especifica el valor efectivo de este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos fp32 sin casting) |
| Idiomas soportados | no disponible (los datos de entrenamiento son LaTeX de arXiv en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32 exportada sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only denso de 4.000 millones de parametros, y aplica continued-pretraining sobre el dataset `JackHsieh/statML-arxiv-iid-160M-20M`, restringido a `train[:4608]` (4.608 documentos de 4.096 tokens cada uno). Cada documento se trocea en chunks de 8 tokens con stride 1; todos los chunks salvo el primero reciben una nota prepensada con el formato `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`. Las notas se generan con el propio Qwen3-4B en modo thinking off, usando el prompt `general-paragraph-nothink-prefill` con la respuesta prefijada por "The text", y se limitan a 512 tokens (576 en el formato final).

El entrenamiento usa AdamW con learning rate 3e-06, betas 0.9/0.95, epsilon 1e-08, weight decay 0.01, schedule coseno con 5% de warmup, grad clip 1.0, batch de 32 documentos, 2 epocas (320 pasos), semilla 0 y 10% de replay desde `JackHsieh/dclm-replay.seq-4096.tokens-32B`. Se ejecuto con FSDP2 full-shard, pesos maestros en fp32, computo en bf16, flash-attention-2 y 8 GPU H100. Los tokens especiales `<|note|>` (id 151669) y `<|/note|>` (id 151670) se inicializan con gaussian-diag y se incluyen en el tokenizer del repo.

## Capacidades

- Modelado de lenguaje causal sobre texto cientifico LaTeX del area stat.ML.
- Condicionamiento por sufijo: el modelo aprende a usar la nota prepensada como contexto para predecir los siguientes 8 tokens.
- Generacion de notas de pensamiento con el formato KEY/THOUGHT mediante los tokens `<|note|>` y `<|/note|>`.
- Capacidad de evaluacion en rejilla de test iid con stride 32 (r_val = 15/512).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (entrenamiento exclusivamente en ingles academico).
- Capacidades especiales: modo "thoughtful" frente a "thoughtless" en la misma pasada, util para experimentos de ablacion.

## Casos de uso

- Investigacion en pensamientos latentes: permite estudiar si un prefijo de nota generada por el propio modelo reduce la perplejidad en los chunks anotados, con una rejilla de evaluacion iid ya definida (stride 32).
- Experimentos de RL sobre los documentos reservados: `train[4608:4864]` queda fuera del entrenamiento y puede usarse como conjunto de evaluacion o de refuerzo contra este mismo checkpoint.
- Ablacion de formato de nota: comparar el rendimiento con y sin el campo KEY, o con distintos limites de longitud de la nota, reutilizando el pipeline de `prestar/cpt/tools/convert_cpt_checkpoint.py`.
- Estudio de continued-pretraining sobre dominios cientificos: sirve como linea base para medir cuanto aporta el preentrenamiento adicional sobre stat.ML arXiv frente al Qwen3-4B-Base original.
- Generacion de texto LaTeX en el dominio stat.ML: el modelo ha visto 4.608 documentos de 4.096 tokens de ese corpus y puede reproducir estilo y estructura de articulos, aunque sin garantias de correccion.
- Reproduccion de experimentos: el checkpoint incluye `checkpoint_meta.json` con el paso y el nombre del run de wandb, lo que facilita replicar el entrenamiento con los mismos hiperparametros.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son de la evaluacion final (paso 320) sobre la rejilla de test iid con stride 32:

| Metrica | Valor |
|---|---|
| NLL/token con pensamiento (thoughtful) | 1.2247 |
| NLL/token sin pensamiento (thoughtless, mismos chunks) | 1.2253 |
| Win rate frente a la pasada sin pensamiento | 50,8% |
| NLL hibrida en todos los chunks | 1.2464 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas activaciones y cache KV; en bf16, unos 8 GB para pesos.
- GPU recomendadas: el entrenamiento se realizo con 8x H100; para inferencia, una A100 de 40 GB o 80 GB es suficiente en fp32, y una RTX 4090 de 24 GB puede alojar los pesos en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 en bf16, siempre que se gestione la cache KV para contextos largos.
- Opciones de despliegue: vLLM, TGI y llama.cpp son compatibles con la arquitectura Qwen3, aunque los tokens especiales `<|note|>` y `<|/note|>` requieren que el tokenizer del repo se cargue explicitamente; Ollama no esta verificado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 4.022 M | no disponible | continued-pretraining stat.ML arXiv con notas prepensadas | apache-2.0 | Hugging Face (73 descargas) |
| Qwen/Qwen3-4B-Base | 4.000 M aprox. | no disponible | preentrenamiento general multilingue | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M aprox. | no disponible | post-entrenamiento instructivo | apache-2.0 | Hugging Face |

La comparacion con otros modelos de la misma categoria (por ejemplo, Llama-3.2-3B o Gemma-2-2B) no esta disponible en la informacion proporcionada, y las diferencias de dominio hacen que la comparacion directa con Qwen3-4B-Base sea la unica relevante.

## Limitaciones y advertencias

- Modelo de investigacion: no ha pasado por RLHF ni DPO, por lo que no es adecuado como asistente conversacional ni para instrucciones generales.
- Sesgos conocidos: los derivados del corpus arXiv stat.ML, con sesgo hacia el ingles academico y hacia practicas de escritura LaTeX de esa comunidad.
- Riesgo de alucinacion: alto en generacion libre, ya que solo ha visto 4.608 documentos de un dominio muy concreto.
- Limitaciones de contexto e idioma: el entrenamiento se limita a documentos de 4.096 tokens y a texto en ingles; no hay datos sobre el comportamiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene sus propios terminos que deben respetarse.
- Caveat para produccion: los tokens `<|note|>` y `<|/note|>` son especificos de este repo y no estan en el tokenizer estandar de Qwen3; cargar el modelo con un tokenizer distinto produce resultados incorrectos.
- La mejora medida frente a la pasada sin pensamiento es marginal (50,8% de win rate), por lo que no debe interpretarse como una ventaja robusta sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-20M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/o5qlr9aa
