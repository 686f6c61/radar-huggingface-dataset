# JackHsieh/4B-base.4B-gpnp-rl-step960-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen

Este checkpoint es el predictor final del estudio de caso de TRIP (Thoughtful Prediction for Data-Efficient Pretraining), un trabajo de investigacion de Jack Hsieh, Neil Band, Tengyu Ma y Tatsunori Hashimoto (arXiv:2612.05253). Parte de Qwen/Qwen3-4B-Base y aplica preentrenamiento continuado (CPT) sobre la ventana completa de 40 millones de tokens del dominio stat.ML de arxiv (`statML-arxiv.train-160M.test-20M`), consumiendo los 9.728 documentos de entrenamiento sin reservar ninguno para RL posterior.

Su peculiaridad es el formato de entrada: antes de cada fragmento de 8 tokens se antepone una nota con los 8 tokens previos (KEY) y un "pensamiento" generado previamente por otro modelo (THOUGHT), delimitados por los tokens especiales `<|note|>` y `<|/note|>` (ids 151669 y 151670). Es una variante "suffix-conditional" con stride 1, es decir, la nota se recalcula para cada avance de un token, lo que convierte al modelo en un predictor condicionado por pensamiento en lugar de un generador de uso general.

El resultado es una mejora marginal de la NLL de validacion (1,2359 nats por token) frente al CPT estandar con datos equivalentes (1,2388) y comparable a la obtencion de 2x datos sin pensamientos (1,2356). Es relevante como evidencia empirica de eficiencia de datos en pretraining, no como modelo listo para producto: el modelo base son 4.022.468.096 parametros y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen3-4B-Base (CPT sobre el checkpoint base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16/fp16 segun repo de 16,1 GB) |
| Idiomas soportados | en (solo ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,1 GB; libreria transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only heredada de Qwen/Qwen3-4B-Base, sin modificaciones estructurales; el trabajo se centra en el formato de condicionamiento de la entrada. Cada fragmento de 8 tokens va precedido de una nota `<|note|>\nKEY:{8 tokens anteriores}\nTHOUGHT:{pensamiento}\n<|/note|>` y despues el documento hasta el fragmento incluido. Los pensamientos provienen del dataset `TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv`. Los tokens `<|note|>` y `<|/note|>` se anaden como tokens especiales con ids 151669 y 151670.

El entrenamiento es CPT sobre `train[:9728]` de `statML-arxiv.train-160M.test-20M` (40M tokens), con un 10 % de documentos de replay de `dclm-replay.32B-tokens`. Hiperparametros: learning rate 3e-6, 2 epocas (676 pasos), AdamW (beta 0,9/0,95; epsilon 1e-8; weight decay 0,01), schedule coseno con 5 % de warmup, gradient clipping 1,0, batch de 32 documentos, longitud de secuencia 4.096 y semilla 0. No se mencionan etapas de RLHF, DPO ni RL adicional en este checkpoint, que precisamente agota el conjunto de entrenamiento para dejarlo sin datos para RL. No se documenta decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles, condicionada al formato de notas con etiquetas think heredadas de la convencion `<|note|> ... <|/note|>`.
- Modelado de lenguaje / prediccion de siguiente token en dominio cientifico (stat.ML de arXiv), que es su objetivo declarado.
- Capacidad de aprovechar informacion contextual de los 8 tokens previos (KEY) y de un pensamiento explícito (THOUGHT) para la prediccion.
- No hay evidencia publicada de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia publicada de capacidades multilingues: la model card solo declara ingles.
- No se documentan capacidades de vision, audio ni modo "thinking" nativo del modelo; el "pensamiento" es una entrada textual, no un proceso interno.

## Casos de uso

- Investigacion en eficiencia de datos de pretraining: reproducir el estudio de caso §5.1 de TRIP comparando este predictor con `standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best` y con la variante de 80M tokens, midiendo NLL de validacion en nats por token.
- Experimentos de aprendizaje con anotaciones auxiliares: evaluar como cambia la NLL al sustituir pensamientos por otras formas de justificacion (ventanas de contexto, resumenes, scores de retencion) en el mismo pipeline de CPT.
- Generacion de pensamientos para nuevos dominios: usar el modelo como base para entrenar y depurar un generador de fichas `<|note|>` en corpus cientificos y medir su efecto en el checkpoint resultante.
- Analisis de condicionamiento suffix-conditional: medir el impacto de stride 1 frente a otros strides sobre la coherencia entre KEY, THOUGHT y el fragmento predicho, util para disenar esquemas de compresion de contexto en preentrenamiento.
- Evaluacion de pipelines de investigacion: ejecutar ablaciones sobre porcentaje de replay (10 % en este run) e hiperparametros (lr 3e-6, 2 epocas) usando `transformers`, con los `test` splits del dataset para comparar configuraciones.
- Baseline para estudios de olvido catastrophic: al ser un finetune sobre Qwen3-4B-Base, sirve como referencia para medir cuanta capacidad general del modelo base se degrada tras CPT domain-specific.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo publicado es la NLL de validacion en nats por token sobre el split `test`, promediada sobre todos los fragmentos excepto el primero de cada documento:

| Modelo | NLL de validacion (nats/token) |
|---|---|
| Standard CPT, sin pensamientos (40M) | 1,2388 |
| Standard CPT, sin pensamientos, 2x datos (80M) | 1,2356 |
| Este modelo (con pensamientos, 40M) | 1,2359 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8-9 GB en bf16/fp16 para los 4.022.468.096 parametros, mas la memoria de activaciones y KV cache; la ventana de 4.096 tokens es moderada, por lo que el overhead del KV cache es contenido.
- En cuantizacion de 8 bits, aproximadamente 4-5 GB solo de pesos; en 4 bits, cerca de 2,5 GB. No se publican versiones GGUF ni cuantizadas oficiales, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB o H100 para experimentos de CPT como el descrito (batch de 32 documentos, secuencia 4.096); para inferencia, RTX 4090 (24 GB) o una RTX 3090 (24 GB) sobran para bf16; incluso una GPU consumer de 12 GB puede ejecutar el modelo en cuantizacion de 8 o 4 bits.
- Cabe en GPU consumer: si, en cualquier GPU con 10 GB o mas en bf16 y en GPUs de 8 GB o mas con cuantizacion.
- Opciones de despliegue: libreria `transformers` (unica soportada de forma nativa), compatible con `text-generation-inference` (tag `text-generation-inference`) y con endpoints_compatible; para cuantizacion y despliegue en local habria que convertirlo a GGUF con llama.cpp o a formato de vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TRIP round-1 terminal predictor) | 4.022.468.096 | 4.096 | 1,2359 | apache-2.0 | Hugging Face, repo de 16,1 GB |
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | ~4.022M | no disponible | 1,2388 | apache-2.0 | Hugging Face |
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best | ~4.022M | no disponible | 1,2356 | apache-2.0 | Hugging Face |
| TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv | ~4.022M | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | ~4.022M | no disponible | no disponible | apache-2.0 | Hugging Face |

