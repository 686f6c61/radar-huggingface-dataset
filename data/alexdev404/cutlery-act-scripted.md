# alexdev404/cutlery-act-scripted

## Resumen

`alexdev404/cutlery-act-scripted` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face sobre el conjunto de datos `Madwesh/cutlery-arrangement-fixedGenV1`. El modelo resuelve una tarea de manipulación concreta —la disposición de cubiertos— mediante aprendizaje por imitación a partir de demostraciones teleoperadas, y predice bloques cortos de acciones (action chunks) en lugar de pasos individuales para reducir el error de acumulación y mejorar la estabilidad del control.

El modelo tiene 51.673.736 parámetros y ocupa 0,2 GB en el repositorio, lo que lo sitúa en el rango de políticas ligeras ejecutables en hardware de consumo. Es relevante porque ejemplifica el flujo actual de LeRobot: entrenamiento reproducible desde un dataset del Hub, exportación en safetensors y despliegue directo sobre brazos robóticos tipo SO-100 mediante `lerobot-record`. No obstante, se trata de un modelo de autor individual con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un backbone transformer con un encoder visual que procesa las observaciones de cámara y un decoder que genera un chunk de acciones futuras de forma condicional a la observación actual y al estado del robot. La predicción por chunks (en lugar de paso a paso) es la innovación central: reduce el horizonte efectivo de decisión, mitiga el sesgo de composición de errores y suaviza las trayectorias. El entrenamiento se realiza por imitación supervisada sobre demostraciones teleoperadas, sin refuerzo ni RLHF.

En este caso concreto, el entrenamiento se ha ejecutado con LeRobot sobre el dataset `Madwesh/cutlery-arrangement-fixedGenV1`. No se dispone de información sobre el número de episodios, la composición del dataset, la resolución de las cámaras, la frecuencia de control ni la configuración exacta de hiperparámetros empleada en el entrenamiento. El nombre del repositorio (`scripted`) sugiere que los datos podrían proceder de una política de generación de demostraciones guionizada, pero este extremo no está confirmado en la model card.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Procesamiento de observaciones visuales mediante encoder integrado en la política.
- Ejecución de la tarea específica de disposición de cubiertos para la que fue entrenado.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Compatible con robots del tipo `so100_follower` según el ejemplo de la model card.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de restauración en entornos controlados: el modelo puede ejecutar la secuencia de colocación de cubiertos sobre una mesa o bandeja siempre que el puesto de trabajo reproduzca las condiciones del dataset de entrenamiento.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, cambios en el número de chunks o configuraciones de encoder visual sobre una tarea acotada.
- Prototipado con LeRobot sobre brazos SO-100: el flujo `lerobot-record --robot.type=so100_follower --policy.path=...` permite evaluar la política en 10 episodios sin infraestructura adicional.
- Base para fine-tuning en tareas de pick-and-place de objetos alargados: al estar en safetensors y con licencia Apache 2.0, se puede reentrenar con un dataset propio manteniendo la arquitectura ACT.
- Docencia y demostraciones de robótica de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, la política cabe en GPUs de consumo y permite montar prácticas de imitación sin clúster.
- Evaluación de pipelines de datos sintéticos o guionizados: si el dataset de origen procede de generación scripted, el modelo permite medir la brecha entre demostraciones sintéticas y ejecución real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de aprendizaje ni comparaciones con otras políticas, y el repositorio registra cero descargas y cero likes en el momento de la consulta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para los 51,7 M de parámetros, más el coste del encoder visual y los buffers de observación; en la práctica, menos de 2 GB en fp32.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el cuello de botella será la latencia del bucle de control, no la memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en placas integradas con soporte CUDA.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), carga directa de safetensors desde el Hub o local; no se documentan exportaciones a GGUF, ONNX, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles. La model card no reporta frecuencia de control ni tiempos por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexdev404/cutlery-act-scripted | 51,7 M | no disponible (chunks de acción) | sin benchmarks publicados | apache-2.0 | Hub de Hugging Face, 0 descargas |
| ACT original (paper 2304.13705) | no disponible en la informacion | chunks de acción | tasas de éxito reportadas en el paper para tareas de manipulación | no disponible en la informacion | paper y código de referencia |
| Otras políticas LeRobot (p. ej. diffusion policy, TDMPC) | no disponible en la informacion | no disponible | no disponible en la informacion | habitualmente apache-2.0 en LeRobot | Hub de Hugging Face |

La comparación cuantitativa no es posible con la información disponible: no hay métricas publicadas para este checkpoint ni datos de parámetros y rendimiento de las alternativas en el material proporcionado.

## Limitaciones y advertencias

- Modelo de robótica especializado en una única tarea (disposición de cubiertos); no generaliza a otras tareas sin reentrenamiento.
- Sin benchmarks ni evaluación independiente: el rendimiento real en el robot es desconocido.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación por terceros.
- Depende de las condiciones del dataset de entrenamiento (iluminación, posición de cámara, tipo de robot); la transferencia a otro montaje puede degradarse.
- El nombre `scripted` sugiere datos generados de forma guionizada, lo que puede introducir un sesgo de distribución respecto a demostraciones humanas reales; no confirmado.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial con atribución, pero la ausencia de evaluación hace recomendable validar antes de cualquier despliegue en producción.
- No se documentan requisitos de seguridad física ni protocolos de parada de emergencia; en un robot real deben implementarse a nivel de control, no delegarse en la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexdev404/cutlery-act-scripted
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/Madwesh/cutlery-arrangement-fixedGenV1
