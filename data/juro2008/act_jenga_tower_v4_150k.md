# Juro2008/act_jenga_tower_v4_150k

## Resumen

`act_jenga_tower_v4_150k` es una política de aprendizaje por imitación para robótica publicada por el usuario Juro2008 en Hugging Face, entrenada con la librería LeRobot sobre el dataset `Juro2008/jenga_tower_v4`. Implementa el método Action Chunking with Transformers (ACT), descrito en el artículo arXiv 2304.13705, que predice bloques cortos de acciones en lugar de pasos individuales para reducir el error de acumulación en tareas de manipulación.

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras aptas para inferencia en GPU de consumo. Está especializado en una tarea concreta de manipulación (una torre de Jenga), por lo que no es un modelo de propósito general sino un checkpoint de política entrenado para un entorno y un robot específicos.

Su relevancia es práctica: sirve como ejemplo reproducible de un pipeline completo de LeRobot (entrenamiento con `lerobot-train` y evaluación con `lerobot-record`), y demuestra el flujo estándar para desplegar políticas ACT en robots tipo SO-100. La licencia Apache 2.0 facilita su reutilización y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/jenga_tower_v4 |
| Tamano del repositorio | 0,2 GB |
| Descargas | 16 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador de observaciones (típicamente un backbone visual tipo ResNet o ViT) con un transformer encoder-decoder que genera un chunk de acciones futuras. En lugar de predecir una sola acción por paso, el modelo predice una secuencia corta, lo que mitiga el sesgo de compounding error característico de las políticas de imitación y permite ejecutar movimientos más suaves y coordinados.

El entrenamiento se ha realizado con LeRobot sobre el dataset `Juro2008/jenga_tower_v4`, que contiene datos de teleoperación de la tarea de torre de Jenga. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens o pasos de entrenamiento, ni sobre si se aplicó RLHF o DPO (no aplica en este tipo de política). El nombre del checkpoint (`150k`) sugiere 150.000 pasos de entrenamiento, aunque este dato no está confirmado en la model card. No se documentan innovaciones adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Ejecución de políticas en robots tipo SO-100 follower.
- Evaluación reproducible mediante episodios registrados (`--episodes=10` en el ejemplo de la model card).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento explícito.

## Casos de uso

- Manipulación de torres de Jenga: el modelo está entrenado específicamente para esta tarea y puede ejecutar la política aprendida sobre un robot SO-100 follower mediante `lerobot-record` con `--policy.path` apuntando al checkpoint.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de LeRobot en un entorno controlado antes de entrenar políticas propias.
- Evaluación comparativa de políticas ACT: al ser un checkpoint público con licencia Apache 2.0, puede usarse como baseline frente a nuevas políticas entrenadas sobre el mismo dataset.
- Desarrollo de pipelines de teleoperación a despliegue: el flujo `lerobot-train` → `lerobot-record` documentado en la model card sirve de plantilla para llevar datos de teleoperación a inferencia en robot real.
- Prototipado en laboratorio con GPU de consumo: con 51,7 M de parámetros y 0,2 GB de pesos, es viable ejecutar inferencia en equipos modestos para pruebas de concepto.
- Formación y docencia en robótica: ejemplo didáctico de política de imitación con action chunking, útil para explicar el método ACT y el uso de LeRobot.
- Integración en celdas de manipulación de precisión: la predicción de chunks reduce el error acumulado, lo que resulta adecuado para tareas que requieren coordinación fina de movimientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en fp32 el peso ronda los 0,2 GB, por lo que la VRAM necesaria es baja (del orden de 1-2 GB incluyendo buffers de observación y batch).
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; el ejemplo de la model card usa `--policy.device=cuda`.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), y en general el stack de LeRobot sobre PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_tower_v4_150k | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | variable | no aplica | no disponible | variable | Hugging Face |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento publicados en la información proporcionada; la comparativa se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un único dataset de teleoperación, la política puede sobreajustarse a las condiciones de ese entorno (iluminación, posición de cámara, robot concreto).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: el checkpoint está entrenado para una tarea y un robot específicos (SO-100 follower en el ejemplo); no se garantiza su transferencia a otros robots, tareas o configuraciones de cámara. No se documentan métricas de éxito, número de episodios de entrenamiento ni procedimiento de evaluación más allá del ejemplo de `lerobot-record`.
- El número de descargas (16) y likes (0) indica un uso muy limitado y poca validación comunitaria.
- El nombre del checkpoint sugiere 150.000 pasos de entrenamiento, pero este dato no está confirmado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_tower_v4_150k
- Dataset: https://huggingface.co/datasets/Juro2008/jenga_tower_v4
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
