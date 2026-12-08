# JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen

Este repositorio contiene un ajuste por preentrenamiento continuado (CPT) del modelo Qwen3-8B-Base, desarrollado por el usuario JackHsieh dentro de un proyecto de investigacion denominado TRIP/prestar. El modelo parte de la base Qwen3-8B de Alibaba y se entrena sobre articulos de arXiv del area stat.ML en formato LaTeX, con una particularidad tecnica: antepone a cada fragmento de documento un "pensamiento" (thought) generado por un modelo generador entrenado con RL, delimitado por las etiquetas note. El objetivo es que el modelo aprenda a condicionar su prediccion sobre una nota explicativa de los proximos 8 tokens.

Se trata de la segunda ronda de CPT de la cadena de 8B, donde los pensamientos provienen de un generador RL cuyo rewarder fue el modelo de primera ronda. El modelo tiene 8.190.735.360 parametros totales (8B densos, no MoE) y se distribuye en formato safetensors con pesos maestros en fp32, con un tamano de repositorio de 32,8 GB.

Es relevante como pieza de investigacion sobre condicionamiento por notas y aprendizaje de representaciones de "pensamiento" en el preentrenamiento, mas que como modelo de proposito general listo para produccion. La model card no documenta capacidades de inferencia estandar (generacion, tool calling, etc.), por lo que su uso practico queda acotado al entorno de investigacion para el que fue disenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base); no se detalla configuracion interna en la informacion disponible |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento usa fragmentos de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32 sin casting; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos maestros fp32; repo de 32,8 GB) |

## Arquitectura y entrenamiento

