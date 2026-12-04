# kavin734/ihategreenblocksplswork

## Resumen

`kavin734/ihategreenblocksplswork` es una política de robótica entrenada con el método ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice trozos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario kavin734 en Hugging Face usando la librería LeRobot de Hugging Face, y está pensado para controlar un robot seguidor tipo SO-100 en una tarea concreta de manipulación (el nombre del dataset sugiere una tarea de retirada o manipulación de bloques verdes).

No es un modelo de lenguaje: es un policy de robótica de 51,7 millones de parámetros, con pesos en formato safetensors y un tamaño de repositorio de 0,2 GB. Su relevancia es acotada: sirve como ejemplo práctico de entrenamiento de políticas de imitación con LeRobot y como checkpoint reutilizable para quien quiera evaluar o adaptar ACT en un setup similar.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del repositorio. Muchos datos técnicos (composición del dataset, hiperparámetros, resultados de evaluación) no están publicados y se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder de visión y decoder de acciones |
| Parámetros totales | 51.678.855 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | local/ihategreenblocks_merged_fixed_noidle |
| Tamaño del repositorio | 0,2 GB |
| Descargas | 30 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un encoder visual (procesa las imágenes de las cámaras del robot), un encoder de estado (posiciones articulares y otras observaciones) y un decoder transformer que genera un chunk de acciones futuras de una sola vez, en lugar de predecir acción a acción. Este chunking reduce el error de compounding y mejora la estabilidad en tareas de manipulación fina.

El entrenamiento se realizó con LeRobot sobre el dataset `local/ihategreenblocks_merged_fixed_noidle`, que no está publicado en abierto y del que no se conocen número de episodios, frecuencia de captura, número de cámaras ni composición exacta. No hay información sobre aumentación de datos, regularización temporal (temporal ensembling) ni sobre si se aplicó algún tipo de RLHF o ajuste posterior: ACT es puramente supervisado sobre demostraciones teleoperadas. La model card no detalla hiperparámetros de entrenamiento (learning rate, batch size, número de épocas, tamaño del chunk de acciones).

## Capacidades

- Control de robot manipulador mediante predicción de chunks de acciones a partir de observaciones visuales y de estado.
- Aprendizaje por imitación a partir de demostraciones teleoperadas; no requiere definición explícita de recompensas.
- Ejecución de una tarea concreta de manipulación (manipulación de bloques verdes) en un entorno de laboratorio.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train`, evaluación e inferencia con `lerobot-record`.
- Compatible con robots seguidores tipo SO-100 (`so100_follower`) según el ejemplo de la model card.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto: no es un modelo de lenguaje.
- Sin capacidades multilingües, de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas ACT en un robot SO-100: cargar el checkpoint con `--policy.path` y ejecutar `lerobot-record` para medir la tasa de éxito en la tarea de bloques verdes. Es el uso directo previsto por el autor.
- Reproducción de experimentos de imitación: servir como referencia de checkpoint entrenado para comparar con nuevas políticas entrenadas sobre el mismo dataset.
- Base para fine-tuning: partir de estos pesos y ajustar con un dataset propio de manipulación de bloques u objetos similares, reduciendo el tiempo de entrenamiento frente a entrenar desde cero.
- Docencia y formación en robótica de imitación: ejemplo real y ligero (0,2 GB) para explicar el pipeline completo de LeRobot (captura, entrenamiento, evaluación).
- Pruebas de integración de LeRobot en CI: usar el checkpoint como artefacto de prueba para validar que un pipeline de inferencia arranca y produce acciones coherentes.
- Benchmark interno de hardware: medir latencia de inferencia de ACT en distintas GPUs con un modelo de 51,7 M de parámetros como carga de trabajo reproducible.
- Prototipado de tareas pick-and-place: adaptar la política a una celda de manipulación con objetos de color similar para validar la viabilidad antes de invertir en un dataset mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, curvas de entrenamiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos safetensors, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más. El cuello de botella real es el encoder visual y el tamaño de las imágenes de entrada, no el número de parámetros.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento se recomienda al menos una RTX 3090 o superior si se aumenta el batch size.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU NVIDIA modernas e incluso en iGPU con suficiente memoria compartida para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), scripts propios con PyTorch y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles. Dependen del robot, la frecuencia de control y el hardware; ACT está diseñado para inferencia en tiempo real en frecuencias de control típicas de brazos manipuladores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/ihategreenblocksplswork (ACT) | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face, 30 descargas |
| Políticas ACT de referencia en LeRobot | variable (decenas de M) | no aplica | tasas de éxito publicadas por tarea en la documentación de LeRobot | apache-2.0 | Hugging Face / LeRobot |
| Diffusion Policy (otra familia de imitación) | variable | no aplica | no comparable directamente sin mismo dataset | MIT / apache-2.0 según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento del modelo ni de comparaciones controladas con alternativas sobre el mismo dataset, por lo que la comparativa es estructural y no de resultados.

## Limitaciones y advertencias

- Modelo específico de una tarea y un entorno: no generaliza a otras tareas, objetos o configuraciones de robot sin reentrenamiento o fine-tuning.
- Dataset de entrenamiento no publicado (`local/...`): imposible auditar la calidad, diversidad y posibles sesgos de las demostraciones.
- Sin métricas de evaluación publicadas: no se puede afirmar su tasa de éxito ni su robustez ante cambios de iluminación, posición de cámara u objetos.
- Riesgo de sobreajuste a las condiciones exactas de captura (colores, fondo, posiciones iniciales); el nombre del modelo sugiere una dependencia fuerte del color de los bloques.
- Sin información sobre seguridad física: no hay garantías de comportamiento seguro en presencia de humanos u obstáculos; se requiere supervisión y paradas de emergencia en el robot.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de documentación sobre el dataset y el entrenamiento limita la confianza para producción.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni tareas cognitivas.
- Repositorio con 30 descargas y 0 likes: sin comunidad ni soporte; el autor no ofrece garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/ihategreenblocksplswork
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
