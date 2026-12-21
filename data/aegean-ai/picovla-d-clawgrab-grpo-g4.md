# aegean-ai/picovla-d-clawgrab-grpo-g4

## Resumen

PicoVLA-D clawgrab grpo g4 es un modelo de vision-lenguaje-accion (VLA) desarrollado por aegean-ai, afinado mediante GRPO (Group Relative Policy Optimization) sobre una politica de imitacion por comportamiento (behavioral cloning) previa. El modelo resuelve una tarea concreta de manipulacion robotica: la recogida de objetos tipo pinza o garra (clawgrab) mediante una recompensa dispersa de entrega (sparse delivery reward). El entrenamiento parte del checkpoint `aegean-ai/picovla-d-clawgrab-bc@v3` y aplica GRPO con un tamano de grupo G = 4 durante 400.000 pasos de entorno.

La relevancia de este modelo radica en que ejemplifica el uso de tecnicas de aprendizaje por refuerzo con recompensa dispersa aplicadas a politicas VLA, un campo donde la senal de recompensa es escasa y el modelo debe aprender a partir de rollouts de entorno. Los metadatos del Hub indican 915,853 parametros de pesos, lo que lo situa en la categoria de modelos ultraligeros (PicoVLA), disenados para despliegue en entornos con recursos muy limitados.

La model card documenta la configuracion completa del entrenamiento y la evolucion de metricas clave (rollout_delivery, greedy_delivery, all_delivered_share, all_failed_share) a lo largo de 402.636 pasos, lo que permite evaluar la progresion del aprendizaje. El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion), no se detalla la arquitectura interna |
| Parametros totales | 915,853 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un VLA (vision-lenguaje-accion) afinado con GRPO, un algoritmo de optimizacion de politica que agrupa rollouts (G = 4) y calcula ventajas relativas dentro de cada grupo. El entrenamiento parte de una politica de behavioral cloning (`aegean-ai/picovla-d-clawgrab-bc@v3`) y se ejecuta durante 400.000 pasos de entorno (hasta 402.636 pasos registrados) con 128 entornos paralelos (n_envs = 128), minibatch de 1024, learning rate de 1e-05, clip de 0.2, max_kl de 0.01, 4 epocas por actualizacion y temperatura de 0.5. La recompensa es una senal dispersa de entrega (sparse delivery reward) en la tarea clawgrab.

La innovacion tecnica principal es la aplicacion de GRPO con recompensa dispersa a una politica VLA de menos de un millon de parametros. La model card registra la evolucion de metricas: `greedy_delivery` pasa de 0.692 en el paso 0 a 0.796 en el paso 370.022, y `all_delivered_share` alcanza 0.594 en el paso 318.310, mientras `all_failed_share` desciende hasta 0.043 en ese mismo punto. No se detalla la composicion del dataset de entrenamiento ni si hubo tecnicas adicionales como DPO o RLHF fuera del propio GRPO.

## Capacidades

- Control de politica para manipulacion robotica en la tarea clawgrab (recogida de objetos tipo garra).
- Aprendizaje por refuerzo con recompensa dispersa mediante GRPO con grupo G = 4.
- Generacion de acciones de politica a partir de observaciones (vision-lenguaje-accion), aunque la model card no detalla las modalidades exactas de entrada.
- Evaluacion greedy y por rollout de la tasa de entrega (delivery) y de exito completo (all_delivered_share).
- No se documentan capacidades de tool calling, agentes multi-paso, generacion de texto general, codigo, matematicas ni capacidades multilingues.
- No se documenta modo de razonamiento (thinking) ni soporte de audio.

## Casos de uso

