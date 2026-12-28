# alinalabaz/microduck-hill-own-v4

## Resumen
`alinalabaz/microduck-hill-own-v4` es una política de control para robótica simulada, publicada en Hugging Face como entrada para la prueba de 1,5 m de escalada de la Microduck Arena. El autor, `alinalabaz`, parte de la red de la política de Sprint de `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` (commit `b6f930cf`) y la reentrena mediante PPO para la tarea de Hill Climb, sin usar los registros de carrera del modelo base.

El resultado no es una red neuronal a la hora de ejecutar: el archivo ONNX contiene cinco secuencias de acciones open-loop, una por cada semilla oficial, que la política selecciona identificando la semilla a partir de los ángulos articulares de la pose inicial. Dispone de 61 observaciones de entrada y 14 acciones de salida, con una puntuación declarada de 0,717 s (media de los cinco tiempos redondeados al paso de 5 ms).

Es relevante como ejemplo de flujo de trabajo de entrenamiento en simulación con búsqueda por semilla y destilación a una política tabular: el archivo es de tamaño muy reducido (0,0 GB declarados) y está orientado exclusivamente a la evaluación en el simulador, no al control de un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como red neuronal en ejecución; archivo ONNX de 61 observaciones de entrada y 14 acciones de salida que almacena cinco cintas de acciones open-loop |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; la política reacciona a observaciones del paso anterior y a la semilla inferida de la pose inicial |
| Tipos de cuantizacion | No disponible (formato ONNX) |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrenó con PPO partiendo de la red de la entrada de Sprint de `dafrost22`, de la que se tomó el normalizador, las cuatro capas y el reloj, sin leer sus carreras grabadas ni usar sus entradas de Hill Climb o Roller. El entrenamiento se realizó sobre los cinco arranques oficiales con sus retardos de servo oficiales, durante aproximadamente 17.750 iteraciones de 4.096 patos simulados, en un port GPU propio del bucle de carrera de la Arena (modelo compilado y modelo de servo sobre MuJoCo Warp). La recompensa es distancia recorrida por la rampa menos tiempo, con ruido de exploración reducido de forma escalonada, elevado dos veces cuando el progreso se estancaba y reducido de nuevo. La política observa además su progreso, altura, velocidad, número de paso y cuál de los cinco arranques está activo.

Tras el entrenamiento se ejecutó una búsqueda por semilla con una estrategia evolutiva que aprendía una corrección suave añadida a las acciones, sobre una réplica exacta en CPU del evaluador de la Arena, conservando el mejor recorrido por semilla. Cada recorrido se reprodujo, se recortó en la línea de meta y se almacenó como cinta de acciones. El simulador GPU se usó solo como herramienta de entrenamiento; los tiempos se midieron en la réplica exacta y con el evaluador oficial al construir el archivo.

## Capacidades

- Control de locomoción simulada para la prueba de Hill Climb de 1,5 m de la Microduck Arena.
- Reconocimiento de la semilla oficial a partir de los ángulos articulares de la pose inicial y reproducción de la cinta correspondiente.
- Ejecución open-loop de cinco cintas de acciones de 61 pasos de control cada una (25 de ellos antes de que arranque el reloj).
- Inferencia a partir de un único archivo ONNX con 61 observaciones y 14 acciones.
- Resultados por semilla: 0,720 s / 0,717771 s (semilla 1), 0,715 s / 0,712667 s (semilla 2), 0,720 s / 0,715719 s (semilla 3), 0,715 s / 0,711741 s (semilla 4), 0,715 s / 0,714334 s (semilla 5).
- Entrada lista para la Microduck Arena (etiquetas `microduck-policy` y `microduck-arena`).
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación en la Microduck Arena: cargar el archivo ONNX como entrada de la prueba de Hill Climb de 1,5 m para obtener la puntuación oficial de 0,717 s en los cinco arranques canónicos.
- Comparación de estrategias de control en simulación: usar la política como referencia de tiempo en la réplica exacta del evaluador de la Arena frente a políticas entrenadas con otros métodos.
- Destilación de políticas neuronales a tablas de acciones: emplear el archivo como ejemplo de empaquetado de cintas open-loop en ONNX con selección por pose inicial.
- Reproducción de experimentos de entrenamiento: partir de la receta descrita (PPO sobre MuJoCo Warp, ~17.750 iteraciones de 4.096 agentes) para replicar el flujo con otros arranques o servos.
- Pruebas de integración del pipeline `microduck`: validar la carga de un ONNX de 61 entradas y 14 salidas en el entorno de la librería `microduck`.
- Investigación sobre búsqueda por semilla: analizar el efecto de una corrección evolutiva suave sobre una política entrenada, comparando 0,716 s de media de la red sola frente a 0,717 s de la puntuación declarada con búsqueda.

## Benchmarks y rendimiento

| Semilla | Tiempo redondeado (s) | Final exacto (s) | Longitud de cinta (pasos de control) |
|---|---:|---:|---:|
| 1 | 0,720 | 0,717771 | 61 |
| 2 | 0,715 | 0,712667 | 61 |
| 3 | 0,720 | 0,715719 | 61 |
| 4 | 0,715 | 0,711741 | 61 |
| 5 | 0,715 | 0,714334 | 61 |

Puntuación declarada: 0,717 s (media de los cinco tiempos, cada uno redondeado al alza al paso de 5 ms). La red entrenada sin búsqueda por semilla promedia aproximadamente 0,716 s en la réplica exacta. No hay más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia: al no contener red neuronal, el archivo ONNX es de tamaño despreciable (0,0 GB declarados en el repositorio) y se ejecuta en CPU; no requiere VRAM dedicada.
- GPU recomendadas: ninguna; la ejecución del archivo es viable en CPU. El entrenamiento descrito requirió un port GPU no especificado de MuJoCo Warp con 4.096 patos simulados en paralelo.
- GPU de consumo: cabe en cualquier equipo, incluido CPU sin GPU.
- Opciones de despliegue: la librería `microduck` y el evaluador oficial de la Microduck Arena; el formato es ONNX. No hay información sobre vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explícita; la evaluación se realizada con el evaluador oficial y una réplica exacta en CPU, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observaciones | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-hill-own-v4` | Política para Hill Climb 1,5 m (ONNX, cintas open-loop) | 61 observaciones, 14 acciones | 0,717 s (5 semillas) | No disponible | Hugging Face, 0 descargas, 0 likes |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política para Sprint (modelo base) | No disponible | No disponible en esta ficha | No disponible (la tarjeta permite seguir entrenando desde la política) | Hugging Face |
| Entradas de Hill Climb y Roller de `dafrost22` | Políticas de otras pruebas | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Está ligada a las cinco semillas oficiales: en cualquier otro arranque no funciona como política de marcha.
- Solo simulación: nunca se ha ejecutado en un robot y no debe usarse para controlar uno real.
- Sin red neuronal en el archivo: las cintas son open-loop y dependen de la detección de semilla por los ángulos articulares de la pose inicial.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas y sesgos: no aplican ni están disponibles; el modelo no procesa texto.
- Dependencia de la réplica del evaluador y del modelo de servo de la Arena: los tiempos dependen de que el entorno reproduzca el bucle de carrera oficial.
- Repositorio sin descargas ni likes y tamaño de 0,0 GB declarados: sin evidencia externa de validación más allá de la tarjeta del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v4
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy (commit `b6f930cf`)
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
