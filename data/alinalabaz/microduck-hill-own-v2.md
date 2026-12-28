# alinalabaz/microduck-hill-own-v2

## Resumen

microduck-hill-own-v2 es una política de robótica en simulación publicada por el usuario alinalabaz en Hugging Face, pensada como entrada para la prueba de Hill Climb de 1,5 m de la Microduck Arena (un espacio de competición de Pollen Robotics). El modelo parte del network de la entrada Sprint de dafrost22 (`dafrost22/microduck-rosscomp-sprint-get-your-own-policy`) y lo reentrena con PPO para subir una rampa, con búsqueda por semilla y grabación de las trayectorias resultantes.

El artefacto final es un único fichero ONNX de 61 observaciones de entrada y 14 acciones de salida que no contiene ninguna red neuronal: almacena cinco cintas de acciones en lazo abierto, una por cada semilla oficial, y reconoce la semilla a partir de los ángulos articulares de la pose inicial para reproducir la cinta correspondiente. El tiempo medio declarado es de 0,721 s (0,725 s en la semilla 1 y 0,720 s en las semillas 2 a 5).

Su relevancia es acotada y experimental: documenta un flujo completo de entrenamiento (simulador GPU propio con MuJoCo Warp, PPO, búsqueda con estrategia evolutiva sobre un replicador CPU del evaluador) y sirve como referencia metodológica para competiciones de control en simulación, no como controlador de un robot real. El repositorio tiene 0 descargas, 0 likes y un tamaño de 0,0 GB en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal en el artefacto final: fichero ONNX con cinco cintas de acciones en lazo abierto (61 observaciones de entrada, 14 acciones de salida). El entrenamiento se realizó sobre una política neuronal de cuatro capas más normalizador y reloj, heredada de la entrada Sprint de dafrost22 |
| Parametros totales | No disponible (el fichero publicado no contiene parámetros de red; el tamaño del repositorio es de 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible. La política opera paso a paso con 61 observaciones; las cintas tienen entre 61 y 62 pasos de control (25 de ellos antes de que arranque el reloj) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El entrenamiento partió del network de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf`, del que solo se tomó la red (normalizador, cuatro capas y reloj), sin leer las carreras grabadas del fichero ni usar nada de las entradas Hill Climb o Roller del mismo autor. Con ese punto de partida se entrenó con PPO para la prueba de Hill Climb sobre las cinco salidas oficiales y sus retardos de servo oficiales, durante aproximadamente 4.400 iteraciones de 4.096 patos simulados. El simulador es un port a GPU propio del bucle de carrera de la Arena, con el modelo compilado de la Arena y el modelo de servo sobre MuJoCo Warp. La recompensa es distancia ascendida en la rampa menos tiempo, con ruido de exploración reducido por etapas; la política recibe además su progreso, altura, velocidad, contador de pasos e identificador de la salida entre las cinco.

Tras el entrenamiento se ejecutó una búsqueda por semilla sobre una réplica CPU exacta del evaluador de la Arena: la política entrenada corría en lazo cerrado en cada semilla oficial mientras una estrategia evolutiva aprendía una corrección pequeña y suave que se sumaba a sus acciones, conservando la ejecución más rápida por semilla. Cada ejecución conservada se reprodujo, se recortó en la meta y se almacenó como cinta de acciones. El fichero final reconoce la semilla a partir de los ángulos articulares de la pose inicial y reproduce su cinta indexada por la acción emitida en el paso anterior. La red entrenada sin la búsqueda por semilla promedia unos 0,726 s en la réplica exacta, frente a los 0,721 s del artefacto publicado.

## Capacidades

- Generación de cintas de acciones para control de articulaciones en la prueba de Hill Climb de 1,5 m de la Microduck Arena, con 14 acciones de salida.
- Identificación de la semilla de salida a partir de los 61 valores de observación (ángulos articulares de la pose inicial).
- Reproducción en lazo abierto de trayectorias optimizadas por semilla, con seguimiento de la acción previa como índice de la cinta.
- Tiempos de finalización declarados: 0,725 s exactos (0,722986 s) en la semilla 1 y 0,720 s exactos (0,718147 s, 0,719619 s, 0,717160 s y 0,718541 s) en las semillas 2 a 5.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo, visión ni audio.
- Ejecución ligera: al no contener red neuronal, la inferencia es una consulta indexada sobre la cinta.

## Casos de uso

- Validación de entradas en la Microduck Arena: el fichero se sube como participación para la prueba Hill Climb y el evaluador oficial mide los tiempos de las cinco semillas, con un resultado esperado de 0,721 s de media.
- Referencia metodológica de entrenamiento: el flujo descrito (PPO sobre MuJoCo Warp, búsqueda con estrategia evolutiva sobre réplica CPU del evaluador, grabación de cintas) se puede replicar para otras pistas y otros retardos de servo.
- Estudio de destilación a cinta: sirve para analizar cuánto se pierde y qué se gana al sustituir una red de cuatro capas por una tabla de acciones indexada, comparando los ~0,726 s de la red frente a los 0,721 s de la cinta.
- Diseño de réplicas exactas de evaluadores: el pipeline exige una réplica CPU que reproduzca el evaluador oficial al milisegundo, útil como plantilla para montar evaluadores deterministas en competiciones de simulación.
- Análisis de robustez a la pose inicial: al depender el reconocimiento de semilla de los ángulos articulares, el artefacto permite estudiar umbrales de tolerancia en la detección de la pose de salida.
- Control de referencia en simulador para calibración de recompensas: los tiempos por semilla (0,720-0,725 s) se pueden usar como cota de comparación al ajustar funciones de recompensa de distancia menos tiempo.
- Pruebas de integración de un pipeline de inferencia ONNX en un bucle de control de 25 ms de paso previo al arranque del reloj y 61-62 pasos de control.

## Benchmarks y rendimiento

| Semilla | Tiempo declarado (s) | Finalización exacta (s) | Longitud de la cinta (pasos de control; 25 antes de que arranque el reloj) |
|---|---:|---:|---:|
| 1 | 0,725 | 0,722986 | 62 |
| 2 | 0,720 | 0,718147 | 61 |
| 3 | 0,720 | 0,719619 | 61 |
| 4 | 0,720 | 0,717160 | 61 |
| 5 | 0,720 | 0,718541 | 61 |

Score final: 0,721 s, media de los cinco tiempos con cada uno redondeado al alza al paso de 5 ms. Como referencia interna, la red entrenada sin búsqueda por semilla promedia unos 0,726 s en la réplica exacta. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el fichero ONNX no contiene red neuronal, por lo que la ejecución es una consulta sobre tablas de acciones.
- GPU recomendadas: no disponibles. La carga es despreciable en cualquier GPU; se puede ejecutar en CPU.
- Cabe en cualquier GPU de consumo y en CPU, dado el tamaño y la ausencia de capas neuronales en el artefacto.
- Opciones de despliegue: ejecución del ONNX con el runtime ONNX estándar dentro del entorno de la Microduck Arena (librería `microduck`). No se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El bucle de control utiliza pasos de 25 ms antes de que arranque el reloj y cintas de 61-62 pasos.
- El entrenamiento, en cambio, requirió un port a GPU del bucle de carrera sobre MuJoCo Warp: unas 4.400 iteraciones de 4.096 patos simulados. No se especifica el hardware exacto empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-own-v2 (alinalabaz) | Artefacto de cintas en ONNX; red subyacente de cuatro capas heredada (tamaño no disponible) | Observaciones de 61 valores; 61-62 pasos de control | 0,721 s de media en las cinco semillas oficiales del Hill Climb | No disponible | Disponible en Hugging Face (0 descargas, 0 likes) |
| dafrost22/microduck-rosscomp-sprint-get-your-own-policy | Red de cuatro capas con normalizador y reloj (tamaño no disponible) | No disponible | Entrada Sprint; su model card permite seguir entrenando desde la política | No disponible en la información proporcionada | Disponible en Hugging Face |
| Otras entradas de la Microduck Arena (Hill Climb, Roller) | No disponible | No disponible | No disponible | No disponible | Parcialmente; solo se cita que la entrada tiene participaciones de Hill Climb y Roller de dafrost22 sin usar |

La comparación de rendimiento solo es homogénea dentro del evaluador oficial de la Microduck Arena, y no se dispone de tiempos publicados de otros competidores en la información disponible.

## Limitaciones y advertencias

- Está atado a las cinco semillas oficiales: en cualquier otra salida no es una política de locomoción. Fuera de esas poses iniciales no produce un comportamiento de caminar válido.
- Solo simulación: nunca se ha ejecutado en un robot real y el autor advierte explícitamente de que no debe usarse como controlador de un robot físico.
- No contiene red neuronal: el ONNX almacena cinco cintas de acciones en lazo abierto, por lo que no hay generalización ni adaptación a perturbaciones que alteren la trayectoria respecto a la grabada.
- El reconocimiento de semilla depende de la comparación de los ángulos articulares de la pose inicial, lo que lo hace sensible a diferencias numéricas en esa observación.
- Sin la búsqueda por semilla, la red entrenada se queda en unos 0,726 s, es decir, el rendimiento del artefacto depende por completo del posprocesado de búsqueda y grabación.
- Licencia no disponible: la ausencia de licencia explícita impide asumir condiciones de uso comercial o de redistribución. Además, el autor declara que la red base proviene de otra participación con permiso del autor original para seguir entrenando.
- Sesgos conocidos y riesgo de alucinación: no disponibles en el contexto de un modelo de control, pero la derivación de la política original y las condiciones de simulación pueden inducir comportamientos específicos de la pista.
- Repositorio sin tracción (0 descargas, 0 likes) y creado el mismo día de la consulta: no hay evidencia externa de reproducción independiente de los tiempos declarados.
- Las métricas declaradas se midieron en un port a GPU propio y en una réplica CPU del evaluador de la Arena, no en grabaciones de carreras de terceros; las cintas contienen únicamente ejecuciones del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v2
- Modelo base (entrada Sprint de dafrost22): https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
