# daveokpare/medgemma-1.5-4b-healthbench-decisions

## Resumen

`daveokpare/medgemma-1.5-4b-healthbench-decisions` es un adaptador LoRA en BF16 que convierte a MedGemma 1.5 4B (basado en Gemma 3 4B multimodal) en un modelo de decisión no autoregresivo para rúbricas binarias de evaluación médica HealthBench. Lo desarrolla el usuario `daveokpare` sobre el modelo base `unsloth/medgemma-1.5-4b-it` y el dataset `daveokpare/healthbench-decisions`.

El modelo recibe una conversación médica, la respuesta de un asistente y una o varias preguntas de rúbrica con respuesta sí/no (tipo `noul`) y devuelve, en un único pase forward, probabilidades calibradas `P(yes)` para todas las preguntas. Sustituye el bucle de generación autoregresiva por una cabeza de decisión conjunta (`Clef JointSchemaHead`) de unos 61,85 millones de parámetros entrenables (1,42 % del backbone).

Es relevante porque ofrece una alternativa calibrada y barata a prometer respuestas generativas para evaluar calidad clínica: en la partición de test alcanza AUC 0,8329 y Macro F1 0,7559 a umbral 0,67 frente a una línea base de tasa constante con AUC 0,5000 y Macro F1 0,4353. El repositorio solo contiene el adaptador y la cabeza (unos 229 MB), no los pesos completos del backbone.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3 4B) con adaptador LoRA BF16 y cabeza de decisión conjunta no autoregresiva (`Clef JointSchemaHead`) |
| Parametros totales | 61,85 M entrenables en el adaptador y la cabeza (1,42 % del backbone); totales del backbone no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | `max_len: 4096` para la entrada; `head_max_len: 1024` para la cabeza de decisión |
| Tipos de cuantizacion | Adaptador en BF16 (`load_in_4bit=False` en el entrenamiento); cuantizaciones del backbone no disponibles |
| Idiomas soportados | No disponibles explícitamente; heredados de Gemma 3 (no detallados en la ficha del repositorio) |
| Licencia | No disponible (el backbone está sujeto a los términos HAI-DEF de Google; el dataset HealthBench asociado, MIT) |
| Formato de pesos | `adapter_model.safetensors`, `joint_head.safetensors`, configuraciones JSON y assets de tokenizador/processor |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/medgemma-1.5-4b-it`, un Gemma 3 4B multimodal cargado en BF16 (`load_in_4bit=False`). Sobre ese backbone se añade un adaptador LoRA con `r=16`, `lora_alpha=16` y `lora_dropout=0`, junto con una cabeza de decisión conjunta `Clef JointSchemaHead`. En vez de generar texto token a token, la cabeza emite logits por pregunta de rúbrica y, tras un escalado de temperatura, probabilidades calibradas para cada ítem `noul` en un único forward pass.

El entrenamiento usa Unsloth `FastDecisionModel` + `DecisionTrainer` con entropía cruzada suave sobre objetivos de acuerdo entre médicos. Datos: `daveokpare/healthbench-decisions` con particiones disjuntas por conversación (`train`: 10.813 respuestas y 21.872 preguntas; `validation`: 1.785 y 3.609; `test`: 1.986 y 4.018). Hiperparámetros: `max_len=4096`, `head_max_len=1024`, batch efectivo 16 (2 por dispositivo × 8 de acumulación), 2 épocas (1.352 pasos), decaimiento coseno, `warmup_steps=0.05`, `weight_decay=0.01`, LR del backbone 2e-4 y de la cabeza 1e-4, sin gradient checkpointing. La calibración posterior fija `folded_temperature=0.6906`, ajustado sobre validación y con ECE de validación de 0,0106. Cómputo: 1 × NVIDIA H100 80 GB en Modal, 29m 29s de entrenamiento (~33 min de extremo a extremo).

## Capacidades

- Clasificación y puntuación binaria de respuestas médicas frente a rúbricas `noul` (sí/no) con probabilidades calibradas `P(yes)`.
- Evaluación conjunta de varias preguntas en un solo pase forward, sin generación autoregresiva.
- Cabeza de decisión con entrada de hasta 1024 tokens (`head_max_len`) sobre un contexto de 4096 tokens.
- Modelo de decisión especializado, no de generación libre: no se describe capacidad de chat, redacción de texto ni de código en la información disponible.
- Capacidades multimodales potencialmente heredadas del backbone Gemma 3 4B, pero no documentadas en la ficha del repositorio.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Multilingüismo: no detallado en la información proporcionada.

## Casos de uso

- Evaluación automática de respuestas clínicas en pipelines de calidad: dada una conversación médico-paciente, una respuesta candidata y las preguntas de rúbrica HealthBench, el modelo devuelve `P(yes)` por pregunta para filtrar respuestas antes de revisión humana.
- Investigación en evaluación médica de LLM: usar el modelo como evaluador calibrado en experimentos que comparen modelos candidatos sobre rúbricas fijas, aprovechando la calibración por temperatura (`0.6906`).
- Auditoría retrospectiva de registros sanitarios anotados: procesar lotes de conversaciones y calcular la probabilidad de cumplimiento de cada ítem de rúbrica para priorizar casos de riesgo.
- Priorización en revisión humana: aplicar el umbral `0.67` seleccionado en validación para ordenar por probabilidad los casos con mayor probabilidad de incumplimiento y minimizar el coste de revisión.
- Análisis del acuerdo inter-médico: la evaluación por médico (8.312 juicios en test) permite estudiar casos de desacuerdo y etiquetas empatadas (0,5) para calibrar políticas de arbitraje.
- Generación de anotaciones preliminares para nuevos datasets: usar las probabilidades como etiquetas blandas para entrenar modelos derivados o para construir conjuntos de evaluación más amplios.
- Despliegue ligero en investigación: el adaptador y la cabeza ocupan unos 229 MB, lo que permite reutilizar un backbone ya alojado y añadir solo la capacidad de decisión sin replicar el modelo completo.

## Benchmarks y rendimiento

Los resultados se obtuvieron con `FastDecisionModel.predict` y `folded_temperature=0.6906`; el umbral 0,67 se eligió en validación. Las métricas ponderadas suaves tratan las etiquetas empatadas (0,5, alrededor del 20 % de las preguntas) como mitad sí y mitad no. Las métricas por médico expanden cada pregunta a un par por juicio booleano de médico.

Validación (1.785 respuestas / 3.609 preguntas / 7.476 juicios):

| Método | Log Loss ↓ | AUC ↑ | Macro F1 @ 0,50 ↑ | Macro F1 @ 0,67 ↑ |
|---|---:|---:|---:|---:|
| Tasa base constante (0,7724, suave) | 0,5412 | 0,5000 | 0,4345 | 0,4345 |
| Solo media por pregunta (suave) | 0,5043 | 0,6707 | 0,5530 | 0,6252 |
| Modelo (ponderado suave) | 0,4413 | 0,8186 | 0,7260 | 0,7399 |
| Modelo (por médico) | 0,4434 | 0,8192 | 0,7281 | 0,7415 |

Test (1.986 respuestas / 4.018 preguntas / 8.312 juicios):

| Método | Log Loss ↓ | AUC ↑ | Macro F1 @ 0,50 ↑ | Macro F1 @ 0,67 ↑ |
|---|---:|---:|---:|---:|
| Tasa base constante (0,7724, suave) | 0,5381 | 0,5000 | 0,4353 | 0,4353 |
| Solo media por pregunta (suave) | 0,4915 | 0,6942 | 0,5606 | 0,6378 |
| Modelo (ponderado suave) | 0,4164 | 0,8298 | 0,7397 | 0,7531 |
| Modelo (por médico) | 0,4152 | 0,8329 | 0,7426 | 0,7559 |

Otras métricas: suelo de entropía irreducible de etiquetas suaves de 0,1576 en validación y 0,1502 en test. Informe de calibración de Unsloth en validación: ECE 0,0106, Decision Accuracy 0,8914 (con redondeo de empates a sí, línea base siempre-sí de 0,8739) y Record Accuracy 0,7994.

## Requisitos de hardware

- Backbone base: Gemma 3 4B; el entrenamiento se realizó en BF16 sobre 1 × NVIDIA H100 80 GB, pero los requisitos de inferencia del backbone no están detallados en la ficha.
- Adaptador y cabeza: unos 229 MB en BF16, fáciles de añadir a una inferencia del backbone; el peso dominante es el backbone.
- VRAM estimada para inferencia: no disponible; con un backbone de 4B en BF16 se esperaría una decena de GB, aunque el dato concreto no figura en la información.
- GPU recomendadas: no disponibles; se menciona una H100 80 GB para entrenamiento, no para inferencia.
- Compatibilidad con GPU consumer: no confirmada; depende del backbone Gemma 3 4B y de la cuantización disponible.
- Opciones de despliegue: la ficha documenta `unsloth.FastDecisionModel.from_pretrained(..., load_in_4bit=False, dtype=torch.bfloat16)`; otros motores como vLLM, llama.cpp, Ollama o TGI no están documentados.
- Latencia y throughput: no disponibles; se indica un único pase forward para todas las preguntas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-1.5-4b-healthbench-decisions | LoRA y cabeza 61,85 M (1,42 %) sobre backbone 4B | 4096 (`head_max_len` 1024) | Decisión binaria sobre rúbricas `noul` HealthBench; AUC test 0,8329, Macro F1 @ 0,67 0,7559 | No disponible (backbone HAI-DEF) | Adaptador público en Hugging Face (0 descargas, 0 likes) |
| unsloth/medgemma-1.5-4b-it | Backbone Gemma 3 4B multimodal | No disponible | Generación de texto/visión médica (chat instructivo) | No disponible (Gemma / HAI-DEF) | público en Hugging Face |
| MedGemma 1.5 4B (Google, backbone base) | 4B | No disponible en la información | Modelo médico multimodal de propósito general | HAI-DEF | Referenciado por el adaptador |
| Otras alternativas de evaluación médica | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos referenciados en la ficha; no hay datos de benchmarks de modelos competidores en la información proporcionada.

## Limitaciones y advertencias

- Solo entrenado sobre las 30 preguntas fijas de rúbrica `noul` (sí/no) del dataset `daveokpare/healthbench-decisions`; la generalización a otras rúbricas o a otros tipos (`choice`, `score`) no se ha probado.
- Alrededor del 20 % de las etiquetas médicas de HealthBench son empates (0,5), lo que introduce un desacuerdo irreducible sustancial (suelo de entropía 0,1502 en test).
- Es un modelo de investigación y evaluación; no es una herramienta de diagnóstico clínico ni debe usarse para decisiones asistenciales sin validación adicional.
- Las probabilidades dependen de la calibración por temperatura `0.6906` ajustada en validación y del umbral 0,67 elegido en validación; aplicar otros umbrales altera el equilibrio entre precisión y exhaustividad.
- El backbone `unsloth/medgemma-1.5-4b-it` está sujeto a los términos HAI-DEF de Google; la licencia del adaptador en sí no se indica, por lo que el uso comercial debe revisarse.
- Los datos de entrenamiento derivan del fichero de meta-evaluación de HealthBench de OpenAI (licencia MIT); se debe respetar la cadena canario para evitar filtrar datos de evaluación a corpus generales.
- No se documentan sesgos específicos, idiomas efectivamente soportados ni requisitos de hardware para inferencia.

## Enlaces

- Repositorio del modelo: https://huggingface.co/daveokpare/medgemma-1.5-4b-healthbench-decisions
- Modelo base en Unsloth: https://huggingface.co/unsloth/medgemma-1.5-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/daveokpare/healthbench-decisions
- Página de modelo base MedGemma: no disponible en la información proporcionada
- Paper de HealthBench: no disponible en la información proporcionada
- Repositorio de Clef `JointSchemaHead`: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
