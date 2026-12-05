# JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv

## Resumen

TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv es un modelo derivado de Qwen/Qwen3-8B-Base mediante entrenamiento continuado (continued pretraining) sobre texto LaTeX de arXiv del area stat.ML. Lo desarrolla el usuario de Hugging Face JackHsieh dentro de un proyecto denominado TRIP/prestar, orientado a estudiar el uso de "pensamientos" (notas generadas por el propio modelo) antepuestos a cada fragmento de documento durante el preentrenamiento. No es un modelo conversacional ni un asistente: es un checkpoint de investigacion pensado como predictor base con condicionamiento por notas.

El modelo conserva la arquitectura transformer densa de Qwen3-8B (8.190.735.360 parametros, sin mezcla de expertos) y anade dos tokens especiales, `<|note|>` y `<|/note|>`, con los que se delimita una nota de contexto que precede al texto a modelar. El entrenamiento se realizo sobre un subconjunto iid de 9.472 documentos de stat.ML arXiv (4.096 tokens cada uno), con un 25 % de replay de DCLM, durante 2 epocas (790 pasos) en 8 GPU H200 con FSDP2 y pesos maestros en fp32.

Su relevancia es acotada y experimental: sirve para reproducir y extender la linea de investigacion sobre notas autogeneradas en preentrenamiento, y como punto de partida para RL sobre el conjunto reservado. No esta pensado para uso general en produccion, y su model card no documenta capacidades de instruccion, tool calling ni evaluaciones estandar de razonamiento o codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen3-8B soporta contexto largo, pero el entrenamiento se realizo con fragmentos de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32 sin casting) |
| Idiomas soportados | no disponibles (datos de entrenamiento en LaTeX de arXiv stat.ML, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-8B-Base sin modificaciones estructurales: un transformer denso con atencion flash-attention-2. La innovacion esta en el regimen de entrenamiento. Cada fragmento de documento se divide en trozos de 8 tokens con stride 1, y a cada trozo no inicial se le antepone una nota con el formato `<|note|>\nKEY:{los 8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`. Las notas provienen de un dataset auxiliar generado con Qwen3-8B en modo thinking desactivado, con un prompt de prefill y la respuesta prefijada con "The text", limitadas a 768 tokens con recorte en caso de exceso y una longitud maxima de pensamiento de 832. Se usan dos notas por fragmento y epoca.

Los datos son 9.472 documentos de stat.ML arXiv (4.096 tokens cada uno) del dataset statML-arxiv-iid-160M-20M, con un 25 % de replay de dclm-replay.seq-4096.tokens-32B y rebarajado del orden principal en cada epoca. La optimizacion usa AdamW con lr 3e-6 (beta 0.9/0.95, epsilon 1e-8, weight decay 0.01), schedule coseno con 5 % de warmup, grad clip 1.0, batch de 32 documentos, 2 epocas (790 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros fp32 y computo bf16 sobre 8 GPU H200. Se anaden dos tokens con inicializacion gaussiana diagonal: `<|note|>` (151669) y `<|/note|>` (151670). El conjunto de validacion es la rejilla iid stride-32 con r_val = 15/512.

## Capacidades

- Modelado de lenguaje sobre texto cientifico en LaTeX del area stat.ML, con condicionamiento por notas antepuestas.
- Generacion de notas de contexto mediante los tokens especiales `<|note|>` y `<|/note|>`.
- Prediccion condicionada por sufijo: cada trozo de 8 tokens no inicial se entrena con su nota correspondiente.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso en modo instruccion.
- No se documenta capacidad multilingue especifica; los datos son fundamentalmente en ingles.
- No se documenta vision, audio ni modo thinking activable en el uso final.

## Casos de uso

- Investigacion en preentrenamiento con notas autogeneradas: el modelo permite reproducir el experimento de notas antepuestas y comparar la NLL con y sin pensamiento sobre la rejilla de validacion stride-32.
- Punto de partida para RL: los 256 documentos reservados (`train[9472:9728]`) estan pensados explicitamente para entrenar con refuerzo contra este modelo, de modo que sirve como politica inicial en experimentos de RL sobre texto cientifico.
- Modelado de lenguaje cientifico especializado: util para medir perplejidad y calidad de continuacion en articulos de stat.ML con vocabulario LaTeX y notacion matematica.
- Estudio de tokens especiales anadidos: permite analizar como afecta la incorporacion de `<|note|>` y `<|/note|>` con inicializacion gaussiana diagonal al comportamiento del modelo base.
- Comparacion de escalado 4B frente a 8B: al existir el hermano Qwen3-4B-Base.40M.statML-arxiv, sirve para estudiar el efecto del tamano en el mismo regimen de entrenamiento.
- Reproduccion de pipelines de entrenamiento: el checkpoint y su `checkpoint_meta.json` permiten validar herramientas de conversion DCP a HF y flujos FSDP2 con pesos fp32.

## Benchmarks y rendimiento

La model card solo reporta la evaluacion final en la rejilla de test iid stride-32 (paso 790):

| Metrica | Valor |
|---|---|
| NLL/token con pensamiento (trozos thoughtful) | 1.1777 |
| NLL/token sin pensamiento (paso propio, trozos thoughtful) | 1.1781 |
| Win rate del paso con pensamiento | 50.9 % |
| NLL hibrida en todos los trozos | 1.1994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 33 GB solo para pesos, mas activaciones y cache KV; el repo ocupa 32,8 GB.
- En bf16 (si se convierte manualmente) los pesos ocuparian unos 16,4 GB, mas overhead.
- GPU recomendadas para el regimen de entrenamiento original: 8 x H200 con FSDP2 full-shard.
- Para inferencia en una sola GPU: A100 80 GB o H100 80 GB en fp32; en consumer GPU no cabe en fp32, y en bf16 requeriria al menos 24 GB con cuantizacion adicional no documentada.
- Opciones de despliegue: no documentadas en la model card; al ser safetensors de Qwen3, es compatible con stacks que soporten Qwen3 (vLLM, TGI, transformers), aunque no hay validacion publicada para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv | 8,19 B | no disponible | Continued pretraining con notas sobre stat.ML arXiv | Apache 2.0 | Hugging Face, 50 descargas |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.statML-arxiv | no disponible (hermano 4B) | no disponible | Mismo regimen, modelo base 4B | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-8B-Base | 8,19 B | contexto largo de Qwen3 (no detallado aqui) | Preentrenamiento general | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica metrica disponible es la NLL del propio checkpoint.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo instruido: no se ha alineado con RLHF ni DPO y no cabe esperar comportamiento de asistente.
- Riesgo alto de alucinacion y de continuaciones incoherentes fuera del dominio stat.ML arXiv.
- El entrenamiento se limita a 790 pasos y 2 epocas sobre 9.472 documentos, por lo que el olvido catastrofico del modelo base es plausible y no se ha medido.
- La ventana de entrenamiento es de 4.096 tokens por documento; el comportamiento mas alla de esa longitud no esta validado.
- Los idiomas soportados no estan documentados; los datos son predominantemente en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- El uso de los tokens `<|note|>` y `<|/note|>` requiere respetar el formato exacto de la model card; un uso incorrecto degrada la calidad.
- No hay benchmarks estandar publicados, por lo que no es posible comparar su calidad general con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-8B.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/y37qlcjw
- Hermano 4B: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.statML-arxiv
