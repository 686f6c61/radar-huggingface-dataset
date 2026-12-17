# eetudigi/so101_sim_lift_fbc_r3

## Resumen

`eetudigi/so101_sim_lift_fbc_r3` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo ha publicado el usuario eetudigi en el Hub de Hugging Face y se ha entrenado y empaquetado con la librería LeRobot de Hugging Face. Su tarea concreta es "Pick up the cube" (coger un cubo) sobre un robot de tipo `so101`, con observaciones de dos cámaras (`wrist` y `front`) y un vector de estado de 6 dimensiones.

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. La política consume estado articular y dos imágenes RGB de 240x320 píxeles y produce un vector de acción de 6 dimensiones. Se entrenó con 258 episodios y 44.607 fotogramas a 30 FPS, durante 5.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5.

Su relevancia es acotada pero clara: es un ejemplo reproducible de política de imitación para un brazo robótico de bajo coste, útil para quienes trabajan con LeRobot y quieren evaluar o reentrenar políticas ACT en tareas de manipulación simples. No es un modelo de lenguaje ni de propósito general: es un controlador visuomotor específico para una tarea y un robot concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación visuomotora |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; ventana de observación por fotograma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo robótico, no lingüístico) |
| Licencia | No disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Entrada: estado | `observation.state`, shape (6,) |
| Entrada: imágenes | `observation.images.wrist` y `observation.images.front`, shape (3, 240, 320) |
| Salida: acción | `action`, shape (6,) |
| Robot objetivo | `so101` |
| Tarea | "Pick up the cube" |
| Librería | lerobot |
| Versión de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una única acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (procesa las dos cámaras), un codificador del estado articular y un transformer que fusiona ambas modalidades para emitir el chunk de acciones. El modelo tiene 51.668.614 parámetros en total.

El entrenamiento se realizó con el dataset `eetudigi/so101_sim_lift_fbc_r3`, compuesto por 258 episodios, 44.607 fotogramas a 30 FPS, con la tarea "Pick up the cube". La configuración de entrenamiento fue: 5.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.7.1. No se documenta en la información disponible si hubo aumento de datos, regularización adicional ni fases de ajuste fino posteriores. Tampoco se detalla la composición del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control visuomotor por imitación: genera acciones de 6 dimensiones a partir de estado articular e imágenes de dos cámaras.
- Predicción por chunks de acciones (action chunking), lo que reduce la acumulación de errores frente a políticas paso a paso.
- Fusión multimodal de estado y visión (dos vistas: muñeca y frontal).
- Ejecución sobre el robot `so101` mediante `lerobot-rollout`.
- Entrenamiento y reentrenamiento con `lerobot-train` usando `--policy.type=act`.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de visión general: la visión se limita a las dos cámaras de entrada entrenadas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Recogida de cubos en entorno simulado o real con robot so101: la política está entrenada específicamente para la tarea "Pick up the cube" y puede ejecutarse con `lerobot-rollout` sobre el robot físico o simulado, siempre que las cámaras y el puerto se configuren correctamente.
- Punto de partida para reentrenamiento en tareas de manipulación similares: el pipeline `lerobot-train --policy.type=act` permite reutilizar la configuración y el dataset como base para nuevas tareas de pick-and-place.
- Evaluación de políticas ACT en investigación: sirve como referencia reproducible con hiperparámetros documentados (5.000 pasos, batch 8, lr 1e-5) para comparar frente a otras políticas de imitación.
- Integración en flujos de aprendizaje por imitación con LeRobot: útil para validar la instalación, la calibración de hardware y el flujo completo de grabación de datos, entrenamiento y despliegue.
- Docencia y demos de robótica de bajo coste: el tamaño reducido (0,2 GB) y el robot so101 lo hacen adecuado para talleres y prácticas con hardware asequible.
- Base para experimentos de chunking de acciones: permite estudiar el efecto del tamaño de chunk y de la configuración de cámaras en la tasa de éxito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y dos imágenes de 240x320, la huella es pequeña y cabe con holgura en GPUs consumer, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte CUDA, sin especificar modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo (0,2 GB de pesos), aunque no se confirma en la documentación.
- Opciones de despliegue: `lerobot-rollout` (inferencia sobre robot) y `lerobot-train` (entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución se realiza a 30 FPS según la tasa del dataset, pero no se documenta latencia medida.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables ni resultados de evaluación frente a otras alternativas (por ejemplo, otras políticas de LeRobot como diffusion policy o VQ-BeT). La comparación cuantitativa no puede realizarse sin datos de rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "More Information Needed", por lo que no se puede confirmar el uso comercial.
- Sin resultados de evaluación: no hay tasa de éxito publicada, por lo que el rendimiento real en el robot es desconocido.
- Especialización extrema: entrenada solo para la tarea "Pick up the cube" sobre el robot `so101`; no generaliza a otras tareas, objetos ni robots sin reentrenamiento.
- Dependencia de la configuración de cámaras: los nombres de cámara (`wrist`, `front`) y las resoluciones (240x320) deben coincidir con los usados en el entrenamiento; cualquier cambio invalida la política.
- Dataset pequeño: 258 episodios y 44.607 fotogramas; puede sufrir sobreajuste y baja robustez ante cambios de iluminación, posiciones de objeto o distractores.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero sí posibles sesgos de distribución del dataset de imitación.
- Riesgo de fallo en producción: al no haber evaluación publicada, no se recomienda su uso directo en entornos críticos sin validación previa.
- Dependencia de la versión de LeRobot: entrenada con LeRobot 0.7.1; versiones distintas pueden requerir ajustes de compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eetudigi/so101_sim_lift_fbc_r3
- Dataset: https://huggingface.co/datasets/eetudigi/so101_sim_lift_fbc_r3
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=eetudigi/so101_sim_lift_fbc_r3
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
