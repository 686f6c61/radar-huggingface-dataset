# ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy_smolvla_b32

## Resumen

Este repositorio contiene una política de imitación basada en SmolVLA, un modelo visión-lenguaje-acción (VLA) compacto desarrollado por Hugging Face en el marco del proyecto LeRobot, y afinada por el usuario ethanCSL sobre el modelo base `lerobot/smolvla_base`. Está especializada en una única tarea robótica de manipulación: apilar un cuenco mediano sobre otro, con observaciones de tres cámaras (alta y dos muñecas) y un estado propioceptivo de 6 dimensiones del brazo. El modelo consume imágenes de 256x256 píxeles procedentes de tres cámaras junto al estado articular y produce un vector de acción de 14 dimensiones que controla el brazo y la pinza.

El modelo tiene 450.046.176 parámetros, un tamaño de repositorio de 0,9 GB en formato safetensors, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que ilustra el flujo completo de ajuste fino de un VLA pequeño orientado a hardware de consumo: entrenamiento mediante imitación con LeRobot 0.6.2 sobre un dataset de 49 episodios y 18.862 fotogramas a 30 FPS, con 20.000 pasos de entrenamiento, batch 32, optimizador AdamW y tasa de aprendizaje 0,0001.

Se trata de un checkpoint de uso muy específico, publicado el 28 de diciembre de 2026, sin descargas ni valoraciones, y sin resultados de evaluación publicados por el autor. Es útil como referencia para quien quiera reproducir el pipeline de entrenamiento o adaptar SmolVLA a tareas concretas de robótica manipulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA de tipo SmolVLA (política visión-lenguaje-acción basada en transformer multimodal con experto de acción; detalles internos de capas no disponibles) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política por episodio; ventana temporal no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; idioma de entrenamiento no especificado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

Datos adicionales relevantes: tipo de robot `arm`, tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), entrada de estado de 6 dimensiones, tres imágenes RGB de 3x256x256 y salida de acción de 14 dimensiones.

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base` y sigue la arquitectura SmolVLA descrita en el artículo arXiv:2506.01844: un modelo visión-lenguaje-acción compacto que acopla un codificador visual, un modelo de lenguaje y un experto de acción, diseñado para inferencia económica y despliegue en hardware de consumo. No se detallan en la model card la profundidad, el número de cabezas, el dominio temporal de la política ni el tamaño de la ventana de observación; estos datos figuran como no disponibles.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el dataset `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy`, compuesto por 49 episodios y 18.862 fotogramas a 30 FPS. La tarea única es "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it.". La configuración reportada es de 20.000 pasos de entrenamiento, batch 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica si hubo refuerzo por retroalimentación humana (RLHF/DPO) ni composición adicional del dataset.

## Capacidades

- Generación de acciones de control robótico de 14 dimensiones (brazo y pinza) a partir de observaciones multisensoriales.
- Percepción visual con tres cámaras sincronizadas: una vista alta y dos vistas de muñeca izquierda y derecha, cada una de 256x256 píxeles.
- Condicionamiento por instrucción textual en lenguaje natural para especificar la tarea.
- Fusión de estado propioceptivo (6 dimensiones) con información visual.
- Ejecución de políticas de imitación en bucle cerrado a 30 FPS de referencia.
- Integración nativa con el flujo de LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito, matemáticas, visión general o audio.

## Casos de uso

- Apilado de cuencos en laboratorio de robótica: el modelo reproduce la tarea entrenada ("Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it.") con un brazo de 6 grados de libertad y una pinza, usando las tres cámaras como entrada. Es adecuado porque la política está afinada exactamente para esa secuencia.
- Punto de partida para ajuste fino en tareas similares: investigadores pueden reentrenar `lerobot-train` partiendo de este checkpoint cuando la distribución de objetos o la posición de las cámaras sea cercana a la del dataset original.
- Evaluación comparativa de VLA compactos: sirve como referencia reproducible de un pipeline SmolVLA completo (dataset propio, 20.000 pasos, batch 32, lr 0,0001) para medir tiempos de convergencia en hardware de consumo.
- Generación de datos por política (rollout): con `--strategy.type=base` y sin duración, la política puede ejecutarse de forma continua para inspección cualitativa del comportamiento y recogida de demos.
- Estudio de escalado de dataset en imitación: con solo 49 episodios y 18.862 fotogramas, el checkpoint permite analizar el efecto de la cobertura de demostraciones sobre el éxito en tareas de apilado.
- Pruebas de integración de hardware: validar la cadena completa cámara-robot-controlador en LeRobot (puerto del robot, índices de cámara, calibración) antes de abordar tareas más complejas.
- Educación y demostración en robótica: ejemplo cerrado de VLA entrenado desde cero sobre un único conjunto de datos, apto para enseñar el ciclo registro-entrenamiento-despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación de robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros y 0,9 GB de pesos en safetensors, la inferencia en precisión nativa requiere del orden de 1 a 2 GB de memoria para los pesos, más el coste de las tres cámaras y del codificador visual, que la model card no cuantifica.
- GPU recomendadas: no especificadas por el autor; la descripción del método SmolVLA indica despliegue en hardware de consumo, sin modelo concreto.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamaño del modelo es compatible con tarjetas de gama media en principio, pero no hay datos de pruebas.
- Opciones de despliegue: LeRobot 0.6.2 mediante `lerobot-rollout` (política `base`) y `lerobot-train`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la única referencia temporal es la frecuencia de grabación de 30 FPS del dataset, que no equivale a la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy_smolvla_b32 | 450.046.176 | no disponible (política por episodio) | sin evaluación publicada | apache-2.0 | Hugging Face, LeRobot 0.6.2 |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face, LeRobot |
| Políticas VLA compactas de la familia SmolVLA | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar cuantitativamente con alternativas de la misma categoría; cualquier cifra distinta de las mostradas sería una suposición.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una única tarea de apilado de cuencos; fuera de ese escenario no hay garantía de comportamiento correcto.
- Sin evaluación cuantitativa: no existen tasas de éxito publicadas, por lo que el rendimiento real en robot es desconocido.
- Dataset pequeño: 49 episodios y 18.862 fotogramas limitan la generalización a nuevas posiciones de objetos, iluminación, distractores o robots distintos.
- Sensibilidad a la configuración de entrada: las claves de observación deben coincidir exactamente (`observation.state`, `observation.images.camera1` a `camera3`) con las del entrenamiento; un desajuste de nombres, calibración o resolución invalida las predicciones.
- Idiomas soportados no documentados: las instrucciones de tarea están en inglés en el dataset y no se aclara el comportamiento con otros idiomas.
- Sesgos: no se documentan sesgos conocidos ni la composición del dataset más allá del recuento de episodios y fotogramas.
- Riesgo de alucinación de acciones: al ser una política de imitación sin restricciones explícitas de seguridad, pueden generarse secuencias de acción no deseadas; se recomienda supervisión y límites de par.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se indican restricciones adicionales del autor.
- Metadatos incompletos: no se especifican cuantizaciones, contexto temporal ni requisitos de hardware, lo que dificulta dimensionar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Artículo SmolVLA (arXiv:2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Registro de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy
