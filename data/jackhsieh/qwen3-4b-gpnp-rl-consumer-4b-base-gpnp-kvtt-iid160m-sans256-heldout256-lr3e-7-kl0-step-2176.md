# JackHsieh/Qwen3-4B.gpnp-rl.consumer-4B-base-gpnp-kvtt-iid160M-sans256.heldout256.lr3e-7-kl0.step-2176

## Resumen
Este repositorio contiene un fine-tuning por refuerzo (RL) de Qwen3-4B publicado por Jack Hsieh como parte del proyecto TRIP ("Thoughtful Prediction for Data-Efficient Pretraining", arXiv:2612.05253). No es un asistente conversacional al uso: es un "thinker" entrenado para generar pensamientos intermedios que ayuden a un predictor de 160M de tokens (el rewarder del sistema) a predecir los siguientes 8 tokens de documentos científicos de estadística y machine learning (statML-arxiv). El modelo se usa en el ajuste de 160M tokens descrito en la sección 5.2 del artículo.

La arquitectura subyacente es la de Qwen3-4B (transformer denso, 4.022.468.096 parámetros), sobre la que se aplicó RL on-policy durante 2.176 pasos con un prompt específico (`general-paragraph-nothink-prefill.jinja`) y decodificación sin modo thinking, con temperatura 1.0 y top-p 1.0. El resultado es una mejora modesta pero medible en la pérdida de validación del predictor asociado: de 1,2254 a 1,2229 nats por token en todos los fragmentos.

Es relevante ahora porque documenta una técnica poco habitual (entrenar por RL a un modelo grande para que sirva como "profesor" de un predictor de contexto ampliado y bajo coste computacional) y porque expone de forma completamente reproducible los hiperparámetros, el prompt y los datos exactos empleados, algo poco frecuente en experimentos de RL sobre LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B); generacion maxima de 2.560 tokens durante el RL |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Tamano del repositorio | 16,1 GB |
| Modelo base | Qwen/Qwen3-4B |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B, un transformer denso de 4.022 millones de parámetros, y se somete a RL on-policy para reescribir el contenido de los pensamientos generados de forma que el predictor "warmstart" de 160M de tokens (TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv) prediga mejor los siguientes 8 tokens. El esquema de RL es RLOO con 8 muestras por prompt, 64 prompts por paso, sin normalización por desviación estándar, sin normalización por longitud y sin penalización KL, con weight decay de 0,01 y tasa de aprendizaje de 3e-7. Se aplicó una penalización por longitud de 0 hasta 512 tokens por debajo del máximo de generación y que crece linealmente hasta 0,1 en el máximo.

Los datos de entrenamiento corresponden a `train[38656:38912]` del dataset statML-arxiv.train-160M.test-20M, es decir, 256 documentos de estadística y ML de arXiv. La inferencia durante el RL usa el prompt `general-paragraph-nothink-prefill.jinja`, con thinking desactivado, temperatura 1,0, top-p 1,0 y una longitud máxima de generación de 2.560 tokens. El resultado de validación es un NLL de 1,2229 nats por token (frente a 1,2254 antes del RL), con una mejora equivalente en la vista de fragmentos submuestreados (1,2067 frente a 1,2097). La innovación clave no está en la arquitectura, sino en el uso del LLM como generador de pensamientos optimizado por RL contra la pérdida de un predictor de largo alcance, lo que conecta con la línea de "thoughtful prediction" para pretraining eficiente en datos.

## Capacidades
- Generacion de texto y de "pensamientos" intermedios como cadena de razonamiento orientada a la prediccion de los siguientes 8 tokens.
- Uso como thinker dentro del pipeline TRIP, emparejado con el predictor rewarder de 160M de tokens.
- Inferencia en transformers y compatibilidad con TGI (text-generation-inference) y endpoints compatibles.
- Soporte base de Qwen3 para generacion de codigo, matematicas y razonamiento general, aunque no se ha evaluado en esta variante.
- Multilingue: la model card declara solo ingles.
- Modo thinking: el RL se realizo con thinking desactivado; no hay evidencia de que el modo thinking este optimizado para esta tarea.

