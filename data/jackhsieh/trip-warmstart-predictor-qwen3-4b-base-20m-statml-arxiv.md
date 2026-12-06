# JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv

## Resumen

TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv es un modelo derivado de Qwen/Qwen3-4B-Base obtenido mediante continued pretraining sobre texto LaTeX de arXiv del area stat.ML. Lo desarrolla el usuario de Hugging Face JackHsieh dentro de un proyecto de investigacion sobre "thoughts" prepensados (prestar) y razonamiento encadenado. El modelo parte de los pesos base de Qwen3-4B-Base (4.022.468.096 parametros) y los ajusta durante dos epocas sobre un subconjunto de 4.608 documentos de 4.096 tokens cada uno, con un total de 320 pasos de optimizacion.

La particularidad del modelo es que cada fragmento de documento se entrena precedido por una "nota" o pensamiento generado por otro modelo (TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv) que resume los 8 tokens anteriores al fragmento. El modelo se entrena con condicionamiento de sufijo (stride 1, k=8) y aprende a predecir el siguiente tramo de texto condicionado por esa nota. Es, por tanto, un "predictor" de warmstart pensado como punto de partida para configuraciones de RL dentro del proyecto prestar, mas que un modelo de proposito general.

Su relevancia es fundamentalmente de investigacion: sirve para estudiar como el continued pretraining con pensamientos prepensados afecta a la perplejidad y al comportamiento del modelo, y como base para experimentos de RL. No es un modelo orientado a produccion ni a uso conversacional, y su publicacion tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con tokens especiales adicionales `<|note|>` y `<|/note|>` |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B-Base soporta contextos largos, pero no se especifica el valor para este derivado) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible (el entrenamiento se realiza sobre LaTeX de arXiv stat.ML, predominantemente en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32 exportada sin casting) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 4.022 millones de parametros, heredado de Qwen/Qwen3-4B-Base. Sobre esa arquitectura se anaden dos tokens especiales, `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con una gaussiana diagonal e incluidos en el tokenizer del repositorio en ese orden. El entrenamiento se realiza con FSDP2 full-shard, pesos maestros en fp32 y computo en bf16, usando flash-attention-2 sobre 8 GPU H100.

El procedimiento de continued pretraining es el siguiente: cada documento se divide en fragmentos de 8 tokens (stride 1, k=8) y cada fragmento no inicial se precede por una nota con formato `<|note|>\nKEY:{los 8 tokens anteriores}\nTHOUGHT:{nota}\n<|/note|>`. Las notas provienen del modelo TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv, generadas con el prompt "general-paragraph-nothink-prefill" y con la respuesta prellenada con "The text", con una longitud maxima de 576 tokens y las notas truncadas conservadas. Se usa una de las dos notas por fragmento y epoca. Los datos son 4.608 documentos de 4.096 tokens del dataset JackHsieh/statML-arxiv-iid-160M-20M (`train[:4608]`), con un 10% de replay de JackHsieh/dclm-replay.seq-4096.tokens-32B; los documentos `train[4608:4864]` quedan reservados para evaluacion o RL. La optimizacion usa AdamW con lr 3e-06 (beta 0.9/0.95, epsilon 1e-08, weight decay 0.01), schedule coseno con 5% de warmup hasta cero, grad clip 1.0, batch de 32 documentos, 2 epocas (320 pasos) y semilla 0. No se documenta RLHF ni DPO; el ajuste es puramente de pretraining continuado.

## Capacidades

- Prediccion de texto condicionada por notas prepensadas: el modelo aprende a continuar fragmentos de LaTeX cientifico dado un resumen de los 8 tokens previos.
- Modelado de lenguaje sobre literatura de machine learning estadistico (stat.ML) en formato LaTeX.
- Generacion de texto autoregresivo estandar, heredada del modelo base Qwen3-4B-Base.
- Soporte de los tokens especiales `<|note|>` y `<|/note|>` para estructurar notas internas.
- Punto de partida para RL y para experimentos de continued pretraining con chain-of-thought.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking explicito en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a texto arXiv stat.ML.

## Casos de uso

- Investigacion sobre continued pretraining con pensamientos prepensados: el modelo sirve como referencia para medir como la insercion de notas afecta a la NLL por token en fragmentos cientificos, comparando la pasada "thoughtful" con la "thoughtless".
- Punto de partida para RL en el proyecto prestar: al haberse reservado los documentos `train[4608:4864]`, el modelo esta pensado como inicializacion para experimentos de aprendizaje por refuerzo sobre ese conjunto de validacion.
- Modelado de lenguaje cientifico especializado: puede emplearse para estimar probabilidades y perplejidad de texto LaTeX de stat.ML, por ejemplo para filtrar o puntuar documentos de arXiv.
- Estudio de condicionamiento de sufijo: permite analizar como el modelo usa la informacion de los 8 tokens anteriores (campo KEY) para predecir el siguiente tramo.
- Reproduccion de experimentos: con los hiperparametros documentados (lr, batch, pasos, semilla) y el run de wandb, sirve para replicar el entrenamiento y comparar variantes.
- Baseline en investigacion de notas internas: util como control frente a modelos que generan sus propias notas en lugar de recibirlas prepensadas.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la informacion disponible son de la evaluacion final del paso 320 sobre la rejilla de test iid con stride 32:

| Metrica | Valor |
|---|---|
| NLL/token en fragmentos con pensamiento (pasada thoughtful) | 1,2247 |
| NLL/token en fragmentos con pensamiento (pasada thoughtless propia) | 1,2253 |
| Win rate thoughtful frente a thoughtless | 50,8% |
| NLL hibrida en todos los fragmentos (all-chunk hybrid) | 1,2464 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos (4.022 millones de parametros a 4 bytes), mas memoria para activaciones y cache KV.
- VRAM estimada en bf16: aproximadamente 8 GB para pesos, mas overhead de activaciones y cache.
- GPU recomendadas: el entrenamiento se realizo en 8x H100; para inferencia basta una GPU con al menos 16-24 GB de VRAM en bf16 (por ejemplo A100 40 GB, L40S o RTX 4090 de 24 GB), aunque no se documentan pruebas concretas.
- Cabe en GPU de consumo en bf16 (RTX 4090 de 24 GB) con margen para contexto moderado; en fp32 requeriria al menos 24 GB y podria no caber con contexto largo.
- Opciones de despliegue: al ser un checkpoint Hugging Face en safetensors, puede cargarse con transformers, vLLM o TGI; no se documentan ficheros GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv | 4.022 M | no disponible | Continued pretraining con notas prepensadas sobre stat.ML arXiv | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4.022 M (aprox.) | no disponible en la informacion | Pretraining general de Qwen3 | apache-2.0 | Hugging Face, ampliamente usado |
| JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-20M-sans-256.stride-1.suffix-conditional | 4.022 M | no disponible | Configuracion identica segun la model card | apache-2.0 | Hugging Face |

La comparativa con modelos de proposito general no es significativa: este checkpoint es un derivado de investigacion de Qwen3-4B-Base, no un modelo alternativo en la misma categoria de uso. No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no esta disenado ni validado para uso en produccion, conversacion ni tareas generales.
- Dominio muy restringido: entrenado exclusivamente sobre LaTeX de arXiv stat.ML, por lo que su comportamiento fuera de ese dominio puede degradarse notablemente.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en texto cientifico.
- Sesgos: no documentados; el corpus de arXiv stat.ML tiene sesgos propios de la literatura academica en ingles.
- Idiomas: no se documenta soporte multilingue; el entrenamiento es predominantemente en ingles.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el modelo hereda las condiciones del modelo base Qwen3-4B-Base; conviene revisar ambas.
- Dependencia de tokens especiales: requiere cargar el tokenizer del repositorio para que `<|note|>` y `<|/note|>` tengan los ids correctos (151669 y 151670).
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, por lo que no se puede evaluar su calidad general.
- Cero adopcion: 0 descargas y 0 likes en el momento de redactar la ficha, sin comunidad que valide su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Copia identica referenciada: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-20M-sans-256.stride-1.suffix-conditional
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/o5qlr9aa
