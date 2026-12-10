# kodaiyen/diffusion_toyblocks_B_o2h64a32

## Resumen

`kodaiyen/diffusion_toyblocks_B_o2h64a32` es una política de control visuomotor entrenada con el algoritmo Diffusion Policy y publicada en el ecosistema LeRobot. No es un modelo de lenguaje: es un modelo de robótica que trata el control motor como un proceso generativo de difusión, produciendo trayectorias de acción multimodales y suaves que funcionan especialmente bien en tareas de manipulación con contacto rico. Lo desarrolla el usuario kodaiyen y se distribuye con licencia Apache 2.0.

El modelo tiene 266.802.560 parámetros (aproximadamente 267 millones) y un tamaño de repositorio de 1,1 GB en formato safetensors. Está entrenado sobre el dataset `taica-physical-ai-2026fw/toy-blocks-demos-B`, un conjunto de demostraciones de manipulación de bloques de juguete. El sufijo del nombre (`o2h64a32`) sugiere una configuración de observación con historial de 2 pasos, horizonte de predicción de 64 y horizonte de acción de 32, aunque estos valores no se confirman en la model card.

Es relevante para quienes trabajan en aprendizaje por imitación y robótica de manipulación, ya que Diffusion Policy es una de las referencias consolidadas para políticas generativas y este checkpoint permite reproducir el pipeline completo de entrenamiento y evaluación con LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parámetros totales | 266.802.560 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de imagen y estado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | taica-physical-ai-2026fw/toy-blocks-demos-B |
| Tamaño del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

Diffusion Policy formula el control visuomotor como un proceso de difusión generativo: en lugar de predecir una única acción de forma determinista, el modelo aprende a denoizar una secuencia de acciones condicionada por las observaciones (imágenes y estado del robot). Esto permite representar distribuciones multimodales de comportamiento y genera trayectorias suaves y coherentes, lo que resulta ventajoso en tareas de manipulación con contacto. La implementación corresponde a la descrita en el paper arXiv:2303.04137 y se integra en LeRobot.

El entrenamiento se realizó sobre el dataset `taica-physical-ai-2026fw/toy-blocks-demos-B`, compuesto por demostraciones de manipulación de bloques de juguete. No se dispone de información sobre el número de episodios, el número de tokens o pasos de entrenamiento, la composición exacta del dataset ni sobre si se aplicaron técnicas de refinamiento posteriores. La model card no detalla innovaciones adicionales más allá del propio esquema de difusión.

## Capacidades

- Generación de trayectorias de acción multimodales y suaves mediante difusión.
- Control visuomotor a partir de observaciones de imagen y estado del robot.
- Manipulación con contacto rico (contact-rich manipulation), el escenario para el que Diffusion Policy está diseñado.
- Ejecución de políticas entrenadas por imitación sobre robots compatibles con LeRobot (por ejemplo, SO-100 follower, según el ejemplo de la model card).
- Entrenamiento desde cero y evaluación mediante las herramientas `lerobot-train` y `lerobot-record`.
- No dispone de capacidades de lenguaje, visión general, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Manipulación de bloques de juguete en laboratorio: el modelo reproduce las demostraciones del dataset `toy-blocks-demos-B` para apilar o manipular bloques, aprovechando la generación de trayectorias suaves de Diffusion Policy en tareas con contacto.
- Evaluación de políticas de imitación: sirve como checkpoint de referencia para comparar variantes de Diffusion Policy con distintas configuraciones de horizonte de observación y acción (el sufijo `o2h64a32` sugiere precisamente eso).
- Reproducción de experimentos: permite reproducir el pipeline completo de LeRobot (entrenamiento, guardado de checkpoints y evaluación con `lerobot-record`) sobre un robot SO-100 follower.
- Docencia e investigación en robótica: al ser un modelo pequeño (267 M de parámetros) y con licencia permisiva, es adecuado para cursos y prototipos de aprendizaje por imitación.
- Base para fine-tuning: puede servir como punto de partida para reentrenar sobre nuevos datasets de manipulación con la misma configuración.
- Pruebas de despliegue en hardware de bajo coste: su tamaño reducido facilita ejecutarlo en estaciones de trabajo con GPU de consumo para experimentación en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 266,8 M de parámetros, los pesos en precisión completa ocupan aproximadamente 1,1 GB, por lo que la inferencia cabría en GPUs de consumo con holgura.
- GPU recomendadas: no especificadas en la model card; el ejemplo de entrenamiento usa `--policy.device=cuda`.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) sobre robots compatibles como SO-100 follower.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de Diffusion Policy ni políticas comparables con datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni un modelo de visión general; no debe evaluarse con benchmarks de texto.
- Entrenado exclusivamente sobre el dataset `toy-blocks-demos-B`; su generalización a otras tareas, objetos o entornos no está documentada.
- Sin datos publicados de benchmarks, por lo que no se puede verificar su rendimiento frente a alternativas.
- El número de descargas y likes es cero, lo que sugiere que no ha sido validado por la comunidad.
- La model card es genérica y no documenta hiperparámetros, composición del dataset ni detalles de entrenamiento; el significado exacto del sufijo `o2h64a32` no se confirma.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del robot recae en el integrador; no hay garantías de seguridad para despliegues físicos.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kodaiyen/diffusion_toyblocks_B_o2h64a32
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
