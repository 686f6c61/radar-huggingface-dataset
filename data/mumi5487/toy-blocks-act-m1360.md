# Mumi5487/toy-blocks-act-m1360

## Resumen

`toy-blocks-act-m1360` es una política de robótica basada en ACT (Action Chunking with Transformers) desarrollada por el usuario Mumi5487 (Grupo 4) para la tarea `HCIS-ToyBlocksCollection-SingleArm-v0` en simulación. El objetivo es que un brazo Franka coloque tres bloques en una caja de almacenamiento en menos de 60 segundos simulados. Se trata de un checkpoint de inferencia entrenado mediante aprendizaje por imitación (imitation learning) sobre demostraciones grabadas localmente.

El modelo tiene 51.673.736 parámetros, se distribuye en formato safetensors con la librería LeRobot y ocupa aproximadamente 0,2 GB en el repositorio. Su entrada consiste en dos vistas RGB (frontal y de muñeca) de 640 × 480 píxeles más un estado de 9 dimensiones, y predice 100 acciones de 8 dimensiones ejecutando un paso por observación con ensamblado temporal (coeficiente 0,003). Es relevante como ejemplo de política de manipulación entrenada con ACT en un entorno de simulación tipo Isaac Sim, documentada con código de entrenamiento y guía de reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control por observación; ventana de acción de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política sigue la arquitectura ACT, un transformer de imitación que predice bloques de acciones (action chunks) a partir de observaciones visuales y de estado. La entrada combina dos cámaras RGB (frontal y de muñeca, 640 × 480) y un vector de estado de 9 dimensiones; la salida son 100 acciones de 8 dimensiones, ejecutando un paso por observación con ensamblado temporal de coeficiente 0,003. El checkpoint usa CUDA y se probó con LeRobot 0.4.4.

El entrenamiento partió de un ACT inicial entrenado durante 200.000 actualizaciones sobre 200 demostraciones grabadas localmente con la receta de recolección ACT-Eric. Posteriormente se añadieron 29 demostraciones que cubren posiciones límite y se reanudó el entrenamiento durante 8.000 actualizaciones sobre las 229 trayectorias totales (520.975 fotogramas a 60 Hz). El objetivo de acción para la consulta k usa el fotograma experto en t + floor(1,36 × k + 0,5), con los límites de episodio enmascarados y las marcas de tiempo de observación sin cambios. Los checkpoints 206k, 207k y 208k se promediaron por igual para producir el modelo final.

## Capacidades

- Control robótico de manipulación en simulación: colocar tres bloques en una caja de almacenamiento con un brazo Franka.
- Aprendizaje por imitación (imitation learning) a partir de demostraciones expertas.
- Procesamiento de entrada multimodal: dos vistas RGB (640 × 480) más estado de 9 dimensiones.
- Predicción de bloques de 100 acciones de 8 dimensiones con ensamblado temporal.
- Integración con el ecosistema LeRobot (checkpoint ACT y ficheros de procesador/normalización).
- No dispone de capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación académica en simulación: usar el checkpoint como política de referencia en la tarea `HCIS-ToyBlocksCollection-SingleArm-v0` para comparar métodos de imitación en un entorno controlado con brazo Franka.
- Reproducción de experimentos de robótica: el repositorio incluye código de entrenamiento y guía de reproducción, lo que permite replicar el pipeline ACT y validar resultados en simulación.
- Investigación en aprendizaje por imitación: servir como base para estudiar el efecto del ensamblado temporal, el tamaño de la ventana de acción (100 pasos) o la ampliación de demostraciones (de 200 a 229 trayectorias).
- Desarrollo de pipelines de recolección de datos: emplear la receta ACT-Eric y el formato de demostraciones (60 Hz, 520.975 fotogramas) como plantilla para nuevas tareas de manipulación.
- Benchmarking de políticas robóticas: comparar el rendimiento del modelo (99/100 en evaluación local emparejada, 119/120 en un test local de 120 escenas) frente a otras políticas ACT o alternativas en la misma tarea.
- Integración en LeRobot: desplegar el checkpoint con LeRobot 0.4.4 en CUDA para ejecutar rollouts en simulación usando el script de la asignatura.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Leaderboard público del curso (envío #43, 19 de diciembre de 2026) | 50/50 éxitos en 1 h 14 min de tiempo real |
| Evaluación local emparejada (cinco condiciones) | 99/100; mediana de 26,52 segundos simulados en episodios exitosos |
| Test local separado de 120 escenas | 119/120, incluyendo 19/20 en la condición de desplazamiento dirigido del bloque verde |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (aproximadamente 0,2 GB de pesos) la huella es reducida, pero el modelo requiere CUDA según la model card.
- GPU recomendadas: no disponible; el checkpoint se probó con CUDA y LeRobot 0.4.4, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (script de rollout del curso); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; se reporta una mediana de 26,52 segundos simulados por episodio exitoso y 1 h 14 min de tiempo real para 50 episodios en el leaderboard.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a la categoría de políticas ACT de imitación para manipulación robótica en simulación, pero no se ofrecen datos de alternativas concretas (parámetros, contexto, rendimiento o licencia) para establecer una comparativa.

## Limitaciones y advertencias

- Los resultados aplican únicamente a simulación; el rendimiento en hardware físico y en evaluación privada es desconocido.
- Colocaciones inusuales de bloques pueden provocar fallos de agarre (se observó 19/20 en la condición de desplazamiento del bloque verde).
- El repositorio contiene solo los ficheros de inferencia de m1360; el experimento posterior con 265 demostraciones es una política separada.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- No se especifican sesgos ni limitaciones de idioma porque el modelo no procesa lenguaje.
- Es necesario conservar ambos ficheros JSON de procesador y ambos estados de normalización para que el checkpoint funcione correctamente.
- El modelo está vinculado a una tarea y un entorno concretos (`HCIS-ToyBlocksCollection-SingleArm-v0`), por lo que su generalización a otras tareas no está demostrada.

## Enlaces

- Hugging Face: https://huggingface.co/Mumi5487/toy-blocks-act-m1360
- Código de entrenamiento y resultados: https://github.com/DerekKO226/physical-ai26-course-project/tree/ACT-Jackson-m1360/experiments/act/speed
- Guía de reproducción: https://github.com/DerekKO226/physical-ai26-course-project/blob/ACT-Jackson-m1360/experiments/act/speed/RUN.md
- Receta de recolección ACT-Eric: https://github.com/DerekKO226/physical-ai26-course-project/tree/94cb8b11c73985acafd9d5f3c70f0e379c23ff8b
