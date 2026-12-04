# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv es un modelo derivado de Qwen3-8B-Base desarrollado por JackHsieh dentro de la linea de investigacion TRIP (prestar). Se trata de un checkpoint de preentrenamiento continuado (continued pretraining, CPT) sobre texto LaTeX de arXiv en la categoria stat.ML, en el que cada fragmento de documento se entrena con una "nota de pensamiento" (thought) antepuesta que describe los siguientes 8 tokens del documento. El objetivo no es un asistente conversacional, sino un predictor de terminal entrenado con senal de razonamiento inyectada en el contexto.

El modelo pertenece a una cadena de dos rondas de CPT sobre el 8B: la primera ronda (warmstart) uso pensamientos generados por el propio Qwen3-8B y solo `train[:9472]`; esta segunda ronda emplea pensamientos producidos por un generador afinado con RL cuyo rewarder fue el modelo de primera ronda, y entrena sobre la ventana iid completa de 40M tokens (`train[:9728]`). Los pesos publicados son la copia maestra en fp32 exportada sin casting.

Es relevante como pieza de investigacion en la linea de "latent thoughts" y preentrenamiento con senal de razonamiento explicita a nivel de token, y como hermano 8B del modelo equivalente sobre Qwen3-4B-Base. No esta pensado como modelo de proposito general: su evaluacion se limita a la perplejidad sobre la rejilla de test iid stride-32 del corpus stat.ML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con atencion flash-attention-2 en entrenamiento |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los documentos de entrenamiento se trocean en fragmentos de 4096 tokens |
| Tipos de cuantizacion | no disponible (el repo publica pesos fp32 sin casting; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el corpus de entrenamiento es LaTeX de arXiv stat.ML, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32 exportada desde checkpoint DCP) |

## Arquitectura y entrenamiento

Se parte de Qwen3-8B-Base, un transformer decoder-only denso de 8.190 millones de parametros. El entrenamiento es un CPT con FSDP2 full-shard, pesos maestros en fp32 y computo en bf16, usando flash-attention-2 sobre 8 GPU H200 repartidas en multiples asignaciones Slurm con reanudacion desde el ultimo checkpoint. La optimizacion usa AdamW con lr 3e-6 (beta 0.9/0.95, epsilon 1e-8, weight decay 0.01), schedule coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos y 2 epocas (812 pasos) con semilla 0.

La innovacion central es la inyeccion de pensamientos: cada fragmento no inicial de 8 tokens de cada documento va precedido de una nota con el formato `<|note|>\nKEY:{los 8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`, con `stride=1, k=8`. Las notas provienen de `TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv`, generadas por un modelo afinado con 1.664 pasos de RL (prestar) cuyo rewarder fue el modelo de primera ronda; se generan con thinking desactivado y un prompt `general-paragraph-nothink-prefill` cuya respuesta se prellena con "The text", con un maximo de 2.048 tokens y `max_thought_length` 2112. Los datos son `statML-arxiv-iid-160M-20M` `train[:9728]` (9.728 documentos x 4096 tokens) con 25% de replay desde `dclm-replay.seq-4096.tokens-32B`, reordenados en cada epoca. Se anaden dos tokens especiales: `<|note|>` (151669) y `<|/note|>` (151670), con inicializacion gaussiana diagonal, incluidos en el tokenizer del repo en ese orden. La evaluacion se hace sobre la rejilla iid stride-32 (`r_val = 15/512`).

## Capacidades

