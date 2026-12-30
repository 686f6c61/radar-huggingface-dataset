# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.160M.statML-arxiv

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-4B-Base.160M.statML-arxiv es un modelo derivado de Qwen3-4B-Base mediante *continued pretraining* sobre articulos LaTeX de arXiv del area stat.ML. Lo desarrolla el usuario JackHsieh y forma parte de una familia de experimentos TRIP/prestar orientados a entrenar modelos con "notas" (pensamientos) antepuestas a cada fragmento de documento. La idea central es que el modelo aprenda a predecir el siguiente bloque de 8 tokens condicionado por una nota generada sobre ese mismo bloque.

El modelo tiene 4.022 millones de parametros, hereda la arquitectura transformer de Qwen3-4B-Base y se ha entrenado sobre una ventana iid de 160 millones de tokens del dataset JackHsieh/statML-arxiv-iid-160M-20M (38.912 documentos de 4.096 tokens cada uno), con un 10 % de replay de DCLM. La innovacion tecnica es el formato de "thought" condicionado: se antepone al documento una nota encapsulada con tokens especiales anadidos (`<|note|>` y `<|/note|>`) que describe los siguientes 8 tokens.

Es relevante como experimento de investigacion sobre *chain-of-thought* como mecanismo de pretraining continuado, no como modelo de proposito general. Se publica bajo licencia Apache 2.0 en safetensors en fp32, con un rendimiento de NLL/token de 1,2027 en el split iid frente a 1,2182 del mismo modelo sin nota.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Base, continued pretraining con thoughts antepuestas) |
| Parametros totales | 4.022.468.096 (~4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (documentos de entrenamiento de 4.096 tokens) |
| Tipos de cuantizacion | no disponible oficialmente; pesos en fp32, compatibles con cuantizacion posterior |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32 master copy) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base y aplica un *continued pretraining* supervisado donde cada fragmento no inicial de 8 tokens de cada documento de entrenamiento va precedido por una nota ("thought") generada por el modelo thinker `JackHsieh/TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv`. La nota se envuelve como `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>` y se antepone al documento, con `max_thought_length` de 2.240 tokens; las notas que superan ese limite se recortan conservando los primeros 2.238 y los ultimos 2 tokens.