- Manipulacion robotica de recogida (clawgrab): el modelo actua como politica de control entrenada con GRPO para maximizar la tasa de entrega de objetos, adecuado por su entrenamiento especifico en recompensa dispersa de entrega.
- Investigacion en RL para VLA: sirve como referencia reproducible de un pipeline GRPO con G = 4, 128 entornos y 400.000 pasos, util para comparar hiperparametros y metricas de convergencia.
- Despliegue en robotica de bajo coste: con 915.853 parametros, el modelo es candidato para entornos embebidos o simuladores con recursos computacionales muy limitados.
- Evaluacion de politicas de imitacion frente a RL: permite comparar la politica base de behavioral cloning (`picovla-d-clawgrab-bc@v3`) con la version afinada por GRPO usando las metricas greedy_delivery y all_delivered_share.
- Generacion de datos de rollouts para entrenamiento: los rollouts del modelo pueden usarse para analizar el comportamiento de la politica en la tarea clawgrab y detectar modos de fallo (all_failed_share).
- Benchmark de algoritmos de RL: el historial de metricas por paso permite validar implementaciones de GRPO frente a los valores de referencia documentados (por ejemplo, greedy_delivery de 0.796 en el paso 370.022).

## Benchmarks y rendimiento

La model card proporciona metricas de entrenamiento (no benchmarks estandar como MMLU o HumanEval):

| steps | seconds | rollout_delivery | greedy_delivery | all_delivered_share | all_failed_share |
|---|---|---|---|---|---|
| 0 | 0 | n/a | 0.692 | n/a | n/a |
| 52826 | 69 | 0.852 | 0.718 | 0.477 | 0.0859 |
| 106648 | 135 | 0.742 | 0.734 | 0.43 | 0.0898 |
| 160226 | 213 | 0.812 | 0.756 | 0.453 | 0.0859 |
| 213168 | 292 | 0.859 | 0.748 | 0.48 | 0.0547 |
| 266332 | 368 | 0.75 | 0.794 | 0.508 | 0.0625 |
| 318310 | 444 | 0.852 | 0.78 | 0.594 | 0.043 |
| 370022 | 521 | 0.758 | 0.796 | 0.543 | 0.0703 |
| 402636 | 567 | 0.789 | 0.762 | 0.512 | 0.0875 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 915.853 parametros, el modelo es ultraligero y cabe en cualquier GPU consumer, aunque no se documenta el pico de memoria real.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) seria suficiente, pero no hay datos confirmados.
- Cabe en consumer GPU: si, por el numero de parametros (menos de 1 millon), aunque no se detalla la memoria de inferencia exacta.
- Opciones de despliegue: no disponible; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo pertenece a la familia PicoVLA de aegean-ai; el checkpoint base documentado es `aegean-ai/picovla-d-clawgrab-bc@v3` (behavioral cloning), pero no se incluyen sus especificaciones completas ni metricas comparativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| picovla-d-clawgrab-grpo-g4 | 915,853 | no disponible | greedy_delivery 0.796 (paso 370.022) | apache-2.0 | Hugging Face |
| picovla-d-clawgrab-bc@v3 | no disponible | no disponible | no disponible | no disponible | referenciado como checkpoint base |
| Otros modelos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinacion: no aplica de forma directa a una politica de control, pero no se documenta comportamiento fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas ni longitud de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales.
- Caveat para produccion: el modelo esta especializado en la tarea clawgrab y no se documenta su generalizacion a otras tareas de manipulacion; las metricas de exito completo (all_delivered_share) se situan en torno a 0.512-0.594, lo que implica una tasa de fallo no trivial.
- El checkpoint final (paso 402.636) muestra un descenso de greedy_delivery (0.762) respecto al mejor valor registrado (0.796 en el paso 370.022), por lo que conviene evaluar que checkpoint usar en produccion.
- No se documenta el pipeline de inferencia ni el formato de observaciones/acciones esperado, lo que dificulta la integracion directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aegean-ai/picovla-d-clawgrab-grpo-g4
- Pagina de la leccion (book page): https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Checkpoint base referenciado: aegean-ai/picovla-d-clawgrab-bc@v3 (no se proporciona URL directa en la informacion disponible)
