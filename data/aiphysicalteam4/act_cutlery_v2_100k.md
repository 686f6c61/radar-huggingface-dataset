# AIphysicalteam4/act_cutlery_v2_100k

## Resumen

`act_cutlery_v2_100k` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario AIphysicalteam4 en Hugging Face bajo la librería LeRobot. El modelo no es un modelo de lenguaje: es un policy de control robótico entrenado sobre el dataset `AIphysicalteam4/Cutlery_Arrangement` para realizar tareas de manipulación y colocación de cubiertos. Predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y facilita el control a alta frecuencia.

Con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robótica. Su relevancia radica en que ilustra el flujo completo de LeRobot: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y despliegue sobre brazos robóticos tipo SO-100. La licencia Apache 2.0 permite uso comercial sin restricciones de atribución más allá de las habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación fijada por la configuración de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | AIphysicalteam4/Cutlery_Arrangement |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un backbone de visión (codificador de imágenes de la escena) con un transformer que fusiona las observaciones con el estado del robot y genera una secuencia de acciones futuras (chunk) de forma autorregresiva. Al predecir varios pasos a la vez, el modelo mitiga el problema de compounding error típico de los policies paso a paso y permite ejecutar movimientos más suaves y coherentes.

El entrenamiento se realizó con LeRobot sobre el dataset `AIphysicalteam4/Cutlery_Arrangement`, compuesto por demostraciones teleoperadas de la tarea de colocación de cubiertos. No se dispone de información sobre el número de episodios, el número de tokens o pasos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos. El sufijo `v2_100k` sugiere una segunda versión entrenada durante 100.000 pasos, pero este dato no está confirmado en la model card.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (action chunks) para manipular objetos en el espacio de trabajo.
- Percepción visual de la escena: integra observaciones de cámara para condicionar la política.
- Ejecución de tareas de colocación y ordenación de cubiertos, según el dataset de entrenamiento.
- Integración nativa con LeRobot: entrenamiento, evaluación e inferencia mediante los comandos `lerobot-train` y `lerobot-record`.
- Compatible con robots de la familia SO-100 (`so100_follower`) en el flujo de evaluación documentado.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes, capacidades multilingües ni visión general fuera del contexto robótico.

## Casos de uso

- Automatización de tareas de mesa en entornos de laboratorio: el policy puede ejecutar la colocación de cubiertos sobre una superficie delimitada, reproduciendo las demostraciones teleoperadas del dataset.
- Prototipado de pipelines de aprendizaje por imitación: sirve como referencia para validar el flujo completo de LeRobot (entrenamiento, checkpoints y evaluación con `lerobot-record`) antes de escalar a tareas más complejas.
- Investigación en action chunking: permite reproducir y comparar el comportamiento de ACT frente a políticas paso a paso en una tarea concreta de manipulación.
- Evaluación de hardware robótico de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, es adecuado para validar brazos SO-100 y configuraciones similares con recursos limitados.
- Generación de datos de evaluación: el comando `lerobot-record` con prefijo `eval_` permite registrar episodios de evaluación para medir tasas de éxito de la política.
- Base para fine-tuning en tareas de restauración o clasificación de cubiertos: el checkpoint puede reentrenarse sobre datasets propios con la misma estructura de observaciones y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe holgadamente en GPUs consumer de gama media.
- GPU recomendadas: no disponible en la documentación; el flujo de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se recomienda una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,7 M de parámetros); no se especifica un modelo mínimo concreto.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), integración con robots SO-100 (`so100_follower`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, ACT se compara habitualmente con políticas de imitación paso a paso (por ejemplo, BC basado en transformers sin action chunking), pero no hay métricas en esta ficha para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cutlery_v2_100k | 51.673.736 | no disponible | no disponible | Apache 2.0 | Hugging Face (AIphysicalteam4) |
| Alternativas ACT | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas paso a paso | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo está especializado en la tarea y el entorno del dataset `Cutlery_Arrangement`, por lo que su generalización fuera de ese contexto no está garantizada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no tiene capacidades de lenguaje; la ventana de observación y el horizonte de acción dependen de la configuración de la política y no se documentan.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con las obligaciones habituales de atribución y aviso de cambios.
- Caveats para producción: no se publican tasas de éxito ni métricas de robustez; el modelo tiene 0 descargas y 0 likes en el Hub, por lo que no hay evidencia comunitaria de validación. El sufijo `v2_100k` no está explicado en la model card. Es imprescindible evaluar la política en el robot objetivo antes de cualquier despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/AIphysicalteam4/act_cutlery_v2_100k
- Dataset: https://huggingface.co/datasets/AIphysicalteam4/Cutlery_Arrangement
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
