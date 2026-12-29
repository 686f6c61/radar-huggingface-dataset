# AnhChenYunMJ/act_cutlery_v1

## Resumen
`AnhChenYunMJ/act_cutlery_v1` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face Hub por el usuario AnhChenYunMJ y entrenada con la librería LeRobot. ACT predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de compuesta y facilita el control continuo en tareas de manipulación.

El modelo está entrenado sobre el dataset `blingblongringrong/cutlery-sm-v1`, orientado a la manipulación de cubiertos, y está pensado para ejecutarse sobre robots tipo SO100 follower mediante los scripts `lerobot-train` y `lerobot-record`. Su relevancia radica en que permite reproducir un pipeline completo de imitación robótica (entrenamiento, evaluación y despliegue) con pesos abiertos bajo licencia Apache 2.0.

El repositorio ocupa 0,2 GB y contiene 51.673.736 parámetros en formato safetensors. No se dispone de resultados de benchmarks ni de métricas de éxito publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que emplea un transformer para predecir secuencias cortas de acciones (chunks) a partir de observaciones, en lugar de predecir una única acción por paso. El modelo se entrena con datos de teleoperación y combina un encoder de observaciones con un decoder autorregresivo que genera el chunk de acciones; esta formulación, descrita en el paper arXiv:2304.13705, suele mejorar la estabilidad frente a políticas paso a paso.

El entrenamiento se ha realizado con LeRobot sobre el dataset `blingblongringrong/cutlery-sm-v1`. No se detallan en la información disponible el número de tokens, la composición del dataset, el número de episodios, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se indica si se empleó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades
- Generación de acciones robóticas por chunks a partir de observaciones del entorno.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- Ejecución de políticas sobre robots SO100 follower mediante `lerobot-record`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio, modo thinking): no disponibles en la información proporcionada.

## Casos de uso
- Manipulación de cubiertos en entornos de laboratorio: el modelo puede ejecutar tareas de agarre y colocación de cubiertos aprendidas del dataset `cutlery-sm-v1`, adecuado para prototipos de investigación en robótica de manipulación.
- Evaluación reproducible de políticas de imitación: permite reproducir experimentos de ACT con LeRobot usando los scripts documentados, útil para comparar configuraciones de entrenamiento.
- Desarrollo de pipelines de teleoperación a autonomía: sirve como punto de partida para convertir demostraciones teleoperadas en políticas autónomas sobre el robot SO100.
- Benchmarking interno de hardware robótico: al ser un modelo pequeño (51,7 M de parámetros), puede ejecutarse en equipos modestos para validar latencias y comportamiento del robot.
- Educación y formación en robótica: su licencia Apache 2.0 y su tamaño reducido lo hacen adecuado para cursos y talleres sobre aprendizaje por imitación.
- Integración en flujos de CI para robótica: los scripts de entrenamiento y evaluación permiten automatizar pruebas de regresión de políticas en entornos simulados o reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors, el peso en memoria es de aproximadamente 0,2 GB en precisión nativa.
- GPU recomendadas: no disponible; el script de entrenamiento documentado usa `--policy.device=cuda`, por lo que se recomienda una GPU con soporte CUDA.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del modelo es plausible que quepa en GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas ACT para manipulación de cubiertos).

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; el riesgo principal es el fallo de la política en tareas fuera de la distribución del dataset de entrenamiento.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es lingüístico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan condiciones adicionales del dataset de entrenamiento.
- Caveats para producción: el modelo está entrenado sobre un dataset específico (`cutlery-sm-v1`) y un robot concreto (SO100 follower); su generalización a otras tareas, robots o entornos no está documentada. No hay métricas de éxito publicadas.

## Enlaces
- Hugging Face: https://huggingface.co/AnhChenYunMJ/act_cutlery_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: blingblongringrong/cutlery-sm-v1 (referenciado en la model card; no se proporciona URL directa)
