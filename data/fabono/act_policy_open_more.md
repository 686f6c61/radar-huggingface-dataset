# fabono/act_policy_open_more

## Resumen

`fabono/act_policy_open_more` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada en Hugging Face Hub mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política robótica entrenada para controlar un robot `so_follower` (SO-100/SO-101) en una tarea concreta de manipulación, abrir un poco más un cajón con tirador amarillo. El modelo consume el estado articular de 6 dimensiones y dos flujos de imagen de 480x640 (cámara de muñeca y cámara superior), y produce un vector de acción de 6 dimensiones.

El método ACT, descrito en el paper arXiv:2304.13705, predice trozos de acción (chunks) en lugar de pasos individuales, lo que reduce el error compuesto y estabiliza la ejecución en robots reales. Esta implementación concreta se entrenó con 60 episodios de teleoperación (23.961 fotogramas a 30 FPS) durante 50.000 pasos con adamw y una tasa de aprendizaje de 1e-5. El repositorio pesa 0,4 GB y contiene 51.668.614 parámetros en formato safetensors.

Su relevancia es acotada: es un ejemplo reproducible de extremo a extremo del flujo de trabajo de LeRobot para aprendizaje por imitación, útil para quienes quieren replicar el pipeline o adaptar una política ACT a su propio robot, no como componente general de IA. La licencia Apache 2.0 permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice secuencias cortas de acciones (chunks) condicionadas por observaciones multimodales. En esta política, la entrada combina `observation.state` de forma `(6,)` con dos imágenes RGB de `(3, 480, 640)` procedentes de las cámaras `wrist` y `top`, y la salida es una acción de forma `(6,)`. El modelo se entrenó con 50.000 pasos, batch de 16, optimizador adamw, tasa de aprendizaje 1e-5 y semilla 1000, usando LeRobot 0.6.1.

El dataset de entrenamiento es `fabono/open_more_drawer_60ep`, con 60 episodios y 23.961 fotogramas a 30 FPS, todos correspondientes a la tarea "A little bit more opening of the drawer with the yellow handle". No se documenta en la model card el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es aprendizaje supervisado por imitación puro sobre demostraciones teleoperadas. Tampoco se detalla la composición exacta del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual multimodal: integra dos cámaras (muñeca y vista superior) a resolución 480x640.
- Ejecución de una tarea específica: abrir un poco más un cajón con tirador amarillo.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la predicción de chunks de acción.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del pipeline robótico.

## Casos de uso

- Replicación del pipeline LeRobot: sirve como referencia para entrenar políticas ACT propias con `lerobot-train` y desplegarlas con `lerobot-rollout`, gracias a que la model card incluye comandos completos.
- Automatización de una tarea de manipulation concreta: abrir un cajón con tirador amarillo en un entorno controlado, usando el comando de rollout documentado con `--task` y `--duration`.
- Benchmark interno de aprendizaje por imitación: comparar la tasa de éxito de esta política con otras variantes ACT entrenadas sobre el mismo dataset `open_more_drawer_60ep`.
- Docencia y formación en robótica: ejemplo didáctico de extremo a extremo (grabación, entrenamiento, despliegue) con hardware asequible tipo SO-100/SO-101.
- Investigación en manipulación visual: base para estudiar sensibilidad a posiciones de objeto, iluminación o distracciones, tal como sugiere la propia model card en la sección de evaluación.
- Prototipado de control por imitación en laboratorio: permite validar la integración de cámaras `wrist` y `top` con el robot antes de escalar a tareas más complejas.
- Punto de partida para fine-tuning: al estar en Apache 2.0 y en formato safetensors, se puede reentrenar o adaptar a variantes de la tarea (por ejemplo, apertura completa del cajón) con nuevos datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, números de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y dos imágenes de 480x640, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se publica una cifra exacta.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cualquier GPU con suficiente memoria para el codificador visual y los dos flujos de imagen es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en modelos tipo RTX 3060/4060 o superiores, aunque no se confirma en la documentación.
- Opciones de despliegue: `lerobot-rollout` (comando documentado en la model card) sobre el stack de LeRobot; también es posible cargar los pesos safetensors con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas ACT comparables ni datos de rendimiento que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Tarea única y muy específica: entrenada exclusivamente para "abrir un poco más el cajón con tirador amarillo"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni número de ensayos, por lo que se desconoce su robustez real.
- Dependencia del hardware: requiere un robot `so_follower` y cámaras con nombres e índices que coincidan con las claves de observación (`wrist`, `top`); el puerto y las cámaras son específicos de cada máquina.
- Sensibilidad al entorno: cambios en posición de objetos, iluminación, distractores o un robot distinto del mismo tipo pueden degradar el rendimiento, como advierte la propia model card.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o inseguras en el robot real; se recomienda supervisión y límites de seguridad.
- Sesgos: no documentados; el dataset de 60 episodios puede no cubrir variabilidad suficiente.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene citar el método ACT y LeRobot según indica la model card.
- Idiomas: no aplica; no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabono/act_policy_open_more
- Dataset de entrenamiento: https://huggingface.co/datasets/fabono/open_more_drawer_60ep
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=fabono/open_more_drawer_60ep
