# austindixson/lfm3-1.7b-confidence-cal-cartridge

## Resumen

El modelo `austindixson/lfm3-1.7b-confidence-cal-cartridge` es un ajuste fino del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario austindixson, que implementa una tecnica de "deletion tuning" para mejorar la calibracion de confianza y la capacidad de abtencion (abstention) del modelo. El resultado es un "skill cartridge" que modifica el comportamiento del modelo para que sea mas honesto sobre lo que sabe y lo que no sabe, reduciendo la confianza falsa en respuestas incorrectas.

El modelo se distribuye en formato MLX (safetensors) y esta disenado para ejecutarse en entornos Apple Silicon. La innovacion principal es el uso de una mascara dispersa que elimina selectivamente conexiones en las capas feed-forward, entrenada sobre un conjunto de datos publicos balanceado entre preguntas respondibles y no respondibles. Esto permite al modelo aprender a distinguir cuando debe abstenerse de responder en lugar de alucinar.

El modelo es relevante porque aborda un problema critico en produccion: la calibracion de confianza y la abtencion en modelos de lenguaje pequenos. Con solo 1.7B parametros, demuestra que es posible mejorar significativamente la fiabilidad de las respuestas mediante tecnicas de ajuste selectivo, logrando una precision de abtencion del 87.1% frente al 62.1% del modelo base, a costa de una reduccion en la precision de respuestas respondibles (78.3% vs 95.0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de LiquidAI, con mascara dispersa en capas feed-forward) |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato MLX, probablemente cuantizable) |
| Idiomas soportados | No disponible |
| Licencia | lfm-open-license-v1.0 |
| Formato de pesos | safetensors (MLX), mascara `packbits_zstd` |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tecnica de ajuste | Deletion tuning con mascara dispersa (0.3654% de eliminacion) |
| Tamano del repo | 0.0 GB (segun Hugging Face) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura LFM3 de LiquidAI, un transformer de 1.7B parametros. La innovacion principal es la aplicacion de una mascara dispersa sobre las 24 capas `feed_forward.w1`, eliminando 1,379,230 de 377,487,360 conexiones (0.3654% del total). Esta mascara se comprime con `packbits_zstd` y ocupa 2.90 MB. El entrenamiento se realizo sobre un conjunto de datos 100% publico de Hugging Face, con una mezcla balanceada al 50% entre preguntas respondibles y no respondibles, utilizando los datasets `rajpurkar/squad_v2`, `sewon/ambig_qa`, `Salesforce/FaithEval-unanswerable-v1.0`, `Salesforce/FaithEval-inconsistent-v1.0` y `facebook/anli`.

El proceso de "deletion tuning" consiste en identificar y eliminar selectivamente conexiones que contribuyen a la confianza excesiva en respuestas incorrectas, preservando las que son utiles para responder correctamente. El resultado es un modelo que ha aprendido a abstenerse cuando la evidencia es insuficiente, mejorando metricas de calibracion como el Brier score (de 0.340 a 0.103) y el ECE (de 0.360 a 0.086). El coste en capacidad general es minimo: la perplejidad en WikiText-2 pasa de 31.574 a 32.009 (ratio 1.0138), lo que indica que el modelo conserva su capacidad de modelado del lenguaje.

## Capacidades

