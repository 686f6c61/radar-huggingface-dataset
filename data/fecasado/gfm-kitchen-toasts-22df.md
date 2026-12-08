# fecasado/gfm-kitchen-toasts-22dF

## Resumen

GFM Kitchen Toasts 22dF (identificador `fecasado/gfm-kitchen-toasts-22dF`) es una política robótica entrenada con LeRobot y publicada por el usuario fecasado. Implementa el método gaze_flow_matching, una variante de flow matching orientada a la generación de acciones motrices a partir de observaciones visuales y de estado del robot. El modelo resuelve una tarea concreta de manipulación en entorno de cocina: trasladar tostadas a un plato, según indica el dataset asociado `fecasado/toasts-to-plate-v2-320x240`.

El modelo pesa aproximadamente 75,2 millones de parámetros (dato extraído de los pesos en safetensors) y el repositorio ocupa 0,3 GB, lo que lo sitúa en la franja de políticas ligeras aptas para ejecución en tiempo real sobre hardware modesto. Se distribuye bajo licencia Apache 2.0 y en formato safetensors, integrado en el ecosistema LeRobot.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional generalista, sino una política de imitación especializada en una única tarea. Resulta útil como referencia para quienes trabajan con flow matching aplicado a robótica y quieren reproducir o adaptar un pipeline de entrenamiento y despliegue con LeRobot sobre un robot tipo SO-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gaze_flow_matching (política de imitación con flow matching, integrada en LeRobot) |
| Parametros totales | 75.248.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica: no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá del nombre del método, gaze_flow_matching. Por el contexto del ecosistema LeRobot y del pipeline `robotics`, se trata de una política de imitación que aprende una distribución de acciones condicionada a observaciones (típicamente imágenes de cámara y estado de las articulaciones) mediante flow matching, una familia de modelos generativos que aprende un campo de velocidades para transportar ruido hacia la acción objetivo. El calificativo "gaze" sugiere un componente de atención o modelado de la mirada, pero la información proporcionada no especifica su funcionamiento.

El entrenamiento se realizó con LeRobot sobre el dataset `fecasado/toasts-to-plate-v2-320x240`, que fija la resolución de las observaciones visuales en 320x240 píxeles. No se dispone de datos sobre número de episodios, número de tokens o muestras, composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de ajuste. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de trayectorias de acción para control robótico de manipulación, condicionadas a observaciones visuales y de estado.
- Ejecución de una tarea específica de pick-and-place en cocina: trasladar tostadas a un plato.
- Aprendizaje por imitación a partir de demostraciones recogidas con LeRobot.
- Integración con el pipeline de LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- Compatibilidad con robots del ecosistema LeRobot, como el `so100_follower` citado en la model card.
- No dispone de soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento, por su naturaleza de política robótica.

## Casos de uso

- Automatización de tareas de cocina: el modelo puede ejecutar la secuencia de recogida y colocación de tostadas en un plato, sirviendo como base para demostraciones de manipulación doméstica con robots de bajo coste.
- Reproducción de investigación en flow matching: al ser un checkpoint público con licencia permisiva, permite reproducir y comparar el método gaze_flow_matching frente a otras políticas de imitación en LeRobot.
- Punto de partida para fine-tuning: equipos que quieran adaptar una política de manipulación a una tarea similar pueden partir de estos pesos y reentrenar con su propio dataset en LeRobot.
- Validación de pipelines de despliegue: útil para probar el flujo `lerobot-record` con `--policy.path` sobre un robot SO-100 y verificar latencias y estabilidad en tiempo real.
- Docencia y prototipado en robótica: el tamaño reducido (75 M de parámetros, 0,3 GB) facilita su uso en laboratorios y aulas con GPUs de gama media.
- Benchmark interno de políticas ligeras: sirve como referencia de rendimiento para comparar nuevas políticas de imitación en tareas de manipulación con observaciones de baja resolución (320x240).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 75,2 M de parámetros en safetensors (probablemente fp32, ~0,3 GB), la inferencia cabría holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una RTX 3060, RTX 4060 o superiores serían suficientes; también cabría en GPUs integradas o CPU para inferencia de baja frecuencia.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de `--policy.device=cuda` para entrenamiento e inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GFM Kitchen Toasts 22dF | 75,2 M | no aplica | Manipulación (tostadas a plato) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | Manipulación genérica (según dataset) | según checkpoint | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | no disponible | no disponible | Manipulación genérica | según checkpoint | Hugging Face |

La información proporcionada no incluye datos de rendimiento de alternativas, por lo que la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (tostadas a plato); no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni mantiene conversaciones.
- No se documentan sesgos, pero al entrenarse con un dataset concreto puede heredar sesgos de las demostraciones (posiciones, iluminación, objetos específicos).
- Riesgo de fallo ante cambios en el entorno (iluminación, disposición de objetos, tipo de robot) no cubiertos por el dataset de entrenamiento.
- La model card es una plantilla sin completar ("Model type not recognized"), lo que limita la trazabilidad del entrenamiento y la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre seguridad en entornos reales.
- No se especifican requisitos de calibración del robot ni protocolos de seguridad; su uso en producción requiere validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/fecasado/gfm-kitchen-toasts-22dF
- Dataset asociado: https://huggingface.co/datasets/fecasado/toasts-to-plate-v2-320x240
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
