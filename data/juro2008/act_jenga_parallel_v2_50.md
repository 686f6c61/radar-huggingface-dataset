# Juro2008/act_jenga_parallel_v2_50

## Resumen

`Juro2008/act_jenga_parallel_v2_50` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), el método presentado en el paper arXiv:2304.13705 y empaquetado con la librería LeRobot de Hugging Face. En lugar de predecir una acción por paso de control, el modelo predice fragmentos cortos de acciones (chunks), lo que reduce el error de composición acumulado y suele elevar las tasas de éxito en tareas de manipulación aprendidas de datos de teleoperación.

El checkpoint corresponde a un entrenamiento concreto sobre el dataset `Juro2008/so101_jenga_parallel_v2`, orientado a la manipulación de piezas de jenga con un brazo SO-101 en configuración paralela. Tiene 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, con licencia Apache 2.0.

Su relevancia es práctica: es un ejemplo reproducible de cómo LeRobot permite entrenar, versionar en el Hub y desplegar políticas ACT sobre hardware de bajo coste (SO-100/SO-101), sin necesidad de infraestructura de entrenamiento a gran escala. No es un modelo de lenguaje: no procesa texto ni genera respuestas, sino que mapea observaciones (imágenes y estado del robot) a comandos de actuador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y cabeza de predicción de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre ventanas de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual tipo ResNet con un transformer codificador-decodificador y una cabeza CVAE que predice un chunk de `k` acciones futuras a partir de la observación actual. La predicción por chunks, junto con la agregación temporal (temporal ensembling) en inferencia, suaviza el control y mitiga el problema de cambios de decisión entre pasos consecutivos. El modelo se entrena de forma supervisada sobre episodios de teleoperación, minimizando una pérdida L1 sobre las acciones objetivo más un término KL de la parte CVAE.

El entrenamiento de este checkpoint se realizó con LeRobot sobre el dataset `Juro2008/so101_jenga_parallel_v2`, con el comando `lerobot-train --policy.type=act`. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de épocas ni si hubo aumentos de datos o ajustes de hiperparámetros. Tampoco se documenta ninguna innovación adicional más allá del método ACT estándar.

## Capacidades

- Control robótico por imitación: genera comandos de actuador para un brazo SO-101 a partir de observaciones visuales y de estado.
- Predicción de chunks de acción con agregación temporal para un control más estable.
- Aprendizaje a partir de datos de teleoperación (no requiere recompensas ni entorno simulable).
- Integración nativa con LeRobot para entrenamiento (`lerobot-train`) y evaluación/inferencia (`lerobot-record`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de entrada/salida de audio o texto.

## Casos de uso

- Manipulación de piezas de jenga con SO-101: el modelo ejecuta la política entrenada para agarrar y colocar piezas en la configuración paralela del dataset, aprovechando la predicción por chunks para movimientos suaves.
- Replicación de una tarea de ensamblaje en laboratorio: sirve como base para reproducir el flujo de teleoperación y evaluar la tasa de éxito con `lerobot-record --episodes=10`.
- Punto de partida para fine-tuning en tareas similares: al ser un checkpoint ACT con licencia Apache 2.0, se puede reentrenar con un dataset propio de otro objeto o configuración de pinza.
- Benchmark interno de políticas de imitación: útil para comparar variantes de ACT (distinto número de chunks, resolución de imagen, ensembling) sobre el mismo dataset.
- Docencia y formación en robótica de bajo coste: demuestra el ciclo completo teleoperación, entrenamiento y despliegue con hardware SO-100/SO-101.
- Validación de pipelines de LeRobot en CI: el checkpoint y el comando de evaluación permiten comprobar que la cadena de inferencia funciona antes de desplegar en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y pesos safetensors en un repositorio de 0,2 GB, el checkpoint cabe holgadamente en GPUs de consumo, aunque el pico real depende de la resolución de imagen de entrada y del tamaño del chunk.
- GPU recomendadas: no especificadas por el autor; LeRobot permite `--policy.device=cuda`, por lo que cualquier GPU NVIDIA con CUDA es válida. Para entrenamiento se recomienda una GPU con al menos 8-12 GB, aunque no hay dato oficial.
- GPU de consumo: previsiblemente sí en RTX 3060/4060 o superiores, dado el tamaño del modelo; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Juro2008/act_jenga_parallel_v2_50` | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | no disponible | no disponible en esta ficha | no disponible | Paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, SmolVLA) | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub / LeRobot |

No se dispone de datos comparativos publicados para este checkpoint concreto frente a otras políticas sobre el mismo dataset.

## Limitaciones y advertencias

- Modelo específico de tarea: la política está entrenada para el dataset `so101_jenga_parallel_v2` y no generaliza a otros objetos, configuraciones de pinza o entornos sin reentrenamiento.
- Sin datos de evaluación: no hay tasas de éxito ni métricas publicadas; el rendimiento real en robot debe medirse antes de usarlo en producción.
- Dependencia de la distribución de entrenamiento: cambios de iluminación, fondo, posición inicial o calibración del brazo pueden degradar la política.
- Riesgo de alucinación en el sentido de acciones no válidas: como toda política de imitación, puede producir comandos fuera de rango si la observación se aleja del dominio de entrenamiento; se recomienda limitar los actuadores por software.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las obligaciones de atribución y el estado del dataset asociado, cuya licencia no se detalla en la información disponible.
- Sin soporte de texto ni multilingüe: no debe emplearse como modelo de lenguaje ni en pipelines que esperen entrada textual.
- Repositorio con muy poca tracción (8 descargas, 0 likes): no hay evidencia comunitaria de robustez ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v2_50
- Dataset asociado: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel_v2
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
