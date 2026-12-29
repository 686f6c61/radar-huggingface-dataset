# alinalabaz/microduck-hill-own-v7

## Resumen

microduck-hill-own-v7 es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, etiquetada con la librería `microduck` y el pipeline `robotics`. Se trata de una entrada para la prueba de Hill Climb de 1,5 m de la Microduck Arena, el entorno de simulación mantenido por Pollen Robotics, y no de un controlador para un robot físico: la propia model card insiste en que es un artefacto de simulación y que no debe ejecutarse sobre hardware real.

El modelo se obtiene por ajuste fino (finetune) de la red de la política `dafrost22/microduck-rosscomp-sprint-get-your-own-policy`, entrenada originalmente para la prueba de Sprint. Sobre esa red se aplicó PPO en un entorno portado a GPU con MuJoCo Warp, con aproximadamente 38.650 iteraciones de 4.096 patos simulados, seguido de una búsqueda por semilla mediante estrategia evolutiva sobre un replicador exacto en CPU del evaluador de la Arena.

El resultado no es una red neuronal en el fichero distribuido: es un único archivo ONNX de 61 observaciones de entrada y 14 acciones de salida que contiene cinco cintas de acciones en bucle abierto, una por cada semilla oficial, y que identifica la semilla a partir de los ángulos articulares de la pose inicial. La relevancia es acotada: sirve como referencia reproducible de evaluación y como ejemplo de metodología de búsqueda por semillas en la Arena, pero no como política generalizable de locomoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal en el fichero distribuido: ONNX con cinco cintas de acciones en bucle abierto (61 observaciones de entrada, 14 acciones de salida). La red base subyacente es un perceptrón multicapa de cuatro capas con normalizador y reloj, según la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; observaciones por paso, no ventana de contexto) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye como ONNX |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

Datos adicionales del artefacto: 5 semillas oficiales, cintas de 61 pasos de control (25 de ellos antes de que empiece el reloj), puntuación de 0,706 s como media de los cinco tiempos, tamaño del repositorio 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El fichero distribuido es un ONNX que expone 61 observaciones y 14 acciones y que almacena cinco cintas de acciones en bucle abierto, una por semilla oficial. En tiempo de ejecución, la política reconoce la semilla a partir de los ángulos articulares de la pose de inicio y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. No hay inferencia neuronal dentro del ONNX: la red entrenada se usó para generar las cintas, no para ejecutarlas.

