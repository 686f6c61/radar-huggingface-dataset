# felixmurraytang/act-so101-cube-to-coaster-v3

## Resumen

ACT SO-101 cube to coaster v3 es una política de imitación basada en la arquitectura ACT (Action Chunking with Transformers) entrenada para controlar un brazo robótico SO-101 en una tarea concreta de pick-and-place: coger un cubo y colocarlo sobre un posavasos. Lo desarrolla el usuario felixmurraytang y se distribuye a través de Hugging Face con la librería LeRobot, el framework de robótica de Hugging Face que estandariza el entrenamiento y la evaluación de políticas robóticas.

El modelo no es un LLM ni un modelo generativo de texto: es una política de control que mapea observaciones visuales y de estado del robot a secuencias de acciones motoras. Con 51.668.614 parámetros y un repositorio de 0,2 GB en formato safetensors, está pensado para ejecutarse en el hardware de control del brazo, no en clústeres de GPU de gran escala.

Su relevancia es acotada pero práctica: demuestra un flujo completo de imitación sobre un robot de bajo coste (SO-101), con un dataset de entrenamiento publicado y un script de evaluación reproducible. El autor ha anunciado que el repositorio canónico pasa a ser felixmurraytang/so101-act con la etiqueta v3, por lo que este checkpoint debe considerarse una instantánea histórica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación que combina un codificador visual (habitualmente un backbone tipo ResNet) con un transformer que predice trozos de acción (action chunks) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza el control. El modelo consume observaciones del robot (imágenes de cámara y estado de las articulaciones) y produce secuencias de comandos para el brazo.

El entrenamiento se realizó durante 25.000 pasos sobre el dataset felixmurraytang/so101-cube-to-coaster-v3-trim, alcanzando una pérdida final aproximada de 0,099. No se documentan en la información disponible el número de episodios de demostración, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se especifican los detalles del backbone visual ni la configuración del transformer.

## Capacidades

- Control robótico de pick-and-place: ejecuta la secuencia de coger un cubo y depositarlo sobre un posavasos con el brazo SO-101.
- Imitación de demostraciones teleoperadas: reproduce la política aprendida de las trayectorias del dataset de entrenamiento.
- Predicción de action chunks: genera bloques de acciones coherentes temporalmente, lo que mejora la estabilidad del movimiento.
- Integración con LeRobot: compatible con el ecosistema de entrenamiento y evaluación de Hugging Face.
- Evaluación reproducible mediante el script teleop/eval_act.py del repositorio mayphus/so101.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es una política motora especializada.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea cubo a posavasos sobre un SO-101, útil como banco de pruebas para validar hardware y calibración antes de escalar a tareas más complejas.
- Reproducción de experimentos de imitación: al publicarse el dataset y el checkpoint, un investigador puede replicar el entrenamiento y comparar la pérdida final con la reportada (≈0,099) para estudiar la variabilidad del pipeline ACT.
- Base para fine-tuning en tareas similares: sirve como punto de partida para reentrenar sobre nuevos objetos o posiciones, aprovechando los pesos ya ajustados al robot SO-101.
- Docencia en robótica de bajo coste: el SO-101 es un brazo accesible y este checkpoint permite demostrar el ciclo completo demostración-entrenamiento-evaluación en un aula.
- Validación de pipelines LeRobot: útil para comprobar que la instalación de LeRobot, la carga de safetensors y el script de evaluación funcionan correctamente en un entorno nuevo.
- Pruebas de robustez ante iluminación: el autor documenta que el checkpoint completó la tarea bajo la luz principal de la sala el 2026-11-05, lo que permite evaluar la sensibilidad del modelo a cambios de condiciones visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es cualitativo: el checkpoint completó un pick-and-place completo bajo la luz principal de la sala el 2026-11-05, y la pérdida final de entrenamiento fue de aproximadamente 0,099 tras 25.000 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,7 millones de parámetros en safetensors, el peso de los pesos en FP32 ronda los 200 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, una RTX 3060 o superior es más que suficiente para el modelo, aunque el cuello de botella real será el control del brazo y las cámaras.
- Cabe en GPU consumer: sí, con amplio margen; también podría ejecutarse en CPU para inferencia, aunque la latencia de control sería mayor.
- Opciones de despliegue: LeRobot como framework principal; el autor referencia el script teleop/eval_act.py del repositorio mayphus/so101. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas ACT, Diffusion Policy u otras alternativas de imitación robótica, ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea cubo a posavasos con el SO-101; no generaliza a otros objetos, posiciones o robots sin reentrenamiento.
- Sensibilidad a condiciones visuales: el propio autor acota el éxito a la iluminación principal de la sala, lo que sugiere dependencia del entorno de entrenamiento.
- Repositorio obsoleto: el autor indica que el repositorio canónico es felixmurraytang/so101-act con la etiqueta v3; este checkpoint debe tratarse como una instantánea que puede no recibir mantenimiento.
- Sin datos de robustez: no se documentan tasas de éxito cuantitativas, número de ensayos ni variabilidad entre ejecuciones, por lo que no puede evaluarse la fiabilidad en producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo depende de hardware y software de terceros (SO-101, LeRobot) cuyas licencias deben verificarse por separado.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse con métricas de LLM ni emplearse en tareas de texto.
- Riesgo de sobreajuste al dataset: con una pérdida final baja y un único escenario documentado, es probable que el modelo memorice trayectorias concretas en lugar de aprender una política general.

## Enlaces

- Hugging Face: https://huggingface.co/felixmurraytang/act-so101-cube-to-coaster-v3
- Repositorio canónico: https://huggingface.co/felixmurraytang/so101-act (etiqueta v3)
- Dataset de entrenamiento: https://huggingface.co/datasets/felixmurraytang/so101-cube-to-coaster-v3-trim
- Repositorio de evaluación: https://github.com/mayphus/so101