El entrenamiento usa 38.912 documentos × 4.096 tokens (la ventana iid completa, `train[:38912]`, sin holdout) mas un 10 % de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B`. La optimizacion es AdamW con lr 1e-5, betas 0,9/0,95, weight decay 0,01, coseno con 5 % de warmup, grad clip 1,0, batch 32 documentos, 2 epochs (2.704 pasos), semilla 0. El *sistema* es FSDP2 full-shard con pesos maestros fp32, computo bf16, flash-attention-2 y 8×H200. Se anadieron dos tokens especiales, `<|note|>` (151669) y `<|/note|>` (151670), inicializados con gaussian-diag e incluidos en el tokenizer del repo. La evaluacion se hace sobre la rejilla iid stride-32 (r_val = 15/512).

## Capacidades

- Prediccion de continuacion de texto tecnico (LaTeX/arXiv, area stat.ML).
- Generacion de "thoughts" condicionadas por fragmentos de 8 tokens, con formato estructurado mediante tokens especiales.
- Modelo base continuado, capacitado para tareas de modelado de lenguaje autorregresivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Pensamiento explicito via etiquetas think: no disponible en la informacion proporcionada (el formato propio usa `<|note|>`).

## Casos de uso

- Investigacion sobre *chain-of-thought* en pretraining continuado: el modelo sirve para reproducir y analizar la hipotesis de si anteponer notas mejora la NLL de prediccion en un dominio acotado (stat.ML LaTeX), comparando NLL con y sin nota (1,2027 vs 1,2182).
- Generacion asistida de articulos LaTeX cientificos: dado un fragmento de documento, el modelo puede condicionar la continuacion sobre notas descriptivas, util para experimentos de autocompletado en dominios matematicos.
- Estudio de recompensas RL con predictoras: al haberse entrenado con notas generadas por un thinker RL, sirve como referencia para disenar recompensas basadas en modelos en un pipeline tipo prestar.
- Investigacion de *continued pretraining* sobre dominios especificos: el dataset de 160M tokens de stat.ML arXiv es una ventana acotada y reproducible para evaluar transferencia de dominio.
- Base para destilacion o ajuste posterior: al ser un modelo base de 4 B, puede servir de punto de partida para experimentos de afinado en tareas de modelado de lenguaje cientifico.
- Analisis de rejillas de evaluacion (stride-32 con r_val = 15/512): útil para reproducir y comparar variantes del pipeline TRIP/test.

## Benchmarks y rendimiento

| Metrica (step 2704, iid stride-32) | Valor |
|---|---|
| NLL/token con nota en chunks con pensamiento | 1,2027 |
| NLL/token propia pasada sin nota en chunks con pensamiento | 1,2182 |
| Win rate del modelo con nota frente al sin nota | 56,8 % |
| NLL/token híbrida sobre todos los chunks | 1,2380 |

Comparacion con el modelo warmstart de la misma saga (step 2686): NLL con nota 1,2096, sin nota 1,2150, win rate 53,2 %, híbrida 1,2351. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB de pesos mas overhead de activaciones; en bf16 unos 8 GB de pesos; en int8 unos 4 GB; en int4 unos 2-2,5 GB. Valores estimados a partir de los 4.022 M de parametros.
- GPU recomendadas: H200 (entrenamiento documentado sobre 8×H200 con FSDP2), A100 80 GB, H100 80 GB.
- En GPU consumer: cabe en RTX 4090 24 GB en bf16 con margen comodo y en fp32 con cierta holgura si se limita el contexto; en GPUs de 8-12 GB es necesario cuantizar a int8/int4.
- Opciones de despliegue: los pesos safetensors son compatibles con transformers; para servir, vLLM, TGI, llama.cpp o Ollama previa conversion y cuantizacion (no documentado en la model card).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1-terminal.predictor (este) | 4 B | no disponible | NLL 1,2027 en chunks con pensamiento, win rate 56,8 % | Apache 2.0 | Hugging Face (repo 16,1 GB) |
| TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv | 4 B | no disponible | NLL 1,2096, win rate 53,2 %, híbrida 1,2351 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base (base original) | 4 B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv | 4 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion entrenado sobre una unica ventana acotada (160M tokens) de stat.ML arXiv; no tiene cobertura fuera de ese dominio.
- Sin split de test independiente: la evaluacion del `train[:38912]` se realiza sobre la rejilla iid stride-32, lo que reduce la garantia de generalizacion.
- Sesgos conocidos: no disponibles explicitamente, pero la distribucion restringida a LaTeX de arXiv implica sesgos hacia ese estilo y vocabulario.
- Riesgo de alucinacion: alto fuera del formato aprendido; el modelo predice tokens condicionado por notas y puede generar texto LaTeX plausible pero incorrecto.
- Idiomas: no confirmados; probablemente orientado a ingles y formulas LaTeX por el dominio de entrenamiento.
- Licencia Apache 2.0 permitida para uso comercial, siempre que se cumplan las condiciones de atribucion y aviso.
- Caveat importante para produccion: es un artefacto de investigacion con 0 descargas y 0 likes, sin pipeline declarado, y los tokens `<|note|>`/`<|/note|>` requieren usar el tokenizer del repo (identificadores 151669 y 151670).
- Pesos en fp32 (16,1 GB de repo), lo que penaliza el despliegue frente a versiones cuantizadas.
- No se documentan resultados de benchmarks estandar ni latencias, por lo que no se recomienda su uso directo en sistemas en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.160M.statML-arxiv
- Modelo warmstart de la saga: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv
- Modelo thinker: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset statML-arxiv: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset replay DCLM: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- WandB run: https://wandb.ai/latent-thoughts/prestar/runs/szfm7qdc
