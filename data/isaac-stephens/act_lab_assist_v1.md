# isaac-stephens/act_lab_assist_v1

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. Este checkpoint concreto, `isaac-stephens/act_lab_assist_v1`, es una política entrenada con LeRobot sobre el dataset `so101_lab_assist_v1` del propio autor, orientada a tareas de asistencia de laboratorio con un brazo robótico SO-101 (variante del SO-100 de bajo coste).

El modelo resuelve el problema de la generación de trayectorias motoras estables a partir de demostraciones teleoperadas: al predecir bloques de acciones, reduce el error de acumulación y el ruido de alta frecuencia típico de las políticas que actúan paso a paso. Es relevante porque permite reproducir un pipeline completo de entrenamiento e inferencia con código abierto (Apache 2.0) y hardware asequible, sin depender de APIs propietarias.

Con 51.668.614 parámetros (unos 51,7 M) y un tamaño de repositorio de 0,2 GB, es un modelo compacto de tipo transformer condicionado por observaciones visuales y de estado, pensado para ejecutarse en una GPU de consumo o incluso en CPU para inferencia de baja frecuencia. La información disponible no detalla la longitud de contexto ni los idiomas, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), política de imitación condicionada por visión y estado |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre ventanas de observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT emplea un transformer encoder-decoder que recibe como entrada las observaciones (imágenes de cámara y estado de las articulaciones) y genera un chunk de acciones futuras de longitud fija. El mecanismo de *action chunking* mitiga el problema de la varianza en la predicción paso a paso y el conocido como *compounding error*, y suele combinarse con un objetivo de reconstrucción tipo CVAE para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realiza por imitación supervisada sobre el dataset `isaac-stephens/so101_lab_assist_v1`, compuesto por episodios teleoperados del robot SO-101 en tareas de asistencia de laboratorio. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens (no aplica) ni si se aplicaron técnicas de RLHF o DPO, que no son habituales en este tipo de políticas.

## Capacidades

- Generación de comandos motores para un brazo robótico SO-101 a partir de observaciones visuales y de estado articular.
- Predicción de chunks de acciones de longitud fija, lo que estabiliza la ejecución frente a ruido sensorial.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere ingeniería de recompensas).
- Ejecución de tareas de asistencia de laboratorio específicas del dataset de entrenamiento.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico, visión general ni capacidades multilingües: es una política motora, no un modelo fundacional de propósito general.

## Casos de uso

- Asistencia de laboratorio automatizada: el modelo reproduce secuencias de manipulación aprendidas del dataset `so101_lab_assist_v1`, adecuado para tareas repetitivas de pipeteo o traslado de material con el SO-101.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, cambios en el dataset o estrategias de *chunking* usando el pipeline de LeRobot.
- Prototipado de robótica de bajo coste: al tener 51,7 M de parámetros, permite iterar en estaciones de trabajo con una sola GPU de consumo y validar políticas antes de escalar a hardware mayor.
- Docencia y formación: el par entrenamiento/inferencia documentado en la model card facilita prácticas guiadas sobre teleoperación, recogida de datos y evaluación de políticas.
- Evaluación comparativa de datasets: al estar entrenado sobre un dataset concreto, permite medir la sensibilidad de ACT a la calidad y cantidad de demostraciones teleoperadas.
- Automatización de tareas de pick-and-place en entornos controlados: la predicción de chunks reduce el *jitter* y mejora la suavidad de la trayectoria en manipulaciones de corto alcance.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precisión completa para 51,7 M de parámetros; holgada en cualquier GPU moderna.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia; A100/H100 no son necesarias, pero pueden acelerar el entrenamiento.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM; también es viable en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de ejecución en CUDA o CPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isaac-stephens/act_lab_assist_v1 | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | éxito alto en tareas simuladas y reales según el paper | según implementación | paper y código de referencia |
| Políticas LeRobot alternativas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | según checkpoint | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una política de imitación específica del dataset `so101_lab_assist_v1`; su generalización fuera de ese entorno y de ese robot es limitada.
- No es un modelo de lenguaje: no procesa texto, no razona simbólicamente y no soporta tool calling ni agentes.
- Riesgo de fallo ante cambios de iluminación, posición de cámara, fondo o configuración del robot distintos de los del entrenamiento.
- No se han publicado métricas de éxito, sesgos ni evaluaciones de robustez; el autor no documenta resultados cuantitativos.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el integrador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.
- No se documentan requisitos de seguridad para operación con hardware físico; deben establecerse límites de par, velocidad y paradas de emergencia externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaac-stephens/act_lab_assist_v1
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/isaac-stephens/so101_lab_assist_v1
