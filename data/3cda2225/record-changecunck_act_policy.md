# 3cda2225/record-ChangeCunck_act_policy

## Resumen

`record-ChangeCunck_act_policy` es una política de imitación basada en ACT (Action Chunking with Transformers) publicada en Hugging Face por el usuario `3cda2225` mediante la librería LeRobot. ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, entrenado a partir de datos de teleoperación, y suele alcanzar tasas de éxito elevadas en tareas de manipulación robótica.

El modelo se ha entrenado sobre el dataset `3cda2225/record-ChangeCunck_20261217_152841` y está orientado a su despliegue en robots compatibles con LeRobot, como el `so100_follower` que aparece en los ejemplos de la model card. Con 51.668.614 parámetros de pesos completos y un tamaño de repositorio de 0,2 GB, es una política ligera pensada para ejecución en tiempo real sobre hardware modesto.

Su relevancia radica en que ejemplifica el flujo actual de robótica open source con LeRobot: entrenamiento reproducible desde un dataset propio, pesos en safetensors y evaluación directa con `lerobot-record`. No obstante, al ser un modelo entrenado para una tarea concreta ("ChangeCunck"), su utilidad fuera de ese entorno es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer para imitación robótica |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación descrito en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura se basa en un transformer que procesa observaciones (típicamente imágenes de cámara y estado del robot) y genera secuencias de acciones.

El entrenamiento se realizó con LeRobot sobre el dataset `3cda2225/record-ChangeCunck_20261217_152841`, que contiene episodios de teleoperación. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; en un método de imitación supervisada como ACT estos datos no son aplicables en el sentido habitual de los LLM. No se documentan innovaciones adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Predicción de chunks de acciones para control robótico en tareas de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Evaluación y despliegue sobre robots compatibles, como `so100_follower`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas ni visión generalista.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Manipulación robótica repetitiva en laboratorio: el modelo ejecuta la tarea "ChangeCunck" aprendida del dataset de teleoperación, prediciendo chunks de acciones que estabilizan el control frente a errores acumulados.
- Evaluación de políticas de imitación: sirve como checkpoint de referencia para comparar configuraciones de entrenamiento con LeRobot sobre el mismo dataset.
- Despliegue en robots de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, puede ejecutarse en hardware embebido o GPUs de consumo para control en tiempo real.
- Investigación en action chunking: permite reproducir y extender el método ACT del paper arXiv:2304.13705 con datos propios.
- Automatización de tareas de pick-and-place: el modelo puede adaptarse a tareas de recogida y colocación si se reentrena con datasets similares.
- Prototipado de pipelines de robótica open source: integración con `lerobot-record` para grabar episodios de evaluación y medir tasas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, la huella en memoria es inferior a 1 GB en precisión completa.
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna (RTX 3060 o superior), aunque no se documenta oficialmente.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo `cuda` en entrenamiento según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| record-ChangeCunck_act_policy | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| ACT (implementación de referencia LeRobot) | no disponible | no disponible | no disponible | Apache 2.0 | GitHub Hugging Face/lerobot |
| Políticas de imitación comparables (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para este checkpoint concreto; la comparación se limita a la familia ACT y a alternativas de imitación robótica sin cifras verificables.

## Limitaciones y advertencias

- Modelo entrenado para una tarea específica ("ChangeCunck"); no generaliza a otras tareas sin reentrenamiento.
- Sin datos de benchmarks ni tasas de éxito publicadas; el rendimiento real es desconocido.
- No es un modelo de lenguaje: no tiene capacidades de texto, código ni razonamiento lingüístico.
- Sesgos conocidos: no documentados; al depender de datos de teleoperación, hereda los sesgos de las demostraciones.
- Riesgo de alucinación en el sentido de acciones incorrectas fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se documentan restricciones adicionales.
- Caveat para producción: 0 descargas y 0 likes en el Hub; no hay evidencia de validación externa ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/3cda2225/record-ChangeCunck_act_policy
- Dataset: https://huggingface.co/datasets/3cda2225/record-ChangeCunck_20261217_152841
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
