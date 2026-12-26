# dantes0115/act-cup-stacking-r2-half-30k

## Resumen

`dantes0115/act-cup-stacking-r2-half-30k` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario dantes0115 en Hugging Face Hub y entrenada con la librería LeRobot. No es un modelo de lenguaje: su tarea es predecir acciones cortas y coordinadas (chunks) para un brazo robótico que debe apilar vasos, a partir de datos de teleoperación. El identificador sugiere un entrenamiento sobre el dataset `dantes0115/cup-stacking-r2`, con 30.000 pasos ("30k") y alguna variante de configuración intermedia ("half"), aunque esos detalles no están documentados en la model card.

El modelo pesa 51.673.736 parámetros (aproximadamente 51,7 millones) y ocupa 0,2 GB en el repositorio, con pesos en formato safetensors y licencia Apache 2.0. Es relevante porque ejemplifica el flujo actual de LeRobot: políticas pequeñas, entrenables en GPU de consumo, reproducibles desde un dataset público y desplegables en robots de bajo coste como el SO-100/SO-101 mediante `lerobot-record`. Su utilidad práctica es acotada: sirve como ejemplo o base para tareas de pick-and-place/apilado, no como modelo general.

La ficha se apoya únicamente en los metadatos del Hub y en la model card; no hay información sobre composición del dataset, hiperparámetros ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.673.736 (51,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de imitación; ventana de observación definida por la configuración, no publicada) |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión de entrenamiento, probablemente FP32/FP16) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 0,2 GB) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, Zhao et al., 2023, arXiv:2304.13705) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras para reducir el error de compounding y permitir trayectorias más suaves. El modelo combina un backbone visual (normalmente ResNet) con un transformer encoder-decoder y un decodificador estilo CVAE que modela la variabilidad de las demostraciones humanas. La configuración concreta de esta instancia (tamaño de chunk, resolución de imagen, número de cámaras, dimensión de acciones) no está publicada en la model card.

El entrenamiento se realizó con LeRobot (`lerobot-train --policy.type=act`) sobre el dataset `dantes0115/cup-stacking-r2`, presumiblemente con 30.000 pasos de optimización según el nombre del repositorio. No se documentan número de episodios, composición del dataset, aumentos de datos, ni si hubo ajuste fino desde un checkpoint previo. Tampoco se indica el robot objetivo, aunque el ejemplo de la card usa `so100_follower`.

## Capacidades

- Control robótico por imitación: genera chunks de acciones (posiciones/velocidades articulares) a partir de observaciones visuales y del estado del robot.
- Ejecución de una tarea concreta de apilado de vasos ("cup stacking"), aprendida de demostraciones teleoperadas.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` e inferencia/evaluación con `lerobot-record`.
- Compatibilidad con robots de la familia SO-100/SO-101 si el dataset de entrenamiento se corresponde con su espacio de acciones.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo fundacional de lenguaje.

## Casos de uso

- Apilado de vasos en laboratorio: ejecutar la política sobre un SO-100 follower para reproducir la tarea aprendida y medir la tasa de éxito con `lerobot-record --episodes=10`.
- Base para ajuste fino en tareas de pick-and-place: reentrenar con `lerobot-train` sobre un dataset propio de manipulación similar y comparar curvas de pérdida frente a este checkpoint.
- Benchmark interno de políticas pequeñas: usar sus 51,7 M de parámetros como referencia de coste y latencia en GPU de consumo frente a políticas más grandes.
- Docencia y formación en aprendizaje por imitación: ilustrar el pipeline completo dataset teleoperado → entrenamiento ACT → despliegue en robot real con LeRobot.
- Prototipado de automatización de bancos de trabajo: adaptar el modelo a una celda que apile piezas cilíndricas o vasos en un entorno controlado.
- Validación de infraestructura de despliegue: probar el flujo de carga de checkpoints safetensors desde el Hub y la integración con el robot antes de entrenar políticas más costosas.
- Reproducción de experimentos: servir como punto de partida para replicar resultados de ACT sobre el dataset `cup-stacking-r2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada: con 51,7 M de parámetros, los pesos ocupan aproximadamente 0,2 GB en FP32; la inferencia completa (backbone visual + buffers) cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, desde una GTX 1060 o RTX 3060 hasta A100/H100; el cuello de botella será la latencia del bucle de control, no la memoria.
- GPU de consumo: sí, cabe en cualquier GPU consumer moderna (RTX 20/30/40, incluso integradas con soporte CUDA); también es viable en CPU para pruebas, aunque con mayor latencia.
- Despliegue: LeRobot (`lerobot-record` con `--policy.path` apuntando al checkpoint local o del Hub). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware. ACT está diseñado para inferencia en tiempo real en robots de bajo coste, pero no hay cifras publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-cup-stacking-r2-half-30k (este) | 51,7 M | No disponible | No publicado | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT de LeRobot | Variables (del orden de decenas de millones) | Configurables | Depende del dataset | Apache 2.0 en la mayoría | Hugging Face Hub / LeRobot |
| Diffusion Policy (LeRobot) | Del orden de decenas de millones | Configurable | Depende del dataset | Apache 2.0 en la implementación de LeRobot | LeRobot |
| SmolVLA (LeRobot) | Mayor que ACT (no disponible aquí) | Configurable | No comparable directamente | No disponible en esta ficha | LeRobot |

No se dispone de datos públicos de rendimiento de este checkpoint ni de comparativas directas publicadas; la comparación es estructural, no medida.

## Limitaciones y advertencias

- Sesgos y sobreajuste: al ser una política entrenada sobre un único dataset y una tarea concreta (apilado de vasos), generalizará mal a otros objetos, posiciones de cámara o robots distintos.
- Riesgo de fallo físico: como política de imitación, puede producir acciones erróneas; debe desplegarse con límites de par, paradas de emergencia y supervisión humana.
- Alucinación: no aplica en el sentido de lenguaje, pero sí existe el equivalente de trayectorias plausibles pero incorrectas fuera de la distribución de entrenamiento.
- Contexto e idioma: no aplica; no es un modelo de texto.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero no hay garantía del autor sobre seguridad o idoneidad para producción.
- Documentación insuficiente: no se especifican episodios, configuración de entrenamiento, número de cámaras, resolución ni robot objetivo; el significado de "half" y "30k" en el nombre es una inferencia no confirmada.
- Sin métricas: no hay tasa de éxito publicada, por lo que no se puede evaluar su calidad sin reproducir la evaluación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/dantes0115/act-cup-stacking-r2-half-30k
- Dataset: https://huggingface.co/datasets/dantes0115/cup-stacking-r2
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
