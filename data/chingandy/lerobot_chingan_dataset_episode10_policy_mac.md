# chingandy/lerobot_chingan_dataset_episode10_policy_mac

## Resumen

`chingandy/lerobot_chingan_dataset_episode10_policy_mac` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) y publicada en el Hub a través de la librería LeRobot de Hugging Face. El repositorio contiene los pesos en formato safetensors de un modelo de ~51,7 millones de parámetros que predice secuencias cortas de acciones ("action chunks") a partir de observaciones visuales y propioceptivas, en lugar de predecir una sola acción paso a paso. Está asociado al dataset `chingandy/lerobot_chingan_dataset_episode10_640x480_old`, del que toma los datos de demostraciones teleoperadas.

El modelo resuelve el problema de aprender políticas de control robótico a partir de demostraciones humanas (imitation learning), con la particularidad de que ACT mitiga la acumulación de errores mediante la predicción de bloques de acciones y una arquitectura de tipo CVAE con codificador visual transformer. Su relevancia práctica es acotada: es un artefacto experimental de un usuario individual, con 0 descargas y 0 likes en el momento de la consulta, orientado a reproducir una tarea concreta grabada en un único episodio de entrenamiento, no a un uso generalista.

La ficha documenta únicamente la información disponible en el Hub y en la model card; los datos no publicados se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y decodificador transformer |
| Parámetros totales | 51.668.662 (según metadatos de pesos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre ventanas de observación del episodio) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, sin variantes cuantizadas en el repo) |
| Idiomas soportados | No disponibles (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería: lerobot) |

Otros datos del repositorio: pipeline `robotics`, referencia arXiv 2304.13705, tamaño del repo 0,2 GB, creado el 2026-12-29 y actualizado el 2026-12-29.

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705. Combina un codificador visual de tipo transformer (que procesa las imágenes de cámara) con un transformer decodificador que genera un chunk de acciones futuras, y emplea un componente de autoencoder variacional condicional (CVAE) para modelar la variabilidad de las demostraciones humanas durante el entrenamiento. En inferencia se usa la ruta determinista, sin el muestreo latente. La predicción por bloques de acciones, en lugar de acción a acción, reduce el horizonte efectivo de planificación y la acumulación de errores típica de las políticas reactivas.

El entrenamiento se realizó con LeRobot (`lerobot-train --policy.type=act`) sobre el dataset `chingandy/lerobot_chingan_dataset_episode10_640x480_old`, según indica la model card. No se especifican en la información disponible el número de tokens, el número de episodios, la composición del dataset, la resolución efectiva de las cámaras, el robot objetivo ni si hubo fases de ajuste adicionales. El nombre del repositorio sugiere una grabación de un único episodio (episode10) a 640x480, y el sufijo `_mac` sugiere entrenamiento o ejecución en hardware Apple, pero ninguno de estos extremos está confirmado en la documentación.

## Capacidades

- Generación de acciones robóticas por chunks a partir de observaciones visuales y de estado del robot.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Control de robots compatibles con LeRobot, con ejemplos en la model card para `so100_follower`.
- Evaluación mediante `lerobot-record`, con grabación de episodios de evaluación y prefijo `eval_` en el repositorio de dataset.
- Integración con el ecosistema LeRobot para entrenamiento, checkpoints y publicación en el Hub.
- Registro opcional de experimentos con Weights & Biases (`--wandb.enable=true` en el comando de entrenamiento).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes, capacidades multilingües, modo de pensamiento ni audio.

## Casos de uso

- Reproducción de una tarea robótica concreta en laboratorio: cargar la política con `--policy.path` en `lerobot-record` sobre un robot `so100_follower` y ejecutar 10 episodios de evaluación para medir la tasa de éxito de la tarea aprendida.
- Punto de partida para fine-tuning con datos propios: usar esta política como referencia de configuración ACT y reentrenar con un dataset mayor mediante `lerobot-train`, aprovechando que la arquitectura y los hiperparámetros por defecto están integrados en LeRobot.
- Validación de pipelines de imitación en hardware de consumo: con 51,7 millones de parámetros y un repo de 0,2 GB, el modelo es viable en equipos con GPU modesta o Apple Silicon, lo que permite iterar sobre el pipeline de datos antes de escalar a clústeres.
- Docencia y experimentación en aprendizaje por imitación: sirve como ejemplo mínimo y reproducible de una política ACT completa, con dataset asociado y comandos de entrenamiento e inferencia documentados.
- Comparación de estrategias de chunking de acciones: permite medir empíricamente el efecto de predecir bloques de acciones frente a políticas paso a paso en una tarea acotada.
- Pruebas de integración de LeRobot en CI: el repositorio puede usarse como fixture para verificar que las versiones de LeRobot cargan checkpoints safetensors y ejecutan `lerobot-record` sin errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en precisión fp32 los pesos ocupan aproximadamente 0,2 GB, a lo que hay que sumar las activaciones del codificador visual y del decodificador transformer.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo es ejecutable en GPU consumer (RTX 3060, RTX 4090) y en Apple Silicon; el sufijo `_mac` del repositorio sugiere que se entrenó o probó en un Mac.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, aunque el dato exacto no está publicado.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo `cuda` en entrenamiento según el comando de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chingandy/lerobot_chingan_dataset_episode10_policy_mac | 51.668.662 | No disponible | No disponible | Apache-2.0 | Hub de Hugging Face, 0 descargas |
| Políticas ACT de referencia en LeRobot | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Difusión de políticas (diffusion policy) para imitación robótica | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Otras políticas publicadas por usuarios en el Hub de LeRobot | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos comparables en la información proporcionada; la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado presumiblemente sobre un único episodio (`episode10`): la generalización a variaciones de posición, iluminación u objetos es muy limitada y no está evaluada.
- Sin métricas de éxito publicadas: no hay evidencia documentada del rendimiento real de la política.
- Sesgos conocidos: no disponibles; en políticas de imitación los sesgos provienen de la distribución de las demostraciones, que aquí no se describe.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: al ser un modelo de control, los fallos se manifiestan como movimientos erráticos o inseguros, por lo que requiere supervisión física y límites de par/velocidad en el robot.
- Limitaciones de contexto e idioma: no aplica en el sentido lingüístico; la ventana de observación y el horizonte de chunk no están documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución y aviso de cambios; no obstante, el modelo se distribuye sin garantías.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo día, por lo que no debe considerarse un artefacto validado para despliegue productivo.
- Dependencia de versión: el checkpoint está ligado a la librería LeRobot y a la configuración del robot `so100_follower`; cambios de versión pueden romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chingandy/lerobot_chingan_dataset_episode10_policy_mac
- Dataset asociado: https://huggingface.co/datasets/chingandy/lerobot_chingan_dataset_episode10_640x480_old
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
