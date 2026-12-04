# Fulcanelli07/dp_push_v1

## Resumen

`Fulcanelli07/dp_push_v1` es una política de control visuomotor basada en Diffusion Policy, entrenada y publicada con la librería LeRobot de Hugging Face. El modelo resuelve tareas de manipulación robótica contact-rich, concretamente una tarea de empuje (push) sobre el robot SO-101, y genera trayectorias de acción multimodales y suaves mediante un proceso generativo de difusión en lugar de una regresión directa acción-observación.

El modelo lo desarrolla el usuario Fulcanelli07 y se distribuye con licencia Apache 2.0. Con 78.027.428 parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto diseñado para inferencia en tiempo real sobre hardware de robótica de bajo coste. Los pesos se publican en formato safetensors y la librería de referencia es LeRobot.

Su relevancia radica en que ejemplifica el flujo de trabajo actual de imitation learning en robótica open source: entrenamiento sobre un dataset propio (`Fulcanelli07/so101_push_v1`), publicación en el Hub y despliegue mediante los scripts `lerobot-train` y `lerobot-record`. No es un modelo de lenguaje, sino una política de acción, por lo que sus capacidades y métricas son propias de robótica y no comparables con benchmarks de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 78.027.428 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones y horizonte de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Dataset de entrenamiento | Fulcanelli07/so101_push_v1 |
| Tamano del repositorio | 0,3 GB |
| Pipeline | robotics |
| Robot de destino | SO-101 (evaluación con `so100_follower` en los scripts de LeRobot) |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que trata el control visuomotor como un proceso generativo de difusión. En lugar de predecir una única acción mediante regresión, el modelo aprende a generar secuencias de acciones multimodales y suaves mediante un proceso iterativo de denoising condicionado por las observaciones. Esta formulación es especialmente adecuada para tareas de manipulación con contacto, donde la distribución de acciones es multimodal y una regresión directa tiende a promediar modos incompatibles. La referencia técnica es el paper arXiv:2303.04137.

El entrenamiento se ha realizado sobre el dataset `Fulcanelli07/so101_push_v1` mediante LeRobot. No se dispone de información sobre el número de episodios, la composición del dataset, el número de pasos de difusión, la arquitectura exacta del backbone de visión o si se aplicaron técnicas de aumento de datos. La model card únicamente documenta el flujo de entrenamiento (`lerobot-train`) y de evaluación (`lerobot-record`), sin detallar hiperparámetros ni innovaciones adicionales más allá del propio paradigma de difusión.

## Capacidades

- Generación de trayectorias de acción multimodales para manipulación robótica contact-rich.
- Control visuomotor a partir de observaciones de cámara y estado del robot.
- Ejecución de la tarea de empuje (push) sobre el robot SO-101 para la que fue entrenado.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Inferencia en tiempo real sobre hardware de robótica de bajo coste (SO-101).
- No dispone de tool calling, function calling, razonamiento multi-step simbólico, capacidades multilingües ni modo thinking: es una política de acción, no un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de empuje en laboratorio: el modelo ejecuta la política aprendida sobre el SO-101 para desplazar objetos, sirviendo como base para experimentos de manipulación contact-rich.
- Reproducción de experimentos de imitation learning: investigadores pueden clonar el repo y el dataset para replicar el entrenamiento y comparar variantes de Diffusion Policy.
- Punto de partida para fine-tuning en tareas similares: al estar entrenado sobre un dataset propio de SO-101, puede reentrenarse con nuevos datasets de empuje u otras tareas de manipulación.
- Docencia y formación en robótica open source: el modelo y sus scripts de LeRobot permiten ilustrar el ciclo completo de entrenamiento y evaluación de una política visuomotor.
- Benchmark interno de políticas de difusión: sirve como referencia para comparar frente a políticas tipo ACT u otras arquitecturas en el mismo robot y dataset.
- Prototipado rápido de pipelines de evaluación: los scripts `lerobot-record` permiten grabar episodios de evaluación (`eval_*`) y medir el éxito de la política de forma reproducible.
- Integración en flujos de investigación con datasets versionados: el emparejamiento explícito modelo-dataset facilita la trazabilidad de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 78 millones de parámetros y pesos en safetensors (repo de 0,3 GB), la huella es reducida y compatible con GPUs de gama media, pero no se confirma un valor exacto.
- GPU recomendadas: no disponible. Los scripts de LeRobot usan `--policy.device=cuda`, por lo que se requiere una GPU con CUDA; el modelo es lo bastante pequeño para GPUs consumer, aunque no se especifica un modelo concreto.
- Cabe en GPU consumer: probablemente sí por tamaño (78 M de parámetros), pero no confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento, `lerobot-record` para evaluación e inferencia). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulcanelli07/dp_push_v1 | 78.027.428 | Diffusion Policy | no aplica | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | no disponible | Action Chunking Transformer | no aplica | según repo | Hugging Face / LeRobot |
| Otras Diffusion Policy en LeRobot | no disponible | Diffusion Policy | no aplica | según repo | Hugging Face / LeRobot |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (empuje sobre SO-101); no generaliza a otras tareas sin reentrenamiento.
- Sin datos publicados sobre sesgos, tasas de éxito o robustez ante cambios de iluminación, posición de objetos o variaciones del entorno.
- Riesgo de fallo en condiciones fuera de la distribución del dataset de entrenamiento, habitual en políticas de imitation learning.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier expectativa de NLP es inaplicable.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a este tipo de modelo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fulcanelli07/dp_push_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/Fulcanelli07/so101_push_v1
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
