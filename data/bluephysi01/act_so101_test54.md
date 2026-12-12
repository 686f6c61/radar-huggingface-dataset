# bluephysi01/act_so101_test54

## Resumen

`act_so101_test54` es una política de imitación (imitation learning) entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705 y popularizado por la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de control robótico que, a partir de observaciones visuales y del estado de las articulaciones, predice secuencias cortas de acciones ("chunks") en lugar de pasos individuales, lo que reduce el error acumulado y estabiliza el control.

El modelo lo publica el usuario `bluephysi01` como artefacto derivado de LeRobot, entrenado sobre el dataset `bluephysi01/so101_test54`. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en tiempo real sobre un robot de tipo SO-101 (brazo de bajo coste compatible con LeRobot). La nomenclatura "test54" sugiere un experimento de validación más que un modelo de producción.

Su relevancia actual es la de servir como ejemplo reproducible de entrenamiento de políticas con LeRobot: el pipeline completo (entrenamiento, evaluación y despliegue) está documentado en la model card, y la licencia Apache 2.0 permite reutilización comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es una arquitectura de transformer diseñada para imitación robótica. El modelo combina un codificador visual (procesa las imágenes de cámara del robot) con un transformer que genera un chunk de acciones futuras de longitud fija. La innovación central del paper es el *action chunking*: en lugar de predecir una acción por paso de tiempo, predice varias acciones de golpe, lo que mitiga el problema de la varianza en la predicción paso a paso y permite un control más suave. Además, ACT introduce un mecanismo de *temporal ensembling* que promedia las predicciones de chunks solapados para reducir el ruido.

Los detalles concretos de entrenamiento de esta instancia no se especifican en la model card: no se indica el número de episodios de demostración, la composición exacta del dataset `so101_test54`, ni si se aplicó data augmentation o regularización específica. El entrenamiento se realizó con la herramienta `lerobot-train` sobre GPU CUDA, según el comando de ejemplo de la model card, pero no se publican hiperparámetros ni curvas de entrenamiento.

## Capacidades

- Control robótico por imitación: genera comandos de acción para un brazo SO-101 a partir de observaciones visuales y del estado de las articulaciones.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales, lo que estabiliza el control.
- Integración nativa con LeRobot: los pesos se cargan directamente en el ecosistema `lerobot` para entrenamiento y evaluación.
- Evaluación reproducible: la model card incluye comandos `lerobot-train` y `lerobot-record` para reproducir el pipeline.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es un modelo puramente motor-visual.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo ejecuta tareas de pick-and-place sobre un SO-101 entrenado con teleoperación, adecuado para experimentos de imitación en entornos controlados.
- Prototipado de políticas con LeRobot: sirve como punto de partida para comparar variantes de ACT sobre el mismo dataset antes de escalar a modelos mayores.
- Validación de pipelines de entrenamiento: el comando `lerobot-train` de la model card permite reproducir el entrenamiento y verificar la integración con CUDA y Weights & Biases.
- Evaluación de robustez visual: al depender de cámaras, permite estudiar cómo afectan cambios de iluminación o posición de cámara al éxito de la tarea.
- Docencia e investigación en imitation learning: modelo pequeño (51,7 M de parámetros) que cabe en una GPU de consumo y permite iterar rápido en experimentos académicos.
- Benchmark interno de datasets: el sufijo "test54" sugiere su uso como referencia para comparar datasets de teleoperación del mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, curvas de aprendizaje ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros); en la práctica, el cuello de botella es el codificador visual y el bucle de control en tiempo real, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (el comando de entrenamiento usa `--policy.device=cuda`); para entrenamiento se recomienda al menos una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `lerobot-record` para evaluación e inferencia; el modelo se carga vía `--policy.path` apuntando a un checkpoint local o del Hub.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, la resolución de cámara y la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_test54 | 51,7 M | ACT (imitation learning) | no aplica | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | ACT | no aplica | no disponible | Paper + código de referencia |
| Diffusion Policy | no disponible | Política de difusión | no aplica | no disponible | Implementación en LeRobot |
| VQ-BeT | no disponible | Transformer discretizado | no aplica | no disponible | Implementación en LeRobot |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con estas alternativas. La comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de experimento: el nombre "test54" y la ausencia de métricas publicadas indican que no está validado para producción.
- Sesgos de dataset: al entrenarse con teleoperación de un operador concreto, hereda los sesgos de sus demostraciones (velocidad, trayectorias, posiciones preferidas).
- Riesgo de fallo en generalización: cambios en iluminación, fondo, posición de cámara u objetos distintos a los del dataset pueden degradar el éxito de la tarea.
- Sin capacidades de lenguaje: no procesa instrucciones en lenguaje natural ni mantiene conversaciones; no debe confundirse con un modelo de propósito general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información de seguridad física: no se documentan límites de par, velocidades máximas ni protocolos de parada de emergencia; su uso en un robot real requiere supervisión.
- Idiomas y contexto: no aplica, pero conviene señalar que la model card está en inglés y no hay documentación en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluephysi01/act_so101_test54
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/bluephysi01/so101_test54
