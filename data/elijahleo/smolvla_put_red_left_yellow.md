# elijahleo/smolvla_put_red_left_yellow

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y estado propioceptivo. Este repositorio concreto, `elijahleo/smolvla_put_red_left_yellow`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios para una tarea específica de manipulación: coger un bloque rojo y colocarlo a la izquierda de un bloque amarillo.

El modelo resuelve el problema de la política de imitación robótica de bajo coste: con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, está pensado para ejecutarse en hardware de consumo, algo poco habitual en el espacio VLA. La arquitectura combina un codificador visual, un modelo de lenguaje y un cabezal de acciones que produce comandos de 6 dimensiones a partir de tres cámaras de 256x256 y un vector de estado de 6 valores.

Es relevante como ejemplo práctico de flujo de trabajo LeRobot de extremo a extremo: grabación de datos, entrenamiento de política y despliegue en robot real. No obstante, es un modelo de nicho, entrenado para una única tarea, sin resultados de evaluación publicados y con solo 20 descargas, por lo que debe tratarse como una demostración reproducible más que como un componente listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | follower |
| Entradas | observation.state (6,), 3 cámaras (3, 256, 256) |
| Salidas | action (6,) |
| Tamaño del repositorio | 0,9 GB |
| Librería | lerobot |

## Arquitectura y entrenamiento

SmolVLA es una política VLA compacta que combina percepción visual y comprensión del lenguaje con generación de acciones motoras. El modelo consume tres flujos de imagen de 256x256 píxeles y un vector de estado propioceptivo de 6 dimensiones, y emite un vector de acción de 6 dimensiones que se envía al robot seguidor. La arquitectura concreta se describe en el paper arXiv:2506.01844, que el autor referencia en la model card; los detalles internos de capas y mecanismos de atención no se detallan en la información disponible.

El ajuste fino se realizó sobre el dataset `put_red_left_yellow`, con 50 episodios, 21.407 fotogramas a 30 FPS y una única tarea: "Pick up the red block and put it to the left of the yellow block". El entrenamiento usó 20.000 pasos, batch size de 8, optimizador AdamW, learning rate 0,0001 y semilla 0. No se especifica si hubo RLHF, DPO ni otras fases de alineación; se trata de aprendizaje por imitación supervisado a partir de demostraciones. La model card menciona seis cámaras en el apartado de detalles (`back`, `right_side`, `gripper`, `newtop`, `newside`, `front`), pero la tabla de entradas solo declara tres flujos visuales (`camera1`, `camera2`, `camera3`), una inconsistencia que conviene verificar antes del despliegue.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot seguidor a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres imágenes de 256x256 píxeles de forma simultánea.
- Comprensión de instrucciones en lenguaje natural: la tarea se especifica como texto ("Pick up the red block and put it to the left of the yellow block").
- Aprendizaje por imitación: reproduce comportamientos aprendidos de 50 demostraciones humanas.
- Ejecución en hardware de consumo: el tamaño de 450 millones de parámetros y 0,9 GB permite inferencia en GPU de gama media.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No dispone de tool calling, function calling, capacidades de agente multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; la tarea está definida en inglés.

## Casos de uso

- Demostración educativa de VLA: sirve para ilustrar el ciclo completo de LeRobot (grabación, entrenamiento, despliegue) en cursos y talleres, ya que el repositorio incluye comandos reproducibles y un dataset público de 50 episodios.
- Pick-and-place en laboratorio: el modelo ejecuta la tarea concreta de mover un bloque rojo junto a uno amarillo, útil como banco de pruebas para calibrar cámaras y brazos antes de escalar a tareas más complejas.
- Base para ajuste fino de nuevas tareas: al partir de `lerobot/smolvla_base` y estar entrenado con 20.000 pasos, sirve como punto de partida para reentrenar con un dataset propio cambiando `--dataset.repo_id` y `--policy.path`.
- Investigación en imitación de bajo coste: permite estudiar el comportamiento de políticas compactas de 450 millones de parámetros en robots de sobremesa sin necesidad de clústeres GPU.
- Validación de pipelines de datos: el dataset de 21.407 fotogramas a 30 FPS permite probar herramientas de visualización y curado de datos de LeRobot antes de invertir en grabaciones mayores.
- Prototipado de automatización de almacén a pequeña escala: la tarea de clasificación por color y posición relativa es análoga a operaciones de picking en celdas de trabajo, aunque el modelo no generaliza fuera de su distribución de entrenamiento.
- Benchmark interno de latencia: al ser un modelo pequeño, permite medir el coste de inferencia por paso de control en distintas GPU y comparar con políticas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación con la plantilla vacía y la frase explícita de que no se han proporcionado resultados para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en FP32 se necesitan aproximadamente 1,8 GB solo para pesos, y en FP16 unos 0,9 GB, más el coste de los tres flujos visuales de 256x256 y del codificador visual.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en tarjetas consumer como RTX 3060, RTX 4060 o superiores, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque el dato exacto no está publicado.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--strategy.type=base`; el entrenamiento usa `lerobot-train` con `--policy.device=cuda`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El control se ejecuta a 30 FPS según la tasa del dataset, pero no se publica el tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_put_red_left_yellow | 450 M | no disponible | Pick-and-place específico | apache-2.0 | Hugging Face, 20 descargas |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base multi-tarea | no disponible en la información | Hugging Face |
| Políticas VLA de mayor tamaño (p. ej. familias tipo OpenVLA) | no disponible en la información | no disponible | Manipulación general | no disponible en la información | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con rigor porque la información proporcionada solo cubre el modelo base y este ajuste. No se dispone de datos de rendimiento, contexto ni licencia de los competidores para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con 50 episodios de un único entorno, hereda los sesgos de posiciones, iluminación y objetos presentes en esas demostraciones.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones fuera de distribución ante objetos, colores o configuraciones no vistas, sin señal de incertidumbre.
- Limitación de tarea única: el modelo solo está entrenado para "coger el bloque rojo y ponerlo a la izquierda del amarillo"; no generaliza a otras instrucciones.
- Inconsistencia en cámaras: la model card lista seis cámaras en los detalles pero declara tres entradas visuales; es necesario verificar los nombres de las cámaras antes de ejecutar `lerobot-rollout`.
- Sin resultados de evaluación: no hay tasa de éxito publicada, por lo que no se puede afirmar su fiabilidad en producción.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero el modelo base y el dataset pueden tener condiciones adicionales que conviene revisar.
- Dependencia de LeRobot 0.6.1: la configuración de entrenamiento fija esa versión, y cambios de API en versiones posteriores pueden romper la reproducibilidad.
- Idiomas: no disponibles; la instrucción de tarea está en inglés y no se documenta soporte multilingüe.
- Madurez: 20 descargas y 0 likes indican un modelo de nicho sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elijahleo/smolvla_put_red_left_yellow
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Dataset de entrenamiento: https://huggingface.co/datasets/put_red_left_yellow
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=put_red_left_yellow
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
