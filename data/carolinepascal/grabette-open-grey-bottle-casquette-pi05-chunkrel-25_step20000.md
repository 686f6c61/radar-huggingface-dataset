# CarolinePascal/grabette-open-grey-bottle-casquette-pi05-chunkrel-25_step20000

## Resumen

Grabette-open-grey-bottle-casquette-pi05-chunkrel-25_step20000 es una política de visión-lenguaje-acción (VLA) obtenida mediante ajuste fino del modelo base lerobot/pi05_base, la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo resuelve una tarea robótica concreta de manipulación: abrir una botella gris ("open the grey bottle"), a partir de tres cámaras y un vector de estado de cuatro dimensiones.

El autor, CarolinePascal, ha entrenado la política sobre un dataset propio de 99 episodios y 25.118 fotogramas a 30 FPS, durante 20.000 pasos con batch de 16 y learning rate de 2,5e-05. El resultado es un checkpoint de 4.143.404.816 parámetros (unos 4,14 mil millones) almacenado en safetensors dentro de un repositorio de 489,7 GB, lo que refleja la presencia de múltiples checkpoints intermedios.

Es relevante como ejemplo práctico de ajuste fino de un VLA de propósito general para una tarea de manipulación específica sobre un robot propio (tipo "grabette"), con licencia Apache 2.0, y como muestra del flujo de trabajo de imitación de LeRobot. No obstante, se trata de un modelo de nicho: cero descargas y un solo "like" en el momento de la consulta, sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), implementación LeRobot/OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica; las instrucciones de tarea se especifican en texto, p. ej. "open the grey bottle") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Cámaras de entrada | left_cam0, right_cam0, casquette |
| Entrada visual | 3 × (3, 360, 480) |
| Entrada de estado | observation.state, shape (4,) |
| Salida de acción | action, shape (16,) |
| Dataset de entrenamiento | local/open-grey-bottle-casquette_act_graspproj_480x360 (99 episodios, 25.118 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.1 |
| Tamaño del repositorio | 489,7 GB |

## Arquitectura y entrenamiento

La política se basa en π₀.₅ (Pi05), un modelo de visión-lenguaje-acción desarrollado por Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La información disponible no detalla la arquitectura interna (composición de torre visual, codificador de lenguaje y cabeza de acciones), el número de tokens de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO; estos datos deben consultarse en la documentación de π₀.₅ y de lerobot/pi05_base.

El ajuste fino es de imitación supervisada sobre el dataset local indicado: 99 episodios de la tarea "open the grey bottle", 25.118 fotogramas a 30 FPS, con tres cámaras a 360×480 y un estado de 4 dimensiones, produciendo acciones de 16 dimensiones. El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, batch de 16, AdamW y learning rate de 2,5e-05 con semilla 1000. El nombre del checkpoint ("chunkrel-25") sugiere una configuración de chunking de acciones con factor 25, aunque la model card no lo documenta explícitamente.

## Capacidades

- Control robótico de manipulación: genera acciones de 16 dimensiones para el robot "grabette" a partir de tres vistas de cámara y del estado del robot.
- Ejecución de una tarea de instrucción única: "open the grey bottle" (abrir la botella gris).
- Percepción visual multivista: procesa simultáneamente left_cam0, right_cam0 y casquette a resolución 360×480.
- Condicionamiento por lenguaje: acepta una descripción de tarea en texto en tiempo de inferencia (parámetro --task).
- Ajuste fino sobre un VLA preentrenado: hereda la formulación de visión-lenguaje-acción de π₀.₅ orientada a generalización en mundo abierto, aunque el ajuste específico la especializa en una sola tarea.
- Integración con el ecosistema LeRobot: ejecutable mediante lerobot-rollout y reentrenable con lerobot-train.
- Tool calling, agentes multi-paso, matemáticas, código, visión general, audio o modo de razonamiento: no disponible / no aplicable a este modelo.

## Casos de uso

- Automatización de una celda de manipulación: ejecutar repetidamente la apertura de la botella gris sobre el robot grabette mediante lerobot-rollout con la tarea "open the grey bottle", usando las tres cámaras calibradas como entrada.
- Base para ajuste fino de tareas similares: partir de este checkpoint (o de lerobot/pi05_base) y reentrenar con lerobot-train sobre un dataset propio de otra tarea de manipulación con el mismo robot y configuración de cámaras.
- Validación de un pipeline de imitación: usar el modelo como referencia para comprobar que la grabación de datos, la calibración de cámaras y el despliegue en el robot funcionan de extremo a extremo.
- Prototipado de investigación en VLA: estudiar el comportamiento de una política π₀.₅ ajustada con pocos episodios (99) y comparar la generalización frente al modelo base.
- Demostraciones y material docente: ilustrar el flujo completo de LeRobot (instalación, grabación, entrenamiento y rollout) con un caso concreto y reproducible.
- Pruebas de robustez visual: evaluar cómo responde la política ante cambios de iluminación, posición de la botella o presencia de distractores, ya que la model card no reporta evaluaciones y estos factores afectan directamente a la dificultad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política; no hay tasas de éxito en robot real ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,14 mil millones de parámetros, una estimación orientativa en FP16 sería de unos 8-9 GB solo para pesos, más memoria para las tres cámaras a 360×480 y el estado de inferencia, pero no hay cifras oficiales.
- GPU recomendadas: no disponible; LeRobot permite seleccionar el dispositivo con --policy.device (p. ej. cuda).
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño de parámetros es plausible en GPUs con 12-16 GB o más en FP16, pero no hay datos oficiales.
- Opciones de despliegue: lerobot-rollout (estrategia base) y lerobot-train para reentrenamiento; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (pi05 ajustado, grabette) | 4.143.404.816 | no disponible | Abrir botella gris en robot grabette | apache-2.0 | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista π₀.₅ | no disponible en la información | Hugging Face (modelo base) |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación por tarea | no disponible | Hugging Face / LeRobot |

La información disponible no permite comparar rendimiento numérico con alternativas; no hay benchmarks publicados para este checkpoint ni datos de parámetros o contexto de los modelos comparables.

## Limitaciones y advertencias

- Especialización extrema: entrenado solo para "open the grey bottle" con el robot grabette; no se espera que funcione en otras tareas, objetos o robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de la configuración de hardware: requiere las cámaras left_cam0, right_cam0 y casquette con los nombres y la resolución exactos (360×480) y un estado de 4 dimensiones; cualquier desviación puede degradar el comportamiento.
- Dataset pequeño: 99 episodios y 25.118 fotogramas; la generalización a posiciones, iluminación o distractores nuevos es incierta.
- Riesgo de sobreajuste al entorno de grabación y de fallos ante condiciones no vistas.
- Sesgos: no documentados; al ser un modelo de control robótico, los sesgos relevantes serían los del dataset de demostraciones (posiciones, objetos y entorno concretos).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base lerobot/pi05_base y el método π₀.₅ deben verificarse por separado; la model card no detalla restricciones adicionales.
- Repositorio de 489,7 GB: el almacenamiento y la descarga son costosos; probablemente incluye múltiples checkpoints, no solo el final.
- Idiomas: no aplica en el sentido habitual; las instrucciones de tarea se pasan en texto y no hay evaluación multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-open-grey-bottle-casquette-pi05-chunkrel-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/open-grey-bottle-casquette_act_graspproj_480x360
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/open-grey-bottle-casquette_act_graspproj_480x360
