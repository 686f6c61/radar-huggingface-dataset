# arrg-unam/smolvla_aspirina_pilot

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado originalmente por Hugging Face y publicado en el artículo arXiv 2506.01844. Esta ficha concreta, `arrg-unam/smolvla_aspirina_pilot`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` realizado por el usuario arrg-unam para una tarea robótica específica de manipulación bimanual: recoger una pastilla de Aspirina y colocarla dentro de una caja en el centro del área de trabajo. El modelo traduce observaciones multimodales (tres cámaras y el estado de las articulaciones) en comandos de acción de 12 dimensiones para un robot bimanual tipo SO-101.

Con 450 millones de parámetros, el modelo está diseñado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios con presupuesto limitado. La relevancia de este tipo de políticas radica en que demuestran que el aprendizaje por imitación con modelos VLA compactos puede resolver tareas de manipulación reales sin necesidad de infraestructura de cómputo masiva. Este checkpoint en particular es un piloto de investigación con solo 50 episodios de entrenamiento, por lo que su robustez fuera del entorno de recogida de datos es limitada.

La licencia Apache 2.0 permite uso comercial y modificación, y el formato de pesos safetensors facilita su integración en el ecosistema LeRobot. No obstante, al ser un ajuste fino con un dataset muy reducido y sin evaluación publicada, debe considerarse una prueba de concepto más que un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo robótico, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un modelo de lenguaje preentrenado de pequeño tamaño y un cabezal de acciones. El modelo consume tres flujos de imagen de 256x256 píxeles (cámaras `left_wrist`, `top` y `right_wrist`) junto con un vector de estado de 6 dimensiones, y produce un vector de acción de 12 dimensiones que controla un robot bimanual `bi_so_follower`. La arquitectura está pensada para inferencia en hardware de consumo, con un total de 450 millones de parámetros.

El ajuste fino se realizó sobre el dataset `Santy250/bimanual-so101-scpt-PickupAspirina-fixed-merged`, compuesto por 50 episodios y 27.926 fotogramas a 30 FPS, con la tarea "Pick up the Aspirina and place it inside the box at the center". El entrenamiento se ejecutó durante 30.000 pasos con un batch size de 32, optimizador AdamW, learning rate de 0,0001 y semilla 1000, usando LeRobot 0.7.0. No se especifica si hubo RLHF, DPO ni técnicas de decodificación especulativa; se trata de aprendizaje por imitación supervisado estándar en el ecosistema LeRobot.

## Capacidades

- Generación de acciones robóticas de 12 dimensiones para control bimanual de un robot SO-101.
- Percepción visual multimodal a partir de tres cámaras simultáneas (muñeca izquierda, cenital y muñeca derecha).
- Fusión de estado propioceptivo (6 dimensiones) con información visual para producir comandos motores.
- Ejecución de la tarea específica de recoger una Aspirina y colocarla en una caja central.
- Integración con el ecosistema LeRobot para rollout y entrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades conversacionales; es una política de control motor, no un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como punto de partida para estudiar cómo políticas VLA compactas generalizan (o no) a partir de pocos episodios, permitiendo comparar curvas de éxito con distintas configuraciones de entrenamiento.
- Prototipado rápido de tareas pick-and-place: un laboratorio con un robot SO-101 bimanual puede desplegar esta política para validar la cadena completa de percepción-acción antes de invertir en datasets mayores.
- Docencia en robótica: al ejecutarse en hardware de consumo y con licencia Apache 2.0, es adecuado para cursos prácticos donde los estudiantes entrenan y evalúan políticas VLA sin acceso a clústeres GPU.
- Base para ajuste fino con datos propios: el checkpoint puede reentrenarse con `lerobot-train` sobre datasets específicos de cada laboratorio, aprovechando que parte de un modelo ya adaptado a manipulación bimanual.
- Evaluación de robustez ante variaciones de iluminación y posicionamiento: al ser un piloto con 50 episodios, es útil precisamente para medir la degradación de rendimiento cuando cambian las condiciones respecto al dataset original.
- Demostración de manipulación bimanual en ferias o presentaciones: la tarea de recoger un objeto y depositarlo en una caja es visualmente clara y el modelo puede ejecutarse en tiempo real a 30 FPS según la configuración del dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (aproximadamente 0,9 GB de repositorio), la inferencia en FP32 requeriría del orden de 1,8 GB de VRAM, y en FP16 alrededor de 0,9 GB, aunque estas cifras son estimaciones por tamaño de parámetros y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060 o superiores; el artículo original de SmolVLA menciona despliegue en hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=arrg-unam/smolvla_aspirina_pilot`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 30 FPS, lo que sugiere que la política está pensada para operar a esa frecuencia, pero no se confirma el rendimiento real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arrg-unam/smolvla_aspirina_pilot | 450 M | No disponible | Pick-and-place bimanual (Aspirina) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | No disponible en la informacion | No disponible | VLA generalista base | Apache 2.0 | Hugging Face |
| OpenVLA | No disponible en la informacion | No disponible | VLA generalista | No disponible en la informacion | No disponible en la informacion |
| π0 (pi-zero) | No disponible en la informacion | No disponible | VLA generalista | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros y licencia cuando estos datos están disponibles.

## Limitaciones y advertencias

- Entrenado con solo 50 episodios y 27.926 fotogramas: la generalización a posiciones, iluminaciones u objetos distintos a los del dataset es muy limitada y no ha sido evaluada.
- Sin resultados de evaluación publicados: no se puede afirmar ninguna tasa de éxito real para la tarea.
- Sesgos conocidos: no documentados, pero al ser un modelo entrenado con un dataset muy específico, heredará cualquier sesgo de posición, iluminación o configuración de cámara del entorno de recogida.
- Riesgo de alucinación motora: como toda política de imitación, puede producir acciones fuera de distribución ante observaciones no vistas, con riesgo de colisiones o movimientos erráticos.
- Limitaciones de idioma: no aplica; el modelo no procesa lenguaje natural de forma conversacional, solo la instrucción de tarea codificada durante el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset subyacente pueden tener sus propias condiciones que conviene verificar.
- Caveat para producción: no debe desplegarse en entornos reales sin una fase de evaluación exhaustiva en el entorno objetivo, con medidas de seguridad física para el robot.
- La tarea incluye una cadena vacía en la lista de tareas del dataset, lo que puede indicar inconsistencias en el etiquetado de los episodios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arrg-unam/smolvla_aspirina_pilot
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Santy250/bimanual-so101-scpt-PickupAspirina-fixed-merged
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia CLI de LeRobot: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
