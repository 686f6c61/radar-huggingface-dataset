# DavidSunok/SADL

## Resumen

SADL (Supply And Demand Loss) es un conjunto de checkpoints y datasets para el entrenamiento de modelos del mundo (world models) orientados a planificación robótica, descrito en el artículo *SADL: On the Demand-Supply Geometry of Representation Collapse* (arXiv:2611.21596) y desarrollado por el grupo zju3dv. El repositorio, publicado por DavidSunok, contiene los pesos entrenados con la técnica SADL junto con las demostraciones expertas en formato HDF5 para cuatro tareas de manipulación y navegación 2D del benchmark LeWorldModel.

El modelo se enmarca en la familia JEPA (Joint-Embedding Predictive Architecture): aprende representaciones latentes del entorno y predice la evolución de esas representaciones condicionadas por acciones, sin reconstruir píxeles. La innovación central es el uso de una única población de BatchNorm compartida entre todas las tareas y GPUs, que según los autores estabiliza el entrenamiento y evita el colapso de representación, un problema clásico en el aprendizaje autosupervisado de tipo predictivo.

Se publican dos variantes: INTACT (predicción latente más acción condicionada a objetivo, con planificadores Direct y Guarded A) y LeWM (solo predicción latente, con planificador CEM). Los checkpoints se distribuyen por tarea y por semilla, tanto en régimen multi-tarea (four_task) como mono-tarea (single_task), e incluyen estadísticas de BatchNorm, configuración del modelo y normalización de acciones. El repositorio ocupa 261,1 GB, lo que refleja el volumen de pesos y datasets incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint-Embedding Predictive Architecture) con BatchNorm compartida entre tareas y GPUs |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo orientado a planificación sobre horizonte de 5 pasos y objetivo a 25 pasos) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato nativo PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entrada visual y acciones) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), con `config.yaml`, `action_stats.json` y `training_config.json` por checkpoint |

## Arquitectura y entrenamiento

SADL se basa en una arquitectura JEPA: un codificador visual transforma observaciones RGB de 224 x 224 en representaciones latentes, y un predictor modela la transición latente condicionada por la acción. El entrenamiento es autosupervisado sobre demostraciones expertas, sin reconstrucción de píxeles, lo que reduce el coste computacional frente a enfoques generativos. La contribución técnica principal es el análisis de la geometría "demanda-oferta" de las representaciones y el uso de una población de BatchNorm compartida por todas las tareas y dispositivos, que actúa como regularizador y previene el colapso de representación.

Se entrenan dos objetivos: INTACT, que combina predicción latente con acción condicionada a objetivo (planificadores Direct y Guarded A), y LeWM, que solo realiza predicción latente (planificador CEM). Cada checkpoint se entrena durante una época sobre cuatro tareas (PushT, Cube, Reacher y TwoRoom) del benchmark LeWorldModel, con tres semillas (3072, 3073, 3074). En el régimen four_task, los cuatro directorios de tarea comparten todos los pesos y estadísticas de normalización y solo difieren en la dimensión y escala de las acciones. Los datasets contienen demostraciones expertas con fotogramas RGB uint8 y acciones en HDF5. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset más allá de las cuatro tareas citadas.

## Capacidades

- Aprendizaje de representaciones latentes del entorno a partir de observaciones visuales, sin reconstrucción de píxeles.
- Predicción de la evolución latente condicionada por acciones (modelo del mundo).
- Planificación de acciones a partir de un objetivo visual: los planificadores Direct, Guarded A y CEM seleccionan secuencias de acciones para alcanzar un estado objetivo.
- Entrenamiento multi-tarea con pesos compartidos: un mismo modelo sirve para PushT, Cube, Reacher y TwoRoom.
- Soporte de evaluación con horizonte de 5 pasos, replanificación cada 5 acciones y objetivo a 25 pasos.
- Checkpoints específicos por letra (J, E, P, A) de tipo INTACT-Lite entrenados conjuntamente en las cuatro tareas.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Planificación de manipulación 2D en entornos tipo PushT: el modelo INTACT con planificador Guarded A alcanza un 88,1 % de éxito, adecuado para investigación en control basado en modelos del mundo.
- Control de brazo robótico para tareas de alcance (Reacher): el checkpoint multi-tarea con planificador Direct logra un 93,4 % de éxito, útil para prototipos de planificación visual.
- Manipulación de cubos (Cube): con un 100 % de éxito en el régimen four_task, sirve como banco de pruebas para validar arquitecturas JEPA antes de escalar a robots reales.
- Navegación en entornos con dos habitaciones (TwoRoom): el modelo alcanza el 100 % con INTACT, aplicable a experimentos de navegación visual con planificación latente.
- Investigación sobre colapso de representación: el repositorio incluye checkpoints y configuraciones para reproducir los experimentos del artículo sobre la geometría demanda-oferta.
- Evaluación comparativa de planificadores: permite contrastar Direct, Guarded A y CEM sobre los mismos pesos y datasets, útil para seleccionar estrategias de planificación en pipelines de robótica.
- Entrenamiento y ajuste de modelos del mundo: los datasets HDF5 con demostraciones expertas permiten reentrenar o hacer fine-tuning de variantes JEPA en laboratorio.

