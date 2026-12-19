# Alan-physical/cup-stacking-diffusion

## Resumen

`Alan-physical/cup-stacking-diffusion` es una política de imitación para robótica basada en Diffusion Policy, entrenada con la librería LeRobot de Hugging Face sobre el dataset propio `Alan-physical/cup-stacking-50` (50 episodios de demostración de apilado de vasos). El modelo trata el control visuomotor como un proceso generativo de difusión, produciendo trayectorias de acción multi-paso suaves en lugar de predicciones de acción puntuales, lo que mejora el rendimiento en tareas de manipulación con contacto rico.

El repositorio tiene 266.802.560 parámetros en pesos completos (aproximadamente 266,8 millones) y ocupa 1,1 GB en el Hub, con pesos en formato safetensors. Está etiquetado con la licencia Apache 2.0 y el pipeline `robotics`. El modelo se publicó el 19 de diciembre de 2026 y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional generalista, sino un checkpoint de política específico para una tarea concreta (apilar vasos) sobre un robot concreto (el ejemplo de la model card usa `so100_follower`). Resulta útil como referencia reproducible del flujo de entrenamiento y evaluación de Diffusion Policy en LeRobot, y como punto de partida para quien quiera replicar el pipeline con sus propios datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor, según el paper arXiv:2303.04137); detalles internos de la red no disponibles |
| Parametros totales | 266.802.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones y horizontes de acción de la política) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que modela la generación de acciones como un proceso de difusión condicionado por observaciones visuales y de estado del robot. En lugar de predecir una única acción, la política genera trayectorias de acción multi-paso mediante denoising iterativo, lo que produce movimientos más suaves y coherentes temporalmente, especialmente en tareas con contacto físico entre objetos. La model card cita el paper arXiv:2303.04137 como referencia del método.

El entrenamiento se realizó con LeRobot sobre el dataset `Alan-physical/cup-stacking-50`, compuesto por 50 episodios de demostración de la tarea de apilado de vasos. No se dispone de información sobre el número total de frames, la composición exacta de las observaciones (resoluciones de imagen, modalidades de entrada), el número de pasos de difusión, el schedule de ruido ni si se aplicó algún tipo de aumento de datos o regularización. Tampoco hay datos sobre hiperparámetros de entrenamiento, duración del entrenamiento ni hardware utilizado. La model card incluye los comandos `lerobot-train` y `lerobot-record` para reproducir el entrenamiento y la evaluación, aunque el ejemplo de entrenamiento muestra `--policy.type=act` en lugar de `diffusion`, lo que sugiere que es una plantilla genérica de LeRobot y no necesariamente la configuración exacta usada para este checkpoint.

## Capacidades

- Generación de trayectorias de acción multi-paso para control robótico visuomotor mediante difusión.
- Manipulación con contacto rico: el método está diseñado específicamente para tareas donde el contacto entre objetos es crítico, como el apilado de vasos.
- Condicionamiento por observaciones: la política consume observaciones del robot (previsiblemente imágenes de cámara y estado de articulaciones, aunque la model card no lo detalla) para generar acciones.
- Integración con LeRobot: compatible con el flujo `lerobot-train` y `lerobot-record` para entrenamiento y evaluación.
- Evaluación en robot real: la model card muestra el comando de evaluación con `--robot.type=so100_follower` y `--episodes=10`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni capacidades de visión generalista más allá de las observaciones que consuma la política.

## Casos de uso

- Apilado de vasos en robot SO-100: el caso de uso directo para el que fue entrenado. Se ejecutaría con `lerobot-record --robot.type=so100_follower --policy.path=Alan-physical/cup-stacking-diffusion`, reproduciendo la tarea de manipulación con contacto que el dataset de 50 episodios cubre.
- Referencia reproducible de Diffusion Policy en LeRobot: sirve como checkpoint de ejemplo para validar que el pipeline de entrenamiento y evaluación de LeRobot funciona correctamente antes de entrenar políticas propias con datos nuevos.
- Punto de partida para fine-tuning en tareas de manipulación similares: al estar bajo Apache 2.0 y en formato safetensors, puede cargarse y ajustarse con datos propios de tareas de apilado o ensamblaje con contacto.
- Benchmark interno de manipulación con contacto: útil para comparar el rendimiento de Diffusion Policy frente a políticas tipo ACT en la misma tarea y robot, ya que la model card menciona ambos tipos de política en LeRobot.
- Docencia y demostración de robótica de imitación: el modelo y su dataset asociado permiten ilustrar el ciclo completo de recogida de demostraciones, entrenamiento de política y evaluación en robot real con un caso concreto y acotado.
- Validación de infraestructura de evaluación robótica: el comando de evaluación con 10 episodios sirve para comprobar la cadena de teleoperación, grabación y reproducción de políticas en un laboratorio antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones cuantitativas con otras políticas. Tampoco se dispone de datos sobre el rendimiento del checkpoint en la tarea de apilado de vasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 266,8 millones de parámetros en pesos completos, una estimación gruesa en fp32 rondaría 1,1 GB solo de pesos, más el coste de las activaciones y del proceso de denoising iterativo, pero no hay datos confirmados.
- GPU recomendadas: no disponible. La model card usa `--policy.device=cuda` en el ejemplo de entrenamiento, lo que indica soporte para GPU NVIDIA, pero no especifica modelos concretos.
- Cabe en GPU de consumo: no confirmado. Por tamaño de pesos es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no hay datos de requisitos reales de memoria durante la inferencia.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`) es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste de inferencia depende del número de pasos de difusión y de la frecuencia de control del robot, datos que no aparecen en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alan-physical/cup-stacking-diffusion | Diffusion Policy (robótica) | 266.802.560 | No aplica | No disponible | Apache 2.0 | Hugging Face Hub |
| Políticas ACT en LeRobot | ACT (robótica) | No disponible | No aplica | No disponible | No disponible | Referenciadas en la documentación de LeRobot |
| Otras políticas Diffusion Policy en LeRobot | Diffusion Policy (robótica) | No disponible | No aplica | No disponible | No disponible | No disponible |

La model card menciona ACT como tipo de política alternativo en LeRobot (`--policy.type=act`), pero no ofrece comparación cuantitativa entre ACT y Diffusion Policy para esta tarea. No se dispone de datos de otros checkpoints comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado únicamente sobre 50 episodios de apilado de vasos; no se espera que generalice a otras tareas de manipulación sin reentrenamiento o fine-tuning.
- Dataset pequeño: 50 episodios es un volumen reducido, lo que puede limitar la robustez frente a variaciones de iluminación, posición inicial de los objetos o condiciones del entorno no representadas en las demostraciones.
- Sin métricas publicadas: no hay tasas de éxito ni evaluación cuantitativa, por lo que no se puede afirmar su fiabilidad en producción sin una evaluación propia.
- Dependencia de la configuración del robot: el ejemplo de evaluación usa `so100_follower`; el comportamiento en otras plataformas o con otras cámaras no está documentado.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de lenguaje, agente conversacional ni sistema de tool calling.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de generar trayectorias de acción no válidas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el modelo no incluye garantías ni soporte del autor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Inconsistencia en la model card: el ejemplo de entrenamiento usa `--policy.type=act` pese a que el modelo es de tipo `diffusion`, lo que puede confundir al reproducir el pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alan-physical/cup-stacking-diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/Alan-physical/cup-stacking-50
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas en LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
