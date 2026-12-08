# JackHsieh/4B-base.4B-gpnp-rl-step1472-kv-tags-thought-thoughts.iid-80M-full.stride-1.suffix-conditional

## Resumen

Este repositorio contiene un modelo Qwen3-4B-Base sometido a un proceso de continued pretraining (CPT) sobre texto LaTeX de arXiv del subdominio stat.ML, con una particularidad: cada fragmento de documento se precede de un "pensamiento" (thought) generado por un modelo generador entrenado con RL. El autor es JackHsieh y el trabajo se enmarca en una línea de investigacion sobre "prestar" (prefijado de pensamientos) y chain-of-thought aplicado al preentrenamiento, no al ajuste supervisado.

El modelo tiene 4.022.468.096 parametros (aproximadamente 4B) y deriva directamente de Qwen/Qwen3-4B-Base, la variante base de la familia Qwen3. La innovacion principal no esta en la arquitectura (que es la de Qwen3, un transformer denso), sino en el regimen de entrenamiento: condicionamiento por sufijo a nivel de chunk de 8 tokens, con pensamientos inyectados en el contexto y un generador de pensamientos entrenado mediante RL con el propio modelo de primera ronda como rewarder.

Es relevante como pieza de investigacion reproducible sobre como el razonamiento explicito (en forma de notas generadas) puede integrarse en el preentrenamiento y no solo en la fase de instruccion. La model card reporta una mejora marginal pero medible en NLL sobre chunks con pensamiento (1.2138 frente a 1.2207 del propio modelo sin pensamiento, win rate 54,3%). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Base soporta contexto largo, pero no se especifica en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32 sin casting) |
| Idiomas soportados | no disponibles (entrenado sobre arXiv stat.ML en LaTeX, predominantemente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32 master copy exportada sin casting) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base: un transformer denso de aproximadamente 4B parametros. El autor no modifica la arquitectura, sino el regimen de entrenamiento. Se anaden dos tokens especiales al tokenizer: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con inicializacion gaussiana diagonal. Cada documento de entrenamiento se trocea en chunks de 8 tokens con stride 1, y a cada chunk no inicial se le antepone una nota con el formato `<|note|>\nKEY:{los 8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`. Las notas provienen de un generador entrenado con RL (1.472 pasos de "prestar RL") cuyo rewarder fue el modelo de primera ronda (`TRIP.warmstart.predictor...`). El prompt del generador es `general-paragraph-nothink-prefill`, con la respuesta prefijada con "The text", y las notas estan limitadas a 1.024 tokens (max_thought_length 1152).