## Benchmarks y rendimiento

Tasa de éxito (%) media ± desviación típica sobre tres semillas de entrenamiento; cada semilla evaluada con semillas 0, 1 y 42, 100 episodios cada una, en NVIDIA RTX 4090 (objetivo a 25 pasos, máximo 50 acciones, horizonte 5, replanificación cada 5 acciones).

| Modelo | Entrenamiento | Planificador | PushT | Cube | Reacher | TwoRoom | Media |
|---|---|---|---|---|---|---|---|
| INTACT | four tasks | Direct | 85,7 ± 0,9 | 100,0 ± 0,0 | 93,4 ± 1,7 | 100,0 ± 0,0 | 94,8 ± 0,4 |
| INTACT | four tasks | Guarded A | 88,1 ± 0,8 | 99,6 ± 0,4 | 93,1 ± 0,7 | 99,8 ± 0,4 | 95,1 ± 0,3 |
| INTACT | single task | Direct | 85,1 ± 0,4 | 100,0 ± 0,0 | 94,9 ± 2,0 | 99,7 ± 0,6 | 94,9 ± 0,5 |
| INTACT | single task | Guarded A | 89,8 ± 0,2 | 99,6 ± 0,2 | 93,7 ± 3,2 | 99,3 ± 0,9 | 95,6 ± 0,9 |
| LeWM | four tasks | CEM | 64,7 ± 18,5 | 59,6 ± 1,3 | 46,7 ± 26,1 | 94,4 ± 1,0 | 66,3 ± 9,2 |
| LeWM | single task | CEM | 83,1 ± 1,6 | 58,9 ± 1,4 | 81,0 ± 4,3 | 91,3 ± 1,5 | 78,6 ± 1,9 |

## Requisitos de hardware

- Evaluación realizada por los autores en una NVIDIA RTX 4090, lo que indica que la inferencia y planificación caben en una GPU de consumo de gama alta.
- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio de 261,1 GB incluye todos los checkpoints y datasets, pero un checkpoint individual (`.pt`) es de tamaño mucho menor.
- GPU recomendadas: RTX 4090 (validada por los autores); otras GPU con suficiente VRAM para cargar el checkpoint y ejecutar el codificador visual.
- Despliegue mediante el código oficial de PyTorch en GitHub (`zju3dv/SADL`), con `evaluate.py` y planificadores Direct, Guarded A y CEM. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SADL (INTACT) | JEPA con BatchNorm compartida | no disponible | no aplica | 95,1 % medio (four_task, Guarded A) | MIT | Hugging Face + GitHub |
| LeWM (incluido en el repo) | JEPA con predicción latente | no disponible | no aplica | 66,3 % medio (four_task, CEM) | MIT | Hugging Face |
| Otros modelos JEPA (p. ej. I-JEPA, V-JEPA) | JEPA de representación visual | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos JEPA alternativos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo específico de robótica y planificación visual: no es un modelo de lenguaje ni soporta tareas de texto, código o matemáticas.
- Entrenado únicamente en cuatro tareas del benchmark LeWorldModel (PushT, Cube, Reacher, TwoRoom); la generalización a entornos reales no está validada en la información disponible.
- Cada checkpoint se entrena durante una sola época, lo que puede limitar la robustez fuera de la distribución de entrenamiento.
- El régimen multi-tarea comparte pesos y estadísticas de normalización, pero difiere en dimensión y escala de acciones; un uso incorrecto de `action_stats.json` puede degradar el rendimiento.
- La variante LeWM muestra alta varianza en algunas tareas (Reacher: 46,7 ± 26,1 en four_task), lo que indica inestabilidad del planificador CEM en ciertos escenarios.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede predecir transiciones latentes incorrectas en estados no vistos.
- Licencia MIT para los pesos; los datasets upstream tienen licencia MIT según las tarjetas originales, con aviso de copyright incluido en `datasets/LeWM-MIT-LICENSE.txt`.
- No se especifican sesgos conocidos ni limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/DavidSunok/SADL
- Artículo: https://arxiv.org/abs/2611.21596
- Repositorio GitHub: https://github.com/zju3dv/SADL
- Página del proyecto: https://zju3dv.github.io/SADL/
- Checkpoints JEPA: https://huggingface.co/DavidSunok/SADL/tree/main/JEPA-Training
- Dataset PushT: https://huggingface.co/datasets/quentinll/lewm-pusht
- Dataset Cube: https://huggingface.co/datasets/quentinll/lewm-cube
- Dataset Reacher: https://huggingface.co/datasets/quentinll/lewm-reacher
- Dataset TwoRoom: https://huggingface.co/datasets/quentinll/lewm-tworooms
