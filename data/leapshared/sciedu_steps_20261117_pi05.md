# leapshared/SciEdu_steps_20261117_pi05

## Resumen

SciEdu_steps_20261117_pi05 es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario leapshared en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base lerobot/pi05_base, que a su vez es la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence, diseñado para la generalización en entornos abiertos. El modelo resuelve el problema de control robótico de manipulación bimanual a partir de observaciones visuales y de estado articular.

El modelo está especializado en tareas de laboratorio científico-educativo: manipulación de hojas, placas metálicas, varillas de electroscopio, minerales, goteros y frascos de reactivos, además de señalización de componentes de un microscopio. Se entrenó sobre un dataset propio de 2915 episodios y 903 521 fotogramas a 30 FPS, con 16 dimensiones de estado y acción.

Con 4 143 404 816 parámetros (aproximadamente 4,14 mil millones) y un tamaño de repositorio de 255,4 GB, es un modelo de gran tamaño para robótica, orientado a despliegue en hardware dedicado más que en GPUs de consumo. Su relevancia actual radica en ser un ejemplo de ajuste fino de un VLA de propósito general a un dominio vertical muy concreto mediante imitación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), implementación LeRobot de π₀.₅ (Pi05) |
| Parámetros totales | 4 143 404 816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | bi_openarm_follower |
| Cámaras de entrada | follower_d455f, left_wrist, right_wrist |
| Dimensión de estado | (16,) |
| Dimensión de acción | (16,) |
| Resolución de imagen | 3 × 480 × 640 por cámara |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (Pi05), un VLA de Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La arquitectura combina un codificador visual que procesa tres flujos de cámara (una frontal y dos de muñeca) con un codificador de estado articular de 16 dimensiones, y produce directamente un vector de acción de 16 dimensiones. No se dispone de detalles adicionales sobre el número de capas, el mecanismo de atención o la composición exacta del backbone.

El ajuste fino se realizó sobre el dataset leapshared/SciEdu_steps_20261117, compuesto por 2915 episodios y 903 521 fotogramas a 30 FPS, con tareas de manipulación de laboratorio. La configuración de entrenamiento incluye 60 000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 2,5e-05 y semilla 42, usando LeRobot 0.6.1. Se trata de aprendizaje por imitación supervisado; no se documenta RLHF ni DPO.

## Capacidades

- Control robótico de manipulación bimanual a partir de observaciones visuales y de estado articular.
- Generación de acciones de 16 dimensiones para un robot bi_openarm_follower.
- Percepción visual mediante tres cámaras: frontal (follower_d455f) y dos de muñeca (left_wrist, right_wrist).
- Ejecución de tareas de laboratorio científico-educativo: colocar hojas, manipular placas metálicas, operar un electroscopio, frotar minerales, usar goteros y organizar frascos de reactivos.
- Señalización de componentes de microscopio (ocular, revólver, objetivo, pinzas, mandos de enfoque, diafragma).
- Generalización a entornos abiertos según el diseño de π₀.₅, aunque el ajuste fino está acotado al dominio del dataset.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Automatización de prácticas de laboratorio educativo: el modelo ejecuta secuencias como colocar una hoja a izquierda o derecha, adecuado porque el dataset cubre exactamente esas tareas con 2915 episodios.
- Manipulación de placas metálicas en disoluciones: puede levantar, mover y sumergir placas en vasos de precipitados, aprovechando las tres vistas de cámara para localizar objetos.
- Operación de electroscopio: sostener y mover una varilla cargada, frotarla con piel y acercarla al electroscopio, tarea de precisión que requiere coordinación bimanual.
- Ensayos de raya con minerales: recoger minerales, frotarlos sobre la placa de raya y devolverlos a su posición, usando la cámara de muñeca para el contacto fino.
- Uso de goteros y reactivos: recoger el gotero por la parte superior, extraer ácido y aplicarlo sobre una muestra, con control de presión implícito en la acción.
- Organización de frascos de reactivos: recoger y devolver frascos en posiciones concretas de dos gradillas, tarea repetitiva adecuada para imitación supervisada.
- Docencia demostrativa de microscopía: señalar componentes del microscopio (ocular, objetivo, diafragma) como apoyo a explicaciones guiadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,14 mil millones de parámetros, en FP16 serían aproximadamente 8,3 GB solo de pesos, más el codificador visual y los buffers de activación.
- GPU recomendadas: no disponible; por tamaño, se requeriría al menos una GPU profesional con memoria suficiente para pesos y activaciones de tres flujos de imagen a 480 × 640.
- GPU de consumo: no se confirma compatibilidad; el tamaño del repositorio (255,4 GB) sugiere pesos en precisión alta y posiblemente checkpoints múltiples, lo que complica el despliegue en GPUs de consumo.
- Opciones de despliegue: LeRobot (versión 0.6.1 o compatible), con los comandos lerobot-* documentados; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| leapshared/SciEdu_steps_20261117_pi05 | 4,14 mil millones | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face (LeRobot) |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | no disponible | OpenPI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado a un robot concreto (bi_openarm_follower) y a una configuración de tres cámaras específica; no es transferible directamente a otro hardware sin reentrenamiento.
- El dominio de tareas está acotado a las 50 tareas de laboratorio del dataset; fuera de ellas el comportamiento no está garantizado.
- Riesgo de alucinación y de acciones erráticas en situaciones visuales no representadas en el dataset, dado que es un modelo de imitación.
- No se documentan sesgos específicos, pero al ser un modelo entrenado en un entorno de laboratorio concreto puede fallar ante cambios de iluminación, fondo u objetos.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base lerobot/pi05_base y de los datos de entrenamiento.
- El tamaño del repositorio (255,4 GB) y los 4,14 mil millones de parámetros implican requisitos de almacenamiento y memoria considerables para producción.
- No se documentan idiomas soportados ni capacidades de texto general; no debe usarse como modelo de lenguaje.
- La información sobre cuantización y latencia es inexistente, lo que dificulta planificar despliegues en tiempo real.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/leapshared/SciEdu_steps_20261117_pi05)
- [Dataset leapshared/SciEdu_steps_20261117](https://huggingface.co/datasets/leapshared/SciEdu_steps_20261117)
- [Visualizar dataset](https://huggingface.co/spaces/lerobot/visualize_dataset?path=leapshared/SciEdu_steps_20261117)
- [Modelo base lerobot/pi05_base](https://huggingface.co/lerobot/pi05_base)
- [Blog de π₀.₅ de Physical Intelligence](https://www.physicalintelligence.company/blog/pi05)
- [Guía de LeRobot para pi05](https://huggingface.co/docs/lerobot/main/en/pi05)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Repositorio LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Instalación de LeRobot](https://huggingface.co/docs/lerobot/main/en/installation)
- [Guía de hardware](https://huggingface.co/docs/lerobot/main/en/hardware_guide)
- [Grabación de datos y entrenamiento de políticas](https://huggingface.co/docs/lerobot/en/il_robots)
- [Chuleta de comandos CLI](https://huggingface.co/docs/lerobot/main/en/cheat-sheet)
