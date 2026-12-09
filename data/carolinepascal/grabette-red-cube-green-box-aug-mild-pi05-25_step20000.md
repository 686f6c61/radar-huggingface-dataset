# CarolinePascal/grabette-red-cube-green-box-aug-mild-pi05-25_step20000

## Resumen

Este repositorio contiene una política de Vision-Language-Action (VLA) denominada pi05, un fine-tuning del modelo base lerobot/pi05_base desarrollado por Physical Intelligence. La política ha sido entrenada mediante aprendizaje por imitación para ejecutar una tarea robótica concreta: colocar un cubo rojo dentro de una caja verde. El autor del fine-tuning es CarolinePascal y el modelo se distribuye a través del ecosistema LeRobot de Hugging Face.

pi05 es la evolución de π₀ y está diseñado para la generalización en entornos abiertos, es decir, para operar en situaciones y configuraciones no vistas durante el entrenamiento. La implementación disponible en LeRobot está adaptada del repositorio OpenPI de Physical Intelligence. El modelo consume observaciones visuales y de estado del robot y produce comandos de acción de 11 dimensiones.

Con 4.143.404.816 parámetros y un tamaño de repositorio de 489,7 GB, se trata de un modelo de gran tamaño orientado a robótica real. La licencia es gemma, lo que condiciona su uso comercial. El modelo fue creado y actualizado en diciembre de 2026 y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), implementación LeRobot de pi05 (adaptada de OpenPI) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un modelo Vision-Language-Action de tipo pi05, la evolución del modelo π₀ de Physical Intelligence. El modelo procesa observaciones multimodales (imágenes de cámara y estado del robot) y genera acciones motoras. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI. No se dispone de información detallada sobre el número de tokens de entrenamiento del modelo base ni sobre la composición de su dataset.

El fine-tuning se realizó sobre el modelo base lerobot/pi05_base con el dataset local/red-cube-green-box-history-norm_graspproj, compuesto por 177 episodios y 31.496 fotogramas a 30 FPS. La tarea entrenada es "put the red cube in the green box". La configuración de entrenamiento fue de 20.000 pasos, batch size de 16, optimizador AdamW, learning rate de 2,5e-05 y semilla 1000, usando LeRobot versión 0.7.0. El robot empleado es de tipo grabette con una cámara (cam0). No se especifica si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación: genera acciones de 11 dimensiones para ejecutar la tarea de recoger un cubo rojo y colocarlo en una caja verde.
- Percepción visual: procesa imágenes de una cámara con resolución de 360x480 y 3 canales.
- Integración de estado del robot: consume un vector de estado de 2 dimensiones junto con la observación visual.
- Ejecución de políticas de imitación: entrenado para reproducir comportamientos demostrados en el dataset de entrenamiento.
- Despliegue en robot real mediante el comando lerobot-rollout con la estrategia base.
- No se dispone de información sobre soporte de tool calling, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking o visión avanzada.

## Casos de uso

- Automatización de tareas pick-and-place en laboratorio: la política ejecuta la secuencia de recoger un cubo rojo y depositarlo en una caja verde, adecuada para experimentos de manipulación robótica reproducibles.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar la generalización de políticas VLA en tareas de manipulación con pocos datos (177 episodios).
- Fine-tuning sobre nuevos objetos: al estar basada en lerobot/pi05_base, puede reentrenarse con datasets propios para otras tareas de manipulación siguiendo el comando lerobot-train.
- Validación de pipelines LeRobot: útil para probar el flujo completo de grabación de datos, entrenamiento y despliegue en un robot grabette.
- Demostraciones educativas de robótica: permite ilustrar el ciclo de vida de una política VLA desde el dataset hasta la ejecución en hardware real.
- Pruebas de robustez ante variaciones: el sufijo "aug-mild" sugiere aumento de datos suave, lo que permite evaluar la tolerancia a ligeras variaciones de posición o iluminación en la tarea entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 4.143 millones de parámetros, la inferencia en precisión completa requeriría del orden de 16 GB solo para pesos, más memoria para activaciones y procesamiento visual.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, se requeriría una GPU con al menos 24 GB de VRAM para precisión completa, como una RTX 4090 o superiores (A100, H100) para mayor margen.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en precisión reducida, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot mediante el comando lerobot-rollout con estrategia base. No se mencionan vLLM, llama.cpp ni Ollama, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CarolinePascal/grabette-red-cube-green-box-aug-mild-pi05-25_step20000 | 4.143.404.816 | no disponible | Manipulación pick-and-place | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista | no disponible | Hugging Face |
| π₀ (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La política está entrenada exclusivamente para la tarea "put the red cube in the green box" con un robot grabette y una cámara cam0; no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real en el robot.
- El dataset de entrenamiento es reducido (177 episodios, 31.496 fotogramas), lo que puede limitar la robustez ante variaciones de iluminación, posición de objetos o distracciones.
- La licencia gemma impone restricciones de uso comercial; es necesario revisar los términos de la licencia Gemma antes de cualquier despliegue productivo.
- Riesgo de alucinación motora: al ser un modelo generativo de acciones, puede producir comandos incorrectos o inseguros en entornos no controlados.
- No se dispone de información sobre sesgos, limitaciones idiomáticas ni comportamiento fuera de la distribución de entrenamiento.
- El tamaño del repositorio (489,7 GB) implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CarolinePascal/grabette-red-cube-green-box-aug-mild-pi05-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de pi05 de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: no disponible como enlace directo en la información proporcionada
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Dataset de entrenamiento: https://huggingface.co/datasets/local/red-cube-green-box-history-norm_graspproj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/red-cube-green-box-history-norm_graspproj
