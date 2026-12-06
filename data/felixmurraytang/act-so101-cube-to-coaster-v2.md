# felixmurraytang/act-so101-cube-to-coaster-v2

## Resumen

ACT SO-101 cube to coaster v2 es una política de imitación (imitation learning) basada en la arquitectura ACT (Action Chunking with Transformers) y entrenada para controlar un brazo robótico de bajo coste SO-101 en una tarea concreta de pick-and-place: recoger un cubo y colocarlo sobre un posavasos. Lo desarrolla el usuario felixmurraytang y se distribuye a través de Hugging Face dentro del ecosistema LeRobot, la librería de robótica de Hugging Face que estandariza el entrenamiento y despliegue de políticas robóticas.

No se trata de un modelo de lenguaje: es un modelo de política visomotora que mapea observaciones (imágenes de cámara y estado de las articulaciones) a acciones de control del robot. Con 51.668.614 parámetros y un repositorio de 0,4 GB, es un modelo compacto pensado para ejecutarse en hardware modesto junto al brazo.

Su relevancia radica en que demuestra el flujo completo de LeRobot aplicado a un robot de código abierto y bajo coste (SO-101), con datos de demostración teleoperados y una política entrenada durante 25.000 pasos que alcanzó una pérdida final de aproximadamente 0,099. La model card indica que este checkpoint completó un pick-and-place completo bajo la iluminación principal de la habitación el 5 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT, o Action Chunking with Transformers, es una política de imitación que predice secuencias de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La política consume observaciones visuales y el estado de las articulaciones del robot y produce comandos de acción para el brazo SO-101. El modelo tiene 51.668.614 parámetros, un tamaño coherente con una política visomotora ligera orientada a inferencia en tiempo real.

El entrenamiento se realizó durante 25.000 pasos sobre el conjunto de datos felixmurraytang/so101-cube-to-coaster-v3-trim, un dataset de demostraciones teleoperadas de la tarea cubo a posavasos, con una pérdida final de aproximadamente 0,099. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el uso de RLHF o DPO (no aplicables en este contexto) ni detalles sobre aumentos de datos. La evaluación se realiza con el script teleop/eval_act.py del repositorio mayphus/so101.

## Capacidades

- Control visomotor de un brazo robótico SO-101 para la tarea específica de recoger un cubo y colocarlo sobre un posavasos.
- Predicción de chunks de acciones a partir de observaciones visuales y estado de articulaciones.
- Ejecución de pick-and-place completo verificado bajo iluminación principal de habitación.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni generación de texto.
- No dispone de capacidades multilingües ni de modalidades de audio.
- No dispone de modo de razonamiento explícito (thinking mode) ni de visión general más allá de la observación de la escena de la tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo permite reproducir la tarea cubo a posavasos sobre un SO-101 sin reentrenamiento, útil para validar montajes y calibraciones de cámaras y brazos.
- Base para fine-tuning en tareas similares: al ser una política ACT entrenada con LeRobot, sirve como punto de partida para reentrenar con nuevos datasets de demostraciones sobre el mismo robot.
- Docencia y formación en robótica de imitación: permite a estudiantes ejecutar una política entrenada de extremo a extremo y comparar con sus propias demostraciones teleoperadas.
- Pruebas de robustez ante iluminación y posiciones: el checkpoint está verificado bajo una condición de luz concreta, lo que lo hace adecuado para experimentos controlados de variación de condiciones.
- Benchmark de referencia para el ecosistema SO-101: al estar publicado en Hugging Face con licencia Apache 2.0, puede usarse como línea base en comparativas de políticas sobre el mismo robot.
- Integración en pipelines de evaluación automatizada: el script eval_act.py permite lanzar evaluaciones repetibles y medir tasas de éxito de la tarea en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors y un repositorio de 0,4 GB, la huella de memoria es reducida y compatible con GPU de gama media y con CPU para inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, una GPU consumer moderna es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: sí, por el reducido número de parámetros; no se especifican modelos concretos.
- Opciones de despliegue: librería LeRobot, con el script teleop/eval_act.py del repositorio mayphus/so101 para evaluación.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints ACT para SO-101 ni datos comparativos de rendimiento.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado únicamente para cubo a posavasos; no generaliza a otras tareas sin reentrenamiento.
- Verificación limitada: la model card solo confirma un pick-and-place completo bajo la iluminación principal de la habitación el 5 de noviembre de 2026; no hay datos de tasa de éxito ni de robustez ante cambios de luz, posición u oclusión.
- Sin información sobre sesgos: no se documentan sesgos, pero al depender de demostraciones teleoperadas puede heredar sesgos de las trayectorias humanas.
- Riesgo de fallo en producción: al ser una política de imitación sin benchmarks publicados, no hay garantías de fiabilidad fuera del entorno de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan patentes ni condiciones adicionales del robot SO-101.
- Idiomas: no aplica; el modelo no procesa lenguaje.
- Contexto: no disponible; no se especifica la ventana de observación ni la longitud de los chunks de acción.

## Enlaces

- Hugging Face: https://huggingface.co/felixmurraytang/act-so101-cube-to-coaster-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/felixmurraytang/so101-cube-to-coaster-v3-trim
- Repositorio de evaluación: https://github.com/mayphus/so101
