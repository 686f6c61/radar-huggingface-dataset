# advanced-control/act_piper_pour_rice_pour_205

## Resumen

`advanced-control/act_piper_pour_rice_pour_205` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. La desarrolla el usuario `advanced-control` y se distribuye a través del ecosistema LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: verter arroz con un robot tipo Piper, aprendiendo de demostraciones teleoperadas en lugar de programación explícita.

La política consume el estado articular del robot (vector de 7 dimensiones) y tres cámaras RGB de 360x640 (`camera_hand`, `camera_chest` y `camera_top`), y produce un vector de acción de 7 dimensiones. En lugar de predecir un único paso, ACT predice fragmentos cortos de acciones (*action chunks*), lo que reduce el error acumulado y mejora la estabilidad en tareas de contacto.

Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño que puede ejecutarse en GPU de consumo. Su relevancia radica en que ejemplifica el flujo actual de robótica de código abierto: dataset abierto, entrenamiento reproducible con LeRobot y política lista para desplegar con `lerobot-rollout`. No obstante, es un modelo altamente especializado en una única tarea y con evaluación real no publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de imitación por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un codificador visual para las observaciones y un decodificador que genera bloques de acciones (*action chunks*) en lugar de pasos individuales. La entrada incluye el estado del robot `observation.state` con forma `(7,)` y tres imágenes de `(3, 360, 640)` procedentes de las cámaras `camera_hand`, `camera_chest` y `camera_top`; la salida es `action` con forma `(7,)`. El mecanismo de chunking mitiga el problema de compounding error típico de las políticas paso a paso.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_pour_205`, compuesto por 205 episodios y 248.142 fotogramas a 15 FPS. La configuración registrada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. La model card no documenta si hubo aumento de datos, regularización temporal ni técnicas de RLHF o DPO, que por otra parte no son habituales en este tipo de políticas.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de estado articular y tres vistas de cámara.
- Predicción por fragmentos de acción (*action chunking*), que mejora la consistencia temporal frente a políticas de un solo paso.
- Control de una tarea específica de vertido de arroz con un robot Piper.
- Fusión de tres flujos visuales simultáneos (`camera_hand`, `camera_chest`, `camera_top`) con el estado propioceptivo.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con la estrategia `base`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni soporte multilingüe, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de vertido en laboratorio: la política puede ejecutar el vertido de arroz sobre un robot Piper tras calibrar cámaras y puerto, usando `lerobot-rollout` con `--policy.path=advanced-control/act_piper_pour_rice_pour_205` y una duración acotada.
- Punto de partida para fine-tuning en tareas de manipulación similares: el checkpoint sirve como inicialización para reentrenar con `lerobot-train --policy.type=act` sobre nuevos datasets de vertido o trasvase de granular.
- Validación de pipelines de imitación en robótica: útil para investigadores que quieran reproducir el flujo dataset-entrenamiento-despliegue con LeRobot 0.6.1 y comparar configuraciones de ACT.
- Generación de datos sintéticos de evaluación: la política puede ejecutarse en bucle para registrar trayectorias y analizar fallos de agarre o derrame antes de desplegar una versión propia.
- Demostraciones educativas de aprendizaje por imitación: el modelo y su dataset asociado permiten ilustrar el ciclo completo de teleoperación, grabación y entrenamiento en cursos de robótica.
- Integración en bancos de pruebas de manipulación: al ser un modelo de 51,67 M de parámetros y 0,2 GB, puede cargarse en estaciones de trabajo modestas para pruebas de latencia y estabilidad de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 M de parámetros en safetensors de precisión completa, el peso ronda los 0,2 GB, por lo que la huella en GPU es reducida y el cuello de botella real son los tres flujos de imagen de 360x640.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas consumer actuales; no hay confirmación oficial.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset se grabó a 15 FPS, pero no se publica la tasa de inferencia en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_pour_rice_pour_205 | 51,67 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | no disponible | no aplica | variable según dataset | apache-2.0 (según repo) | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | no disponible | según repo | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (vertido de arroz con robot Piper); no generaliza a otras tareas sin reentrenamiento.
- No hay resultados de evaluación en robot real publicados, por lo que la tasa de éxito es desconocida.
- Depende de la configuración exacta de cámaras (`camera_hand`, `camera_chest`, `camera_top`) y del espacio de estados/acciones de 7 dimensiones; cambios en el robot o en la disposición de cámaras invalidan la política.
- Requiere calibración previa del robot y de las cámaras; el ejemplo de la model card usa 640x480 a 30 FPS en las cámaras, mientras que el entrenamiento se hizo con imágenes de 360x640, lo que puede introducir discrepancias si no se ajusta.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de entrenamiento.
- La licencia apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantías y sin evaluación de seguridad para entornos reales.
- El dataset de entrenamiento tiene 205 episodios y 248.142 fotogramas a 15 FPS; la cobertura de condiciones (posiciones, iluminación, distractores) no está documentada.
- La búsqueda web no devolvió información relevante sobre este modelo; los resultados obtenidos corresponden a un producto de limpieza de PC sin relación con la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour_205
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour_205
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_pour_205
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
