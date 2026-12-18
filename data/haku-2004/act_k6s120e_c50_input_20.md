# Haku-2004/act_k6s120e_c50_input_20

## Resumen

`Haku-2004/act_k6s120e_c50_input_20` es una política de imitación basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha publicado el usuario Haku-2004 en Hugging Face, entrenado y empaquetado con la librería LeRobot de Hugging Face, y está orientado a robótica (pipeline `robotics`).

Se trata de un checkpoint pequeño (51,6 millones de parámetros, repo de 0,2 GB) entrenado sobre el dataset `Haku-2004/k6_4seg`, presumiblemente de demostraciones teleoperadas. Su relevancia es práctica: permite reproducir un flujo completo de entrenamiento y despliegue de una política de control robótico con herramientas abiertas (LeRobot) y licencia Apache 2.0, sin dependencias de modelos de lenguaje ni de APIs externas.

No es un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto conversacional. Es una política de control que mapea observaciones (típicamente imágenes de cámara y estado del robot) a comandos de actuación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.619.974 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Haku-2004/k6_4seg |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras. La arquitectura combina un codificador de observaciones (habitualmente un backbone visual tipo ResNet o ViT para las imágenes de cámara, más el estado propioceptivo del robot) con un transformer que genera la secuencia de acciones del chunk, y un decodificador de estilo CVAE que modela la variabilidad de las demostraciones humanas.

El entrenamiento se realiza con LeRobot sobre el dataset `Haku-2004/k6_4seg`, que según el nombre apunta a episodios de 4 segundos con una configuración concreta de tarea y robot. El nombre del checkpoint (`k6s120e_c50_input_20`) sugiere parámetros de entrenamiento como 120 épocas y un chunk de 50 pasos, aunque la model card no lo documenta explícitamente. No se dispone de información sobre número de demostraciones, composición del dataset, aumentos de datos ni si hubo ajuste fino posterior.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones, apto para tareas de manipulación aprendidas de demostraciones teleoperadas.
- Ejecución autónoma de políticas entrenadas: se evalúa con `lerobot-record` sobre robots compatibles (el ejemplo de la model card usa `so100_follower`).
- Entrenamiento reproducible desde cero con `lerobot-train` sobre datasets del Hub.
- Integración con el ecosistema LeRobot (checkpoints, datasets, registro de episodios).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de pensamiento ni de etiquetas think.

## Casos de uso

- Manipulación robótica de precisión en laboratorio: la política predice chunks de 50 acciones, lo que reduce el efecto de errores puntuales de predicción y suaviza el control en tareas de agarre y colocación.
- Replicación de tareas teleoperadas: partiendo de demostraciones grabadas por un operador humano, se entrena una política que reproduce la tarea de forma autónoma en un robot de bajo coste como el SO-100.
- Evaluación comparativa de políticas: sirve como checkpoint de referencia para medir tasas de éxito con `lerobot-record` y `--episodes=10` frente a otras configuraciones de entrenamiento.
- Prototipado académico de aprendizaje por imitación: el tamaño reducido (51,6 M de parámetros) permite iterar rápidamente en un solo equipo con GPU de consumo.
- Automatización de tareas repetitivas en celdas de montaje: el chunking de acciones facilita movimientos consistentes en tareas de pick-and-place de corta duración (episodios de 4 segundos según el dataset).
- Base para ajuste fino en tareas nuevas: al ser una política ACT estándar con licencia Apache 2.0, puede reentrenarse sobre datasets propios de otro robot o tarea sin restricciones de uso comercial.
- Docencia y formación en robótica: el flujo completo (dataset, entrenamiento, evaluación) es reproducible con comandos de LeRobot y no requiere infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de entrenamiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repo), la inferencia en FP32 ocupa del orden de 0,2 GB de pesos, más las activaciones del backbone visual y del transformer, que dependen de la resolución de imagen y del tamaño del chunk.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente; el ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque el autor no publica requisitos concretos.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haku-2004/act_k6s120e_c50_input_20 | 51,6 M | Política ACT (LeRobot) | no aplica | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | no disponible | Política ACT | no aplica | variable (según autor) | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | no disponible | Política de difusión | no aplica | variable (según autor) | Hugging Face |
| Políticas pi0 / SmolVLA (LeRobot) | no disponible | VLA (visión-lenguaje-acción) | no disponible | variable (según autor) | Hugging Face |

No se dispone de datos de rendimiento de estas alternativas en la información proporcionada, por lo que la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset concreto (`k6_4seg`), la política hereda la distribución de escenas, iluminación y objetos de esas demostraciones y puede degradarse fuera de ella.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de acción incorrectas ante observaciones fuera de distribución.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje ni tiene ventana de contexto conversacional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub, sin validación externa conocida; no se publican tasas de éxito ni condiciones de evaluación. Antes de usarlo en un robot real debe validarse en entorno controlado. El nombre del checkpoint sugiere hiperparámetros (épocas, chunk, entradas) que no están confirmados en la model card.
- Dependencia de la librería LeRobot y de la compatibilidad del robot (el ejemplo usa `so100_follower`); no se garantiza funcionamiento en otras plataformas sin reentrenamiento o ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haku-2004/act_k6s120e_c50_input_20
- Dataset de entrenamiento: https://huggingface.co/datasets/Haku-2004/k6_4seg
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