- Modelado de lenguaje causal sobre texto LaTeX/cientifico de arXiv stat.ML; el modelo esta especializado en predecir continuaciones de documentos de este dominio.
- Prediccion condicionada por notas: puede procesar el formato `<|note|>` con campos KEY y THOUGHT antepuestos al documento, segun el esquema de entrenamiento.
- Generacion de texto autoregresiva estandar heredada de Qwen3-8B-Base (no se documenta ninguna capacidad adicional especifica).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el corpus de entrenamiento es fundamentalmente en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en preentrenamiento con senal de razonamiento: reproducir o extender la cadena TRIP comparando este checkpoint con el warmstart y con el hermano 4B sobre la misma rejilla iid stride-32.
- Modelado de lenguaje en dominio cientifico: evaluar perplejidad y calidad de continuacion sobre documentos LaTeX de stat.ML, usando el formato de notas para condicionar la prediccion de los siguientes 8 tokens.
- Base para experimentos de CPT: punto de partida para nuevas rondas de preentrenamiento continuado sobre corpus arXiv con la misma receta (lr 3e-6, 2 epocas, 25% replay DCLM).
- Estudio de reward modeling y RL sobre notas: analizar como las notas generadas por RL (rewarder = modelo de primera ronda) afectan a la NLL de los fragmentos thoughtful frente a los thoughtless.
- Analisis de tokens especiales: investigar el efecto de los tokens `<|note|>` y `<|/note|>` anadidos con inicializacion gaussiana diagonal en el comportamiento del modelo.
- Generacion de texto cientifico asistida: usar el modelo como generador de continuaciones de articulos en el dominio stat.ML, con la advertencia de que no es un asistente conversacional afinado.

## Benchmarks y rendimiento

| Metrica (step 812, rejilla iid stride-32) | Este modelo (ronda 2) | Modelo ronda 1 (step 790) |
|---|---|---|
| NLL/token thoughtful | 1.1743 | 1.1777 |
| NLL/token thoughtless (propio pase) sobre fragmentos thoughtful | 1.1786 | 1.1781 |
| Win rate thoughtful vs thoughtless | 53,7% | 50,9% |
| NLL hibrida all-chunk | 1.1998 | 1.1994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 8.190 millones de parametros, en fp32 los pesos ocupan aproximadamente 32,8 GB, en bf16 unos 16,4 GB y en cuantizaciones de 8 y 4 bits aproximadamente 8,2 GB y 4,1 GB respectivamente (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 8x H200 con FSDP2; para inferencia se requieren GPU con al menos 16-24 GB en bf16, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 (24 GB) en bf16 o cuantizado; no confirmado por el autor.
- Opciones de despliegue: no se documentan; al ser pesos safetensors de transformers, son compatibles con el ecosistema habitual (vLLM, TGI, llama.cpp si se convierten a GGUF), aunque el tokenizer anadido con `<|note|>` y `<|/note|>` requiere atencion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TRIP round-1 terminal predictor 8B) | 8.190 M | no disponible | NLL thoughtful 1.1743 en rejilla iid stride-32 | apache-2.0 | Hugging Face (24 descargas) |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv | 8.190 M (base Qwen3-8B) | no disponible | NLL thoughtful 1.1777 (step 790) | apache-2.0 | Hugging Face |
| JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv | aproximadamente 4.000 M (base Qwen3-4B) | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B-Base | 8.190 M | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion: no es un asistente afinado; no se documentan capacidades de chat, tool calling ni agentes.
- Dominio muy restringido: entrenado exclusivamente sobre LaTeX de arXiv stat.ML con notas sinteticas; el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: como modelo de lenguaje causal, puede generar contenido incorrecto o inventado, especialmente fuera del dominio de entrenamiento.
- Sesgos: no documentados; el corpus arXiv stat.ML tiene sesgos propios de la literatura cientifica en ingles.
- Idioma: no se declaran idiomas soportados; el corpus es predominantemente en ingles, por lo que el castellano no esta garantizado.
- Formato de notas: el modelo espera el esquema `<|note|>`/`<|/note|>` con KEY y THOUGHT; un uso fuera de ese formato puede degradar el rendimiento.
- Licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3-8-Base tiene sus propias condiciones que deben respetarse.
- Pesos en fp32 (32,8 GB en el repo): requieren conversion o cuantizacion para despliegue eficiente.
- Sin soporte comunitario: 24 descargas y 0 likes; no hay reportes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Modelo de primera ronda (warmstart): https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Generador de pensamientos (thinker): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Hermano 4B: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/ccni1oz6
