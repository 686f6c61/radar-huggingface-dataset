# ilab2021136/act_pick_cube

## Resumen

`ilab2021136/act_pick_cube` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario ilab2021136 en Hugging Face y se ha entrenado y subido mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. Resuelve una tarea concreta de manipulación: mover todos los cubos de una cesta a un papel.

La política consume el estado del robot (vector de 6 dimensiones) y dos cámaras (vista superior y vista de muñeca, ambas a 480x640 píxeles) y produce un vector de acción de 6 dimensiones. Está pensada para el robot `so_follower` (SO-100/SO-101 de LeRobot) y se ha entrenado sobre un dataset propio de 50 episodios y 54.682 fotogramas a 30 FPS.

Con 51.668.614 parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de consumo. Su relevancia es la de un ejemplo reproducible de entrenamiento de políticas ACT con LeRobot 0.6.0, no la de un modelo de propósito general: es una política específica de tarea, robot y entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija de estado e imágenes) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `top`, `wrist` (3x480x640 cada una) |
| Entrada de estado | `observation.state` (6,) |
| Salida de acción | `action` (6,) |
| Dataset de entrenamiento | ilab2021136/pick-cube_20261209_154111 (50 episodios, 54.682 fotogramas, 30 FPS) |
| Tarea | "Move all cubes from the basket to the paper" |
| Pasos de entrenamiento | 100.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-5 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.0 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las dos cámaras) con un transformer que predice secuencias de acciones (chunks) en lugar de una sola acción por paso. Esto reduce el error de acumulación típico de las políticas paso a paso y permite movimientos más suaves. El modelo se entrenó con 100.000 pasos, batch de 8, AdamW y learning rate de 1e-5, semilla 1000, usando LeRobot 0.6.0.

El entrenamiento se basa exclusivamente en datos de teleoperación del dataset `pick-cube_20261209_154111`: 50 episodios y 54.682 fotogramas a 30 FPS sobre la tarea de trasladar cubos de una cesta a un papel. No se documenta el uso de RLHF, DPO ni datos adicionales. La model card no detalla la composición del dataset más allá de la tarea y el número de episodios.

## Capacidades

- Control de robot manipulador `so_follower` para la tarea concreta de mover cubos de una cesta a un papel.
- Percepción visual con dos cámaras simultáneas (vista superior y vista de muñeca).
- Predicción de chunks de acciones de 6 dimensiones a partir del estado del robot y de las imágenes.
- Aprendizaje por imitación a partir de datos de teleoperación (no requiere recompensa explícita).
- Ejecución en tiempo real mediante `lerobot-rollout` con estrategia base.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera de las dos cámaras indicadas.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política ejecuta la tarea de trasladar cubos de una cesta a un papel sobre un SO-100/SO-101, adecuada para reproducir experimentos de aprendizaje por imitación con ACT.
- Docencia y formación en robótica: sirve como ejemplo completo y reproducible de entrenamiento de una política con LeRobot, desde la grabación de datos hasta el despliegue con `lerobot-rollout`.
- Prototipado rápido de pipelines de imitación: al ser un modelo pequeño (51,7 M de parámetros) y con licencia Apache 2.0, se puede usar como plantilla para adaptar ACT a nuevas tareas y robots.
- Evaluación comparativa de métodos de imitación: útil como referencia base frente a otras políticas (Diffusion Policy, VQ-BeT) en tareas de manipulación simples.
- Automatización de tareas repetitivas de clasificación de objetos: el modelo puede reutilizarse como punto de partida para tareas de ordenación de piezas pequeñas, reentrenando con datos propios.
- Demostraciones en ferias y divulgación: la inferencia en tiempo real sobre hardware de consumo permite montar demos de manipulación robótica asequibles.
- Investigación en robustez visual: al depender de dos cámaras, permite estudiar el efecto de cambios de iluminación, posiciones de objetos y oclusiones en el éxito de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 51,7 M de parámetros, los pesos en FP32 ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4060, RTX 4090, A100, H100); el cuello de botella real es la captura y el procesamiento de las dos cámaras a 30 FPS, no el modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas; también es viable en CPU para pruebas, aunque con mayor latencia.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) es el método documentado; el modelo se carga con la librería LeRobot. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el dataset está grabado a 30 FPS y el modelo está pensado para control en tiempo real, pero no se publican cifras de latencia ni de tasa de éxito.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_pick_cube (este) | 51,7 M | estado (6,) + 2 cámaras 480x640 | pick-cube sobre so_follower | apache-2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no disponible | imitación general | no disponible | paper |
| Diffusion Policy | no disponible | no disponible | imitación general | no disponible | no disponible |
| Otras políticas LeRobot ACT | variable | variable | tareas diversas | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este modelo concreto; la comparación se limita a la categoría y a la licencia.

## Limitaciones y advertencias

- Política específica de tarea, robot y entorno: solo se ha entrenado para "Move all cubes from the basket to the paper" con el robot `so_follower` y las cámaras `top` y `wrist`; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay tasas de éxito en robot real, por lo que se desconoce su robustez ante cambios de iluminación, posiciones u oclusiones.
- Riesgo de sobreajuste al dataset: con solo 50 episodios, la variabilidad de escenarios es limitada y el modelo puede fallar fuera de la distribución de entrenamiento.
- Dependencia de la calibración: el rendimiento depende de la calibración del robot y de la colocación exacta de las cámaras; cambios en la configuración pueden degradar la política.
- Sin capacidades de texto ni multilingües: no es un modelo de lenguaje y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar los términos del dataset asociado.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo visual puede verse afectado por condiciones de iluminación y por el aspecto de los objetos del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilab2021136/act_pick_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/ilab2021136/pick-cube_20261209_154111
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ilab2021136/pick-cube_20261209_154111
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
