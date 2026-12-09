# kavin734/smolvla

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante aprendizaje por imitación. Este repositorio concreto (`kavin734/smolvla`) es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de manipulación bimanual, orientado a la tarea específica de clasificar cubos rojos y azules en sus cajas correspondientes. El modelo resuelve el problema de desplegar políticas robóticas en hardware de consumo sin requerir clústeres de GPU, manteniendo un rendimiento competitivo frente a modelos VLA de mayor tamaño.

La arquitectura combina un codificador visual, un modelo de lenguaje compacto y un decodificador de acciones que produce trayectorias de control directamente a partir de observaciones multimodales (imágenes de varias cámaras más el estado de las articulaciones). Con 450 millones de parámetros totales, el modelo es capaz de ejecutarse en GPUs de consumo, lo que lo hace relevante para laboratorios con presupuesto limitado y para prototipado rápido de tareas de manipulación.

Este ajuste concreto es un "specialist": está entrenado exclusivamente para una tarea y una configuración de robot específicas (dos cámaras de muñeca y una cámara externa, estado de 6 dimensiones, acción de 16 dimensiones). Es relevante ahora porque demuestra el flujo completo de LeRobot para pasar de un modelo base público a una política funcional en un robot real con un dataset relativamente pequeño (199 episodios, 41.709 fotogramas).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que procesa observaciones multimodales (imágenes de cámaras y estado proprioceptivo del robot) junto con una instrucción en lenguaje natural, y emite directamente un vector de acción. La arquitectura sigue el diseño del paper SmolVLA (arXiv:2506.01844), pensado para reducir el coste computacional frente a VLA de gran escala manteniendo capacidad de generalización. El modelo base `lerobot/smolvla_base` se ajusta aquí mediante aprendizaje por imitación supervisado.

El ajuste fino se realizó sobre el dataset `kavin734/twohandedsortv2`: 199 episodios, 41.709 fotogramas a 30 FPS, con la tarea "sort the red and blue cubes into their boxes". La configuración de entrenamiento fue de 20.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.0. No se documenta uso de RLHF, DPO ni refuerzo; es imitación pura sobre demostraciones. Las entradas incluyen tres cámaras de 256x256 (camera1, camera2, camera3), una cámara vacía de 480x640 (empty_camera_0), y un estado de 6 dimensiones; la salida es una acción de 16 dimensiones.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de 16 dimensiones a partir de observaciones visuales y de estado.
- Percepción multimodal: consume hasta tres cámaras RGB más una cámara adicional y el estado de las articulaciones.
- Ejecución de instrucciones en lenguaje natural: la tarea se especifica como texto ("sort the red and blue cubes into their boxes").
- Aprendizaje por imitación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Despliegue en hardware de consumo: 450 M de parámetros permiten inferencia en GPU de gama media.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train` para ejecución y reentrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes de texto; es una política robótica especializada.

## Casos de uso

- Clasificación de objetos en línea de montaje: el modelo ejecuta la tarea de separar cubos por color en cajas, adecuado para demostrar picking-and-placing bimanual con dos brazos y cámaras de muñeca.
- Prototipado de políticas en laboratorio: al ser un ajuste de `smolvla_base` con 199 episodios, sirve como plantilla para validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite estudiar el efecto del número de episodios y la configuración de cámaras en el éxito de una política VLA compacta.
- Demostraciones educativas: el modelo cabe en una GPU de consumo y puede ejecutarse en talleres o cursos de robótica sin infraestructura de clúster.
- Benchmark de referencia para tareas de sorting: útil como línea base al comparar nuevas políticas sobre el mismo dataset `twohandedsortv2`.
- Despliegue en robots de bajo coste: al requerir solo 450 M de parámetros, es viable en estaciones con RTX 3060/4060 o superiores, reduciendo la barrera de entrada frente a VLA de miles de millones de parámetros.
- Reentrenamiento rápido para variantes de la tarea: cambiando el dataset y manteniendo el mismo base model, se puede adaptar a nuevas posiciones de cubos o cajas con un coste de entrenamiento moderado (20.000 pasos, batch 16).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni de comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en fp32 los pesos ocupan aproximadamente 1,8 GB, y en fp16 alrededor de 0,9 GB, más el coste de los codificadores visuales y buffers de activación.
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 3060 (12 GB) o RTX 4060 (8 GB) deberían ser suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=kavin734/smolvla`), que es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. La ejecución se realiza a 30 FPS según el dataset, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/smolvla (este) | 450 M | no disponible | Sorting bimanual especializado | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base generalista | apache-2.0 (según repo base) | Hugging Face |
| Políticas VLA de gran escala (p. ej. RT-2, OpenVLA) | no disponible en la información | no disponible | VLA generalistas | no disponible | no disponible |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación cualitativa se limita a señalar que este modelo es un ajuste especializado del base SmolVLA, con menor tamaño que los VLA generalistas de gran escala, lo que reduce requisitos de hardware a costa de generalidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("sort the red and blue cubes into their boxes") y una configuración de robot concreta; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de la configuración de cámaras: las claves de observación (`camera1`, `camera2`, `camera3`, `empty_camera_0`) deben coincidir exactamente con las del entrenamiento; un cambio de montaje o iluminación puede degradar el comportamiento.
- Riesgo de sobreajuste al dataset: con 199 episodios y 20.000 pasos de entrenamiento, es probable que la política memorice posiciones y condiciones del entorno de grabación.
- Sin soporte documentado de cuantización: no se han publicado versiones GGUF ni INT8, lo que limita opciones de despliegue en hardware muy restringido.
- Idiomas no documentados: aunque la tarea se especifica en inglés, no hay información sobre robustez a instrucciones en otros idiomas.
- Sesgos: no documentados; al ser una política robótica, los sesgos relevantes serían de distribución visual (colores, formas, iluminación) del dataset de entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de evaluación y la especialización hacen recomendable validar en el entorno objetivo antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/twohandedsortv2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/twohandedsortv2
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
