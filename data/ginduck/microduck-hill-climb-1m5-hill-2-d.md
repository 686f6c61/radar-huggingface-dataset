# GinDuck/microduck-hill-climb-1m5-hill-2-d

## Resumen

`microduck-hill-climb-1m5-hill-2-d` es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El checkpoint lo publica el usuario GinDuck dentro del ecosistema de retos de la comunidad microduck-challenges y está pensado para ejecutarse directamente sobre el robot físico a 50 Hz. No es un modelo de lenguaje ni un modelo generativo: es una política de locomoción que produce 14 acciones motoras a partir de 61 observaciones.

La tarea objetivo es una subida de rampa ("hill climb") de 1,5 metros, en la que la política prioriza velocidad bruta manteniendo la trayectoria. Según la model card, completa cada intento en aproximadamente 1,4 segundos. El artefacto distribuido es un fichero ONNX con el normalizador de observaciones embebido, acompañado de un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck.

El modelo es relevante como ejemplo de política de RL lista para despliegue en robótica de bajo coste: entrenada en simulación con mjlab, exportada a ONNX y cargada en un slot de política del daemon `robotctl`. El repo es de tamaño prácticamente nulo (0,0 GB), lo que confirma que se trata de un artefacto de pesos ligeros, no de un modelo neuronal de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL exportada a ONNX; red neuronal de política para control de locomoción) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de 61 dimensiones por paso de control) |
| Tipos de cuantizacion | no disponible (artefacto ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación mediante mjlab (framework de RL basado en MuJoCo), dentro del repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. La tarea registrada es `Mjlab-HillClimb1m5-MicroDuck` y el entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 3000 iteraciones y semilla 1, con registro en TensorBoard bajo el nombre de ejecución `hill-2`. El checkpoint publicado corresponde a la iteración 2250. La base es `mjlab-microduck 0.1.0` en el commit `1efd853be`.

El entorno de control opera a 50 Hz con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones. La política es de tipo "perpetual": una marcha que se repite indefinidamente hasta que se le indica lo contrario, cargada en un slot de política del daemon. El normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que el robot alimenta observaciones en crudo. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción cuadrúpeda: genera 14 acciones motoras a 50 Hz para el robot microduck a partir de 61 observaciones.
- Subida de rampa: política especializada en ascender una rampa de 1,5 metros priorizando velocidad y mantenimiento de la línea.
- Ejecución perpetua: marcha continua que se repite hasta que se detiene o se sustituye la política en el slot.
- Despliegue directo en hardware: artefacto ONNX con normalización integrada, listo para cargarse con `robotctl policy load`.
- Sin tool calling, sin capacidades de agente, sin multilingüismo ni visión: no es un modelo de lenguaje ni multimodal.
- Sin modo de razonamiento ni etiquetas think: es una política de control puramente reactiva.

## Casos de uso

- Demostración de locomoción en robot de bajo coste: cargar la política en un microduck físico para mostrar una subida de rampa rápida en talleres, ferias o clases, aprovechando que el artefacto es ligero y se despliega con un único comando.
- Benchmark de referencia en la Microduck Arena: usar el checkpoint como línea base de velocidad (≈1,4 s por intento) frente a otras políticas de la comunidad en la clasificación de la arena.
- Reproducción de experimentos de RL: servir como punto de partida documentado (tarea, commit, semilla, hiperparámetros) para que otros investigadores reproduzcan o comparen recetas de entrenamiento con mjlab.
- Evaluación de robustez en simulación: ejecutar la política en el simulador con variaciones de fricción, masa o pendiente para medir su margen antes de llevarla al robot real.
- Integración en pipelines de robótica: cargar el `policy.onnx` en el daemon `robotctl` dentro de un flujo de despliegue automatizado, usando el `manifest.json` para validar el esquema antes de la ejecución.
- Docencia de control y RL: ilustrar el ciclo completo simulación → exportación ONNX → despliegue en hardware con un ejemplo real y de código abierto.
- Comparación de estrategias de marcha: contrastar esta política centrada en velocidad bruta con otras que prioricen estabilidad o eficiencia energética en la misma tarea de subida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta una métrica de rendimiento en la tarea: aproximadamente 1,4 segundos por intento de subida de rampa de 1,5 metros, sin tabla comparativa con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un ONNX de política ligera y el repo ocupa 0,0 GB, por lo que se espera que quepa en cualquier dispositivo capaz de ejecutar ONNX Runtime.
- GPU recomendadas: no disponibles. Para el robot físico la inferencia ocurre en la propia computadora del microduck; para simulación, mjlab con 4096 entornos paralelos requiere una GPU de gama alta (el autor no especifica modelo).
- ¿Cabe en GPU de consumo? Muy probablemente sí para inferencia de la política, dado el tamaño del artefacto, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: daemon `robotctl` (comando `sudo robotctl policy load <slot> GinDuck/microduck-hill-climb-1m5-hill-2-d`), ONNX Runtime para el fichero `policy.onnx`, y mjlab/MuJoCo para simulación.
- Latencia y throughput: control a 50 Hz (20 ms por paso de control); tiempo de tarea ≈1,4 s por subida. No se publican métricas de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni sus especificaciones, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada únicamente para la tarea `Mjlab-HillClimb1m5-MicroDuck`; no se garantiza su comportamiento en terrenos, pendientes o condiciones distintas.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial o de redistribución; hay que contactar con el autor antes de cualquier uso en producción.
- No reproducible bit a bit: el propio autor advierte que el entrenamiento en GPU no es determinista entre máquinas; los pesos publicados no se pueden regenerar exactamente.
- Dependencia del entorno de simulación: el rendimiento declarado (≈1,4 s) procede de simulación; la transferencia al robot real puede degradarse por diferencias de fricción, masa o calibración.
- Sin datos de sesgos, alucinación o idioma: no aplica al no ser un modelo de lenguaje, pero tampoco hay evaluación de robustez publicada.
- Repo prácticamente vacío en tamaño y sin documentación adicional más allá de la model card; escasa trazabilidad fuera del commit y la semilla indicados.
- Popularidad mínima (16 descargas, 0 likes): sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-d
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
