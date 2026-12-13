# lucazanett/pi05_wiping_bs_low_c50

## Resumen

π₀.₅ (Pi05) es un modelo de visión-lenguaje-acción (VLA) desarrollado por Physical Intelligence, disenado para la generalización en entornos abiertos en robótica. Esta ficha concreta, `lucazanett/pi05_wiping_bs_low_c50`, es un ajuste fino (fine-tune) del modelo base `lerobot/pi05_base` realizado por el usuario lucazanett mediante la librería LeRobot de Hugging Face. El modelo está especializado en una única tarea física: limpiar una pizarra blanca ("Wipe the white board clean.").

Se trata de una política de imitación entrenada sobre un dataset propio de 100 episodios y 161.844 fotogramas a 50 FPS, capturados con un robot `hrii_panda` equipado con tres cámaras (vista base y dos muñecas). El modelo consume observaciones visuales de 224x224 píxeles más un vector de estado de 32 dimensiones, y produce un vector de acción de 10 dimensiones.

Con 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) y un repositorio de 9,4 GB en formato safetensors, este modelo es relevante como ejemplo práctico de cómo adaptar un VLA de propósito general a una tarea concreta de manipulación robótica mediante aprendizaje por imitación, siguiendo el flujo de trabajo estándar de LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05) de Physical Intelligence; implementación LeRobot adaptada de OpenPI |
| Parámetros totales | 4.143.404.816 (aproximadamente 4,1 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto general) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | hrii_panda |
| Cámaras | behind_rgb, wrist_rgb (entradas: base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb) |
| Entrada visual | (3, 224, 224) por cámara |
| Entrada de estado | (32,) |
| Salida de acción | (10,) |
| Dataset de entrenamiento | lucazanett/wiping_policy_bs_low_01 |
| Episodios | 100 |
| Fotogramas | 161.844 |
| Frecuencia de captura | 50 FPS |
| Pasos de entrenamiento | 30.000 |
| Tamaño de batch | 8 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.0 |
| Tamaño del repositorio | 9,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (Pi05), un VLA de Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones completamente nuevas no vistas durante el entrenamiento. La implementación utilizada aquí proviene de LeRobot, que a su vez adapta el repositorio OpenPI de Physical Intelligence. La arquitectura combina percepción visual (tres cámaras RGB a 224x224), un vector de estado proprioceptivo de 32 dimensiones y una cabeza de acción que emite 10 dimensiones de control motor.

El ajuste fino se realizó sobre el dataset `lucazanett/wiping_policy_bs_low_01`, compuesto por 100 episodios y 161.844 fotogramas grabados a 50 FPS con un robot `hrii_panda`. El entrenamiento consistió en 30.000 pasos con un batch de 8, optimizador AdamW, learning rate de 2,5e-05 y semilla 1000, usando LeRobot 0.7.0. Se trata de aprendizaje por imitación supervisado sobre una única tarea ("Wipe the white board clean."), sin que la model card documente fases de RLHF, DPO ni otras innovaciones técnicas adicionales más allá de las propias del modelo base π₀.₅.

## Capacidades

- Control robótico de manipulación: genera trayectorias de acción de 10 dimensiones para un robot `hrii_panda` a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres flujos RGB simultáneos (vista base, muñeca izquierda, muñeca derecha) a 224x224.
- Ejecución de tareas físicas especializadas: entrenado específicamente para limpiar una pizarra blanca.
- Generalización en entornos abiertos: hereda de π₀.₅ la capacidad de adaptarse a entornos y situaciones no vistos durante el entrenamiento (según la descripción del modelo base).
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al tratarse de un modelo de robótica.

## Casos de uso

- Limpieza automatizada de pizarras en entornos educativos o corporativos: el modelo ejecuta la tarea de borrar una pizarra blanca sobre un robot `hrii_panda`, integrándose en flujos de mantenimiento automatizado de aulas y salas de reuniones.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar cómo un VLA de propósito general se adapta a una tarea concreta con solo 100 episodios y 30.000 pasos de entrenamiento.
- Base para ajustes finos adicionales: al derivar de `lerobot/pi05_base`, puede reentrenarse con `lerobot-train` sobre nuevos datasets para otras tareas de manipulación.
- Benchmarking de políticas robóticas: útil para comparar el rendimiento de π₀.₅ frente a otras políticas VLA en tareas de contacto con superficies (borrado, limpieza, pulido).
- Despliegue en laboratorio con hardware Panda: permite validar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) con un robot Franka Panda y tres cámaras.
- Docencia y formación en robótica: ejemplo didáctico de extremo a extremo para enseñar el flujo de trabajo de LeRobot, desde la captura de datos hasta la ejecución de una política entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni de comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,1 mil millones de parámetros en safetensors, una estimación orientativa en fp16 rondaría los 8-9 GB de pesos, pero no se confirma en la model card.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada. El tamaño del modelo (9,4 GB de repositorio) sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no se aporta dato oficial.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--policy.path=lucazanett/pi05_wiping_bs_low_c50`; entrenamiento mediante `lerobot-train` con `--policy.device=cuda`.
- Latencia y throughput: no disponibles. No se documentan métricas de inferencia en tiempo real ni frecuencia de control alcanzada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucazanett/pi05_wiping_bs_low_c50 | 4,1 B | no disponible | Limpieza de pizarra (hrii_panda) | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista π₀.₅ | no disponible | Hugging Face |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA generalista | no disponible | OpenPI |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparativa se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en una única tarea: solo está entrenado para limpiar una pizarra blanca; no es un VLA de propósito general utilizable directamente en otras tareas.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real documentadas, por lo que se desconoce su fiabilidad en producción.
- Dependencia de hardware específico: requiere un robot `hrii_panda` y tres cámaras configuradas con los nombres exactos de las claves de observación (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`).
- Dataset limitado: 100 episodios y 161.844 fotogramas de una sola tarea; la generalización a variaciones de iluminación, posiciones u objetos no está verificada.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma, que impone restricciones y obligaciones específicas; debe revisarse antes de cualquier despliegue comercial.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante observaciones no vistas, con riesgo para el robot y el entorno.
- Sin soporte documentado de idiomas ni de texto: no aplica como modelo de lenguaje.
- Idiomas soportados no disponibles: la model card no especifica ningún idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_wiping_bs_low_c50
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/wiping_policy_bs_low_01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/wiping_policy_bs_low_01
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
