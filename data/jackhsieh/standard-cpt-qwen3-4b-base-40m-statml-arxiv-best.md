# JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best

## Resumen

standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best es un modelo de lenguaje derivado de Qwen/Qwen3-4B-Base mediante entrenamiento continuado (continued pretraining, CPT) sobre un subconjunto de 40 millones de tokens de un corpus de articulos arXiv de estadistica y machine learning. Lo desarrolla el usuario JackHsieh y se publica bajo licencia Apache 2.0. No es un modelo nuevo desde cero ni un ajuste por instrucciones: es una celda concreta de un barrido de hiperparametros (learning rate x replay) seleccionada por la menor perdida de validacion final.

El entrenamiento se realizo con prediccion simple del siguiente token, sin modo de razonamiento (la model card lo etiqueta como "thoughtless", es decir, sin etiquetas think ni cadenas de pensamiento). Los pesos publicados son la copia maestra en fp32 exportada sin conversion de tipo, lo que explica el tamano del repositorio (16,1 GB) para un modelo de 4.022.468.096 parametros.

Su interes es acotado pero claro: sirve como referencia reproducible de un experimento de CPT controlado sobre Qwen3-4B-Base, con hiperparametros documentados, run de Weights & Biases publico y una perdida de validacion concreta (1,24312 nats/token en el split de test de 20M tokens). Es util para quien investigue recetas de continued pretraining, mezclas de replay o el efecto de dominios especializados en modelos base de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base; detalles internos de la arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa documentos de 4096 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados son fp32 sin casting) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4B parametros, y se somete a continued pretraining con prediccion simple del siguiente token. No hay RLHF, DPO ni ajuste por instrucciones en esta etapa: es un CPT puro sobre texto de dominio. Los datos principales son el tramo i.i.d. de 40M tokens de JackHsieh/statML-arxiv-iid-160M-20M (concretamente train[:9728], documentos de 4096 tokens), con un 10 % de replay procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B y rebarajado del orden principal en cada epoca.

La optimizacion usa AdamW con learning rate 3e-06 (betas 0,9/0,95, eps 1e-08, weight decay 0,01), schedule coseno con 5 % de warmup hasta 0, grad clip 1,0, batch de 32 documentos, 2 epocas (676 pasos) y semilla 0. El sistema es FSDP2 con sharding completo, pesos maestros en fp32, computo en bf16 y flash-attention-2 sobre 4 GPU H100. La seleccion de esta celda se hizo por perdida de validacion final en el split de test de 20M tokens del corpus, y se re-ejecuto con checkpoint final.

## Capacidades

- Generacion de texto autoregresiva y modelado del lenguaje, heredadas de Qwen3-4B-Base.
- Mayor familiaridad con vocabulario y estilo de articulos arXiv de estadistica y machine learning tras el CPT.
- Prediccion del siguiente token sin modo de razonamiento: no genera etiquetas think ni cadenas de pensamiento.
- No hay evidencia en la informacion disponible de soporte de tool calling o function calling especifico para esta variante.
- No hay evidencia en la informacion disponible de capacidades de agente o razonamiento multi-paso entrenadas.
- Capacidades multilingues: no disponibles como dato declarado; hereda lo que tuviera el modelo base.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Investigacion en continued pretraining: replicar o comparar la receta (learning rate 3e-06, 10 % de replay, 2 epocas) sobre Qwen3-4B-Base para estudiar el efecto del CPT de dominio en la perdida de validacion.
- Modelado de lenguaje en dominio cientifico: usar el modelo como base para tareas de continuacion o perplexity sobre texto de estadistica y machine learning, donde el CPT deberia reducir la perdida respecto al base.
- Punto de partida para ajuste supervisado (SFT): al ser un modelo base sin alineacion, es adecuado como inicializacion para posteriores fine-tunings de instrucciones en dominios tecnicos.
- Generacion de resumenes o completados de articulos tecnicos en un pipeline de investigacion, siempre con validacion humana dado que no esta alineado.
- Experimentos de mezcla de datos y replay: el repositorio documenta el dataset de replay y el run de W&B, lo que permite reproducir y variar la proporcion de replay (0,1 en esta celda).
- Evaluacion de olvido catastrofico: comparar el rendimiento del modelo en tareas generales frente a Qwen3-4B-Base para medir cuanto se degrada el conocimiento general tras el CPT de dominio.
- Referencia de infraestructura: servir como ejemplo de entrenamiento FSDP2 con pesos maestros fp32 y computo bf16 en 4x H100 para equipos que monten pipelines de CPT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perdida de validacion final:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (split de test de 20M tokens) | 1,24312 nats/token |
| Perdida de validacion de la celda del barrido | 1,24316 nats/token |
| Pasos de entrenamiento | 676 (2 epocas) |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 24 GB o mas.
- VRAM estimada en bf16/fp16 tras conversion: en torno a 8-9 GB para pesos; cuantizaciones de 8 bits o 4 bits reducirian aun mas el requisito, aunque no se publican pesos cuantizados.
- GPU recomendadas: A100, H100 o L40S para inferencia en fp32 o bf16 sin cuantizar; el entrenamiento documentado uso 4x H100 con FSDP2.
- Cabe en GPU de consumo: si se convierte a bf16 o se cuantiza, es viable en RTX 4090 (24 GB) y potencialmente en GPUs de 12-16 GB con cuantizacion a 4 bits, aunque esto no esta validado en la informacion disponible.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requieren conversion previa desde los pesos fp32 en safetensors; no se proporcionan artefactos GGUF ni configuraciones de servido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | 4.022.468.096 | no disponible (documentos de 4096 tokens) | CPT de dominio sobre Qwen3-4B-Base | Apache 2.0 | Hugging Face, 761 descargas |
| Qwen/Qwen3-4B-Base | 4B (aproximado) | no disponible en la informacion proporcionada | Pretraining general | Apache 2.0 | Hugging Face |
| Otras variantes CPT de Qwen3-4B-Base | no disponible | no disponible | CPT de dominio | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks ni de otras variantes CPT comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo alineado: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o inexacto sin filtros.
- Riesgo de alucinacion elevado en tareas de hechos, especialmente fuera del dominio de estadistica y machine learning.
- El CPT se realizo sobre solo 40M tokens y 2 epocas, por lo que el desplazamiento de distribucion respecto al base es limitado y podria no ser suficiente para tareas de dominio exigentes.
- Posible olvido catastrofico del conocimiento general de Qwen3-4B-Base; no se documenta una evaluacion de retencion.
- Idiomas soportados no declarados; el corpus de entrenamiento es presumiblemente en ingles (arXiv), lo que puede degradar el rendimiento en castellano.
- Longitud de contexto efectiva no documentada; el entrenamiento usa ventanas de 4096 tokens, aunque el modelo base podria soportar mas.
- Pesos en fp32 sin casting: el repositorio ocupa 16,1 GB y requiere conversion antes de desplegar en la mayoria de frameworks de inferencia.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantias de calidad ni soporte; conviene validar en el caso de uso concreto.
- No hay pipeline declarado ni model card con evaluaciones cualitativas, lo que dificulta estimar su comportamiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset principal: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de entrenamiento en Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/qmnvlea6
