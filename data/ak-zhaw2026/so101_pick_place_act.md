# ak-zhaw2026/so101_pick_place_act

## Resumen

so101_pick_place_act es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo ha sido desarrollado por el usuario ak-zhaw2026 y distribuido a través del ecosistema LeRobot de Hugging Face. Resuelve una tarea concreta de manipulación robótica: recoger un objeto y depositarlo en una caja objetivo ("Pick up the object and place it in the target box"), ejecutada sobre un robot de tipo so_follower con una única cámara frontal.

A diferencia de los modelos de lenguaje, se trata de un modelo de política visomotora: consume el estado articular del robot (vector de 6 dimensiones) y una imagen RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real a 30 FPS sobre hardware de consumo.

El modelo es relevante como ejemplo de flujo de trabajo completo de aprendizaje por imitación con LeRobot 0.7.0: entrenamiento desde un dataset de teleoperación de tan solo 3 episodios y 2224 fotogramas, y despliegue directo mediante el comando `lerobot-rollout`. No obstante, se trata de un artefacto de prueba (el identificador del dataset incluye "test") sin resultados de evaluación publicados ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visomotor, no procesa lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Camaras | front (1 camara, 3x480x640) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de accion | action, forma (6,) |
| Frecuencia de datos | 30 FPS |
| Libreria | lerobot 0.7.0 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un encoder de imágenes (procesa la observación visual de la cámara frontal a 480x640) con un transformer que integra el estado articular de 6 dimensiones y genera secuencias de acciones de 6 dimensiones. El modelo tiene 51.668.614 parámetros en formato safetensors.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset ak-zhaw2026/so101_pick_place_test_20261205_171010, compuesto por 3 episodios, 2224 fotogramas a 30 FPS y una única tarea. La configuración fue: 20.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni aumentos de datos; se trata de aprendizaje supervisado puro desde teleoperación. El volumen de datos es muy reducido, lo que limita la generalización.

## Capacidades

- Manipulación robótica visomotora: ejecuta la tarea "Pick up the object and place it in the target box" sobre un robot so_follower.
- Predicción de chunks de acción: genera secuencias de acciones de 6 dimensiones en lugar de pasos sueltos, lo que aporta suavidad y robustez al control.
- Fusión de estado y visión: integra el estado articular (6,) con una imagen RGB de 480x640 para condicionar la política.
- Control en tiempo real: diseñado para ejecutarse a 30 FPS, la frecuencia de los datos de entrenamiento.
- Aprendizaje por imitación: replicable mediante el comando `lerobot-train` con `--policy.type=act`.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo de política, no un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un objeto y depositarlo en una caja objetivo sobre un so_follower, adecuado para prototipos de manipulación con una sola cámara frontal.
- Validación de pipelines de aprendizaje por imitación: sirve como referencia para comprobar el flujo completo de LeRobot (grabación, entrenamiento, rollout) con un dataset mínimo de 3 episodios.
- Investigación en robótica de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, puede desplegarse en estaciones de trabajo modestas para experimentos académicos.
- Reproducción de experimentos ACT: permite comparar la configuración documentada (20.000 pasos, lr 1e-05, batch 8, semilla 1000) con variantes propias.
- Docencia y formación: ejemplo didáctico de política visomotora entrenada desde teleoperación, útil para explicar action chunking y el formato de observaciones de LeRobot.
- Base para fine-tuning en tareas similares: punto de partida para reentrenar con más episodios o con objetos y posiciones distintas, dado que la tarea y el robot están bien delimitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No existen tasas de éxito, métricas de precisión ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la huella de pesos es inferior a 1 GB y el grueso del coste corresponde al encoder visual y a las imágenes de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente por tamaño de modelo; para inferencia en tiempo real a 30 FPS se recomienda una GPU de gama media o superior (por ejemplo, RTX 3060 o superior). No hay datos oficiales de latencia.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; no se especifican modelos concretos validados.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path=ak-zhaw2026/so101_pick_place_act` y `--strategy.type=base`; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`.
- Latencia y throughput: no disponibles; la referencia de 30 FPS corresponde a la frecuencia de captura del dataset, no a una medición de inferencia publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_pick_place_act | 51.668.614 | ACT (LeRobot) | estado (6,) + imagen 3x480x640 | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT en LeRobot Hub | no disponible | ACT | variable según robot y cámaras | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | diffusion policy | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparación se limita a la categoría (políticas de imitación para manipulación robótica) y al ecosistema de despliegue (LeRobot).

## Limitaciones y advertencias

- Sin licencia declarada: la model card indica "More Information Needed"; no se puede asumir uso comercial permitido.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que el rendimiento es desconocido.
- Dataset muy reducido: 3 episodios y 2224 fotogramas limitan la generalización a posiciones, iluminación, objetos o distracciones distintas de las del entrenamiento.
- Una sola cámara y robot específico: entrenado para so_follower con cámara frontal; no es portable directamente a otras morfologías o configuraciones de cámara sin reentrenamiento.
- Tarea única: solo cubre "Pick up the object and place it in the target box"; no es un modelo generalista.
- Riesgo de sobreajuste y de fallo ante cambios de entorno: al ser aprendizaje por imitación con pocos datos, es sensible a variaciones de contexto no vistas.
- Sin capacidades de lenguaje, tool calling ni razonamiento: no debe emplearse como modelo conversacional.
- Nombre de dataset con "test": el artefacto parece ser una prueba de flujo de trabajo más que un modelo listo para producción.
- Idiomas: no aplica; no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ak-zhaw2026/so101_pick_place_act
- Dataset de entrenamiento: https://huggingface.co/datasets/ak-zhaw2026/so101_pick_place_test_20261205_171010
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ak-zhaw2026/so101_pick_place_test_20261205_171010
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
