# Gyseop/omx_realreal5

## Resumen

`Gyseop/omx_realreal5` es una política de robótica entrenada con el método ACT (Action Chunking with Transformers), un algoritmo de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario Gyseop en Hugging Face y se ha entrenado y subido mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. Con 51.668.614 parámetros, es un modelo compacto orientado a control de brazos robóticos de bajo coste, no a generación de lenguaje.

Su relevancia es práctica: ACT permite que un robot aprenda tareas de manipulación a partir de demostraciones teleoperadas con relativamente pocos datos, y este checkpoint concreto está asociado al dataset `Gyseop/record-realreal5`, presumiblemente grabaciones de un robot tipo SO-100/SO-101. No es un modelo de propósito general ni un LLM: es un artefacto de investigación reproducible para un entorno y una tarea concretos, con licencia Apache 2.0 y solo 28 descargas en el momento de la consulta.

Conviene interpretarlo como un ejemplo de política entrenada con LeRobot más que como un modelo con capacidades generales. No hay información sobre idiomas, benchmarks publicados ni contexto textual: su "entrada" son observaciones visuales y de estado del robot, y su "salida" son acciones motoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación y horizonte de chunk definidos por configuración) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705. La arquitectura combina un codificador visual (típicamente ResNet) con un transformer que procesa la observación y un decodificador que emite un *chunk* de acciones futuras de una sola vez, en lugar de predecir acción a acción. Este enfoque reduce el error de acumulación y mejora la estabilidad del control, además de permitir entrenamiento con un objetivo de modelado de acciones condicionado a la observación, con regularización sobre la variabilidad de las demostraciones.

El checkpoint se ha entrenado con LeRobot sobre el dataset `Gyseop/record-realreal5`, que no está descrito en la información disponible (número de episodios, frecuencia de control, composición de sensores y tarea concreta: no disponibles). No se documenta uso de RLHF, DPO ni datos sintéticos. El modelo card solo confirma el tipo de política (`act`), la licencia y los comandos de entrenamiento e inferencia con `lerobot-train` y `lerobot-record`.

## Capacidades

- Control robótico por imitación: predice chunks de acciones a partir de observaciones visuales y de estado del robot.
- Aprendizaje a partir de demostraciones teleoperadas, sin necesidad de recompensas ni entorno simulado.
- Ejecución de políticas en robots compatibles con LeRobot (por ejemplo, `so100_follower` en los ejemplos del model card).
- Evaluación reproducible mediante `lerobot-record` con prefijo `eval_` en el dataset de evaluación.
- Integración con Weights & Biases para seguimiento del entrenamiento.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de "thinking"; no es un modelo de lenguaje.

## Casos de uso

- Manipulación de objetos en laboratorio: el modelo ejecuta la tarea aprendida (recogida, colocación o apilado, según el dataset) en un brazo SO-100/SO-101, aprovechando que ACT está diseñado para tareas de contacto con éxito alto en entornos controlados.
- Reproducción de experimentos de aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de ACT, hiperparámetros o datasets en el mismo robot y tarea.
- Base para *fine-tuning* con nuevas demostraciones: al ser un checkpoint pequeño (51,7 M de parámetros), se puede reentrenar con `lerobot-train` sobre un dataset propio en una GPU de consumo.
- Evaluación de pipelines de LeRobot: útil para validar el flujo completo de `lerobot-record` y la integración con el Hub antes de escalar a datasets mayores.
- Docencia y prototipado en robótica de bajo coste: permite montar un banco de pruebas de imitación con hardware asequible y una política ya entrenada.
- Investigación en chunking de acciones: punto de partida para estudiar el efecto del horizonte de chunk y de la frecuencia de control en la estabilidad del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye tasas de éxito, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 51,7 M de parámetros; en la práctica, el cuello de botella es el codificador visual y el *batch* de observaciones, no los pesos.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060/4060; para entrenamiento, una RTX 4090 o A100 acelera la convergencia, pero no son imprescindibles.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record`), con soporte de dispositivos CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gyseop/omx_realreal5 | 51,7 M | ACT (imitación) | no aplica | apache-2.0 | Hugging Face |
| Políticas ACT de LeRobot (checkpoints de ejemplo) | ~50 M típicamente | ACT (imitación) | no aplica | apache-2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | variable, mayor coste | difusión de acciones | no aplica | variable | Hugging Face / LeRobot |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | VLA con LLM | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación es estructural, no de resultados.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un robot concretos; no generaliza a otros entornos, objetos o morfologías sin reentrenamiento.
- Sin datos de evaluación: no hay tasas de éxito publicadas, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia del dataset `Gyseop/record-realreal5`: si la distribución de demostraciones es estrecha, el modelo heredará sus sesgos (posiciones, iluminación, objetos).
- Riesgo de fallo silencioso: en robótica, una política que falla puede causar daños físicos; se requiere supervisión y paradas de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre idiomas ni contexto textual: no debe emplearse como modelo de lenguaje ni en tareas de NLP.
- Fecha de creación futura (2026-11-28) en los metadatos: conviene verificar la procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Gyseop/omx_realreal5
- Dataset asociado: https://huggingface.co/datasets/Gyseop/record-realreal5
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
