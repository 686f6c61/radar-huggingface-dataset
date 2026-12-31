# JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv

## Resumen

TRIP.round-1-non-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv es un modelo derivado de Qwen/Qwen3-8B-Base, desarrollado por el usuario JackHsieh, que ha recibido un entrenamiento continuado (continued pretraining) sobre articulos de arXiv de la categoria stat.ML en formato LaTeX. La particularidad tecnica es que cada fragmento de 8 tokens del documento de entrenamiento va precedido de una "nota de pensamiento" (thought) generada previamente por un modelo thinker, de modo que el predictor aprende a condicionar la prediccion del siguiente chunk de 8 tokens sobre esa nota. Pertenece a la familia de experimentos "prestar" del autor, centrada en cadena de pensamiento aplicada a pretraining continuado.

El modelo es el hermano de 8B del Qwen3-4B-Base equivalente del mismo autor, y en la practica es identico al modelo terminal "terminal.predictor" salvo que no entrena sobre los ultimos 256 documentos de la ventana de 40M, lo que reduce el numero de pasos de 812 a 790 y deja esos 256 documentos (train[9472:9728]) como conjunto reservado, por ejemplo para RL contra este propio modelo.

Es relevante como caso de estudio metodologico: demuestra que inyectar notas auxiliares con informacion sobre los proximos 8 tokens reduce la NLL por token de 1.1787 a 1.1745 en el grid de test (win rate del 53,4%), una mejora modesta pero medible frente a la pasada sin pensamiento del mismo modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con continued pretraining y tokens especiales de nota |
| Parametros totales | 8.190.735.360 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (secuencias de entrenamiento); contexto nativo de Qwen3-8B-Base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32 sin conversion) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint fp32 maestro, repo de 32,8 GB) |

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-8B-Base, un transformer decoder-only de 8.190 M de parametros. Sobre ella se aplica continued pretraining con FSDP2 full-shard (pesos maestros en fp32, computo en bf16), flash-attention-2 y 8 GPU H200. Se anaden dos tokens especiales al tokenizer: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con distribucion gaussiana diagonal. Durante el entrenamiento, cada chunk no inicial de 8 tokens de cada documento va precedido por un bloque con formato `<|note|>\nKEY:{los 8 tokens previos al chunk}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota procede del modelo thinker `JackHsieh/TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv` (obtenido tras 1.664 pasos de RL prestar) y describe los proximos 8 tokens (hasta 2.048 tokens, truncados con notas recortadas). El esquema es suffix-conditional con stride 1 y k = 8; la evaluacion se hace sobre un grid de test iid con stride 32.

Los datos son `JackHsieh/statML-arxiv-iid-160M-20M`, concretamente `train[:9472]` (9.472 documentos de 4.096 tokens), con un 25% de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenacion aleatoria en cada epoca. La optimizacion usa AdamW con lr 3e-6 (beta 0,9/0,95, epsilon 1e-8, weight decay 0,01), schedule coseno con 5% de warmup hasta 0, grad clip 1,0, batch de 32 documentos, 2 epocas (790 pasos) y seed 0. La exportacion se hizo cargando directamente los shards DCP en el modelo de `transformers`, equivalente de baja memoria de `prestar/cpt/tools/convert_cpt_checkpoint.py to-hf`.

## Capacidades

- Generacion de texto y modelado autoregresivo de siguiente token sobre documentos tecnicos en LaTeX (stat.ML de arXiv).
- Prediccion condicionada por notas de pensamiento: el modelo consume bloques `<|note|> ... <|/note|>` con los 8 tokens previos al chunk y una nota sobre los proximos 8 tokens.
- Capacidad de evaluacion bajo dos modos: pasada "thoughtful" (con nota) y pasada "thoughtless" (sin nota), util para medir la ganancia de la nota.
- Razonamiento en un paso centrado en un horizonte corto de 8 tokens (fragmento local), no en tareas largas de cadena de pensamiento.
- Multilingue: no disponible (los datos son arXiv stat.ML en LaTeX, mayoritariamente en ingles).
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para prediccion de chunks, no para agentes.
- Capacidades especiales: tokens `<|note|>` y `<|/note|>` integrados en el tokenizer del repo; checkpoint fp32 maestro sin casting.

## Casos de uso

- Investigacion en cadena de pensamiento aplicada a pretraining: usar el modelo para reproducir la comparativa NLL "thoughtful vs thoughtless" sobre el grid iid stride-32 y validar si la nota auxiliar aporta informacion util antes de escalar a otros dominios.
- Generacion de texto cientifico en LaTeX: continuar fragmentos de articulos stat.ML respetando el formato LaTeX y la estructura de parrafos.
- Experimentos de RL contra el predictor: los 256 documentos reservados (train[9472:9728]) permiten entrenar un thinker o una politica que maximice la reduccion de NLL sobre ellos sin contaminar el conjunto de entrenamiento del predictor.
- Evaluacion de modelos thinker: usar la diferencia de NLL entre pasada con nota y sin nota como senal de recompensa para el modelo que genera las notas.
- Linea base para comparativas de continued pretraining: sirve como referencia step 790 frente al modelo terminal (step 812) y al warmstart (step 790) del mismo autor para medir el efecto de excluir los ultimos 256 documentos.
- Analisis de sensibilidad al horizonte de prediccion: los chunks de 8 tokens con stride 1 permiten estudiar como la nota afecta a la prediccion a corto plazo en documentos tecnicos.

## Benchmarks y rendimiento

Datos de evaluacion final del autor (step 790, grid de test iid stride-32). NLL por token:

| Metrica | Este modelo (step 790) | Modelo terminal (step 812) | Warmstart (step 790) |
|---|---|---|---|
| NLL thoughtful (con nota) | 1,1745 | 1,1743 | 1,1777 |
| NLL thoughtless (sin nota) | 1,1787 | 1,1786 | 1,1781 |
| Win rate thoughtful vs thoughtless | 53,4% | 53,7% | 50,9% |
| NLL hybrido (todos los chunks) | 1,1999 | 1,1998 | 1,1994 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 8.190 M de parametros requieren aproximadamente 32,8 GB solo en pesos, mas KV cache y activaciones; por encima de 40 GB en practica. En bf16/fp16, unos 16,4 GB de pesos; en cuantizacion 8 bits, aproximadamente 8,2 GB; en cuantizacion 4 bits, unos 4,1 GB. El repo no publica GGUF ni cuantizaciones.
- GPU recomendadas: el entrenamiento se hizo en 8x H200 (FSDP2); para inferencia en fp32 se requiere una GPU con 40 GB o mas (A100 40/80 GB, H100 80 GB) o varias GPU.
- Cabe en consumer GPU en cuantizacion 4-8 bits (RTX 3090/4090 de 24 GB con margen en 8 bits; en bf16 tambien cabe en 24 GB con contexto moderado, pero no en fp32).
- Opciones de despliegue: `transformers` (formato safetensors nativo) y cualquier stack compatible con Qwen3; vLLM, llama.cpp y Ollama no estan confirmados en la informacion, aunque el formato safetensors permite convertirlos si se necesita. El tokenizer debe cargarse desde el propio repo para incluir `<|note|>` y `<|/note|>`.
- Latencia y throughput estimados: no disponibles. El modelo es de 8B, por lo que el throughput sera inferior al de un 4B en configuracion equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (non-terminal, step 790) | 8.190 M | 4.096 en entrenamiento | NLL thoughtful 1,1745; win rate 53,4% | Apache 2.0 | Hugging Face, 0 descargas |
| TRIP.round-1-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv | 8.190 M | 4.096 en entrenamiento | NLL thoughtful 1,1743; win rate 53,7% | Apache 2.0 | Hugging Face |
| TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv | 8.190 M (base Qwen3-8B) | no disponible | NLL thoughtful 1,1777; win rate 50,9% | Apache 2.0 | Hugging Face |
| TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv | 4B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa es dentro de la propia familia experimental del autor; no hay en la informacion modelos publicos comparables con el mismo esquema de notas prefijadas en stat.ML.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validaciones externas.
- El modelo no es un asistente general: el continued pretraining sobre stat.ML arXiv en LaTeX desplaza el estilo y la distribucion hacia texto cientifico en LaTeX, por lo que puede degradar su comportamiento en dominios generales respecto a Qwen3-8B-Base.
- La evaluacion se limita a NLL en un grid de test del propio dataset; no hay datos de benchmarks estandar, ni de instrucciones, ni de seguridad.
- No dispone de informacion sobre sesgos, riesgo de alucinacion especifica, idiomas soportados ni evaluaciones multilingues.
- El contexto de entrenamiento es de 4.096 tokens; usarlo con contextos mayores no esta respaldado por la informacion disponible.
- Requiere usar el tokenizer del repo para los tokens `<|note|>` y `<|/note|>`; con el tokenizer original de Qwen3 se pierde el mecanismo de notas que da sentido al modelo.
- Licencia Apache 2.0 permite uso comercial, pero conviene comprobar las obligaciones de atribucion y las condiciones del modelo base Qwen3-8B-Base.
- El checkpoint esta en fp32 (32,8 GB), lo que complica su despliegue en GPU de consumo sin conversion previa.
- Los pesos provienen de un checkpoint DCP exportado manualmente; existen riesgos de conversion no documentados mas alla de la nota del autor.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Modelo terminal hermano: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Modelo warmstart: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-8B-Base.40M.statML-arxiv
- Modelo thinker (generador de notas): https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-8B.40M.statML-arxiv
- Hermanos 4B y thoughts: JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv y JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv (referenciados en la model card)
- Datasets: JackHsieh/statML-arxiv-iid-160M-20M y JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/wbwx3h9k
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