El proceso de entrenamiento tuvo tres fases descritas por el autor. Primero, PPO sobre la red de Sprint de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf` para la prueba de Hill Climb, con las cinco salidas oficiales y sus retardos de servo oficiales, alrededor de 38.650 iteraciones de 4.096 patos simulados; el simulador es una portación propia a GPU del bucle de carrera de la Arena (modelo compilado y modelo de servo sobre MuJoCo Warp). La recompensa es distancia ascendida menos tiempo, con ruido de exploración decreciente y varios repuntes al estancarse el progreso; la política observa además su progreso, altura, velocidad, número de pasos y cuál de las cinco salidas es la actual.

Segundo, búsqueda por semilla: sobre un replicador exacto en CPU del evaluador de la Arena, la política entrenada se ejecutó en bucle cerrado en cada semilla oficial mientras una estrategia evolutiva aprendía una corrección pequeña y suave añadida a sus acciones, conservando la ejecución más rápida por semilla. Tercero, grabación: cada ejecución conservada se reprodujo, se recortó en la meta y se almacenó como cinta de acciones. Los tiempos publicados se midieron en el replicador y después con el evaluador oficial al construir el fichero.

| Semilla | Tiempo (s) | Meta exacta (s) | Longitud de cinta (pasos) |
|---|---:|---:|---:|
| 1 | 0,710 | 0,707473 | 61 |
| 2 | 0,705 | 0,703951 | 61 |
| 3 | 0,705 | 0,704276 | 61 |
| 4 | 0,705 | 0,703967 | 61 |
| 5 | 0,705 | 0,704307 | 61 |

## Capacidades

- Reproducción de cinco cintas de acciones en bucle abierto, una por cada semilla oficial de la prueba Hill Climb de 1,5 m de la Microduck Arena.
- Identificación de la semilla activa a partir de los ángulos articulares de la pose de inicio.
- Indexado de la cinta por la acción emitida en el paso anterior.
- Entrada de 61 observaciones y salida de 14 acciones por paso de control.
- Evaluación reproducible en el replicador en CPU del evaluador oficial de la Arena y en el evaluador oficial.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión, ni audio, ni modo de pensamiento: es una política de control motriz.
- La red entrenada original, sin la búsqueda por semilla, promedia aproximadamente 0,710 s en el replicador exacto.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: la política puede enviarse a la prueba Hill Climb de 1,5 m del Space de Pollen Robotics para obtener un tiempo de referencia de 0,706 s (media de las cinco semillas) con el que medir otras entradas.
- Investigación en políticas de control simulado: sirve para estudiar hasta qué punto una política entrenada con PPO puede sustituirse por cintas en bucle abierto sin pérdida apreciable de tiempo, dado que el ONNX reproduce 0,705-0,710 s por semilla frente a los 0,710 s de media de la red sin búsqueda.
- Desarrollo de metodologías de búsqueda por semilla: documenta un flujo reproducible (PPO en MuJoCo Warp a GPU, réplica exacta en CPU del evaluador, estrategia evolutiva para correcciones suaves) que puede reutilizarse en otras pruebas de la Arena.
- Pruebas de integración de la librería `microduck`: un ONNX de 61 entradas y 14 salidas con cintas por semilla es un caso mínimo para validar cargadores, réplicas del evaluador y tuberías de envío a la Arena.
- Reproducción de resultados de terceros: permite verificar la afirmación del autor de que el entrenamiento partió solo de la red de Sprint de dafrost22 y no de las carreras grabadas en su fichero, aplicando el evaluador oficial al artefacto.
- Docencia y demostración de bucle abierto frente a bucle cerrado: el contraste entre las cintas fijas y la red conectada en cerrado (0,710 s de media en el replicador) es un ejemplo cuantificado de la diferencia entre ambas estrategias en una tarea de carrera corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los tiempos de la prueba Hill Climb medidos en el replicador exacto del evaluador y con el evaluador oficial:

| Metrica | Valor |
|---|---|
| Semilla 1 (tiempo / meta exacta) | 0,710 s / 0,707473 s |
| Semilla 2 (tiempo / meta exacta) | 0,705 s / 0,703951 s |
| Semilla 3 (tiempo / meta exacta) | 0,705 s / 0,704276 s |
| Semilla 4 (tiempo / meta exacta) | 0,705 s / 0,703967 s |
| Semilla 5 (tiempo / meta exacta) | 0,705 s / 0,704307 s |
| Puntuación (media de las cinco, redondeada al paso de 5 ms) | 0,706 s |
| Red entrenada sin búsqueda por semilla | ~0,710 s de media en el replicador exacto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el fichero es un ONNX con 61 entradas, 14 salidas y cinco cintas de 61 pasos, por lo que la carga de memoria debería ser mínima, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible. Al tratarse de un artefacto de simulación, el cuello de botella está en el simulador de la Arena (MuJoCo Warp) más que en la política. El autor menciona una portación propia a GPU; no se especifica modelo de GPU.
- Cabe en GPU de consumo: no hay datos publicados sobre requisitos, pero el tamaño del repositorio es de 0,0 GB y el propio fichero es un ONNX de cintas, consistente con una carga reducida en cualquier GPU de consumo; no se confirma explícitamente.
- Opciones de despliegue: evaluador oficial de la Microduck Arena y replicador en CPU del evaluador (usado por el autor para las mediciones de 0,705-0,710 s). La librería indicada es `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los tiempos publicados (0,703-0,710 s) son tiempos de carrera en simulación, no de inferencia del ONNX.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Habilitad de generalizar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-own-v7 (este) | ONNX con cinco cintas de acciones (bucle abierto) | 61 obs. / 14 acciones | No: ligada a las cinco semillas oficiales | no disponible | Hugging Face, 0 descargas, 0 likes en la consulta |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Red de política de cuatro capas (base del finetune) | no disponible | Política de Sprint con red neuronal; la model card permite seguir entrenando | no disponible | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas de control | no disponible | no disponible | no disponible | Space de Pollen Robotics (no se dispone de listado detallado) |

No se dispone de datos verificables de parámetros, contexto ni rendimiento del modelo base ni de otras entradas de la Arena en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que no es un controlador para un robot real y que no debe ejecutarse sobre hardware.
- Dependencia fuerte de la semilla: la política está ligada a las cinco semillas oficiales; en cualquier otra salida no es una política de marcha y no se garantiza ningún comportamiento.
- Sin red neuronal en el fichero: el ONNX reproduce cintas en bucle abierto y reconocimiento de semilla por ángulos articulares, de modo que no hay adaptación a perturbaciones ni a variaciones de la dinámica del simulador.
- Validez temporal: los tiempos publicados (0,706 s de puntuación) provienen del replicador exacto y del evaluador oficial en el momento de construir el fichero; cambios en el entorno o en el modelo de servos de la Arena pueden invalidarlos.
- Licencia no disponible: no figura licencia en la información consultada, por lo que el uso comercial debe considerarse no autorizado hasta confirmación del autor; además el modelo deriva de una política de terceros (dafrost22) cuyos términos tampoco se detallan.
- Procedencia de datos: el autor afirma que solo se tomó la red de Sprint y no las carreras grabadas en el fichero de dafrost22; no es una garantía verificable a partir de la información disponible.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de los resultados.
- Sin idiomas ni contexto: los campos de idioma y de ventana de contexto no aplican y figuran como no disponibles; no hay sesgos lingüísticos que evaluar, pero tampoco capacidades de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v7
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Revisión concreta del modelo base citada en la model card: `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf`
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio del modelo: no disponible
