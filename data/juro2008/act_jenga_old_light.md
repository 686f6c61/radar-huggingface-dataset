# Juro2008/act_jenga_old_light

## Resumen

`act_jenga_old_light` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo lo publica el usuario Juro2008 en Hugging Face mediante la librería LeRobot de Hugging Face, y está asociado al dataset `Juro2008/so101_jenga_old_light`, lo que sugiere un entrenamiento sobre demostraciones de teleoperación con un robot SO-101 en una tarea de manipulación de piezas de Jenga.

El modelo resuelve el problema del control robótico fino a partir de datos de demostración: en lugar de programar trayectorias, aprende una política que mapea observaciones visuales y de estado a comandos de actuación. ACT, presentado en el paper arXiv:2304.13705, es una de las referencias habituales en manipulación con robots de bajo coste porque combina un transformer con un codificador visual y logra tasas de éxito altas con relativamente pocas demostraciones.

Con 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto. Su relevancia es acotada: no es un modelo de lenguaje, sino un artefacto de robótica específico de una tarea y un robot concretos, útil como referencia reproducible del pipeline de entrenamiento de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a política robótica; ACT opera sobre ventanas de observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/so101_jenga_old_light |
| Tamaño del repositorio | 0,2 GB |
| Fecha de creación | 2026-12-08 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT es un transformer que procesa observaciones (típicamente imágenes de cámaras y el estado de las articulaciones) y emite un *chunk* de acciones futuras de longitud fija en cada paso de inferencia. Esta predicción por bloques reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad del control. El modelo incluye un codificador visual para las imágenes y una cabeza de decodificación de acciones; el paper original describe además una técnica de *temporal ensembling* para suavizar la ejecución de los chunks solapados.

El entrenamiento se realizó con LeRobot sobre el dataset `so101_jenga_old_light`, que por el nombre corresponde a demostraciones de teleoperación con el robot SO-101 en una tarea de manipulación de piezas de Jenga. No se especifican en la información disponible el número de episodios, la composición exacta del dataset, el número de tokens ni si se aplicaron etapas de refinamiento posteriores. Tampoco se documentan innovaciones adicionales más allá del método ACT estándar.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones visuales y de estado (aprendizaje por imitación).
- Predicción de chunks de acción, lo que permite ejecutar movimientos continuos y suavizados.
- Manipulación de objetos en una tarea concreta de tipo Jenga con el robot SO-101.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües, de visión general, audio ni modo de pensamiento.
- No dispone de API conversacional; su interfaz es la de una política robótica.

## Casos de uso

- Reproducción de experimentos de ACT: sirve como checkpoint de referencia para validar el pipeline de entrenamiento de LeRobot con el robot SO-101 y el dataset asociado.
- Manipulación de piezas de Jenga en laboratorio: el modelo ejecuta la política aprendida para apilar o retirar piezas, útil en entornos de investigación de manipulación fina.
- Base para *fine-tuning*: al ser un checkpoint ACT compacto (51,7 M de parámetros), puede adaptarse a tareas similares con pocas demostraciones adicionales.
- Evaluación comparativa de métodos de imitación: permite contrastar ACT frente a otras políticas (por ejemplo, diffusion policies) en la misma tarea y robot.
- Docencia y formación en robótica: ejemplo completo y ligero de entrenamiento por imitación con hardware de bajo coste.
- Despliegue en robots de bajo coste: el tamaño reducido permite inferencia en GPUs de consumo o incluso en CPU, facilitando pruebas en laboratorios sin infraestructura dedicada.
- Generación de datos sintéticos de evaluación: la política puede ejecutarse en simulación para producir trayectorias y comparar con las demostraciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño del modelo (51,7 M de parámetros, ~0,2 GB de pesos); en la práctica, el consumo depende del codificador visual y del tamaño de las imágenes de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; también es viable en CPU para pruebas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de inferencia en local o desde el Hub de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_old_light (este modelo) | 51,7 M | no aplica | Manipulación Jenga con SO-101 | apache-2.0 | Hugging Face |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | Manipulación general (ALOHA) | no disponible | Paper y código de referencia |
| Diffusion Policy (referencia habitual en LeRobot) | no disponible | no aplica | Manipulación por imitación | no disponible | Implementación en LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una tarea y un robot (SO-101, tarea Jenga): no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Riesgo de fallo por cambio de condiciones: iluminación, posición de cámara o variaciones en el entorno pueden degradar la política aprendida.
- Sin métricas publicadas de tasa de éxito ni de robustez; no se puede evaluar su rendimiento real a partir de la información disponible.
- Sesgos: los derivados de las demostraciones de teleoperación del dataset, que no está documentado en detalle.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- Sin soporte lingüístico ni de razonamiento simbólico; no debe presentarse como un modelo de propósito general.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juro2008/act_jenga_old_light
- Dataset asociado: https://huggingface.co/datasets/Juro2008/so101_jenga_old_light
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
