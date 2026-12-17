# kobayashi1225/my_policy_record-test_21

## Resumen

`kobayashi1225/my_policy_record-test_21` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT) y distribuida a través de la librería LeRobot de Hugging Face. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Está asociado a un robot de tipo `so_follower` con dos cámaras (`arm` y `side`) y una tarea concreta: "Pick up cube".

El repositorio ocupa 0,2 GB y contiene 51.668.614 parámetros en formato safetensors. La política consume el estado del robot (vector de 6 dimensiones) y dos imágenes RGB de 240x320 píxeles, y produce un vector de acción de 6 dimensiones. Se entrenó durante 50.000 pasos con un batch size de 8, optimizador AdamW y una tasa de aprendizaje de 1e-5 sobre un dataset de 31 episodios y 30.995 fotogramas a 30 FPS.

Su relevancia es acotada: se trata de un artefacto experimental de un usuario individual, sin resultados de evaluación publicados, orientado a reproducir una tarea específica de recogida de un cubo. Es útil como ejemplo reproducible del flujo de entrenamiento e inferencia de LeRobot con ACT, pero no como política generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice secuencias cortas de acciones (chunks) condicionadas por observaciones visuales y propioceptivas. El modelo combina un codificador visual para las dos cámaras (`observation.images.arm` y `observation.images.side`, ambas de 3x240x320) con un codificador del estado del robot (`observation.state`, vector de 6 componentes) y un decodificador transformer que genera el chunk de acciones (`action`, vector de 6 componentes). La predicción por chunks mitiga el problema de cambio de distribución en imitación y suele mejorar la tasa de éxito frente a políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.5.2 durante 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset de origen es `kobayashi1225/record-test_21_20261217_163046`, con 31 episodios, 30.995 fotogramas a 30 FPS y la tarea "Pick up cube". No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales fuera de ese dataset.

## Capacidades

- Generación de acciones robóticas en forma de chunks a partir de observaciones visuales y de estado.
- Control de un robot `so_follower` con dos cámaras (`arm` y `side`) y vector de estado de 6 dimensiones.
- Ejecución de una tarea de manipulación concreta: "Pick up cube".
- Aprendizaje por imitación a partir de datos de teleoperación.
- Inferencia en tiempo real a 30 FPS, coherente con la tasa del dataset de entrenamiento.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento (no aplica a este tipo de modelo).

## Casos de uso

- Recogida de un cubo con un robot `so_follower`: la política se ejecuta con `lerobot-rollout` y reproduce la tarea aprendida a partir de los 31 episodios de teleoperación.
- Reproducción de experimentos de imitación con ACT: sirve como referencia para validar el pipeline de entrenamiento de LeRobot con un dataset pequeño (30.995 fotogramas) y 50.000 pasos.
- Punto de partida para fine-tuning en tareas de manipulación similares: al estar en formato safetensors y con licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre nuevos datasets.
- Docencia y demostración de action chunking: permite ilustrar cómo la predicción por chunks reduce el error de acumulación frente a políticas paso a paso.
- Integración en pipelines de evaluación de políticas robóticas: el modelo expone entradas y salidas bien definidas (estado 6D, dos imágenes 3x240x320, acción 6D) que facilitan la comparación con otras políticas.
- Prototipado de control visual para brazos robóticos de bajo coste: dos cámaras de 240x320 y un vector de estado de 6 dimensiones son suficientes para tareas de pick-and-place sencillas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors y un repo de 0,2 GB, el modelo cabe holgadamente en GPUs de consumo, aunque no se documenta el pico de memoria durante la inferencia.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, pero no se especifica un modelo concreto de GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (51,7 M), aunque no hay confirmación explícita en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible; el dataset y la inferencia se documentan a 30 FPS, pero no se reportan medidas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kobayashi1225/my_policy_record-test_21 | 51.668.614 | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone en la información proporcionada de datos comparativos con modelos concretos de la misma categoría; la comparativa se limita a señalar la existencia de otras políticas ACT y de imitación en el ecosistema LeRobot sin cifras verificables.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real de la política en la tarea "Pick up cube".
- Entrenada con un dataset muy pequeño (31 episodios, 30.995 fotogramas) y una única tarea, por lo que la generalización a nuevas posiciones, iluminación, objetos o robots es incierta.
- Depende de la configuración exacta de hardware: robot `so_follower`, dos cámaras con nombres `arm` y `side`, y vector de estado de 6 dimensiones; cualquier cambio en la configuración invalida la política.
- Sin sesgos documentados, pero al ser un modelo de imitación hereda los sesgos y la distribución de los datos de teleoperación.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no incluye garantías ni soporte.
- Artefacto experimental de un usuario individual, sin mantenimiento ni versionado documentado más allá de la fecha de creación (2026-12-17).

## Enlaces

- Hugging Face: https://huggingface.co/kobayashi1225/my_policy_record-test_21
- Dataset de entrenamiento: https://huggingface.co/datasets/kobayashi1225/record-test_21_20261217_163046
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kobayashi1225/record-test_21_20261217_163046
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
