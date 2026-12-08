# JackHsieh/Thoughtless.Qwen3-4B-Base.80M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-4B-Base.80M-iid.statML-arxiv.best es un modelo derivado de Qwen/Qwen3-4B-Base obtenido mediante preentrenamiento continuado (continued pretraining, CPT) con prediccion simple del siguiente token, sin fase de razonamiento explicito. Lo desarrolla el usuario JackHsieh dentro de una linea de trabajo denominada "prestar" y "thoughtless", orientada a estudiar como afecta el CPT a un modelo base cuando se elimina cualquier etapa de pensamiento o alineamiento posterior. El modelo conserva la arquitectura original de Qwen3-4B-Base (transformer denso de aproximadamente 4.022 millones de parametros) y solo modifica los pesos mediante un ajuste adicional sobre un corpus especifico.

El entrenamiento se realizo sobre una ventana i.i.d. de 80 millones de tokens del dataset JackHsieh/statML-arxiv-iid-160M-20M (documentos de 4096 tokens) con un 25 por ciento de replay del dataset JackHsieh/dclm-replay.seq-4096.tokens-32B. Se trata de la mejor celda de un barrido de tasa de aprendizaje y replay, seleccionada por la perdida de validacion final sobre el split de test de 20 millones de tokens del mismo corpus: 1,23976 nats/token.

Su relevancia es acotada y experimental: no es un modelo de proposito general ni un asistente, sino un artefacto de investigacion para estudiar dinámicas de CPT, olvido catastrofico y mezcla de datos. Resulta util para quien quiera reproducir experimentos de preentrenamiento continuado sobre Qwen3-4B-Base con receta y datos publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los documentos de entrenamiento son de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 sin casting) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra en fp32 exportada sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parametros, y se somete a preentrenamiento continuado con prediccion simple del siguiente token, sin ninguna etapa de razonamiento explicito ni de alineamiento (de ahi la etiqueta "thoughtless"). Los pesos finales son la copia maestra en fp32 exportada sin conversion de precision, aunque el calculo durante el entrenamiento se hizo en bf16.

La receta concreta es la siguiente: datos de train[:19456] de JackHsieh/statML-arxiv-iid-160M-20M (ventana i.i.d. de 80 millones de tokens, documentos de 4096 tokens) con un 25 por ciento de replay procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B y rebarajado del orden principal en cada epoch. Optimizacion con AdamW (lr 7e-06, betas 0.9/0.95, eps 1e-08, weight decay 0.01), schedule coseno con 5 por ciento de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 epochs (1.622 pasos) y semilla 0. El sistema empleado fue FSDP2 con sharding completo, pesos maestros en fp32, computo en bf16, flash-attention-2 y 4 GPU H100. La perdida de validacion final en el ultimo paso sobre el split de test de 20 millones de tokens es de 1,23976 nats/token (la celda del barrido marcaba 1,23974).

## Capacidades

- Generacion de texto autoregresiva basica, heredada de Qwen3-4B-Base y ajustada al dominio statML/arxiv del corpus de CPT.
- Modelado de lenguaje y calculo de perplejidad sobre texto cientifico del area de estadistica y machine learning.
- No incluye modo de razonamiento ni etiquetas think: el entrenamiento es "thoughtless", sin fase de pensamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre preentrenamiento continuado: sirve como punto de comparacion reproducible (receta, datos, hiperparametros y semilla documentados) frente a otras celdas del barrido de tasa de aprendizaje y replay.
- Estudio de olvido catastrofico: permite medir cuanto conocimiento general de Qwen3-4B-Base se degrada tras 1.622 pasos de CPT sobre un corpus estrecho de estadistica y ML.
- Evaluacion de mezclas de datos: el 25 por ciento de replay de DCLM permite analizar el efecto de la proporcion de datos de repeticion sobre la perdida de validacion.
- Modelado de lenguaje en dominio cientifico: calculo de perplejidad y generacion de texto sobre articulos de estadistica y machine learning en formato arXiv.
- Base para experimentos posteriores de ajuste: al ser un modelo base con licencia Apache 2.0, puede usarse como inicializacion en estudios de SFT o DPO dentro de un pipeline de investigacion.
- Reproduccion de resultados: el enlace a la ejecucion de wandb y la especificacion completa de hiperparametros permiten replicar el entrenamiento con 4 GPU H100.
- Analisis de precision: al publicarse los pesos en fp32 sin casting, es util para estudiar efectos de redondeo al convertir a bf16 o a cuantizaciones de menor precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final sobre el split de test de 20 millones de tokens del corpus statML-arxiv:

| Metrica | Valor |
|---|---|
| Val loss final (nats/token, ultimo paso) | 1,23976 |
| Val loss de la celda del barrido | 1,23974 |
| Pasos de entrenamiento | 1.622 (2 epochs) |
| Tokens de entrenamiento (ventana i.i.d.) | 80 millones |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de 24 GB o superior.
- VRAM estimada en bf16: aproximadamente 8 GB para pesos, viable en GPU de consumo con 12-16 GB.
- GPU recomendadas para entrenamiento segun la model card: 4x H100 con FSDP2.
- Cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 4080 de 16 GB) si se convierte a bf16 o a cuantizaciones de 8/4 bits; la informacion proporcionada no incluye pesos GGUF ni cuantizados.
- Opciones de despliegue: al ser un transformer estandar de Qwen3, es compatible con stacks habituales como vLLM, TGI, llama.cpp u Ollama, aunque no se documenta ninguna integracion concreta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.80M-iid.statML-arxiv.best | 4.022 millones | no disponible | Apache 2.0 | CPT de 80M tokens sobre statML-arxiv con 25 por ciento de replay; val loss 1,23976 nats/token |
| Qwen/Qwen3-4B-Base | 4.022 millones | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base original del que deriva; sin CPT especifico de dominio |
| Otras celdas del barrido de JackHsieh | 4.022 millones | no disponible | Apache 2.0 | Variantes de tasa de aprendizaje y replay; esta es la mejor por val loss |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no ha pasado por etapas de alineamiento (RLHF, DPO) ni de instruccion, por lo que no debe usarse como asistente conversacional en produccion.
- Riesgo elevado de alucinacion y de generar texto plausible pero incorrecto, especialmente fuera del dominio statML/arxiv.
- El CPT sobre un corpus estrecho puede haber degradado conocimiento general y capacidades multilingues de Qwen3-4B-Base; no se documenta una evaluacion de olvido catastrofico.
- Idiomas soportados no especificados; se desconoce el comportamiento fuera del ingles cientifico.
- Longitud de contexto efectiva no documentada; los documentos de entrenamiento son de 4096 tokens.
- Pesos publicados en fp32 sin casting, lo que incrementa el tamano del repo (16,1 GB) y los requisitos de VRAM frente a una version en bf16.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no esta pensado ni validado para ello.
- Sin datos de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.80M-iid.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Ejecucion de wandb: https://wandb.ai/latent-thoughts/prestar/runs/zog13cj8
