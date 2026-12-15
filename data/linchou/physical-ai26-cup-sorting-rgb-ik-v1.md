# LinChou/physical-ai26-cup-sorting-rgb-ik-v1

## Resumen

`LinChou/physical-ai26-cup-sorting-rgb-ik-v1` es un artefacto de calibración para robótica (no un modelo de lenguaje ni una red neuronal profunda en el sentido habitual) publicado en Hugging Face por el usuario LinChou. Su contenido principal es un fichero `estimator.json` con la calibración ajustada para la tarea "Cup Sorting" del nivel avanzado de Physical AI, en la que un brazo robótico Franka debe estimar las posiciones iniciales de dos vasos a partir de una vista RGB frontal fija y asignar cada vaso a su pad de destino correspondiente.

El estimador se ajustó a partir del primer fotograma frontal y de las etiquetas de pose proporcionadas por el simulador para las 24 demostraciones base. La ejecución de los dos traslados no la realiza el estimador, sino la cinemática Franka del simulador y un controlador de waypoints compartido. El artefacto incluye el fichero de calibración, la referencia a la revisión del código fuente evaluado y las instrucciones de reproducción.

Su relevancia es acotada: se trata de un artefacto de tarea específica, sin descargas ni likes en el momento de la consulta, orientado a reproducir un resultado concreto en un entorno de simulación (tarea de Gym `HCIS-CupSorting-SingleArm-v1`), no a un uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador calibrado basado en reglas/ajuste (fichero `estimator.json`); no se especifica una arquitectura de red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (`estimator.json`) |

## Arquitectura y entrenamiento

El artefacto no es un modelo de aprendizaje profundo convencional: es un estimador calibrado almacenado en `estimator.json`. Su entrada es la vista RGB frontal fija del simulador y su salida son las dos posiciones iniciales de los vasos junto con la asignación correcta de los dos pads predefinidos. La ejecución física (los dos traslados) la realiza la cinemática Franka del simulador junto con un controlador de waypoints compartido, no el propio estimador.

El ajuste se realizó a partir del primer fotograma frontal y de las etiquetas de pose que el simulador proporcionó para cada una de las 24 demostraciones base. La comparación de desarrollo se hizo con 16 inicios coincidentes a semilla 4211, donde RGB–IK completó 15/16 (8/8 con asignación azul-izquierda y 7/8 con azul-derecha). No se documentan detalles sobre función de pérdida, optimizador ni proceso de validación más allá de lo indicado.

## Capacidades

- Estimación de la posición inicial de dos vasos a partir de una imagen RGB frontal fija.
- Identificación de la asignación correcta entre cada vaso y su pad de destino (dos configuraciones: azul-izquierda y azul-derecha).
- Integración con la cinemática Franka del simulador y con el controlador de waypoints compartido para ejecutar los dos traslados.
- Ejecución dentro de la tarea de Gym `HCIS-CupSorting-SingleArm-v1`.
- Tolerancia medida a variaciones en las posiciones iniciales de los vasos, la iluminación y los colores de los pads.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo de razonamiento.

## Casos de uso

- Reproducción del resultado publicado: ejecutar `scripts/rollout.py --policy_type vision-sort-ik --policy_checkpoint_path estimator.json` contra la revisión de código fuente indicada para verificar las cifras de evaluación congelada (46/50 a semilla 4311).
- Evaluación de políticas de robótica en simulación: usar el estimador como línea base de comparación frente a políticas aprendidas (por ejemplo, redes de imitación o RL) en la misma tarea de clasificación de vasos.
- Desarrollo de pipelines de percepción a acción: emplear la salida del estimador (posiciones de vasos y asignación de pads) como entrada para el controlador de waypoints y la cinemática Franka en el simulador.
- Estudio de robustez a condiciones de iluminación y color: el conjunto de evaluación cubre 25 colocaciones iniciales y condiciones de iluminación distintas para cada asignación de pads, lo que permite analizar la sensibilidad del estimador.
- Docencia y formación en robótica aplicada: la tarea de clasificación de vasos con brazo único y cámara fija es un escenario acotado y reproducible para introducir percepción RGB, cinemática inversa y control por waypoints.
- Validación de entornos de simulación: comprobar la coherencia entre las etiquetas de pose del simulador y las estimaciones del calibrador en las demostraciones base.

## Benchmarks y rendimiento

| Evaluación | Semilla | Resultado global | Azul-izquierda | Azul-derecha |
|---|---|---|---|---|
| Comparación de desarrollo | 4211 | 15/16 | 8/8 | 7/8 |
| Evaluación congelada (held-out) | 4311 | 46/50 | 24/25 | 22/25 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el artefacto es un fichero JSON de calibración; el coste computacional reside en el simulador y en la ejecución de la cinemática Franka).
- GPU recomendadas: no disponible. El requisito real depende del simulador de la tarea `HCIS-CupSorting-SingleArm-v1`, no del estimador.
- Cabida en GPU de consumo: no determinable con la información disponible.
- Opciones de despliegue: ejecución mediante `scripts/rollout.py` del repositorio de referencia, con `--policy_type vision-sort-ik` y `--policy_checkpoint_path estimator.json`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El artefacto es una calibración específica de tarea (clasificación de vasos con brazo único en simulación) y no se han identificado alternativas equivalentes publicadas en la información disponible.

## Limitaciones y advertencias

- El estimador está calibrado para una cámara frontal fija y dos posiciones de destino conocidas; la variación medida cubre únicamente posiciones iniciales de vasos, iluminación y colores de pads, por lo que no hay evidencia de generalización a otras cámaras, puntos de vista, número de vasos o tareas.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- El artefacto no ejecuta los traslados por sí mismo: depende de la cinemática Franka del simulador y del controlador de waypoints compartido, cuya disponibilidad y versión deben coincidir con la revisión de código fuente indicada.
- La evaluación congelada muestra un 92 % de éxito (46/50) con 3 fallos en azul-izquierda y 3 fallos en azul-derecha (24/25 y 22/25 respectivamente), lo que indica que la asignación azul-derecha es ligeramente menos fiable en la muestra evaluada.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de la distribución de entrenamiento más allá de las variaciones declaradas.
- El artefacto registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LinChou/physical-ai26-cup-sorting-rgb-ik-v1
- Repositorio de código (revisión evaluada): https://github.com/iamal12/physical-ai-2026-cup-stacking/tree/fe2e28792528eccdc30248c2cf51f7a9bf20de12
- Instrucciones de reproducción: https://github.com/iamal12/physical-ai-2026-cup-stacking/blob/advanced/docs/cup_sorting.md
