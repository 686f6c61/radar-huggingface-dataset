# Ekuthon2026/act_chocoramoez_merged

## Resumen

`Ekuthon2026/act_chocoramoez_merged` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), el método presentado en el paper arXiv:2304.13705. No es un modelo de lenguaje: es un modelo de robótica que consume observaciones visuales y de estado de un brazo robótico y produce comandos de acción de 6 dimensiones. Lo desarrolla el usuario Ekuthon2026 y se ha entrenado y publicado con la librería LeRobot de Hugging Face.

El modelo resuelve una tarea concreta de manipulación ("chocoramo") sobre el robot `so_arm101`, un brazo de bajo coste. Recibe dos flujos de imagen de 480x480 píxeles (cámara de muñeca y cámara estática) más un vector de estado de 6 componentes, y emite un vector de acción también de 6 componentes. La arquitectura ACT predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele mejorar la tasa de éxito en tareas de manipulación teleoperada.

Con 51,7 millones de parámetros y un repositorio de 5 GB, es un modelo compacto pensado para inferencia en tiempo real junto al robot. Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de imitación (grabación de datos, entrenamiento con LeRobot y despliegue con `lerobot-rollout`) sobre hardware asequible. La model card no reporta resultados de evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; usa ventana de observación de la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se identifica con la etiqueta "chocoramo") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación en robótica. Un codificador visual procesa las imágenes de las cámaras `wrist` y `static` (ambas de 3x480x480), y un decodificador genera un chunk de acciones de dimensión 6 a partir del estado del robot (6 componentes). La predicción por chunks, en lugar de paso a paso, es la innovación central del método: el modelo emite una secuencia corta de acciones de una vez, lo que mejora la estabilidad y la tasa de éxito frente a políticas reactivas.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `Ekuthon2026/chocoramoez-merged`: 52 episodios, 32.466 frames a 50 FPS, una única tarea ("chocoramo"). La configuración fue de 20.000 pasos, batch de 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos adicionales; es aprendizaje por imitación supervisado a partir de teleoperación.

## Capacidades

- Generación de comandos de acción de 6 dimensiones para el brazo `so_arm101` a partir de observaciones visuales y de estado.
- Percepción visual con dos cámaras simultáneas (muñeca y estática) a resolución 480x480.
- Ejecución de una tarea de manipulación concreta ("chocoramo") aprendida por imitación.
- Predicción de chunks de acción, lo que aporta suavidad y reduce el error acumulado en la ejecución.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de un pipeline de imitación completo: sirve como referencia para grabar un dataset con LeRobot, entrenar una política ACT y desplegarla, útil para equipos que se inician en robótica de imitación.
- Manipulación de objetos sobre `so_arm101`: la política ejecuta la tarea "chocoramo" en el robot para el que fue entrenada, con las cámaras y el estado configurados en la model card.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT entrenado, puede servir de punto de partida para reentrenar con un dataset propio de otro objeto o gesto.
- Docencia y laboratorio: modelo pequeño (51,7 M de parámetros) y licencia Apache 2.0 que permiten usarlo en prácticas de aprendizaje por imitación sin coste de licencia.
- Validación de hardware de bajo coste: permite comprobar el funcionamiento de un `so_arm101` con dos cámaras y verificar calibración y sincronización antes de escalar a tareas más complejas.
- Benchmark interno de infraestructura de inferencia robótica: al ser compacto, sirve para medir latencia de `lerobot-rollout` en distintas GPUs antes de desplegar políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors el peso de los pesos es de unos 0,2 GB en FP32, por lo que la VRAM necesaria es modesta y dominada por los buffers de imagen (dos flujos de 480x480).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior cubre con holgura la inferencia. Para entrenamiento, una RTX 4090 o A100 acelera los 20.000 pasos, aunque el modelo es pequeño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 4-6 GB de VRAM disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del robot, las cámaras y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_chocoramoez_merged (este) | 51,7 M | no aplica | Manipulación "chocoramo" en `so_arm101` | Apache 2.0 | Hugging Face, 29 descargas |
| Otras políticas ACT de LeRobot | variable | no aplica | Manipulación genérica | normalmente Apache 2.0 | Hub de Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | Manipulación por difusión | variable | Hub de Hugging Face |
| Políticas VLA tipo pi0/OpenVLA | miles de millones | contexto textual | Manipulación guiada por lenguaje | variable | Hub de Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenada para una única tarea ("chocoramo") y un único robot (`so_arm101`); no generaliza a otros objetos, brazos o configuraciones de cámara sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Dataset pequeño (52 episodios, 32.466 frames): riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posición de objetos o distractores.
- Depende de la configuración exacta de cámaras (`wrist` y `static`) y del estado de 6 componentes; un desajuste en nombres o calibración rompe la inferencia.
- No procesa lenguaje natural ni admite instrucciones en texto más allá de la etiqueta de tarea.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no hay garantías del autor sobre el comportamiento del modelo.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí de ejecutar acciones incorrectas o inseguras en el robot; se recomienda supervisión y paradas de emergencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekuthon2026/act_chocoramoez_merged
- Dataset de entrenamiento: https://huggingface.co/datasets/Ekuthon2026/chocoramoez-merged
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ekuthon2026/chocoramoez-merged
