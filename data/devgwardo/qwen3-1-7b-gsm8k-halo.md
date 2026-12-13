# DevGwardo/qwen3-1.7b-gsm8k-halo

## Resumen

Qwen3-1.7B GSM8K Halo es un ajuste fino del modelo Qwen/Qwen3-1.7B desarrollado por DevGwardo para la competicion White Circle Halo (pista `ft-hf`). El modelo parte de la arquitectura Qwen3 de 1.720 millones de parametros y se ha post-entrenado especificamente para mejorar el razonamiento matematico sobre el conjunto de datos GSM8K, manteniendo el resto de capacidades del modelo base.

El entrenamiento se realizo en una sola GPU NVIDIA H200 SXM mediante la herramienta WhiteCircle Halo 1.3.0, aplicando un pipeline de dos etapas: primero un SFT con LoRA sobre muestras on-policy (variante STaR), y despues un DPO con pares de longitud emparejada. El objetivo era aumentar la precision en problemas aritmeticos de varios pasos y reducir la tasa de truncamiento de las respuestas.

El resultado es una mejora de +4,30 puntos en GSM8K test (de 77,41% a 81,70% con 3 semillas) y una reduccion de la tasa de truncamiento del 4,12% al 1,84%, sin degradacion significativa en IFEval. Es un modelo de investigacion orientado a competicion, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 de 1.7B parametros, un transformer decoder-only con atencion por causalidad. El post-entrenamiento se realizo sobre el split de entrenamiento de `openai/gsm8k`, excluyendo 500 filas de desarrollo y 4 coincidencias casi exactas de 13-gramas con el conjunto de test para evitar filtracion.

El pipeline consta de dos etapas. La primera es un SFT con LoRA sobre muestras on-policy tipo STaR: se muestrearon k=4 respuestas del modelo base sobre 3.500 prompts limpios, se conservaron 1.569 completaciones correctas (los 745 problemas Goldilocks de frontera mas 824 filas de replay con todas las respuestas correctas) y se entreno una LoRA durante 1 epoca con r=32, alpha=64, use_rslora=true y lr=1e-5. La segunda etapa es un DPO on-policy con pares emparejados en longitud: se muestrearon k=4 respuestas del modelo de la etapa 1 sobre 3.469 prompts limpios disjuntos, se generaron 700 pares (chosen = la respuesta correcta mas corta, rejected = la respuesta incorrecta de longitud mas cercana) y se entreno durante 1 epoca con beta=0.1 y lr=5e-6.

## Capacidades

- Generacion de texto y razonamiento aritmetico de varios pasos, optimizado para problemas tipo GSM8K.
- Razonamiento matematico con cadenas de pensamiento (el modelo base Qwen3 soporta modo thinking, aunque la evaluacion reportada se hizo con `enable_thinking=false`).
- Generacion de codigo y tareas generales de lenguaje heredadas del modelo base Qwen3-1.7B.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente en este ajuste).
- Capacidades multilingues heredadas del modelo base (idiomas concretos no disponibles en la informacion proporcionada).
- No se documentan capacidades de vision ni audio en este ajuste.

## Casos de uso

- Evaluacion comparativa de tecnicas de post-entrenamiento: el modelo sirve como referencia reproducible de un pipeline SFT+DPO on-policy sobre un modelo pequeno, util para investigadores que quieran replicar o contrastar el metodo.
- Razonamiento aritmetico en produccion de baja latencia: con 1.7B parametros puede desplegarse en GPUs de consumo para resolver problemas de matematicas de varios pasos con una precision cercana al 82% en GSM8K.
- Generacion de explicaciones paso a paso en tutoria educativa: el ajuste DPO prioriza respuestas correctas y mas cortas, lo que reduce la verbosidad en explicaciones matematicas.
- Sistemas de verificacion de calculos: integrado en pipelines donde se necesita resolver y justificar operaciones aritmeticas encadenadas con menor tasa de truncamiento (1,84%).
- Base para nuevos ajustes especializados: al ser un modelo pequeno con licencia Apache 2.0, puede servir como punto de partida para fine-tunes en dominios matematicos o cientificos.
- Experimentacion en entornos con recursos limitados: su tamano permite iterar rapidamente en una sola GPU, comparando variantes de SFT, DPO o RL sin grandes infraestructuras.
- Benchmarking de tecnicas de alineacion: util para medir el impacto de DPO con pares emparejados en longitud frente a otras estrategias de preferencia.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre `openai/gsm8k` test split (n=1.319, `enable_thinking=false`):

| Metrica | Qwen3-1.7B base | Qwen3-1.7B GSM8K Halo | Delta |
|---|---|---|---|
| GSM8K test 3 semillas (42, 43, 44; T=0.6) | 77,41% | 81,70% (81,43 / 81,50 / 82,18) | +4,30 pts (IC 95%: +2,80 a +5,79) |
| GSM8K test greedy (T=0.0) | 77,41% (1021/1319) | 81,58% (1076/1319) | +4,17 pts |
| Tasa de truncamiento (3 semillas) | 4,12% | 1,84% | −2,28 pts |
| IFEval strict (n=404, greedy) | 67,08% | 67,57% | +0,50 pts |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: alrededor de 1,8 GB de pesos; en 4 bits: alrededor de 0,9 GB (estimaciones teoricas, no verificadas en la informacion disponible).
- GPU recomendadas: NVIDIA H200 SXM (usada en el entrenamiento), A100, H100. Para inferencia basta con GPUs de consumo como RTX 3090, RTX 4090 o RTX 4060 Ti de 16 GB.
- Cabe en GPUs de consumo: si, en la mayoria de modelos con 8 GB o mas de VRAM en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers (segun formatos disponibles; solo se confirma safetensors en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B GSM8K Halo | 1,72B | no disponible | 81,70% (3 semillas) | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,72B | no disponible | 77,41% | Apache 2.0 | Hugging Face |
| Otros modelos de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo orientado a competicion e investigacion: no hay evidencia de validacion en produccion ni de robustez fuera de GSM8K.
- Riesgo de sobreajuste al formato y distribucion de GSM8K; el rendimiento en otros dominios matematicos o de razonamiento no esta documentado.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen3-1.7B.
- Riesgo de alucinacion: presente como en cualquier LLM; el ajuste no lo elimina, solo mejora la precision en aritmetica de varios pasos.
- La evaluacion reportada usa `enable_thinking=false`; el comportamiento con modo thinking activado no esta documentado.
- Idiomas soportados no especificados; el ajuste se entreno sobre GSM8K, que es predominantemente en ingles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin descargas ni likes en el momento de la consulta; comunidad practicamente inexistente, lo que limita la validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DevGwardo/qwen3-1.7b-gsm8k-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/DevGwardo/halo-gsm8k-qwen3-dataset
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Codigo (rama ft-hf): https://github.com/DevGwardo/halo/tree/ft-hf
- Writeup Space: https://huggingface.co/spaces/DevGwardo/halo-cfbench-qwen3-writeup
