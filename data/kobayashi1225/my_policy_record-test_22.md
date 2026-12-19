# kobayashi1225/my_policy_record-test_22

## Resumen

`kobayashi1225/my_policy_record-test_22` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), una arquitectura de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario kobayashi1225 en el Hub de Hugging Face utilizando LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. La política está asociada a un robot de tipo `so_follower` (SO-101 follower) equipado con dos cámaras (`arm` y `side`) y entrenada para la tarea "Insert a rod into a hole using a soft gripper".

El modelo resuelve un problema concreto de manipulación robótica: insertar una varilla en un orificio mediante una pinza blanda, aprendiendo de 30 episodios de datos teleoperados (36.345 fotogramas a 30 FPS). Con 51.668.614 parámetros, es una política ligera orientada a inferencia en tiempo real sobre hardware modesto, no un modelo de lenguaje. Su relevancia radica en que ejemplifica el flujo completo de LeRobot: grabación de datos, entrenamiento de una política ACT y despliegue en un robot físico mediante el comando `lerobot-rollout`.

La información disponible no incluye detalles sobre arquitectura interna más allá de la referencia al paper de ACT, ni datos de evaluación en robot real. El repositorio ocupa 0,2 GB y los pesos están en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica, no LLM) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Parámetro | Valor |
|---|---|
| Tipo de robot | `so_follower` |
| Cámaras | `arm`, `side` |
| Entrada `observation.state` | STATE, forma `(6,)` |
| Entrada `observation.images.arm` | VISUAL, forma `(3, 240, 320)` |
| Entrada `observation.images.side` | VISUAL, forma `(3, 240, 320)` |
| Salida `action` | ACTION, forma `(6,)` |
| Librería | lerobot |
| Pipeline | robotics |
| Versión de LeRobot | 0.5.2 |

## Arquitectura y entrenamiento

La política sigue el método ACT (Action Chunking with Transformers), descrito en el paper arXiv:2304.13705. ACT es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un fragmento (chunk) de acciones futuras a partir de las observaciones actuales. Esta formulación reduce el error de acumulación y mejora la estabilidad en tareas de manipulación de precisión. La arquitectura combina un codificador visual (para las dos cámaras de entrada) con un transformer que fusiona las representaciones visuales y el estado propioceptivo del robot para producir las acciones.

El entrenamiento se realizó con LeRobot 0.5.2 sobre el dataset `kobayashi1225/record-test_22_20261219_142610`, compuesto por 30 episodios y 36.345 fotogramas a 30 FPS, con la tarea "Insert a rod into a hole using a soft gripper". La configuración de entrenamiento fue: 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se dispone de información sobre aumentos de datos, composición detallada del dataset ni si se aplicaron técnicas de regularización adicionales.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones a partir de dos vistas de cámara (240x320 píxeles cada una) y del estado propioceptivo del robot (6 dimensiones).
- Predicción de fragmentos de acción (action chunking): produce secuencias cortas de acciones en lugar de pasos aislados, lo que mejora la suavidad y la estabilidad del movimiento.
- Percepción visual multi-cámara: procesa simultáneamente las vistas `arm` y `side` para estimar la posición relativa de la varilla y el orificio.
- Ejecución de una tarea específica: inserción de una varilla en un orificio con pinza blanda sobre un robot `so_follower`.
- Despliegue en tiempo real: integrable con el comando `lerobot-rollout` para ejecución continua sobre el robot físico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de inserción de precisión en líneas de montaje: la política puede ejecutar la inserción de una varilla en un orificio con una pinza blanda de forma autónoma, reduciendo la dependencia de programación manual de trayectorias. Es adecuada porque ACT está diseñado específicamente para tareas de manipulación que requieren precisión submilimétrica.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible del flujo LeRobot (grabación de datos, entrenamiento ACT, despliegue con `lerobot-rollout`) para comparar configuraciones de entrenamiento o variantes del método.
- Prototipado rápido de políticas robóticas: con 51,6 millones de parámetros y 0,2 GB de pesos, la política se entrena y despliega en hardware modesto, lo que permite iterar sobre nuevas tareas con ciclos cortos.
- Benchmark de manipulación con pinzas blandas: la tarea de inserción con soft gripper es un caso representativo de manipulación deformable; la política puede usarse como línea base en experimentos comparativos.
- Educación y formación en robótica: el repositorio incluye instrucciones completas de instalación, grabación y despliegue, lo que facilita su uso en cursos y talleres de robótica con LeRobot.
- Evaluación de robustez visual: al depender de dos cámaras, la política permite estudiar cómo afectan cambios de iluminación, oclusiones o posiciones de cámara al rendimiento de ACT en tareas de inserción.
- Integración en pipelines de investigación con SO-101: el robot `so_follower` es de bajo coste y código abierto, por lo que la política puede desplegarse en laboratorios con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 millones de parámetros en safetensors, la huella en memoria es del orden de cientos de MB, muy inferior a la de un LLM.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU utilizado.
- Compatibilidad con GPU de consumo: por el tamaño del modelo (51,6 M de parámetros) y el tamaño del repositorio (0,2 GB), es previsible que quepa en GPU de consumo, aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política está pensada para ejecución en tiempo real a 30 FPS (frecuencia de los datos de entrenamiento), pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La política pertenece a la categoría de políticas ACT entrenadas con LeRobot para robots SO-101, pero no se han incluido datos de otras políticas en la búsqueda.

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para "Insert a rod into a hole using a soft gripper" sobre un robot `so_follower`; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de la configuración de cámaras: las entradas visuales tienen forma fija `(3, 240, 320)` y los nombres de cámara (`arm`, `side`) deben coincidir con los usados en el entrenamiento; cambios de montaje o calibración pueden degradar el rendimiento.
- Dataset pequeño: 30 episodios y 36.345 fotogramas es un volumen reducido, lo que limita la diversidad de condiciones cubiertas (posiciones, iluminación, distractores).
- Sesgos de datos: al provenir de teleoperación humana, la política hereda los sesgos y la variabilidad del operador que grabó los episodios.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas o inseguras en el robot físico; se recomienda supervisión y límites de seguridad.
- Licencia apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de LeRobot y del dataset asociado.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse para tareas de NLP.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kobayashi1225/my_policy_record-test_22
- Dataset de entrenamiento: https://huggingface.co/datasets/kobayashi1225/record-test_22_20261219_142610
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kobayashi1225/record-test_22_20261219_142610
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
