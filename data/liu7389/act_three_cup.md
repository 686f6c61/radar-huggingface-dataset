# Liu7389/act_three_cup

## Resumen
`Liu7389/act_three_cup` es una política de robótica basada en Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice bloques o "chunks" de acciones de corta duración en lugar de pasos individuales. El modelo lo ha entrenado y publicado el usuario Liu7389 mediante la librería LeRobot de Hugging Face, sobre el conjunto de datos `Liu7389/three-cup-stacking` (tarea de apilado de tres vasos), y está asociado al artículo arXiv:2304.13705.

Su relevancia radica en dos factores: por un lado, ACT es un método de referencia en manipulación robótica que habitualmente logra tasas de éxito altas entrenando con datos de teleoperación; por otro, se distribuye en el formato nativo de LeRobot (safetensors), listo para inferencia y evaluación sobre robots compatibles como el SO-100 follower. Los pesos suman 51.673.736 parámetros, el repositorio ocupa 0,2 GB y la licencia es Apache 2.0, lo que facilita su despliegue tanto en investigación como en prototipos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT) para políticas de robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin salida de語言) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación basado en Transformer que, en lugar de predecir una acción por paso, genera un chunk de acciones futuras de corta duración. Esto reduce el efecto de la acumulación de errores y permite obtener trayectorias más estables con datos de teleoperación. El modelo se entrenó con LeRobot (`lerobot-train`) sobre el dataset `Liu7389/three-cup-stacking`, específico de la tarea de apilado de tres vasos.

No se dispone de detalles sobre el número de episodios, la composición exacta del dataset ni si hubo etapas adicionales como RLHF o DPO; en modelos de imitación como ACT esto no es habitual. Se recomienda revisar la documentación oficial de ACT para la definición completa de hiperparámetros (número de capas, dimensión de embeddings, longitud del chunk de acciones, etc.).

## Capacidades
- Control robótico por imitación en tareas de manipulación (apilado de vasos como tarea objetivo).
- Predicción de chunks de acciones en lugar de una sola acción por paso.
- Integración nativa con LeRobot para entrenamiento, inferencia y evaluación.
- Evaluación sobre robots compatibles, como `so100_follower`, mediante `lerobot-record`.
- Compatibilidad con registros de experimentos (por ejemplo, W&B) durante el reentrenamiento.
- No es un modelo generativo de texto ni de imagen; no dispone de capacidades conversacionales, tool calling ni multilingües.

## Casos de uso
- **Apilado de tres vasos en laboratorio**: usar la política directamente como controlador de bajo nivel para una tarea específica, aprovechando que el modelo fue entrenado con el dataset `three-cup-stacking`. Es adecuado porque ACT está optimizado para trayectorias cortas y repetitivas con éxito alto.
- **Benchmark de aprendizaje por imitación**: evaluar el comportamiento de ACT frente a otras políticas (por ejemplo, políticas basadas en difusión) empleando `lerobot-record` y el conjunto de evaluación con prefijo `eval_`. Adecuado porque permite comparar en condiciones reproducibles con el mismo pipeline.
- **Prototipado de control robótico en hardware SO-100**: desplegar la política en un `so100_follower` para validar la cadena completa (captura, inferencia y actuación) antes de escalar a tareas propias. Adecuado porque el comando de ejemplo del model card ya utiliza ese robot.
- **Generación de datos de imitación reentrenables**: partir de este checkpoint como base y reentrenar con `lerobot-train` sobre nuevos episodios de apilado para adaptar el modelo a otra mesa, iluminación o cámara. Adecuado porque la distribución de pesos y la licencia Apache 2.0 lo permiten sin restricciones de uso comercial.
- **Aula o taller de robótica**: usar el modelo como ejemplo didáctico de aprendizaje por imitación con ACT, mostrando el bucle teleoperación-entrenamiento-evaluación. Adecuado por su tamaño moderado (0,2 GB) y su integración con la documentación oficial de LeRobot.
- **Integración en pipelines de investigación**: añadir el modelo como componente de un pipeline mayor que gestione planificación de alto nivel y delegue el control fino al ACT entrenado para la tarea. Adecuado porque expone una interfaz estándar de política LeRobot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada. Los 51,7 M de parámetros sugieren que el modelo cabe con holgura en GPUs de consumo, pero no se especifica tamaño exacto ni cuantización.
- GPU recomendadas: el model card indica `--policy.device=cuda` para el entrenamiento, sin detallar modelos concretos. GPUs de consumo tipo RTX 30/40 con 8 GB o más son razonables para inferencia, aunque no está confirmado.
- Opciones de despliegue: LeRobot (`lerobot-train` y `lerobot-record`) como vía oficial. No hay referencia a llama.cpp, Ollama, vLLM ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Liu7389/act_three_cup | 51.673.736 | no disponible | ACT, imitación por chunks | apache-2.0 | Hugging Face (librería lerobot) |
| ACT de referencia (arXiv:2304.13705) | no disponible | no disponible | ACT, imitación por chunks | no disponible en la búsqueda | Paper académico |
| Políticas LeRobot para SO-100 | no disponible | no disponible | Varias (por ejemplo, difusión) | no disponible | Hugging Face / LeRobot Docs |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Modelo de robótica altamente especializado: entrenado específicamente para apilado de tres vasos. Su uso fuera de esa tarea probablemente requiera reentrenamiento.
- No se han publicado benchmarks ni tasas de éxito verificables en la información disponible; el model card solo indica que ACT "habitualmente alcanza tasas de éxito altas".
- Sesgos conocidos: no disponibles. Al depender de datos teleoperados, el modelo hereda inevitablemente los sesgos de la política de recogida de datos, aunque no se documentan.
- Riesgo de alucinación en el sentido habitual no aplica; sin embargo, el modelo puede fallar en trayectorias fuera de distribución (nuevos objetos, cámaras o condiciones de luz).
- Contexto e idiomas no aplican; no es un modelo de lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución, sin cláusulas adicionales observadas.
- Despliegue en producción: la evaluación se limita a un comando de `lerobot-record` con `--episodes=10`; no hay garantías de robustez fuera del banco de pruebas.
- Fecha de creación y actualización reciente (2026-12-25) con 0 descargas y 0 likes: no existe evidencia pública de uso ni validación por terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Liu7389/act_three_cup
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: Liu7389/three-cup-stacking (referenciado en los tags)
