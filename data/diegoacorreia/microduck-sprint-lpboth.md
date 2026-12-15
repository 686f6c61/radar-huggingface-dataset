# DiegoACorreia/microduck-sprint-lpboth

## Resumen

`DiegoACorreia/microduck-sprint-lpboth` es una política de control locomotora entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. Se trata de un modelo de robótica, no de un modelo de lenguaje: recibe observaciones de 61 dimensiones del estado del robot y emite 14 acciones a 50 Hz, con el objetivo de mantener una marcha perpetua (el robot camina de forma continua hasta que se le indica lo contrario).

El modelo se ha entrenado con el framework `mjlab` (versión 0.1.0) sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges`, con 4096 entornos paralelos, 2000 iteraciones y semilla 1, alcanzando el checkpoint 1999. Se distribuye en formato ONNX con el normalizador de observaciones ya integrado en el grafo, de modo que el consumidor puede alimentar observaciones crudas directamente.

Su relevancia es acotada: es una política concreta de un robot concreto, publicada por un usuario individual sin métricas de rendimiento publicadas ni licencia declarada. Resulta útil para quien necesite una marcha base para microduck y quiera reproducir el entrenamiento o cargarla en una ranura de política del daemon `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Otros datos de la model card: tarea `Mjlab-Sprint2m-MicroDuck`, rama `lp-both`, commit `789ffc516`, checkpoint `1999`, semilla `1`, base `mjlab-microduck 0.1.0 @ 1efd853be`, inicio de entrenamiento `2026-12-15T05:28:47Z`. Tamaño del repositorio: 0.0 GB.

## Arquitectura y entrenamiento

La model card no describe la topología de la red (capas, activaciones, tamaño de las capas ocultas). Lo que sí se documenta es la interfaz: 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que la entrada esperada son observaciones crudas en lugar de normalizadas.

El entrenamiento se realizó con `mjlab` sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos paralelos, un máximo de 2000 iteraciones y semilla 1, registrando en TensorBoard con el nombre de ejecución `lpboth`. El autor advierte explícitamente de que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. El repositorio incluye el comando exacto de reproducción (`uv run train ... --env.scene.num-envs 4096 --agent.max-iterations 2000 --agent.seed 1`).

## Capacidades

- Generación de marcha perpetua para el robot microduck: la política mantiene la locomoción de forma continua hasta que se le indica lo contrario.
- Control a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Integración directa con el daemon de microduck mediante `robotctl policy load <slot> DiegoACorreia/microduck-sprint-lpboth`.
- Normalización de observaciones incluida en el propio modelo ONNX, lo que simplifica la integración en el robot.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es exclusivamente una política de control motor.

## Casos de uso

- Locomoción base en microduck: cargar la política en una ranura con `robotctl policy load` para que el robot camine de forma continua en pruebas de laboratorio o demostraciones.
- Punto de partida para ajuste fino o comparación: al ser una política "perpetua" de referencia, sirve como línea base frente a otras políticas de la tarea `Mjlab-Sprint2m-MicroDuck`.
- Investigación en aprendizaje por refuerzo sim-a-real: el modelo permite estudiar la transferencia de políticas entrenadas en `mjlab` al robot físico microduck.
- Reproducción de experimentos: el comando documentado con `uv.lock`, commit y semilla fija permite replicar el pipeline de entrenamiento en otra máquina y comparar políticas resultantes.
- Evaluación de ruido y robustez de la marcha: al integrar el normalizador en el ONNX, se puede alimentar observaciones crudas del robot y medir cómo responde la política ante perturbaciones.
- Integración en el ecosistema `robotctl`: cualquier flujo que ya use el esquema 2 de manifiestos de políticas puede incorporar este modelo sin cambios en el cargador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y la red es una política de control pequeña, pero no se publica el número de parámetros ni el tamaño del ONNX.
- GPU recomendadas: no disponible para inferencia; para reentrenar, el comando documentado usa 4096 entornos paralelos en GPU, sin especificar el modelo de GPU empleado.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del artefacto, pero no hay datos confirmados.
- Opciones de despliegue: el daemon de microduck con `robotctl` (carga en ranura de política) y ejecución del ONNX mediante runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz (20 ms por paso) según la especificación de la tarea.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para microduck ni de métricas comparables, por lo que la comparativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-lpboth | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas de la misma tarea | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni de redistribución, lo que supone un riesgo legal para cualquier despliegue en producto.
- Sin métricas publicadas: no hay evidencia documentada de robustez, tasa de caídas ni comportamiento ante terrenos o perturbaciones distintas de las del entrenamiento.
- Entrenamiento no reproducible bit a bit: el autor indica que repetir el entrenamiento produce una política comparable, no idéntica.
- Acoplamiento fuerte al hardware: la política está diseñada para el microduck concreto (61 observaciones, 14 acciones, 50 Hz) y no es transferible a otro robot sin reentrenamiento.
- Arquitectura interna no documentada: no se conocen el número de parámetros ni la topología, lo que dificulta estimar requisitos de cómputo y analizar el modelo.
- Sin información de sesgos ni de seguridad: no se documentan límites de par, comportamientos ante fallos ni protocolos de parada segura más allá de la carga en ranura del daemon.
- Repositorio sin descargas ni interacciones: no hay señales de uso comunitario ni validación externa.
- Idiomas: no aplica, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DiegoACorreia/microduck-sprint-lpboth
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon
