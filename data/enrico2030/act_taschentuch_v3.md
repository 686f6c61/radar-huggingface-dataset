# Enrico2030/act_taschentuch_v3

## Resumen

`Enrico2030/act_taschentuch_v3` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), el método presentado en el paper arXiv:2304.13705 y entrenada con la librería LeRobot de Hugging Face. El modelo aprende a partir de datos teleoperados y predice bloques (chunks) de acciones en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Está publicado por el usuario Enrico2030 en el Hub de Hugging Face con el pipeline `robotics`.

El modelo está especializado en una única tarea: "Pick up the blue tissue pack and put it in the white bowl" (coger el paquete de pañuelos azul y colocarlo en el bol blanco). Se entrenó con el dataset `Enrico2030/taschentuch_schale_v3`, que contiene 60 episodios y 74.503 fotogramas a 30 FPS. La política consume el estado del robot (6 dimensiones) y dos cámaras (`front` y `side`, 480x640) y produce una acción de 6 dimensiones para el robot `so_follower`.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre robots de bajo coste tipo SO-100/SO-101. No es un modelo de lenguaje: es una política visuomotora específica de tarea, y su relevancia radica en servir como ejemplo reproducible de entrenamiento de políticas ACT con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política visuomotora; ventana de observación definida por el chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Tipo de robot | so_follower |
| Cámaras de entrada | front, side (3, 480, 640) |
| Entrada de estado | observation.state (6,) |
| Salida | action (6,) |
| Dataset de entrenamiento | Enrico2030/taschentuch_schale_v3 (60 episodios, 74.503 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | adamw |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador visual tipo ResNet con un transformer que fusiona las características visuales de las cámaras con el estado propioceptivo del robot. En lugar de predecir una acción por paso, el modelo predice un chunk de K acciones futuras, lo que mitiga el problema de compound error típico de las políticas de imitación y permite ejecutar movimientos más suaves y coherentes. La arquitectura incorpora además una consulta latente (latent variable) que ayuda a modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.7.2 sobre 60 episodios teleoperados de la tarea "Pick up the blue tissue pack and put it in the white bowl", con 74.503 fotogramas a 30 FPS. Se usaron 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW y learning rate 1e-05, con semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni refuerzo; se trata de aprendizaje supervisado por imitación puro a partir de demostraciones. No se especifica el número total de tokens ni la composición del dataset más allá de los episodios y fotogramas indicados.

## Capacidades

- Control visuomotor para manipulación robótica: genera comandos de acción de 6 dimensiones (posición/orientación) para el robot `so_follower` a partir de dos vistas de cámara y del estado propioceptivo.
- Aprendizaje por imitación: reproduce la tarea demostrada ("coger el paquete de pañuelos azul y colocarlo en el bol blanco") sin necesidad de recompensas explícitas.
- Predicción por chunks de acciones: reduce el error acumulado y produce trayectorias más estables que políticas paso a paso.
- Entrada multimodal: fusión de dos cámaras RGB (front y side, 480x640) con el vector de estado de 6 dimensiones.
- Ejecución en tiempo real a 30 FPS sobre hardware de bajo coste.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de capacidades de visión general fuera del contexto de control robótico.

## Casos de uso

- Automatización de tareas pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un paquete de pañuelos y depositarlo en un bol, replicando las demostraciones teleoperadas. Es adecuado porque está entrenado específicamente para esa tarea y robot.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline ACT completo con LeRobot, incluyendo dataset, configuración de entrenamiento y comandos de rollout.
- Prototipado de robots de bajo coste (SO-100/SO-101): al tener 51,7 M de parámetros y 0,2 GB de pesos, puede ejecutarse en un PC con GPU consumer o incluso en CPU con latencia aceptable para control a 30 FPS.
- Evaluación de generalización visuomotora: útil para estudiar cómo varía el éxito ante cambios de posición de objetos, iluminación o distractores, ya que la model card deja la evaluación real-robot como trabajo pendiente.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos datasets de manipulación mediante `lerobot-train --policy.type=act`, aprovechando la arquitectura ya validada.
- Demostración educativa de LeRobot: los comandos `lerobot-rollout` y `lerobot-train` documentados permiten reproducir el flujo completo de grabación, entrenamiento y despliegue en un taller o curso.
- Integración en bancos de pruebas de robótica: como política de referencia para comparar con otros métodos de imitación (Diffusion Policy, VQ-BeT) en la misma tarea y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito real-robot, ni comparativas con otras políticas en la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia en fp32 requiere aproximadamente 0,2-0,5 GB de VRAM, y en fp16/bf16 alrededor de 0,1-0,3 GB, sin contar los buffers de las cámaras.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también es viable en CPU para control a 30 FPS dado el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM; también en placas integradas y en CPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con el robot `so_follower` vía puerto serie y cámaras OpenCV. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la model card; el control se ejecuta a 30 FPS según la tasa del dataset de entrenamiento, pero no se reportan mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enrico2030/act_taschentuch_v3 | 51,7 M | ACT (LeRobot) | Pick-and-place específico | no disponible | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | ACT | Manipulación bimanual (ALOHA) | no disponible | Paper + código de referencia |
| Diffusion Policy | no disponible | Política de difusión | Manipulación diversa | no disponible | Repositorios públicos |
| Otras políticas LeRobot ACT | variable | ACT | Tareas específicas | variable | Hugging Face Hub |

No se dispone de datos de benchmarks comparativos en la información proporcionada, por lo que la comparativa se limita a parámetros, tipo de método y disponibilidad. No se conocen resultados de rendimiento de este checkpoint frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado con 60 episodios de un único operador, es probable que herede sesgos de las demostraciones (posiciones, velocidades y estilo de manipulación del teleoperador).
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (nuevas posiciones de objetos, iluminación, distractores o robots distintos).
- Limitaciones de contexto o idioma: no aplica idioma; la política está limitada a la tarea y al robot `so_follower` con dos cámaras concretas (`front` y `side`).
- Restricciones de licencia para uso comercial: la licencia no está disponible en la model card ni en los metadatos del Hub, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveats para producción: no hay evaluación real-robot publicada; el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. La tarea es muy específica y no hay garantía de éxito fuera del entorno de entrenamiento.
- Dependencia de la versión de LeRobot: entrenado con LeRobot 0.7.2; cambios de API en versiones posteriores pueden requerir adaptaciones.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enrico2030/act_taschentuch_v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Enrico2030/taschentuch_schale_v3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Enrico2030/taschentuch_schale_v3
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
