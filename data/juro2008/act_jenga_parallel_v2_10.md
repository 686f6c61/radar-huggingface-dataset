# Juro2008/act_jenga_parallel_v2_10

## Resumen

`Juro2008/act_jenga_parallel_v2_10` es una política de aprendizaje por imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario Juro2008 en Hugging Face Hub mediante la librería LeRobot. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, una técnica que reduce el error de acumulación en tareas de manipulación y suele mejorar las tasas de éxito en entornos reales.

La política está entrenada sobre el dataset `Juro2008/so101_jenga_parallel_v2`, orientado a una tarea de manipulación tipo Jenga con un brazo robótico SO-101 en configuración paralela. El repositorio ocupa 0,2 GB y contiene 51.668.614 parámetros en formato safetensors, lo que la sitúa en el rango de políticas ligeras aptas para inferencia en tiempo real sobre GPU de consumo.

Su relevancia radica en que ejemplifica el flujo actual de LeRobot: entrenamiento reproducible desde un dataset teleoperado, publicación en el Hub y evaluación directa con `lerobot-record`. Es un artefacto muy específico de una tarea concreta, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico por observación) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (típicamente ResNet con backbone preentrenado) que procesa las observaciones de cámara, un codificador de estado propioceptivo y un transformer encoder-decoder que genera un chunk de acciones futuras de forma conjunta. Predecir varios pasos a la vez mitiga el problema de la acumulación de errores típico de las políticas que actúan paso a paso.

El entrenamiento se realiza con LeRobot sobre el dataset `Juro2008/so101_jenga_parallel_v2`, compuesto por demostraciones teleoperadas del brazo SO-101 ejecutando una tarea de Jenga en configuración paralela. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de pasos de entrenamiento ni si se aplicaron técnicas de aumento de datos. El modelo se publica como checkpoint final (`_v2_10`), sin tarjeta con detalles de hiperparámetros.

## Capacidades

- Control robótico por imitación: genera chunks de acciones (posiciones articulares o del efector final) a partir de observaciones visuales y de estado.
- Manipulación de objetos en tarea específica: entrenado para la tarea Jenga con el brazo SO-101 en configuración paralela.
- Inferencia en tiempo real con LeRobot mediante `lerobot-record` y `--policy.path`.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios desde línea de comandos.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de capacidades de visión general más allá del codificador visual de la política.

## Casos de uso

- Automatización de una celda de manipulación Jenga: el modelo ejecuta la política entrenada sobre el brazo SO-101 para mover piezas, adecuado porque el checkpoint está ajustado exactamente a esa tarea y ese robot.
- Evaluación reproducible de políticas en laboratorio: usar `lerobot-record` con `--policy.path` para registrar 10 episodios y medir tasa de éxito antes de desplegar cambios en el dataset o en el hardware.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio similar (manipulación con SO-101) aprovechando la receta y los hiperparámetros del ecosistema LeRobot.
- Benchmark interno de políticas ACT: comparar este checkpoint (`_v2_10`) con versiones anteriores o con otras políticas LeRobot sobre el mismo dataset para decidir qué versión desplegar.
- Investigación en action chunking: analizar cómo varía la tasa de éxito según el tamaño del chunk o la frecuencia de control usando este modelo como referencia reproducible.
- Demostración educativa de imitación robótica: servir como ejemplo completo de pipeline teleoperación → dataset → entrenamiento → despliegue en un curso o tutorial de robótica open source.
- Integración en un sistema de control de bajo coste: al tener ~51,7 M de parámetros y 0,2 GB de repo, puede ejecutarse en una GPU de consumo junto al resto del stack de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (51,7 M de parámetros, repo de 0,2 GB) es esperable que quepa holgadamente en GPU de consumo, pero no hay medición publicada.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- GPU de consumo: previsiblemente compatible con RTX 3060/4060 o superiores por el reducido tamaño del checkpoint, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juro2008/act_jenga_parallel_v2_10 | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face Hub (LeRobot) |
| Otras políticas ACT publicadas en LeRobot Hub | variable | no aplica | no disponible | habitualmente Apache 2.0 | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | no disponible | habitualmente Apache 2.0 | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo es válido para la tarea Jenga con el brazo SO-101 en la configuración del dataset de entrenamiento; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin métricas publicadas: no hay tasa de éxito, número de episodios de evaluación ni curvas de entrenamiento en la model card.
- Riesgo de sobreajuste al entorno de demostración: cambios en iluminación, posición de cámara, fondo o piezas pueden degradar el rendimiento, algo habitual en políticas de imitación.
- Dependencia de la pila LeRobot: la inferencia requiere la versión compatible de `lerobot` y el formato de observaciones esperado por la política.
- Sin información sobre sesgos: no aplica en el sentido de sesgos de lenguaje, pero sí existe el riesgo de sesgo hacia las condiciones exactas de las demostraciones teleoperadas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de los componentes preentrenados del codificador visual si los hubiera.
- Repositorio con muy poca tracción (17 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento ni soporte.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código, razonamiento ni tareas de visión general.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_v2_10
- Dataset asociado: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel_v2
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