El modelo es un Qwen3-8B-Base denso sometido a preentrenamiento continuado sobre el dataset `JackHsieh/statML-arxiv-iid-160M-20M`, usando `train[:9728]` (9.728 documentos de 4.096 tokens cada uno), con un 25% de replay proveniente de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenacion del orden principal en cada epoca. La innovacion central es el condicionamiento por sufijo: cada fragmento de 8 tokens no inicial de cada documento va precedido de una nota con formato `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota describe los proximos 8 tokens y se limita a 2.112 tokens. Se usa stride 1 con k=8 y se evalua sobre una rejilla de test iid con stride 32 (r_val = 15/512).

Los pensamientos provienen de un generador entrenado con RL (1.664 pasos de prestar RL) cuyo rewarder fue el modelo de primera ronda `TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv`; el generador es `TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv`, con thinking desactivado y prompt `general-paragraph-nothink-prefill` cuya respuesta se prellena con "The text". La optimizacion emplea AdamW con lr 3e-6 (beta 0,9/0,95, epsilon 1e-8, weight decay 0,01), schedule coseno con 5% de warmup hasta 0, grad clip 1,0, batch de 32 documentos, 2 epocas (812 pasos) y semilla 0. El entrenamiento se ejecuto con FSDP2 full-shard, pesos maestros fp32, computo bf16, flash-attention-2 y 8 GPU H200, repartido en multiples asignaciones Slurm interrumpidas con reanudacion desde el ultimo checkpoint. Se anadieron dos tokens especiales: `<|note|>` = 151669 y `<|/note|>` = 151670, con inicializacion gaussiana diagonal e incluidos en el tokenizer del repositorio en ese orden.

## Capacidades

- Modelo base de lenguaje (Qwen3-8B-Base) con preentrenamiento continuado sobre texto cientifico LaTeX de stat.ML.
- Condicionamiento por notas: acepta y utiliza bloques `<|note|>...<|/note|>` con un campo KEY (8 tokens previos) y un campo THOUGHT (nota sobre los proximos 8 tokens).
- Prediccion de siguiente token con contexto de nota; el modelo esta optimizado para el regimen de "suffix conditional" descrito.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documenta modo thinking nativo en este checkpoint (el generador de pensamientos si lo usa, pero este modelo es el predictor).
- Capacidades multilingues: no disponibles.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre condicionamiento por notas en preentrenamiento: permite estudiar si una nota explicativa de los proximos tokens mejora la NLL frente a un pase sin nota, con la metrica ya definida en la model card (1,1743 frente a 1,1786).
- Reproduccion de experimentos de CPT: sirve como punto de partida o de comparacion para replicar la cadena TRIP con el mismo dataset y receta de optimizacion.
- Analisis de representaciones de "pensamiento": al estar entrenado con notas generadas por RL, permite estudiar como el modelo integra informacion auxiliar en la prediccion.
- Generacion de texto cientifico en dominio stat.ML: puede usarse para continuar o completar fragmentos LaTeX de articulos de estadistica y aprendizaje automatico, aunque sin garantias de calidad fuera del dominio de entrenamiento.
- Evaluacion de tecnicas de RL aplicadas a generadores de notas: el modelo es el rewarder/predictor en una cadena de dos rondas, util para estudiar senales de recompensa.
- Base para experimentos de destilacion de notas: se puede emplear como profesor o alumno en esquemas donde las notas se usan como supervision intermedia.
- Estudio de la relacion entre stride y condicionamiento de sufijo: la configuracion stride 1 / k 8 permite analizar el efecto de la densidad de notas en el entrenamiento.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de evaluacion final del autor (paso 812, rejilla de test iid stride 32):

| Metrica | Valor |
|---|---|
| NLL/token con nota (thoughtful) | 1,1743 |
| NLL/token sin nota (thoughtless) en fragmentos con nota | 1,1786 |
| Win rate de la nota | 53,7% |
| NLL hibrida (todos los fragmentos) | 1,1998 |
| Modelo de primera ronda (paso 790): NLL con nota | 1,1777 |
| Modelo de primera ronda (paso 790): NLL sin nota | 1,1781 |
| Modelo de primera ronda (paso 790): win rate | 50,9% |
| Modelo de primera ronda (paso 790): NLL hibrida | 1,1994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 32,8 GB solo para pesos, mas overhead de activaciones y KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100, H200).
- En bf16/fp16: aproximadamente 16,4 GB para pesos; cabe en RTX 4090 (24 GB) con margen limitado para contexto corto.
- En cuantizacion de 8 bits: aproximadamente 8,2 GB; en 4 bits: aproximadamente 4,1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: H200 (usada en entrenamiento), H100, A100 80 GB para fp32; RTX 4090 o A6000 para bf16.
- Opciones de despliegue: al ser un checkpoint de investigacion en safetensors con tokenizer propio, es compatible con transformers; vLLM, TGI o llama.cpp requeririan conversion y validacion del tokenizer con los tokens anadidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (TRIP round-1 predictor 8B) | 8,19B | no disponible (entrenado a 4096) | apache-2.0 | Hugging Face | CPT especializado en stat.ML con notas |
| Qwen/Qwen3-8B-Base | 8B (aprox.) | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base original sin CPT |
| TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv | 8B (aprox.) | no disponible | apache-2.0 | Hugging Face | Primera ronda de la cadena, rewarder del generador RL |
| TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv | 8B (aprox.) | no disponible | apache-2.0 | Hugging Face | Generador de pensamientos entrenado con RL |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, salvo las NLL del predictor de primera ronda frente a este.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion ni como asistente general.
- Dominio muy restringido: entrenado exclusivamente sobre articulos arXiv de stat.ML en LaTeX; el rendimiento fuera de ese dominio no esta caracterizado.
- No se documentan capacidades de tool calling, agentes ni multilingues; asumir su ausencia.
- Riesgo de alucinacion no evaluado; al ser un modelo base, puede generar texto plausible pero incorrecto.
- El tokenizer incluye tokens anadidos (`<|note|>`, `<|/note|>`) que deben respetarse; un uso sin ellos invalida el regimen de condicionamiento.
- Pesos en fp32 sin casting: el repositorio ocupa 32,8 GB y no se ofrecen variantes cuantizadas oficiales.
- La licencia apache-2.0 permite uso comercial, pero la falta de evaluacion de sesgos y de calidad en dominios generales desaconseja su despliegue comercial sin validacion adicional.
- El checkpoint se exporto desde un DCP final; el archivo `checkpoint_meta.json` acompana a los pesos con el paso y el nombre del run, pero no se garantiza compatibilidad con pipelines estandar sin conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv
- Modelo de primera ronda (rewarder): https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Generador de pensamientos (thinker): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv
- Hermano de 4B: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/ccni1oz6
