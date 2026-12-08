# kantipTH/physical-ai26-cup-broader-50-trajectory

## Resumen

`physical-ai26-cup-broader-50-trajectory` es una política de imitación para robótica publicada por el usuario kantipTH en Hugging Face, compatible con la librería LeRobot. Su tarea es muy concreta: predecir la trayectoria que debe seguir un brazo Franka Panda simulado para apilar un vaso azul sobre un vaso rosa en el simulador Isaac Sim. No es un modelo de lenguaje ni un transformer generativo: es un regresor de tipo ridge regression que mapea dos centroides de vasos detectados en la imagen de la cámara de muñeca y el ángulo medido de la séptima articulación a una secuencia de 595 pasos con siete objetivos de brazo y un comando de pinza.

El modelo se entrenó con 50 demostraciones del dataset `kantipTH/physical-ai26-cup-broader-50`, de las cuales 26 provienen de una máquina de estados y 24 de teleoperación por teclado. El checkpoint incluye pesos, configuración de política, configuración de entrenamiento, preprocesador de observaciones y postprocesador de acciones. El tamaño real de los pesos safetensors es de 28.592 parámetros, lo que lo convierte en un artefacto extremadamente ligero.

Su relevancia es acotada y de carácter didáctico: forma parte de un proyecto de curso de IA física y demuestra un pipeline completo de imitación, entrenamiento y evaluación en simulación. El autor reporta 24/24 ensayos exitosos en la semilla 42 y 24/24 en la semilla 43, aunque todos los arranques caen dentro de la cobertura verificada de posiciones de objetos, por lo que miden rendimiento dentro de ese dominio y no generalización fuera de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ridge regression sobre características de imagen (centroides de vasos) y ángulo articular; no es un transformer |
| Parametros totales | 28.592 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de una sola observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tarea | apilado de vasos (cup stacking) con Franka Panda simulado |
| Salida | 595 pasos × (7 objetivos de brazo + 1 comando de pinza) |
| Entrenamiento | 50 demostraciones (26 máquina de estados + 24 teleoperación) |

## Arquitectura y entrenamiento

La política no emplea una red neuronal profunda ni un transformer: según la model card, se trata de una regresión ridge que toma como entrada los dos centroides de los vasos en la imagen de la cámara de muñeca en el instante de apertura y el ángulo medido de la séptima articulación, y produce una trayectoria fija de 595 pasos con siete objetivos articulares y un comando de pinza. El entrenamiento alinea el agarre y la liberación finales entre demostraciones de distinta longitud, de modo que la política aprende una secuencia temporal normalizada.

El conjunto de entrenamiento consta de 50 demostraciones del dataset `kantipTH/physical-ai26-cup-broader-50`, combinando 26 episodios generados por una máquina de estados y 24 por teleoperación con teclado. El repositorio incluye los pesos evaluados, la configuración de política, la configuración de entrenamiento, el preprocesador de observaciones y el postprocesador de acciones. No se documentan innovaciones como decodificación especulativa, atención lineal ni mecanismos de razonamiento multi-paso; la política es determinista y específica de la tarea.

## Capacidades