## Casos de uso
- Investigacion sobre pretraining eficiente en datos: usar el thinker junto con el predictor de 160M de tokens para experimentos que BUSCAN reducir el coste de predictor manteniendo calidad de prediccion a largo plazo; el modelo ya viene preentrenado para ello.
- Reproduccion de resultados del paper TRIP: ideal para replicar la seccion 5.2 con los hiperparametros exactos (lr 3e-7, 2.176 pasos, RLOO con 8 muestras).
- Generacion de "cadenas de pensamiento" sobre documentos cientificos: para experimentos de sumarizacion o reescritura donde se quiera un pensamiento intermedio que reduce la perplejidad del texto objetivo.
- Baseline de RL on-policy para comparar contra otros thinkers (e.g., con KL, con normalizacion de longitud) en el rango de 4B parametricos.
- Destilacion inversa: usar el thinker entrenado para etiquetar documentos statML-arxiv y entrenar un modelo mas pequeno con esos datos en un pipeline de "teacher-student".
- Analisis de comportamiento de modelos tras RL con recompensas no estandar: util como estudio de caso de como cambia el modo de generacion (thinking off) tras 2.176 pasos de RLOO sin penalizacion KL.
- Evaluacion de latencia/throughput con TGI para servir el thinker en un endpoint interno de investigacion.

## Benchmarks y rendimiento

| Metrica | Antes del RL | Despues del RL |
|---|---|---|
| Validation NLL (todos los fragmentos) | 1,2254 | 1,2229 |
| Validation NLL (submuestreo 1/32) | 1,2097 | 1,2067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son el NLL del predictor anteriormente citado.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: ~8 GB de pesos (4.022 millones de parametros x 2 bytes) mas activaciones; en la practica se necesita ~10-12 GB para secuencias largas (2.560 tokens).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio en produccion; RTX 4090 24 GB valida para inferencia con BF16 o 8-bit.
- Cabe en consumer GPU: si, en RTX 4090, RTX 3090 (24 GB) y GPUs de 12-16 GB si se cuantiza (aunque no se publican recetas de cuantizacion oficiales).
- Opciones de despliegue: transformers, TGI (text-generation-inference), endpoints compatibles. No se mencionan vLLM ni llama.cpp en la ficha, aunque deberian ser compatibles al ser un modelo Qwen3 estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JackHsieh/Qwen3-4B.gpnp-rl...step-2176 | 4.022M | no disponible | Thinker RL en TRIP | Apache-2.0 | Hugging Face (2.992 descargas) |
| Qwen/Qwen3-4B (base) | 4.022M | no disponible | Asistente general, code, reasoning | Apache-2.0 | Hugging Face |
| TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv | ~160M | no disponible | Predictor rewarder del thinker | Apache-2.0 | Hugging Face |

No se dispone de comparativa con modelos externos al proyecto TRIP en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo esta especializado como thinker para el pipeline TRIP; usarlo como asistente general probablemente rinda peor que el Qwen3-4B base.
- La mejora en NLL de validacion es pequena (0,0025 nats/token), por lo que la ganancia practica es limitada fuera de los experimentos del paper.
- El entrenamiento usa un unico corpus (statML-arxiv, 256 documentos) y, por tanto, hay sesgo hacia vocabulario y estilo de articulos cientificos de estadistica/ML.
- Solo declarado para ingles.
- El RL se ejecuto con thinking desactivado y sin penalizacion KL; el comportamiento en modo thinking no esta caracterizado.
- El prompt especifico de prefill (`general-paragraph-nothink-prefill.jinja`) y los hiperparametros deben respetarse para reproducir el rendimiento; desviarse puede degradar la calidad.
- Aunque la licencia Apache-2.0 permite uso comercial, la utilidad practica del modelo fuera de investigacion es cuestionable.
- Riesgo de alucinacion estandar en modelos de 4B; sin datos especificos de evaluacion de alucinacion.

## Enlaces
- Hugging Face: https://huggingface.co/JackHsieh/Qwen3-4B.gpnp-rl.consumer-4B-base-gpnp-kvtt-iid160M-sans256.heldout256.lr3e-7-kl0.step-2176
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Rewarder: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.160M.statML-arxiv
- Dataset: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Prompt: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.160M.statML-arxiv/blob/main/trip/general-paragraph-nothink-prefill.jinja
- W&B del proyecto: https://wandb.ai/latent-thoughts/prestar-RL
