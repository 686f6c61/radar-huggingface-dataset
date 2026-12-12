# cbmusetti/reward-model-english_without_ties

## Resumen

El modelo `reward-model-english_without_ties` es un modelo de recompensa (reward model) de tipo pairwise desarrollado por cbmusetti en el contexto de una tesis sobre generacion de humor mediante aprendizaje por refuerzo. Su funcion es puntuar pares de chistes candidatos ante una misma noticia, de modo que el chiste que los humanos prefirieron reciba una recompensa mayor. Se construye sobre `google-bert/bert-base-uncased` y se entrena con una formulacion Bradley-Terry sobre preferencias estrictas, descartando los pares empatados.

El modelo resuelve un problema concreto dentro de un pipeline de RLHF: disponer de una funcion de recompensa automatica y reproducible para guiar la generacion de chistes. No es un modelo generativo, sino un clasificador de secuencias que devuelve una puntuacion escalar por par (noticia, chiste). Su relevancia es acotada y experimental: cuenta con cero descargas y cero likes en Hugging Face, y esta pensado como artefacto de investigacion reproducible, no como componente de produccion general.

El repositorio incluye dos variantes: `best_trial/` (el mejor trial de Optuna, con validacion cruzada) y `ensemble/` (el modelo final, con tres semillas y recompensas promediadas). El tamano del repositorio es de 6.0 GB, aunque el modelo base BERT es mucho menor; el peso corresponde probablemente a los multiples checkpoints y al ensemble.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con cabeza de clasificacion de secuencias para reward modeling pairwise (Bradley-Terry) |
| Parametros totales | no disponible (base: BERT-base, ~110 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length` de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint de `transformers` + wrapper config) |

## Arquitectura y entrenamiento

La arquitectura parte de `google-bert/bert-base-uncased`, un transformer encoder, al que se anade una cabeza de clasificacion de secuencias que produce una puntuacion de recompensa. El modelo se entrena con una formulacion Bradley-Terry sobre preferencias estrictas: los pares empatados se eliminan del dataset. La variante se denomina `RewardModelWithoutTies`. La entrada combina la noticia y el chiste candidato, con una longitud maxima de 256 tokens.

El entrenamiento se optimizo mediante Optuna. El mejor trial (numero 9) obtuvo un objetivo validado de 0.581 con `batch_size` 128, `dropout` 0.1591, `encoder_learning_rate` 3.422e-05, `head_learning_rate` 4.117e-05, 9 epocas, `freeze_strategy` `last_6`, `layer_lr_decay` 0.8642, scheduler lineal, `warmup_ratio` 0.02265 y `weight_decay` 0. El conjunto de datos consta de 2791 pares de entrenamiento y 1867 de test, con semilla de particion 42 y sin empates. El modelo final es un ensemble de tres miembros (semillas 42, 43 y 44) con recompensas promediadas.

## Capacidades

- Puntuacion pairwise de chistes: dada una noticia y dos chistes candidatos, asigna una recompensa a cada uno.
- Modelado de preferencias humanas estrictas (sin empates) mediante Bradley-Terry.
- Uso como funcion de recompensa en pipelines de RLHF para generacion de humor.
- Capacidad de ensemble: promedio de recompensas de tres miembros entrenados con semillas distintas.
- Solo ingles.
- No soporta tool calling ni function calling.
- No es un modelo generativo: no produce texto, solo puntuaciones.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Entrenamiento por refuerzo de generadores de chistes: el modelo actua como reward model en un bucle RLHF, puntuando los chistes generados ante una noticia y guiando la politica del generador hacia respuestas preferidas por humanos.
- Filtrado de candidatos en generacion de humor: dado un lote de chistes generados para una misma noticia, el modelo ordena por recompensa y permite seleccionar el mejor candidato antes de publicarlo.
- Evaluacion automatica de sistemas de humor: se usa como metrica de preferencia para comparar dos generadores de chistes sin necesidad de anotacion humana continua.
- Investigacion academica reproducible: sirve como artefacto de referencia para estudiar reward models en dominios creativos, con hiperparametros y particiones documentadas.
- Seleccion de datos sinteticos: puntuar pares generados para descartar candidatos de baja recompensa antes de incorporarlos a un dataset de entrenamiento supervisado.
- Experimentos de alineacion con preferencias: permite estudiar el efecto de eliminar empates en el entrenamiento de reward models y comparar con variantes con empates.
- Prototipado de sistemas de recomendacion de contenido humoristico: ordenar chistes candidatos por preferencia estimada en un entorno controlado y de bajo coste.

## Benchmarks y rendimiento

Metricas del conjunto de test del ensemble (proporcionadas en la model card):

| Modelo | `non_tied_preference_accuracy` | `eval_loss` | `mean_margin` |
|---|---|---|---|
| `RewardModelWithoutTies_seed_42` | 0.5528 | 0.7579 | 0.1609 |
| `RewardModelWithoutTies_seed_43` | 0.5629 | 0.7061 | 0.1371 |
| `RewardModelWithoutTies_seed_44` | 0.5512 | 0.785 | 0.1498 |
| Media de semillas | 0.5556 | 0.7497 | 0.1493 |
| Desviacion tipica de semillas | 0.005218 | 0.0327 | 0.009725 |
| `RewardModelWithoutTies_ensemble` | 0.5629 | 0.7289 | 0.1493 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no es generativo y esas metricas no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-base ronda los 110 M de parametros, por lo que en fp32 ocupa aproximadamente 0.44 GB y en fp16 unos 0.22 GB; el ensemble de tres miembros triplica esa cifra (aprox. 1.3 GB en fp32).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluida una GTX 1660 o superior; para lotes grandes se recomienda RTX 3090, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM para el ensemble.
- Opciones de despliegue: la model card indica cargar mediante el codigo de la tesis (`hub_upload.load_ensemble_from_hub` y `load_best_trial_from_hub`), que restaura el wrapper. Al ser un checkpoint de `transformers`, tambien puede cargarse con `transformers` directamente, y desplegarse con TGI o vLLM si se adapta la cabeza de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `cbmusetti/reward-model-english_without_ties` | ~110 M (BERT-base) | 256 | MIT | Hugging Face, 0 descargas | Reward model pairwise para chistes, solo ingles |
| Reward models genericos basados en BERT (p. ej. variantes de `bert-base-uncased` afinadas para preferencias) | ~110 M | 512 | variable | Hugging Face | No disponible comparativa directa publicada |
| Reward models basados en LLM (p. ej. variantes de 7B afinadas con RLHF) | 7 B o mas | 4k-32k | variable | Hugging Face | Mayor coste computacional y mayor capacidad general, pero no especializados en humor |

No se dispone de comparativas publicadas con alternativas equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no es multilingue.
- La precision de preferencia en test es baja (0.5629 en el ensemble), apenas por encima del azar, lo que limita su fiabilidad como reward model.
- Entrenado exclusivamente sobre pares de chistes vinculados a noticias; no generaliza a otros dominios sin reentrenamiento.
- Los pares empatados se descartaron, por lo que el modelo no modela indiferencia entre candidatos.
- Ventana de contexto limitada a 256 tokens, insuficiente para noticias o chistes largos.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero la puntuacion puede ser poco calibrada fuera de la distribucion de entrenamiento.
- Licencia MIT permite uso comercial, pero el modelo es un artefacto de tesis con cero descargas y sin validacion externa; no se recomienda en produccion sin evaluacion adicional.
- El repositorio ocupa 6.0 GB por los multiples checkpoints y el ensemble, lo que complica su distribucion.
- Requiere el codigo de la tesis para restaurar el wrapper correctamente; la carga directa con `transformers` puede perder la configuracion exacta (longitud maxima, umbral de empates).

## Enlaces

- Hugging Face: https://huggingface.co/cbmusetti/reward-model-english_without_ties
- Repositorio de la tesis: https://github.com/carlos-musetti/tesis
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