- Predicción de trayectorias de apilado de vasos para un brazo Franka Panda simulado en Isaac Sim.
- Mapeo de observaciones visuales (centroides de vasos en cámara de muñeca) y propriocepción (ángulo de la séptima articulación) a comandos de brazo y pinza.
- Generación de secuencias de 595 pasos con siete objetivos articulares y un comando de pinza por paso.
- Integración con LeRobot mediante la clase personalizada `cuptrajectory`.
- Ejecución headless en GPU CUDA con múltiples entornos paralelos (`--num_envs`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Docencia y prácticas de imitación en robótica: el modelo sirve como ejemplo mínimo y reproducible de un pipeline LeRobot completo (dataset, entrenamiento, checkpoint y rollout) para cursos de IA física.
- Evaluación de políticas en simulación: permite lanzar 24 ensayos por semilla con `scripts/rollout.py` y comparar tasas de éxito entre configuraciones.
- Reproducción de experimentos: al incluir configuración de política, entrenamiento, preprocesador y postprocesador, facilita la replicación exacta de los resultados reportados.
- Prototipado de tareas de manipulación pick-and-place: la metodología de alineación de agarre y liberación entre demostraciones de distinta longitud es reutilizable para otras tareas de apilado.
- Benchmark interno de simuladores: sirve para validar la integración de Isaac Sim con LeRobot y la clase `cuptrajectory` en un entorno Linux/NVIDIA.
- Estudio de generalización limitada: útil para analizar cómo una política de regresión ridge se comporta dentro de la cobertura de posiciones verificada y dónde falla fuera de ella.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Semilla 42 (24 ensayos, 20 s por ensayo) | 24/24 apilados correctamente |
| Semilla 43 (24 ensayos, 24 arranques nuevos) | 24/24 apilados correctamente |
| Cobertura | Los 48 arranques caen dentro de la cobertura verificada de posiciones de objetos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; los pesos safetensors ocupan 28.592 parámetros, por lo que el checkpoint cabe en cualquier GPU con unos pocos cientos de MB libres, aunque el coste real lo domina el simulador Isaac Sim.
- GPU recomendadas: estación de trabajo Linux con GPU NVIDIA; el autor indica "supported Linux/NVIDIA workstation" y ejecución con `--device cuda`.
- Cabe en GPU de consumo: probablemente sí para la política en sí, pero Isaac Sim con cámaras habilitadas exige una GPU NVIDIA dedicada con suficiente VRAM; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot con el script `scripts/rollout.py` del repositorio del proyecto y la clase `cuptrajectory`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la evaluación usa 20 segundos por ensayo y `--num_envs 3` como ejemplo.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas de imitación para apilado de vasos con Franka Panda en Isaac Sim) en la información disponible.

## Limitaciones y advertencias

- Modelo altamente específico: solo predice trayectorias para apilar un vaso azul sobre uno rosa con un Franka Panda simulado; no es reutilizable para otras tareas sin reentrenamiento.
- Generalización limitada: los 48 ensayos exitosos caen dentro de la cobertura verificada de posiciones de objetos; no se reporta rendimiento fuera de esa cobertura.
- Dependencia del simulador: requiere Isaac Sim, entorno Linux/NVIDIA y la revisión concreta del repositorio del proyecto; no funciona como modelo autónomo fuera de ese stack.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Sin datos de sesgos, alucinación o multilingüismo: no aplica como modelo de lenguaje, pero tampoco se documentan análisis de robustez ante variaciones de iluminación, oclusión o cambios de cámara.
- Tamaño ínfimo (28.592 parámetros): la política es determinista y de baja capacidad; no debe esperarse adaptación a nuevos objetos o configuraciones sin nuevo entrenamiento.
- Fecha de creación futura en los metadatos (2026-12-08): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kantipTH/physical-ai26-cup-broader-50-trajectory
- Dataset de entrenamiento: https://huggingface.co/datasets/kantipTH/physical-ai26-cup-broader-50/tree/5093dea5f046ea89b9b3b52310b4eb9b5277f29b
- Implementación de la política: https://github.com/kantippayamontri/physical_ai_course_project/blob/9239c5def02d2d012410b661a90d057f193989e4/scripts/cup_trajectory.py
- Código de entrenamiento: https://github.com/kantippayamontri/physical_ai_course_project/blob/9239c5def02d2d012410b661a90d057f193989e4/experiments/train_trajectory.py
- Log de ensayos semilla 42: https://github.com/kantippayamontri/physical_ai_course_project/blob/9239c5def02d2d012410b661a90d057f193989e4/experiments/rollouts/broader-50-seed42.jsonl
- Log de ensayos semilla 43: https://github.com/kantippayamontri/physical_ai_course_project/blob/9239c5def02d2d012410b661a90d057f193989e4/experiments/rollouts/broader-50-seed43.jsonl
- Configuración del simulador: https://github.com/kantippayamontri/physical_ai_course_project/blob/9239c5def02d2d012410b661a90d057f193989e4/docs/getting_started.md
