# JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv

## Resumen

TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv es un modelo derivado de Qwen3-4B-Base desarrollado por el usuario JackHsieh en el marco del proyecto TRIP/PRESTAR. Se trata de un ajuste por continuacion de preentrenamiento (continued pretraining) sobre el corpus stat.ML de arXiv en formato LaTeX, en el que cada fragmento de documento se precede de una "nota de pensamiento" generada previamente por el propio Qwen3-4B. El objetivo es que el modelo aprenda a condicionar la generacion sobre esas notas, es decir, que interiorice una forma de razonamiento previo al texto que predice.

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Base, con 4.022.468.096 parametros totales, y se distribuye en safetensors con pesos en fp32 exportados directamente desde el checkpoint maestro del entrenamiento. El entrenamiento se realizo sobre una ventana iid de 160M tokens de stat.ML arXiv, excluyendo los ultimos 256 documentos para dejar un conjunto de validacion reservado, lo que lo convierte en una pieza pensada para experimentacion con RL y evaluacion de razonamiento condicionado.

Es relevante ahora porque ejemplifica una linea de investigacion activa: el uso de cadenas de pensamiento generadas por el propio modelo como senal de entrenamiento en preentrenamiento continuado, en lugar de limitarse a RLHF o SFT posteriores. La licencia Apache 2.0 y su tamano de 4B lo hacen accesible para laboratorios con recursos limitados que quieran reproducir o extender este tipo de experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es stat.ML arXiv, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, exportados sin casting desde el checkpoint maestro) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4B parametros, y se somete a preentrenamiento continuado con un esquema de "pensamiento antepuesto": cada fragmento de documento va precedido de un bloque `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota es una descripcion de los siguientes 8 tokens generada por el Qwen3-4B original con el modo thinking desactivado y un prompt de tipo general-paragraph-nothink-prefill. Se usan dos notas por fragmento y epoca, con longitud maxima de pensamiento de 576 tokens. La condicion de sufijo es estricta: cada chunk de 8 tokens no inicial de cada documento lleva su nota (stride 1, k=8), y la evaluacion se hace sobre una rejilla de test iid con stride 32.

Los datos son 38.656 documentos del dataset `JackHsieh/statML-arxiv-iid-160M-20M`, cada uno de 4.096 tokens, con un 10% de replay desde `JackHsieh/dclm-replay.seq-4096.tokens-32B` y rebarajado del orden principal en cada epoca. La optimizacion emplea AdamW con lr 1e-5, betas 0.9/0.95, epsilon 1e-8, weight decay 0.01, schedule coseno con 5% de warmup hasta cero, grad clip 1.0, batch de 32 documentos y 2 epocas (2.686 pasos) con semilla 0. El sistema de entrenamiento fue FSDP2 con full-shard, pesos maestros en fp32 y computo en bf16, flash-attention-2 y 8 GPU H100. Se anadieron dos tokens especiales: `<|note|>` (id 151669) y `<|/note|>` (id 151670), con inicializacion gaussiana diagonal, incluidos en el tokenizer del repositorio en ese orden.

## Capacidades

- Generacion de texto condicionada por notas de pensamiento antepuestas, segun el formato `<|note|>...<|/note|>`.
- Modelado de lenguaje sobre texto cientifico en LaTeX del area stat.ML de arXiv.
- Razonamiento de corto alcance: las notas describen los siguientes 8 tokens, no razonamientos largos.
- Soporte de los tokens especiales `<|note|>` y `<|/note|>` para delimitar el contexto de pensamiento.
- Capacidades heredadas de Qwen3-4B-Base (generacion, codigo, matematicas) no verificadas tras el continued pretraining; no disponible en la informacion.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el corpus es fundamentalmente en ingles.
- Modo thinking nativo: no disponible; el modelo base se uso con thinking desactivado para generar las notas.

## Casos de uso

- Investigacion en cadenas de pensamiento como senal de preentrenamiento: el modelo sirve como banco de pruebas para estudiar si las notas antepuestas mejoran la prediccion de tokens en dominios cientificos, comparando con Qwen3-4B-Base sin ajuste.
- Entrenamiento por refuerzo sobre el conjunto reservado: los 256 documentos retenidos (`train[38656:38912]`) permiten hacer RL contra este modelo sin contaminacion, tal y como indica la model card.
- Generacion asistida de LaTeX cientifico: el ajuste sobre stat.ML arXiv permite completar fragmentos de articulos con estructura y vocabulario propios del area, siempre que se respete el formato de notas.
- Reproduccion de experimentos de continued pretraining: la configuracion detallada (lr, schedule, batch, semilla, sistema FSDP2) y el run de wandb facilitan la replicacion en laboratorios con 8 GPU H100 o equivalente.
- Estudio de tokens especiales y tokenizer: la inclusion de `<|note|>` y `<|/note|>` con inicializacion gaussiana diagonal permite analizar como el modelo aprende a usar tokens nuevos anadidos en preentrenamiento continuado.
- Base para experimentos de destilacion de razonamiento: las notas generadas por el Qwen3-4B original pueden usarse como profesor para estudiar tecnicas de destilacion de pensamiento en modelos de 4B.
- Evaluacion de transferencia de dominio: comparar el rendimiento en stat.ML frente al modelo base permite medir cuanto conocimiento especifico de dominio se incorpora con solo 160M tokens de continued pretraining.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos (4.022M parametros × 4 bytes), mas activaciones y cache KV; en la practica se recomienda convertir a bf16 o fp16 para reducir a unos 8 GB de pesos.
- VRAM estimada en bf16/fp16: alrededor de 8-9 GB para pesos, con overhead adicional segun longitud de contexto y batch.
- GPU recomendadas: H100 o A100 para entrenamiento o inferencia de referencia; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) o GPUs con 12-16 GB si se cuantiza a 8 bits (no se publican pesos cuantizados, habria que generarlos).
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con flash-attention-2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv | 4.022M | no disponible | Continued pretraining con notas antepuestas sobre stat.ML arXiv | Apache 2.0 | Hugging Face (49 descargas) |
| Qwen/Qwen3-4B-Base | 4.022M (aprox.) | no disponible en esta ficha | Preentrenamiento general de Qwen | Apache 2.0 | Hugging Face (modelo base publico) |
| Qwen/Qwen3-4B | 4.022M (aprox.) | no disponible en esta ficha | Preentrenamiento + post-entrenamiento (thinking/no-thinking) | Apache 2.0 | Hugging Face (modelo instruct publico) |

La comparacion con otros modelos de 4B con continued pretraining sobre dominios cientificos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en stat.ML arXiv en LaTeX; su comportamiento fuera de ese dominio no esta documentado y puede degradarse respecto al Qwen3-4B-Base original.
- Las notas de pensamiento describen solo los siguientes 8 tokens, por lo que no constituyen razonamiento de largo alcance; usarlas como cadena de pensamiento completa seria un mal uso.
- El formato de inferencia exige respetar la estructura `<|note|>...<|/note|>`; ignorarla puede producir salidas degeneradas.
- Riesgo de alucinacion en la generacion de contenido cientifico: el modelo puede producir referencias, ecuaciones o afirmaciones plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del corpus arXiv stat.ML, con posible sesgo hacia practicas y terminologia de esa comunidad.
- Limitaciones de idioma: el corpus es predominantemente en ingles; el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base tiene sus propios terminos que deben respetarse; conviene revisar la licencia de Qwen.
- El conjunto de validacion reservado (`train[38656:38912]`) no debe usarse para ajuste si se quiere mantener la validez de la evaluacion.
- Solo 49 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido, sin garantias de mantenimiento ni soporte.
- Pesos en fp32: el repositorio ocupa 16,1 GB, lo que complica el despliegue directo sin conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/241vaokz
