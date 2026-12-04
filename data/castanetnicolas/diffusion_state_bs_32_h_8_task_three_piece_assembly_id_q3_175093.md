# castanetnicolas/diffusion_state_BS_32_H_8_TASK_three_piece_assembly_ID_q3_175093

## Resumen

Este repositorio contiene una política de imitación entrenada con LeRobot para una tarea concreta de ensamblaje robótico: insertar dos piezas sobre una base mediante un brazo Franka Emika Panda. Se trata de una Diffusion Policy, un enfoque que modela el control visuomotor como un proceso generativo de difusión y produce trayectorias de acción multimodales y suaves, especialmente adecuadas para tareas con contacto rico entre objetos. El modelo forma parte del ecosistema LeRobot de Hugging Face y se distribuye con licencia Apache 2.0.

El modelo no es un modelo de lenguaje: es un policy de robótica que consume el estado del robot (9 dimensiones) y un estado de entorno (42 dimensiones) y emite un vector de acción de 7 dimensiones, típico de un manipulador de 6 grados de libertad más la pinza. Los pesos suman 250.669.703 parámetros en formato safetensors, lo que lo sitúa en el orden de magnitud de un modelo de visión pequeño, no de un LLM. El repositorio ocupa 1,0 GB.

Es relevante por su carácter práctico: muestra cómo entrenar y desplegar una política de difusión con LeRobot 0.6.1 sobre un dataset MimicGen de 200 episodios y 67.101 frames a 20 FPS, y sirve como referencia reproducible para quien quiera adaptar el pipeline a su propio robot o tarea. No obstante, es un artefacto de investigación con evaluación real todavía pendiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 250.669.703 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el horizonte de predicción H=8) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en safetensors; LeRobot no documenta cuantizaciones para este policy) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica con un string fijo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política sigue el paradigma Diffusion Policy descrito en el paper arXiv:2303.04137: en lugar de regresar directamente una acción, aprende a generar la secuencia de acciones mediante un proceso de difusión condicionado por las observaciones. Esto permite representar distribuciones multimodales de acciones y produce trayectorias suaves, lo que se traduce en un comportamiento más estable en tareas de ensamblaje con contacto. El nombre del repositorio indica un batch size de 32 y un horizonte H=8, es decir, el modelo predice secuencias de 8 pasos de acción.

El entrenamiento se realizó con LeRobot 0.6.1 durante 200.000 pasos, con optimizador Adam, learning rate 0,0001, batch size 32 y semilla 1000. El dataset es `castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects`, con 200 episodios y 67.101 frames a 20 FPS, generado con MimicGen para la tarea "Insert the first piece into the base, then insert the second piece on top of it." No se documenta en la model card el número de tokens ni composición del dataset más allá de estas cifras, ni si hubo etapas de RLHF o DPO (no aplicables en este contexto de imitación).

## Capacidades

- Control visuomotor para manipulación robótica: genera trayectorias de acción de 7 dimensiones (6 DoF + pinza) a partir del estado del robot y del entorno.
- Ejecución de una tarea de ensamblaje concreta: inserción secuencial de dos piezas sobre una base.
- Política de imitación entrenada sobre datos MimicGen, pensada para el robot Franka Emika Panda.
- Entrada de observación de estado propio (9 dimensiones) y de estado del entorno (42 dimensiones).
- Integración con el stack LeRobot: rollout mediante `lerobot-rollout` y reentrenamiento mediante `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general ni audio; la percepción se limita a las features de estado definidas en el dataset.

## Casos de uso

- Automatización de ensamblaje en línea de producción: el policy ejecuta la inserción de dos piezas sobre una base con un Panda, adecuado para celdas de montaje repetitivas donde la tarea está bien delimitada y se dispone de datos de demostración.
- Investigación en imitation learning: sirve como baseline reproducible de Diffusion Policy con LeRobot 0.6.1 para comparar variantes de arquitectura, horizonte o tamaño de batch.
- Generación de datos sintéticos con MimicGen: el dataset asociado y el pipeline permiten estudiar la transferencia de políticas entrenadas con datos aumentados a robots reales.
- Prototipado rápido de políticas robóticas: el comando `lerobot-rollout` permite desplegar el modelo en un Panda con cámaras OpenCV en pocos minutos, útil para validar hardware y calibración.
- Benchmark de tareas de contacto rico: la inserción de piezas es un caso clásico de manipulación con contacto; el modelo puede usarse para medir estabilidad y suavidad de trayectorias frente a políticas de regresión directa.
- Formación y docencia en robótica: el repositorio incluye instrucciones completas de instalación, grabación y entrenamiento, lo que lo hace útil como ejemplo didáctico del flujo LeRobot de extremo a extremo.
- Base para fine-tuning en tareas similares: al estar en Apache 2.0 y en safetensors, puede reentrenarse con `lerobot-train` sobre datasets propios de ensamblaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet.").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 250,7 M de parámetros en safetensors (1,0 GB de repo), la inferencia en FP32 requiere del orden de 1 GB de pesos más activaciones, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 3060/4060 o superior sería suficiente; para entrenamiento con batch size 32 se recomienda una GPU con al menos 8-12 GB de VRAM, aunque el dato no está confirmado.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; el cuello de botella real es el robot y las cámaras, no la GPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a la frecuencia del robot (el dataset está a 20 FPS), pero no se publican métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_state_BS_32_H_8_TASK_three_piece_assembly (este) | 250,7 M | H=8 | Ensamblaje de dos piezas con Panda | Apache 2.0 | Hugging Face, 28 descargas |
| Otras Diffusion Policy de LeRobot en el Hub | no disponible | variable | Tareas diversas de manipulación | variable (mayoritariamente Apache 2.0) | Hugging Face |
| Políticas ACT (Action Chunking Transformer) de LeRobot | no disponible | variable | Manipulación por imitación | variable | Hugging Face |

No se dispone de datos de rendimiento comparables publicados para este modelo ni para alternativas concretas en la información proporcionada; la comparativa se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación real publicada: no hay tasas de éxito ni número de ensayos, por lo que no puede afirmarse su robustez en el robot físico.
- Especificidad de tarea: el policy está entrenado únicamente para la tarea "Insert the first piece into the base, then insert the second piece on top of it." y para el robot Panda; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno de entrenamiento: cambios en posiciones de objetos, iluminación, distracciones o un robot distinto del mismo tipo pueden degradar el rendimiento, como advierte la propia model card.
- Dependencia de las features de observación: las cámaras y claves de observación deben coincidir exactamente con las del entrenamiento (`observation.state` de 9 dimensiones y `observation.environment_state` de 42 dimensiones).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de trayectorias incorrectas o inseguras en entornos no vistos.
- Sesgos: no documentados; el dataset MimicGen puede no representar la variabilidad del mundo real.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías ni soporte.
- Fecha de creación futura (2026-11-29) en los metadatos: conviene verificar la procedencia y vigencia del artefacto antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_state_BS_32_H_8_TASK_three_piece_assembly_ID_q3_175093
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/mimicgen_three_piece_assembly_d1_state_objects
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
