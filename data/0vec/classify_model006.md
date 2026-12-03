# 0vec/classify_model006

## Resumen

`0vec/classify_model006` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario 0vec en Hugging Face, se distribuye con la librería LeRobot de Hugging Face y está pensado para controlar robots manipuladores a partir de datos de teleoperación.

El modelo resuelve el problema de la generación de trayectorias de control de bajo nivel en tareas de manipulación: en lugar de predecir una sola acción por paso de tiempo, emite un "chunk" de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad del control. Es relevante para quien quiera desplegar o reentrenar una política de imitación sobre un robot tipo SO-100 con un flujo de trabajo estandarizado (entrenamiento, grabación y evaluación) dentro del ecosistema LeRobot.

El checkpoint tiene 51.594.886 parámetros (unos 51,6 millones) en formato safetensors, ocupa 0,6 GB en el repositorio y se ha entrenado sobre el dataset `0vec/dataset_raw_classify006_sync`. No es un modelo de lenguaje: es una política de robótica, por lo que sus especificaciones, capacidades y evaluación se miden en términos de éxito en tareas de manipulación, no de benchmarks de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.594.886 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de observaciones configurada en LeRobot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT descrita en el paper arXiv:2304.13705. Se trata de un transformer que combina un codificador de observaciones (imágenes de cámara y estado de las articulaciones) con un decodificador que predice un chunk de acciones futuras de forma conjunta, en lugar de una acción por paso. Este diseño, junto con el uso de una representación latente con componente estocástico (estilo CVAE), ayuda a modelar la multimodalidad de las demostraciones humanas y reduce el error acumulado típico de las políticas paso a paso.

El entrenamiento es de imitación supervisada sobre datos de teleoperación, en este caso el dataset `0vec/dataset_raw_classify006_sync`. La model card no detalla el número de episodios, la composición del dataset, el número de tokens ni si se aplicaron etapas de RLHF o DPO (no aplicables en este dominio). El flujo de entrenamiento se realiza con `lerobot-train` usando `--policy.type=act`, y la evaluación con `lerobot-record` sobre un robot `so100_follower`. No se documentan innovaciones adicionales más allá de las propias del método ACT.

## Capacidades

- Control de robots manipuladores mediante predicción de chunks de acciones a partir de observaciones visuales y de estado.
- Aprendizaje por imitación a partir de demostraciones de teleoperación.
- Ejecución de políticas entrenadas para tareas específicas (en este caso, la tarea asociada al dataset `classify006`).
- Integración con el ecosistema LeRobot para entrenamiento, grabación y evaluación.
- Compatibilidad con robots tipo SO-100 (el ejemplo de la model card usa `so100_follower`).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política de control, no un modelo generativo de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Clasificación y manipulación de objetos en línea de producción: la política puede ejecutar la tarea de clasificación para la que fue entrenada sobre un robot SO-100, usando las observaciones de cámara para decidir el chunk de acciones.
- Reentrenamiento sobre datos propios: sirve como punto de partida para ajustar una política ACT con `lerobot-train` sobre un dataset nuevo, aprovechando el flujo estandarizado de LeRobot.
- Evaluación comparativa de políticas de imitación: al ser un checkpoint pequeño (51,6 M de parámetros), permite iterar rápido en experimentos de evaluación con `lerobot-record` y medir tasas de éxito.
- Prototipado de automatización en laboratorio: útil para validar pipelines de captura de datos, entrenamiento y despliegue antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: base reproducible para estudiar el efecto del tamaño del dataset, la ventana de observación o el número de pasos del chunk en el rendimiento.
- Demostraciones educativas: ejemplo completo de política ACT publicada en el Hub, útil para enseñar el ciclo completo de LeRobot en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,6 GB en safetensors; en FP32 ocupa aproximadamente 0,2 GB de pesos (51,6 M de parámetros), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM para inferencia; para entrenamiento se recomienda una RTX 3090/4090 o superior, y A100/H100 para entrenamientos más largos.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA o CPU vía `--policy.device`.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del robot, la frecuencia de control y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 0vec/classify_model006 | 51,6 M | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | variable | no disponible | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy | variable | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo está especializado en la tarea concreta del dataset `0vec/dataset_raw_classify006_sync`; no generaliza a otras tareas sin reentrenamiento.
- El rendimiento depende fuertemente de la calidad y cantidad de las demostraciones de teleoperación; no se documentan métricas de éxito.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código ni razonamiento.
- Riesgo de fallo en condiciones de iluminación, posiciones de cámara o configuraciones de robot distintas a las del entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- No se documentan sesgos, limitaciones de idioma ni restricciones adicionales más allá de la licencia.
- La fecha de creación del repositorio (2026-12-02) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0vec/classify_model006
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/0vec/dataset_raw_classify006_sync
