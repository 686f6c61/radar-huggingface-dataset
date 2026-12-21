# aegean-ai/minivla-clawgrab-grpo-g16

## Resumen

PicoVLA-D fine-tuned es un modelo de visión-lenguaje-acción (VLA) desarrollado por aegean-ai, obtenido mediante ajuste fino con GRPO (Group Relative Policy Optimization) sobre la política de imitation learning (behavioral cloning) `aegean-ai/picovla-d-clawgrab-bc@v3`. El modelo está especializado en una tarea concreta de manipulación robótica: la recogida de objetos dispersos ("clawgrab") medida mediante una recompensa dispersa de entrega (sparse delivery reward).

El entrenamiento se realizó con GRPO con un tamaño de grupo G = 16 durante 400.000 pasos de entorno, con un learning rate de 1e-05, clip de 0.2, 4 épocas por actualización, minibatch de 1024 y 128 entornos en paralelo. Se trata de un modelo de muy pequeño tamaño (los metadatos del Hub indican 915.853 parámetros en los pesos, aunque el tamaño del repositorio figura como 0.0 GB), lo que lo orienta a experimentación en robótica y aprendizaje por refuerzo más que a despliegue generalista.

Su relevancia radica en que documenta de forma transparente el proceso de RL sobre una política VLA con recompensa dispersa, incluyendo la curva de entrenamiento completa (rollout_delivery, greedy_delivery, all_delivered_share, all_failed_share) y la configuración exacta de hiperparámetros, lo que lo convierte en un caso de estudio reproducible para investigadores que trabajan en fine-tuning de políticas robóticas con GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 915.853 (segun metadatos de pesos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una política de behavioral cloning (`aegean-ai/picovla-d-clawgrab-bc@v3`) y se ajusta con GRPO, un algoritmo de optimización de política basado en grupos. La configuración de entrenamiento documentada incluye: algoritmo GRPO, clip de 0.2, 4 épocas, evaluación cada 8 iteraciones, tamaño de grupo G = 16, learning rate de 1e-05, restricción de KL máxima de 0.01, 400.000 pasos máximos, minibatch de 1024, 128 entornos paralelos, semilla 7 y temperatura de muestreo de 0.5. La recompensa utilizada es una recompensa dispersa de entrega (sparse delivery reward), lo que implica que la señal de refuerzo solo se obtiene cuando se completa la tarea de entrega.

La curva de entrenamiento registrada muestra la evolución de `rollout_delivery` (tasa de entrega con muestreo), `greedy_delivery` (tasa de entrega con política greedy), `all_delivered_share` (proporción de episodios con todos los objetos entregados) y `all_failed_share` (proporción de episodios con fallo total). El punto de partida (paso 0) tiene un `greedy_delivery` de 0.692. A lo largo de los 404.951 pasos registrados, el `greedy_delivery` alcanza su máximo de 0.752 en el paso 163.607 y decae posteriormente hasta 0.576 en el paso 404.951, mientras que `all_failed_share` sube hasta 0.219 en el último registro. Esto sugiere que el ajuste con GRPO produjo una mejora inicial moderada seguida de inestabilidad y degradación en las últimas fases del entrenamiento.

## Capacidades

- Control robótico para tareas de manipulación tipo "clawgrab" (recogida y entrega de objetos) en entornos simulados.
- Política de acción condicionada por observaciones visuales y de estado del entorno (VLA).
- Aprendizaje por refuerzo con recompensa dispersa mediante GRPO.
- Evaluación dual: muestreo con temperatura 0.5 (`rollout_delivery`) y política greedy (`greedy_delivery`).
- Soporte de entrenamiento paralelo en 128 entornos.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: el modelo sirve como referencia reproducible de un pipeline GRPO sobre una política VLA, con hiperparámetros y curva de entrenamiento completos, útil para comparar algoritmos de RL en tareas de manipulación con recompensa dispersa.
- Reproducción de experimentos de fine-tuning VLA: la configuración documentada (G = 16, lr 1e-05, clip 0.2, 400.000 pasos) permite replicar el ajuste sobre la política base `picovla-d-clawgrab-bc@v3` y validar los resultados de entrega reportados.
- Estudio de estabilidad de GRPO en recompensas dispersas: la curva de entrenamiento muestra degradación del `greedy_delivery` tras el paso 163.607, lo que permite analizar fenómenos de colapso de política y ajustar regularización KL o tasas de aprendizaje.
- Evaluación de políticas robóticas en entornos simulados: el modelo puede cargarse para medir `rollout_delivery`, `greedy_delivery`, `all_delivered_share` y `all_failed_share` en el mismo entorno de entrenamiento y comparar contra la política de behavioral cloning de partida.
- Docencia y formación en VLA y RL: el modelo acompaña a una página de libro (`aegean.ai/aiml-common/lectures/vla/grpo-vla`) y puede usarse como ejemplo práctico en cursos sobre visión-lenguaje-acción y optimización de políticas.
- Prototipado de bajo coste: con 915.853 parámetros y pesos en safetensors, el modelo es ligero y adecuado para experimentación en hardware modesto, aunque no se documentan requisitos de inferencia.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las métricas de entrenamiento reportadas en la model card:

| Pasos | Segundos | rollout_delivery | greedy_delivery | all_delivered_share | all_failed_share |
|---|---|---|---|---|---|
| 0 | 0 | n/a | 0.692 | n/a | n/a |
| 54878 | 74.7 | 0.867 | 0.736 | 0.0938 | 0.0781 |
| 108838 | 147 | 0.75 | 0.748 | 0.141 | 0.0781 |
| 163607 | 216 | 0.734 | 0.752 | 0.125 | 0.156 |
| 217434 | 290 | 0.797 | 0.74 | 0.125 | 0.0312 |
| 270306 | 364 | 0.562 | 0.736 | 0.188 | 0.0312 |
| 322628 | 433 | 0.812 | 0.702 | 0.172 | 0.0469 |
| 376958 | 506 | 0.641 | 0.602 | 0.156 | 0.109 |
| 404951 | 540 | 0.5 | 0.576 | 0.0312 | 0.219 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 915.853 parámetros en safetensors, el modelo es muy ligero y probablemente quepa en cualquier GPU consumer, pero no se documentan requisitos oficiales.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente, aunque el tamaño de parámetros sugiere que sí sería viable.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama, TGI ni a un entorno de simulación concreto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas VLA de muy pequeño tamaño ajustadas con RL, pero no se aportan alternativas ni métricas cruzadas con otros modelos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-grpo-g16 | 915.853 | no disponible | greedy_delivery max 0.752 (paso 163607) | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento decae en las últimas fases del entrenamiento: `greedy_delivery` baja de 0.752 (paso 163.607) a 0.576 (paso 404.951) y `all_failed_share` sube a 0.219, lo que indica inestabilidad de la política final.
- La recompensa es dispersa y específica de la tarea "clawgrab"; el modelo no generaliza a otras tareas de manipulación sin reentrenamiento.
- No se documentan idiomas, contexto ni capacidades de lenguaje natural; no debe asumirse comportamiento conversacional.
- No se especifica el entorno de simulación ni la arquitectura base, lo que dificulta la reproducibilidad completa.
- El tamaño del repositorio figura como 0.0 GB y los parámetros de pesos (915.853) son inusualmente bajos para un VLA, por lo que conviene verificar la integridad de los pesos antes de usarlos en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se aportan garantías de robustez ni de seguridad en entornos reales.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no se documentan evaluaciones de seguridad ni de robustez de la política.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-grpo-g16
- Página del libro / lección: https://aegean.ai/aiml-common/lectures/vla/grpo-vla
- Política base de behavioral cloning: aegean-ai/picovla-d-clawgrab-bc@v3 (referenciada en la model card; no se proporciona URL directa)