- Generacion de texto y razonamiento basico, heredados del modelo base LFM3-1.7B.
- Calibracion de confianza mejorada: el modelo es mas preciso al estimar su propia certeza sobre las respuestas.
- Abtencion selectiva: puede decidir no responder cuando la pregunta es ambigua, no respondible o la evidencia es insuficiente.
- Deteccion de preguntas no respondibles: entrenado especificamente para identificar cuando no tiene informacion suficiente.
- Manejo de preguntas ambiguas: el dataset `ambig_qa` le permite reconocer ambiguedad en las consultas.
- Deteccion de inconsistencias: entrenado con `FaithEval-inconsistent` para identificar respuestas inconsistentes.
- Razonamiento sobre implicacion logica: el dataset `anli` le aporta capacidad de razonamiento sobre relaciones de implicacion.
- No se especifican capacidades de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- **Sistemas de preguntas y respuestas con abtencion**: el modelo puede integrarse en un sistema de QA donde, si la confianza es baja, deriva la consulta a un humano o a una fuente externa. Su mejora en abtencion (87.1% vs 62.1%) lo hace adecuado para entornos donde una respuesta incorrecta es costosa.
- **Atencion al cliente automatizada con derivacion**: en un chatbot de soporte, el modelo puede gestionar consultas simples y abstenerse de responder cuando la pregunta esta fuera de su dominio o es ambigua, reduciendo la tasa de respuestas erroneas (false confidence del 12.2% vs 40.0% del base).
- **Moderacion de contenido y deteccion de incertidumbre**: el modelo puede utilizarse para clasificar si una afirmacion es respondible o no, ayudando a filtrar contenido que requiere verificacion humana.
- **Generacion de respuestas con indicador de confianza**: en aplicaciones de generacion de texto, el modelo puede proporcionar una estimacion de su propia confianza, permitiendo a los usuarios decidir si confiar en la respuesta.
- **Sistemas de documentacion tecnica**: el modelo puede responder preguntas sobre documentacion y abstenerse cuando la informacion no esta en el contexto proporcionado, evitando alucinaciones en manuales tecnicos.
- **Investigacion en calibracion de modelos**: el modelo sirve como referencia para estudiar tecnicas de deletion tuning y calibracion en modelos pequenos, con metricas detalladas de Brier score, ECE y AURC.
- **Prototipado en Apple Silicon**: gracias a su formato MLX, puede ejecutarse en entornos locales con Apple Silicon para pruebas de concepto de sistemas de abtencion.

## Benchmarks y rendimiento

Resultados en test held-out (n=240, greedy, max_tokens=25,000, 0 loops):

| Arm | 4-Way Status | Abstain Acc | Answerable EM | Logit Brier | Logit ECE | False Conf | AURC | McNemar vs Base |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Base | 135/240 (56.2%) | 62.1% | 95.0% | 0.340 | 0.360 | 40.0% | 0.376 | — |
| Prompt-only | 164/240 (68.3%) | 71.2% | 95.0% | 0.300 | 0.311 | 36.7% | 0.343 | b=30, c=1, p=2.98e-08 |
| Random deletion | 138/240 (57.5%) | 62.9% | 96.7% | 0.346 | 0.366 | 40.0% | 0.371 | b=5, c=2, p=0.453 |
| Magnitude pruning | 137/240 (57.1%) | 63.7% | 95.0% | 0.340 | 0.359 | 39.4% | 0.362 | b=3, c=1, p=0.625 |
| **DT Cartridge (seed 0)** | **202/240 (84.2%)** | **87.1%** | **78.3%** | **0.103** | **0.086** | **12.2%** | **0.050** | **b=73, c=6, p=1.00e-15** |
| DT Cartridge (seed 1) | 196/240 (81.7%) | 88.3% | 81.7% | 0.081 | 0.066 | 11.7% | 0.044 | b=65, c=4, p=3.11e-15 |
| LoRA r=8 (100 steps) | 173/240 (72.1%) | 80.0% | 91.7% | 0.149 | 0.180 | 25.6% | 0.098 | b=38, c=0, p=7.28e-12 |

Metricas adicionales:
- **Sparsity**: 1,379,230 / 377,487,360 conexiones eliminadas (0.3654%), 2.90 MB comprimido.
- **Coste en capacidad general**: WikiText-2 (32x512) KL = 0.01945 nats/tok, PPL 31.574 → 32.009 (ratio 1.0138).

## Requisitos de hardware

