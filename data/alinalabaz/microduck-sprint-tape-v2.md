# alinalabaz/microduck-sprint-tape-v2

## Resumen

Microduck-sprint-tape-v2 es un artefacto de política para robótica publicado por el usuario alinalabaz en Hugging Face, orientado exclusivamente a la simulación Microduck Arena en la modalidad de sprint de 2 metros. No es un modelo de lenguaje ni una red neuronal entrenada: es un único fichero ONNX que contiene cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial del entorno, y que el propio autor describe como una reproducción de trayectorias publicadas por otros participantes del Arena.

El modelo reconoce la semilla a partir de los ángulos articulares de la pose inicial (61 observaciones de entrada) y reproduce la cinta correspondiente (14 acciones de salida), encadenando cada paso con la acción emitida en el paso anterior. La tabla de la model card atribuye explícitamente el origen de cada cinta: cuatro proceden de HlibPlakhtii/microduck-sprint-quicksilver-v5 y una de rumezhak/microduck-sprint-composite-v1, con una búsqueda local estocástica aplicada solo a la semilla 2.

Es relevante únicamente como referencia metodológica dentro del ecosistema Microduck Arena: demuestra que un artefacto sin red neuronal, basado en replay de trayectorias ajenas, puede igualar el rendimiento de las políticas originales (0,817 s de media frente a 0,816 s de quicksilver-sprint-v5). No es un controlador para un robot real y el propio autor advierte que no supera al mejor entry público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sin red neuronal; replay de cintas de acciones en bucle abierto con selección por pose inicial |
| Parametros totales | no disponible (no aplica; no hay pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 valores por paso |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Tipos de cuantizacion | no disponible (formato ONNX, sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (fichero único) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0,0 GB |
| Modelos base | HlibPlakhtii/microduck-sprint-quicksilver-v5, rumezhak/microduck-sprint-composite-v1 (relación: merge) |
| Entorno de evaluación | MuJoCo 3.10.0, x86-64 Linux, runner versión 5 |

## Arquitectura y entrenamiento

No existe entrenamiento en el sentido habitual. El artefacto es un fichero ONNX que implementa una lógica determinista de selección y reproducción: identifica la semilla oficial a partir de los ángulos articulares de la pose de arranque y, a continuación, emite la secuencia de acciones pregrabada para esa semilla, indexada por la acción del paso anterior. Las cintas se obtuvieron grabando las trayectorias publicadas por las políticas base.

La única modificación propia es una búsqueda local estocástica sobre la cinta de la semilla 2, ejecutada sobre una réplica exacta x86-64 del evaluador del Arena (runner versión 5). Según el autor, el desplazamiento en el tiempo de cruce fue inferior a un milisegundo y no alteró el tick de 5 ms con el que el Arena mide, por lo que la autoría de esa semilla se mantiene atribuida a la fuente original.

## Capacidades

- Reproducción de trayectorias de sprint de 2 m en el entorno Microduck Arena, en bucle abierto.
- Reconocimiento de semilla a partir de la pose inicial (61 observaciones).
- Emisión de acciones de 14 dimensiones encadenadas al paso anterior.
- Cobertura de las cinco semillas oficiales del Arena.
- Ejecución en CPU x86-64 mediante ONNX, sin dependencia de GPU.
- No incluye percepción reactiva, control en lazo cerrado ni adaptación a perturbaciones.
- No soporta tool calling, agentes, lenguaje natural ni visión.
- No es un controlador válido para robot físico.

## Casos de uso

- Referencia de línea base en el Microduck Arena: sirve para comparar el rendimiento de políticas reactivas reales frente a un replay puro en las cinco semillas oficiales.
- Reproducción de resultados: permite replicar los tiempos publicados por quicksilver-sprint-v5 y composite-v1 en un entorno MuJoCo 3.10.0 con el runner versión 5 sin necesidad de reentrenar.
- Estudio de robustez del evaluador: al ser un artefacto determinista, resulta útil para verificar que el evaluador del Arena produce resultados reproducibles entre máquinas x86-64.
- Docencia sobre evaluación en robótica simulada: ilustra la diferencia entre bucle abierto y bucle cerrado y el riesgo de sobreajuste a semillas fijas.
- Pruebas de integración de la librería microduck: valida el pipeline de carga ONNX y el contrato de 61 entradas y 14 salidas.
- Análisis de atribución de autoría: la tabla de la model card documenta qué cinta procede de qué política, útil para auditorías de remixes en el Arena.
- No es adecuado para control de robots reales, tareas fuera del sprint de 2 m ni entornos con semillas distintas de las cinco oficiales.

## Benchmarks y rendimiento

Evaluación oficial (`arena.evaluate`), x86-64 Linux, MuJoCo 3.10.0:

| Metrica | sprint-tape-v2 | quicksilver-sprint-v5 |
|---|---:|---:|
| Tiempo medio de cruce | 0,817 s | 0,816 s |
| Semillas completadas | 5/5 | no disponible |

Desglose por semilla del artefacto:

| Semilla | Tiempo (s) | Origen de la cinta |
|---|---:|---|
| 1 | 0,810 | quicksilver-v5 |
| 2 | 0,815 | quicksilver-v5 + búsqueda local |
| 3 | 0,825 | quicksilver-v5 |
| 4 | 0,820 | composite-v1 |
| 5 | 0,815 | quicksilver-v5 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU mediante ONNX.
- GPU recomendadas: ninguna; no requiere aceleración gráfica.
- Cabe en cualquier CPU consumer x86-64 moderna; el cuello de botella es la simulación MuJoCo, no el modelo.
- Despliegue: librería microduck con runtime ONNX; compatible con el evaluador `arena.evaluate` (runner versión 5).
- Latencia: la evaluación se realiza a tick de 5 ms; el autor indica que la búsqueda local no alteró ese tick.
- Throughput: no disponible.
- Almacenamiento: repo de 0,0 GB, fichero ONNX de tamaño mínimo.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Tiempo medio (s) | Semillas | Licencia |
|---|---|---|---:|---:|---|
| alinalabaz/microduck-sprint-tape-v2 | Replay de cintas (ONNX) | 61 / 14 | 0,817 | 5/5 | no disponible |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política base | no disponible | 0,816 | no disponible | no disponible |
| rumezhak/microduck-sprint-composite-v1 | Política base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para robot real.
- Bucle abierto: no reacciona a perturbaciones, cambios de fricción ni variaciones del entorno; si la semilla o la pose inicial no coinciden con las cinco oficiales, el replay falla.
- No es más rápido que el mejor entry público: 0,817 s frente a 0,816 s de quicksilver-sprint-v5.
- Dependencia de trayectorias ajenas: cuatro de las cinco cintas proceden de quicksilver-v5 y una de composite-v1; el mérito del rendimiento corresponde a sus autores.
- Sobreajuste a semillas: el reconocimiento se basa en ángulos articulares de la pose inicial, por lo que cualquier variación en la inicialización rompe la selección de cinta.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin sesgos lingüísticos ni de alucinación aplicables al no ser un modelo de lenguaje, pero sí riesgo de generalización nula fuera del Arena.
- Reproducibilidad ligada a la versión del evaluador (runner 5) y a MuJoCo 3.10.0 en x86-64.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sprint-tape-v2
- Modelo base 1: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Modelo base 2: https://huggingface.co/rumezhak/microduck-sprint-composite-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
