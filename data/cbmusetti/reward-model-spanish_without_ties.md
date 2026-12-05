# cbmusetti/reward-model-spanish_without_ties

## Resumen

El modelo `cbmusetti/reward-model-spanish_without_ties` es un modelo de recompensa (reward model) de tipo pairwise para chistes en castellano, desarrollado por cbmusetti en el contexto de una tesis sobre generacion de humor con aprendizaje por refuerzo. Dado un texto de noticia y dos chistes candidatos, el modelo puntua cada uno de modo que el chiste preferido por humanos reciba una recompensa mayor. Se emplea como componente de senal de recompensa en pipelines de RLHF/RL sobre generadores de humor.

Tecnicamente es un fine-tuning del encoder `dccuchile/bert-base-spanish-wwm-cased` (BERT base en castellano, ~110 millones de parametros) con una cabeza de clasificacion por pares y una formulacion Bradley-Terry sobre preferencias estrictas, descartando los pares empatados. El modelo se distribuye como un ensemble de tres semillas (42, 43 y 44) entrenadas sobre el split de entrenamiento completo, y se carga mediante el codigo de la tesis, no directamente con `transformers`.

Su relevancia es acotada pero especifica: cubre un nicho poco atendido (evaluacion de humor en castellano) y sirve como referencia practica de como construir un reward model de dominio con un encoder pequeno y un dataset de 1408 pares de entrenamiento. No es un modelo generativo ni un LLM de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, `dccuchile/bert-base-spanish-wwm-cased`) con cabeza de clasificacion por pares y formulacion Bradley-Terry |
| Parametros totales | ~110 millones (heredados del BERT base en castellano; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan cuantizaciones) |
| Idiomas soportados | es (castellano) |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformers` sequence-classification + wrapper config propio) |

## Arquitectura y entrenamiento

El modelo parte de un encoder BERT base en castellano y anade una cabeza de recompensa que puntua pares (noticia, chiste). La variante `RewardModelWithoutTies` aplica una perdida Bradley-Terry sobre preferencias estrictas: los pares empatados se eliminan del dataset. El entrenamiento se realizo mediante busqueda de hiperparametros con Optuna (trial 81 como mejor configuracion, con objetivo cross-validado de 0.7054) y posterior reentrenamiento del ensemble final con tres semillas (42, 43, 44) sobre el split de entrenamiento completo, promediando las recompensas de los miembros.

Hiperparametros del mejor trial: `batch_size` 128, `dropout` 0.1557, `encoder_learning_rate` 3.491e-05, `head_learning_rate` 6.95e-05, `epochs` 5, `freeze_strategy` last_6 (se congelan las seis primeras capas del encoder), `layer_lr_decay` 0.9507, `scheduler_type` cosine, `warmup_ratio` 0.001637, `weight_decay` 0 y `max_length` 256. Los datos de entrenamiento son 1408 pares y los de test 954 pares, con semilla de split 42 y sin empates retenidos. No se documenta composicion del dataset mas alla del sha256 del CSV fuente.

## Capacidades

- Puntuacion de recompensa pairwise: asigna un score a cada chiste candidato dado un texto de noticia, de modo que el preferido por humanos obtiene mayor recompensa.
- Comparacion de preferencias estrictas: entrenado para discriminar entre dos opciones sin empates.
- Evaluacion de humor en castellano: dominio especifico de generacion de chistes a partir de noticias.
- Integracion en pipelines de RL: pensado como funcion de recompensa para RLHF/RL sobre un generador de humor.
- Ensemble de tres semillas: reduce varianza en la senal de recompensa promediando miembros.
- No soporta tool calling, function calling, agentes, vision ni audio.
- No es un modelo generativo: no produce texto, solo puntuaciones.

## Casos de uso

- Entrenamiento por refuerzo de generadores de humor: usar el modelo como reward model en un bucle RLHF donde el generador propone chistes para una noticia y el modelo puntua cada candidato para actualizar la politica.
- Filtrado y ranking de candidatos en produccion: dado un lote de chistes generados para una noticia, ordenar por recompensa y seleccionar el mejor antes de publicacion o revision humana.
- Evaluacion automatica de sistemas de generacion de humor: comparar dos versiones de un generador midiendo la tasa de preferencia segun el reward model sobre un conjunto de noticias fijo.
- Investigacion academica sobre humor en castellano: servir como baseline reproducible (licencia MIT, codigo publico) en experimentos de generacion de humor.
- Anotacion asistida: priorizar pares de chistes para revision humana, reduciendo el coste de anotacion al preseleccionar los candidatos mas prometedores.
- Deteccion de degradacion de calidad: monitorizar la recompensa media de un generador desplegado para detectar caidas de calidad tras cambios de modelo o de prompt.

## Benchmarks y rendimiento

Metricas del ensemble en el conjunto de test (954 pares), segun la model card:

| Modelo | non_tied_preference_accuracy | eval_loss | mean_margin |
|---|---|---|---|
| seed 42 | 0.6813 | 0.6491 | 0.7449 |
| seed 43 | 0.6562 | 0.6899 | 0.7831 |
| seed 44 | 0.6782 | 0.6605 | 0.7678 |
| media de semillas | 0.6719 | 0.6665 | 0.7653 |
| desviacion tipica | 0.01119 | 0.01716 | 0.01571 |
| ensemble | 0.6677 | 0.6561 | 0.7653 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores son especificas del dominio de humor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0.5 GB en fp32 para un BERT base (~110 M parametros); el repo ocupa 4.7 GB porque incluye los checkpoints de `best_trial/` y `ensemble/` completos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090); tambien CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de 4-6 GB.
- Opciones de despliegue: el modelo se carga mediante el codigo de la tesis (`hub_upload.load_ensemble_from_hub`), que restaura el wrapper con `max_length` y umbral de empate; al ser un checkpoint de `transformers` sequence-classification, puede servirse con TGI o scripts propios, pero requiere el wrapper para un uso correcto. No se documenta soporte en vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cbmusetti/reward-model-spanish_without_ties` | ~110 M (BERT base es) | 256 tokens | Reward model pairwise de humor en castellano | MIT | Hugging Face + repo de tesis |
| Reward models genericos en castellano | no disponible | no disponible | Preferencias generales | variable | no disponible |
| `dccuchile/bert-base-spanish-wwm-cased` (base) | ~110 M | 512 tokens | Encoder de proposito general | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo evalua chistes en castellano a partir de noticias; fuera de ese dominio su senal no es fiable.
- Dataset pequeno: 1408 pares de entrenamiento y 954 de test, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al estilo del corpus.
- Precision moderada: la exactitud de preferencia en test ronda 0.67, lejos de un uso como juez automatico de alta confianza.
- Sesgos no documentados: la model card no describe sesgos de genero, politica o cultura presentes en los chistes del corpus.
- Riesgo de recompensa mal calibrada: al usarse en RL, puede favorecer atajos del generador (chistes ofensivos o repetitivos) si no se regulariza.
- Carga no estandar: requiere el codigo de la tesis para restaurar el wrapper; no es plug-and-play con `transformers` pese a ser un checkpoint de sequence-classification.
- Licencia MIT: permite uso comercial, pero el modelo base y el dataset de origen pueden tener condiciones propias no detalladas en la model card.
- Sin soporte multilingue ni de contexto largo: `max_length` de 256 tokens limita noticias y chistes largos.
- Sin mantenimiento garantizado: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de tesis.

## Enlaces

- Hugging Face: https://huggingface.co/cbmusetti/reward-model-spanish_without_ties
- Repositorio de la tesis: https://github.com/carlos-musetti/tesis
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