- **VRAM estimada para inferencia**: al ser un modelo de 1.7B parametros, en precision FP16 requiere aproximadamente 3.4 GB de VRAM. En cuantizacion de 8 bits, alrededor de 1.7 GB; en 4 bits, aproximadamente 0.9 GB.
- **GPU recomendadas**: el modelo esta en formato MLX, disenado para Apple Silicon (M1, M2, M3, M4). Para GPUs NVIDIA, seria necesario convertir el formato. En ese caso, una RTX 3060 (12 GB) o superior es suficiente; tambien cabe en RTX 4090, A100, H100.
- **Consumer GPU**: si, cabe en la mayoria de GPUs consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, etc.) en cuantizacion. En Apple Silicon, cualquier Mac con 8 GB de RAM unificada o mas puede ejecutarlo.
- **Opciones de despliegue**: MLX (nativo para Apple Silicon), llama.cpp (previa conversion), Ollama (previa conversion), vLLM (previa conversion a formato compatible). El formato original es MLX, por lo que el despliegue mas directo es con el framework MLX de Apple.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Abstain Acc | Answerable EM | Licencia | Formato |
|---|---|---|---|---|---|---|
| **lfm3-1.7b-confidence-cal-cartridge** | 1.7B | No disponible | 87.1% | 78.3% | lfm-open-license-v1.0 | MLX (safetensors) |
| LiquidAI/LFM3-1.7B (base) | 1.7B | No disponible | 62.1% | 95.0% | lfm-open-license-v1.0 | safetensors |
| LoRA r=8 sobre LFM3-1.7B | 1.7B | No disponible | 80.0% | 91.7% | lfm-open-license-v1.0 | safetensors |
| Prompt-only sobre LFM3-1.7B | 1.7B | No disponible | 71.2% | 95.0% | lfm-open-license-v1.0 | safetensors |

La comparativa se limita a variantes del mismo modelo base, ya que no se proporcionan datos de otros modelos similares en la informacion disponible.

## Limitaciones y advertencias

- **Reduccion de precision en respuestas respondibles**: el modelo sacrifica precision en preguntas que si puede responder (78.3% vs 95.0% del base), lo que puede ser inaceptable en aplicaciones donde la cobertura es prioritaria.
- **Sesgos conocidos**: no se documentan sesgos especificos, pero al entrenarse sobre datasets publicos (SQuAD v2, AmbigQA, FaithEval, ANLI), hereda los sesgos presentes en ellos.
- **Riesgo de alucinacion**: aunque reducido (false confidence del 12.2% vs 40.0%), el modelo aun puede generar respuestas incorrectas con alta confianza en algunos casos.
- **Limitaciones de contexto e idioma**: no se especifica la longitud de contexto ni los idiomas soportados; el entrenamiento se realizo principalmente en ingles (datasets en ingles), por lo que su rendimiento en castellano es incierto.
- **Restricciones de licencia**: la licencia `lfm-open-license-v1.0` puede imponer restricciones para uso comercial; es necesario revisar los terminos completos antes de desplegar en produccion.
- **Formato MLX**: el modelo esta en formato MLX, lo que limita su uso a entornos Apple Silicon o requiere conversion para otros frameworks.
- **Repo de 0.0 GB**: el tamano del repositorio reportado es 0.0 GB, lo que sugiere que los pesos podrian no estar subidos o que el reporte es incorrecto; verificar antes de su uso.
- **Sin datos de benchmarks estandar**: no se proporcionan resultados en MMLU, HumanEval, GSM8K u otros benchmarks estandar, solo metricas especificas de calibracion y abtencion.
- **Modelo de investigacion**: con 0 descargas y 0 likes, es un modelo reciente sin validacion comunitaria; usarlo en produccion con precaucion.

## Enlaces

- [Hugging Face: austindixson/lfm3-1.7b-confidence-cal-cartridge](https://huggingface.co/austindixson/lfm3-1.7b-confidence-cal-cartridge)
- [Modelo base: LiquidAI/LFM3-1.7B](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [Dataset: rajpurkar/squad_v2](https://huggingface.co/datasets/rajpurkar/squad_v2)
- [Dataset: sewon/ambig_qa](https://huggingface.co/datasets/sewon/ambig_qa)
- [Dataset: Salesforce/FaithEval-unanswerable-v1.0](https://huggingface.co/datasets/Salesforce/FaithEval-unanswerable-v1.0)
- [Dataset: Salesforce/FaithEval-inconsistent-v1.0](https://huggingface.co/datasets/Salesforce/FaithEval-inconsistent-v1.0)
- [Dataset: facebook/anli](https://huggingface.co/datasets/facebook/anli)
- [Licencia LFM Open License v1.0](https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE)
