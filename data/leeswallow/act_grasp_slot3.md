# leeswallow/act_grasp_slot3

## Resumen

`act_grasp_slot3` es una política de imitación basada en ACT (Action Chunking Transformer) entrenada con la librería LeRobot para el manipulador móvil Gongubot, concretamente sobre el brazo OMX. El modelo no es un modelo de lenguaje, sino un checkpoint de robótica que aprende una única tarea: agarrar una herramienta situada en el compartimento 3 (bandeja de brazo abierto), en este caso un martillo. Lo publica el usuario `leeswallow` y el repositorio ocupa 0,2 GB con 51.596.934 parámetros en formato safetensors.

El entrenamiento se realizó durante 60.000 pasos sobre 15 episodios (150-164) del dataset `leeswallow/gongubot_grasp`, con una configuración de chunk de 30 pasos y `n_action_steps` de 15. El autor reporta un éxito de 3/3 en pruebas reales sobre el robot físico. Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea y plataforma concretas, no de un modelo generalista, y cuenta con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) sobre LeRobot |
| Parametros totales | 51.596.934 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación definida por el dataset) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de acciones motoras) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Chunk / n_action_steps | 30 / 15 |
| Entrenamiento | 60.000 pasos, 15 episodios (150-164) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y de estado propioceptivo. En esta configuración se emplea un chunk de 30 pasos y se ejecutan 15 acciones por inferencia (`n_action_steps`), lo que reduce la frecuencia de replanificación y suaviza la ejecución. El checkpoint corresponde a la tarea de agarre de un martillo en el compartimento 3 (bandeja de brazo abierto) del manipulador móvil Gongubot con brazo OMX.

El entrenamiento se realizó durante 60.000 pasos sobre 15 episodios del dataset `leeswallow/gongubot_grasp` (episodios 150 a 164). No se dispone de información sobre composición del dataset, aumentos de datos, ni sobre si hubo fases de RL, DPO o ajuste posterior. El autor indica que la política aprendió únicamente el agarre; las trayectorias de aproximación al compartimento, elevación y entrega se resuelven mediante rutas de coordenadas externas, no aprendidas por el modelo.

## Capacidades

- Predicción de acciones motoras para el brazo OMX del manipulador móvil Gongubot.
- Ejecución de la tarea de agarre de un martillo situado en el compartimento 3 (bandeja de brazo abierto).
- Generación de chunks de acción de 30 pasos con ejecución de 15 acciones por inferencia.
- Integración con la librería LeRobot para carga, inferencia y despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de capacidades de visión generativa; la visión se usa únicamente como entrada de observación para la política.

## Casos de uso

- Automatización de agarre en línea de montaje: la política ejecuta el agarre de herramientas en el compartimento 3 tras la aproximación por ruta de coordenadas, lo que permite integrarla en un ciclo de recogida y entrega con un PLC o un nodo de control.
- Reproducción de experimentos de imitación robótica: sirve como referencia reproducible para validar pipelines de LeRobot con ACT sobre un brazo OMX y un dataset pequeño (15 episodios).
- Punto de partida para fine-tuning en tareas de agarre similares: al estar entrenada solo en agarre, es un candidato razonable para transferir a otras herramientas o compartimentos con pocos episodios adicionales.
- Validación de configuración chunk/n_action_steps: permite comparar el efecto de 30/15 frente a otras combinaciones en la estabilidad del agarre en hardware real.
- Docencia e investigación en aprendizaje por imitación: el checkpoint y el dataset asociado permiten estudiar el comportamiento de ACT con presupuestos de datos muy reducidos.
- Integración en el nodo `il_policy_node.py` del repositorio `gongubot_mobile_robot`: el autor enlaza explícitamente el script de inferencia, por lo que el caso de uso directo es desplegar la política en ese nodo de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es un éxito de 3/3 en pruebas reales sobre el robot físico para la tarea de agarre en el compartimento 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros en safetensors y un repositorio de 0,2 GB, el peso en memoria es reducido y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifica un modelo concreto.
- Cabe en GPU de consumo: sí, por el tamaño de parámetros, aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (librería declarada), con integración en el nodo `il_policy_node.py` del repositorio del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información recibida. Como referencia de categoría, ACT es una arquitectura de imitación para robótica publicada en el ecosistema LeRobot, pero no se dispone de datos de otros checkpoints concretos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Tarea única: la política solo ha aprendido el agarre de un martillo en el compartimento 3; no cubre aproximación, elevación ni entrega, que dependen de rutas de coordenadas externas.
- Dataset muy pequeño: 15 episodios (150-164) y 60.000 pasos de entrenamiento; la generalización a otras posiciones, herramientas o condiciones de iluminación no está demostrada.
- Licencia no disponible: no se puede confirmar el uso comercial; debe verificarse con el autor antes de cualquier despliegue productivo.
- Sin datos de sesgos, alucinación o limitaciones de idioma: no aplican en el sentido habitual, pero tampoco se documentan modos de fallo de la política.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de validación por terceros.
- Dependencia de hardware específico: el modelo está entrenado para el brazo OMX del Gongubot; su uso en otra plataforma requeriría reentrenamiento o fine-tuning.
- Fecha de creación en el Hub: 2026-12-19, según los metadatos; conviene verificar la vigencia y posibles actualizaciones del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/leeswallow/act_grasp_slot3
- Dataset asociado: `leeswallow/gongubot_grasp` (referenciado en la model card; no se proporciona URL directa)
- Repositorio de código: https://github.com/JunYeoby/gongubot_mobile_robot (script `mobile_robot_arm/scripts/il_policy_node.py`)