Los datos son `JackHsieh/statML-arxiv-iid-160M-20M`, ventana `train[:19456]` (19.456 documentos de 4.096 tokens), con un 25% de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B`. La optimizacion usa AdamW con lr 7e-6 (beta 0.9/0.95, epsilon 1e-8, weight decay 0.01), schedule coseno con 5% de warmup, grad clip 1.0, batch de 32 documentos, 2 epocas (1.622 pasos) y semilla 0. El entrenamiento se hizo con FSDP2 full-shard, pesos maestros en fp32 y computo en bf16, flash-attention-2, sobre 8 GPU H200 (a traves de multiples asignaciones Slurm interrumpidas, reanudando desde el ultimo checkpoint). La condicionalidad por sufijo implica que cada chunk de 8 tokens de cada documento es "thoughtful" (stride=1, k=8), y la evaluacion se hace sobre una rejilla de test iid con stride 32 (r_val = 15/512).

## Capacidades

- Generacion de texto y modelado de lenguaje sobre dominio cientifico (LaTeX de arXiv stat.ML).
- Razonamiento explicito mediante notas inyectadas en el contexto (etiquetas note y thought), no mediante etiquetas think convencionales.
- Prediccion condicionada por sufijo a nivel de chunk de 8 tokens: el modelo aprende a usar la nota como contexto para predecir el chunk siguiente.
- Capacidad de "pensar" sobre el siguiente fragmento de texto: dado un prefijo de 8 tokens (KEY), genera o aprovecha una nota (THOUGHT) que describe los proximos tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo es una base CPT, no un modelo de instrucciones.
- Capacidades multilingues: no documentadas; el entrenamiento es casi exclusivamente en ingles cientifico.
- Capacidades especiales: modo de pensamiento via notas pregeneradas (no modo thinking nativo de Qwen3); no hay vision ni audio.

## Casos de uso

- Investigacion en preentrenamiento con chain-of-thought: usar el modelo y su receta para estudiar si inyectar notas generadas por RL mejora la modelizacion del lenguaje en dominios cientificos, comparando la NLL con y sin pensamiento (1.2138 frente a 1.2207 en la model card).
- Modelado de lenguaje especializado en LaTeX cientifico: el modelo ha visto 19.456 documentos de stat.ML con estructura LaTeX, por lo que puede emplearse como base para tareas de continuacion de texto tecnico, normalizacion de formulas o generacion de prosa matematica.
- Reproduccion de experimentos de RL sobre generadores de pensamiento: el repositorio documenta la cadena completa (warmstart, round-1 thinker, round-1 thoughts, round-1 predictor) y permite reproducir el pipeline de "prestar RL" con recompensas basadas en un modelo CPT.
- Base para ajuste fino posterior en tareas de razonamiento matematico: al ser un modelo base con sesgo hacia stat.ML, sirve como punto de partida para SFT/DPO en problemas de estadistica y aprendizaje automatico, aprovechando el formato de notas.
- Estudio de condicionalidad por sufijo: util para investigadores que quieran analizar como el modelo usa informacion futura (los 8 tokens previos como KEY) para predecir el siguiente chunk, un regimen poco habitual en modelos abiertos.
- Evaluacion de tecnicas de contexto aumentado con notas: se puede comparar el rendimiento del modelo con notas inyectadas frente a un Qwen3-4B-Base sin CPT para medir el efecto real del prefijado de pensamientos en tareas downstream.
- Generacion de documentacion tecnica asistida: con un ajuste ligero, el modelo puede redactar explicaciones de pasajes de papers, ya que ha sido expuesto a prosa y formulas de arXiv.

## Benchmarks y rendimiento

| Metrica | Este modelo (step 1622) | Primera ronda (step 1600) |
|---|---|---|
| NLL/token con pensamiento (chunks thoughtful) | 1,2138 | 1,2171 |
| NLL/token sin pensamiento (chunks thoughtful) | 1,2207 | 1,2201 |
| Win rate (thoughtful vs thoughtless) | 54,3% | 52,5% |
| NLL hibrida en todos los chunks | 1,2411 | 1,2405 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se distribuyen en fp32 (16,1 GB de repo), por lo que en fp32 se necesitan aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache. En bf16/fp16 serian unos 8 GB; en cuantizacion de 8 bits unos 4-5 GB, y en 4 bits unos 2,5-3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 8x H200 con FSDP2. Para inferencia, una A100 40/80 GB, H100 o H200 son adecuadas; una RTX 4090 (24 GB) puede alojar el modelo en bf16 o cuantizado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 o cuantizado; en GPUs de 16 GB probablemente solo en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo, que solo trae safetensors). El tokenizer incluye los tokens `<|note|>` y `<|/note|>` en ese orden, por lo que hay que respetar el tokenizer del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este modelo (TRIP round-1 predictor) | 4,02B | no disponible | Apache 2.0 | CPT con notas inyectadas y RL |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta ficha | Apache 2.0 | Base densa sin CPT especifico |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv | ~4B | no disponible | Apache 2.0 | Primera ronda de CPT con pensamientos stock |
| JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv | ~4B | no disponible | no disponible | Generador de pensamientos entrenado con RL |

La comparativa se limita a la propia cadena de modelos del autor, ya que no se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de instrucciones: no sigue instrucciones de forma fiable ni tiene alineacion conversacional.
- El entrenamiento se limita a stat.ML de arXiv en LaTeX, predominantemente en ingles; el rendimiento fuera de ese dominio sera mucho peor.
- La mejora reportada es marginal (NLL 1,2138 frente a 1,2207, win rate 54,3%), por lo que el beneficio practico del regimen de notas es pequeno y debe interpretarse con cautela.
- Riesgo de alucinacion alto en generacion abierta, como en cualquier modelo base de 4B.
- Sesgos conocidos: no documentados por el autor; al entrenar sobre arXiv stat.ML, hereda sesgos de estilo y terminologia de esa comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de Qwen3-4B-Base y de datasets del autor; conviene revisar las condiciones de los datasets de replay (dclm-replay) si se redistribuye.
- El formato de notas (`<|note|>`, `<|/note|>`) es especifico de este trabajo; no es compatible con el modo thinking nativo de Qwen3 y requiere usar el tokenizer del repo.
- La evaluacion se hace sobre una rejilla iid con stride 32 (r_val = 15/512), no sobre benchmarks estandar, por lo que la comparabilidad con otros modelos es limitada.
- El checkpoint se exporto desde un DCP final; el archivo `checkpoint_meta.json` acompana a los pesos y conviene verificarlo antes de usar el modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-rl-step1472-kv-tags-thought-thoughts.iid-80M-full.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Primera ronda (warmstart predictor): https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Generador de pensamientos (thinker): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.80M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/lbc1gn9c
