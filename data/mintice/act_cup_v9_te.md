# MintIce/act_cup_v9_te

## Resumen

ACT v9 + temporal ensembling es una política de imitación para robótica manipulativa desarrollada por el usuario MintIce como proyecto de curso. Implementa la arquitectura Action Chunking Transformer (ACT) sobre un brazo Franka Panda simulado en Isaac Sim, entrenada para la tarea de apilar vasos (cup-stacking). El modelo se distribuye en formato safetensors a través de la librería LeRobot y cuenta con 51.673.736 parámetros.

La versión v9 se entrenó sobre el dataset MintIce/cup_v9, compuesto por 371 episodios (la versión v8 más 87 demostraciones de transporte largo), durante 90.000 pasos con batch 16 y semilla de entrenamiento 1000. En inferencia emplea temporal ensembling con coeficiente 0,01, n_action_steps=1 y chunk_size=100, lo que permite agregar predicciones de múltiples chunks de acción para producir trayectorias más estables.

Su relevancia radica en que documenta un resultado de éxito muy alto (649/650 episodios en seis semillas de evaluación) en una tarea de manipulación simulada, y sirve como referencia reproducible para quienes trabajan con ACT, LeRobot e Isaac Sim en proyectos de aprendizaje por imitación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una arquitectura de aprendizaje por imitación basada en transformer que predice chunks de acciones futuras en lugar de una sola acción por paso. El modelo aprende una política que, dado el estado de observación (imágenes de cámara y estado del robot), genera una secuencia de 100 acciones (chunk_size=100). En inferencia se aplica temporal ensembling con coeficiente 0,01 y n_action_steps=1, técnica que combina las predicciones de varios chunks solapados para reducir la varianza y suavizar la trayectoria ejecutada.

El entrenamiento se realizó sobre el dataset MintIce/cup_v9, con 371 episodios que incluyen las demostraciones de la versión v8 más 87 episodios de transporte largo. Se entrenó durante 90.000 pasos con batch de 16 y semilla 1000. La tarea se ejecuta sobre un Franka Panda en el simulador Isaac Sim. No se dispone de información sobre la composición detallada del dataset, el número total de tokens o frames, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto de imitación).

## Capacidades

- Generación de chunks de acción de hasta 100 pasos para control de un brazo Franka Panda en simulación.
- Ejecución de la tarea de apilar vasos (cup-stacking) con transporte largo de objetos.
- Inferencia con temporal ensembling para estabilizar la política.
- Integración con el ecosistema LeRobot para carga y despliegue.
- Entrenamiento y evaluación en Isaac Sim.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni multilingüismo; es una política de robótica específica de tarea.

## Casos de uso

- Reproducción de experimentos de aprendizaje por imitación: el modelo sirve como política de referencia para validar pipelines de ACT con LeRobot en tareas de apilado de vasos, gracias a su tasa de éxito documentada de 649/650 episodios.
- Evaluación de temporal ensembling: permite comparar el efecto del coeficiente 0,01 y n_action_steps=1 frente a la ejecución sin ensembling en la misma tarea y semillas.
- Benchmark de manipulación en Isaac Sim: útil como línea base para comparar nuevas políticas (por ejemplo, variantes de ACT o métodos de difusión) en el mismo entorno simulado.
- Desarrollo de pipelines de robótica con LeRobot: el formato safetensors y la integración con LeRobot facilitan cargar la política en scripts de evaluación y despliegue.
- Estudio de transporte largo: los 87 episodios adicionales de transporte largo permiten analizar el comportamiento de la política en trayectorias extendidas.
- Docencia y proyectos de curso: el repositorio de origen (physical-ai26-course-project) y las versiones previas v4 y v8 ofrecen una progresión documentada para enseñar iteración sobre políticas de imitación.
- Validación de robustez entre semillas: las evaluaciones en semillas 2026, 2027, 2028, 2029, 42, 31 y 7 permiten estudiar la variabilidad de la política ante cambios de inicialización.

## Benchmarks y rendimiento

Resultados de éxito reportados en la model card (tasa de éxito por semilla de evaluación):

| Semilla | Éxito |
|---|---|
| 2027 | 100/100 |
| 2028 | 100/100 |
| 2029 | 100/100 |
| 42 | 50/50 |
| 31 | 100/100 |
| 7 | 100/100 |
| 2026 | 99/100 |
| Total | 649/650 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de una política de robótica y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (repo de 0,2 GB), la huella en memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque la simulación en Isaac Sim requiere una GPU con soporte para RTX (los requisitos de Isaac Sim no se detallan en la ficha).
- Cabe en GPU consumer: sí, por el tamaño del modelo; los requisitos reales vendrán determinados por el simulador Isaac Sim y el renderizado.
- Opciones de despliegue: LeRobot (librería declarada), con pesos en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MintIce/act_cup_v9_te | 51.673.736 | no aplica | 649/650 en 7 semillas | no disponible | Hugging Face (LeRobot) |
| MintIce/act_cup_v8_te | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| MintIce/act_cup_v4_te | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |

Las versiones v8 y v4 son las referencias directas del autor (versión previa y política de referencia, respectivamente). No se dispone de datos de parámetros ni de rendimiento de esas versiones en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica de tarea (apilado de vasos con Franka Panda en Isaac Sim); no generaliza a otras tareas ni a robots reales sin validación adicional.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión general, tool calling ni multilingüismo.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El rendimiento se ha medido únicamente en simulación (Isaac Sim) sobre semillas concretas; el gap sim-to-real no está evaluado.
- La tasa de éxito de 99/100 en la semilla 2026 indica que existe al menos un fallo documentado, aunque el resto de semillas alcanzan el 100 %.
- El modelo depende de la configuración exacta de inferencia (temporal_ensemble_coeff=0,01, n_action_steps=1, chunk_size=100); cambiar estos parámetros puede alterar el rendimiento.
- El dataset de entrenamiento (371 episodios) es pequeño y específico; el sesgo hacia las condiciones de esas demostraciones es probable.
- No hay información sobre sesgos, alucinación (no aplica) ni restricciones adicionales más allá de la licencia no especificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MintIce/act_cup_v9_te
- Dataset: https://huggingface.co/datasets/MintIce/cup_v9
- Versión previa: https://huggingface.co/MintIce/act_cup_v8_te
- Política de referencia: https://huggingface.co/MintIce/act_cup_v4_te
- Repositorio de código: https://github.com/SoWiEee/physical-ai26-course-project