Los tres primeros se comparan en la NLL de validacion publicada; el resto de comparativas de rendimiento general no estan disponibles en la informacion consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a documentos de stat.ML de arXiv en ingles, lo que puede introducir sesgos de dominio y de estilo academicos.
- Riesgo de alucinacion: es un modelo de pretraining sin alineamiento ni RLHF documentados, por lo que no debe usarse en tareas de respuesta factual sin evaluacion adicional.
- Limitaciones de contexto e idioma: solo se declara ingles y la longitud de secuencia de entrenamiento es 4.096; no hay evidencias de generalizacion a otros idiomas ni a contextos mas largos.
- La entrada depende de un formato especifico (`<|note|>\nKEY:...\nTHOUGHT:...\n<|/note|>`) y de tokens especiales no estandar con ids 151669 y 151670, por lo que el uso fuera del pipeline previsto puede degradar el comportamiento.
- Preparado para prediccion de fragmentos de 8 tokens con condicionamiento suffix-conditional, no como chatbot o asistente; su uso como generador general no esta validado.
- Agota los 9.728 documentos de entrenamiento y no deja datos para RL, por lo que no se puede continuar el entrenamiento con RL sobre este dominio sin nuevos datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3-4B-Base, que conviene revisar antes de su explotacion.
- Diferencia frente al baseline sin pensamientos (1,2359 vs 1,2388 nats por token) muy pequena: cualquier evaluacion en produccion requiere replicar las mediciones con los splits `test`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-rl-step960-kv-tags-thought-thoughts.iid-40M-full.stride-1.suffix-conditional
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Contrapartida standard CPT (40M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Contrapartida standard CPT (80M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best
- Variante non-terminal: https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Registro en W&B: https://wandb.ai/latent-thoughts/prestar/runs/vit63y1w
