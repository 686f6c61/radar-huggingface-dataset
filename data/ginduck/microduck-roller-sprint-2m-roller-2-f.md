# GinDuck/microduck-roller-sprint-2m-roller-2-f

## Resumen

`microduck-roller-sprint-2m-roller-2-f` es un checkpoint de politica de control entrenada por refuerzo para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo generativo multimodal: es una politica de locomocion que produce acciones motoras a partir de observaciones del estado del robot. El autor del checkpoint es el usuario GinDuck, que lo publica como parte de su segunda tanda de experimentos ("roller run") dentro de los retos comunitarios de microduck.

La politica esta especializada en una marcha de sprint sobre ruedas ("rollers"): a diferencia de checkpoints anteriores que priorizaban el patinaje, este abandona esa estrategia y corre a maxima velocidad, completando cada recorrido en aproximadamente 1,5 segundos. Segun la model card, se trata de una politica "perpetua": se ejecuta de forma continua hasta que se le indica lo contrario, y se carga en una ranura de politica del demonio del robot mediante el comando `robotctl policy load`.

El modelo se distribuye como un artefacto ONNX con normalizador de observaciones embebido, lo que permite alimentarlo directamente con observaciones crudas sin preprocesado adicional. Su relevancia es acotada pero concreta: sirve como referencia reproducible de entrenamiento RL en simulacion (mjlab) para un robot de investigacion de bajo coste, e ilustra el flujo completo de entrenamiento, exportacion y despliegue en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada por refuerzo (reinforcement learning) para robot cuadrupedo; red neuronal exportada a ONNX, con normalizador de observaciones embebido |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observacion de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de politicas de microduck) |

Otros parametros operativos documentados:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Entorno de entrenamiento | mjlab-microduck 0.1.0 @ 1efd853be |
| Tarea | `Mjlab-RollerSprint2m-MicroDuck` |
| Checkpoint | 5250 |
| Semilla | 1 |
| Entornos paralelos de entrenamiento | 2048 |
| Iteraciones maximas | 6000 |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La politica se entrena con aprendizaje por refuerzo en simulacion usando mjlab (entorno de entrenamiento fisico basado en MuJoCo para microduck), dentro del repositorio `microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. La tarea `Mjlab-RollerSprint2m-MicroDuck` define un objetivo de sprint sobre ruedas: el agente recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. El entrenamiento se ejecuta con 2048 entornos paralelos durante un maximo de 6000 iteraciones con semilla 1, y el checkpoint publicado corresponde a la iteracion 5250.

No se documenta en la informacion disponible la arquitectura interna de la red (numero de capas, unidades, tipo de politica, algoritmo RL concreto como PPO o SAC, ni funcion de recompensa). La model card indica explicitamente que el entrenamiento no es reproducible bit a bit entre maquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una politica comparable, pero no los mismos pesos, lo cual es habitual en RL sobre GPU. La receta de entrenamiento es compartida por el usuario TheSauceman.

La innovacion practica del artefacto es de ingenieria de despliegue: el normalizador de observaciones va embebido en `policy.onnx`, de modo que el consumidor puede pasar observaciones crudas, y el `manifest.json` sigue el esquema 2 del manifiesto de politicas del demonio de microduck, lo que permite cargarlo en una ranura de politica con un unico comando.

## Capacidades

- Locomocion de sprint sobre ruedas: genera una marcha de carrera rapida sobre rollers, completando cada recorrido en aproximadamente 1,5 segundos.
- Politica perpetua: se ejecuta de forma continua hasta que se le ordena detenerse, sin horizonte de episodio fijo.
- Control a 50 Hz con 14 acciones y 61 observaciones, adaptado a la morfologia del microduck.
- Normalizacion de observaciones integrada: acepta observaciones crudas sin preprocesado externo.
- Carga en hardware real mediante `robotctl policy load <slot> ...` en una ranura de politica del demonio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Demostracion de sprint en el robot microduck: cargar el checkpoint en una ranura y ejecutar la politica para mostrar una marcha de carrera rapida sobre ruedas en demostraciones y ferias.
- Referencia de entrenamiento RL reproducible: usar la tarea `Mjlab-RollerSprint2m-MicroDuck`, el commit y la semilla documentados para reproducir un pipeline completo de entrenamiento en mjlab y comparar variantes.
- Base para fine-tuning de marchas: partir de este checkpoint y ajustar recompensas o condiciones iniciales para obtener variantes de velocidad, estabilidad o consumo energetico.
- Benchmark interno de control: comparar la politica con otros checkpoints de la misma tanda (por ejemplo, variantes de patinaje) midiendo tiempo por recorrido y estabilidad.
- Pruebas de integracion del demonio y del manifiesto: validar el flujo `robotctl policy load`, el esquema 2 de `manifest.json` y la carga de ONNX con normalizador embebido en pipelines de CI del robot.
- Evaluacion en la Microduck Arena: inscribir la politica en las competiciones comunitarias y visualizar las repeticiones 3D en QuackPack para comparar tiempos y clasificaciones.
- Docencia e investigacion en robotica de bajo coste: usar un caso completo y documentado de simulacion a hardware real para ensenar RL aplicado a locomotion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es cualitativo y operativo: cada recorrido se completa en aproximadamente 1,5 segundos. No se proporcionan metricas de recompensa, velocidad media, tasa de exito ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la politica es de muy baja dimension (61 observaciones, 14 acciones), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no se especifican. Para entrenamiento, la configuracion documentada usa 2048 entornos paralelos en mjlab, lo que en la practica requiere una GPU de datacenter (A100, H100 o similar); no se detalla el hardware exacto empleado.
- GPU de consumo: la inferencia de la politica ONNX deberia caber en cualquier GPU de consumo e incluso ejecutarse en CPU; no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime para inferencia; el demonio de microduck con `robotctl policy load`; mjlab para entrenamiento y evaluacion en simulacion.
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es 50 Hz, lo que fija un presupuesto de 20 ms por paso de control, pero no se publican mediciones reales de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-roller-sprint-2m-roller-2-f (GinDuck) | Politica RL para microduck, sprint sobre ruedas | 61 / 14 | 50 Hz | no disponible | Hugging Face, ONNX |
| Otros checkpoints de la misma tanda "roller" de GinDuck | Politica RL para microduck, variantes de patinaje | no disponible | no disponible | no disponible | Hugging Face |
| Politicas de referencia de microduck-challenges (Pollen Robotics) | Politicas RL de ejemplo para microduck | segun tarea | segun tarea | segun repositorio | GitHub |

No se dispone de datos numericos comparativos (parametros, contexto, rendimiento) de alternativas en la informacion proporcionada; la comparacion se limita a categoria, formato y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta herramientas ni agentes; cualquier uso fuera del control del microduck es inadecuado.
- Licencia no disponible: no se puede confirmar el permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Especializacion estrecha: la politica esta entrenada para sprint sobre ruedas y puede comportarse mal en otras morfologias, superficies o configuraciones del robot.
- Dependencia del entorno: el rendimiento depende de la simulacion mjlab-microduck 0.1.0 y de la tarea concreta; la transferencia a hardware real puede degradarse por diferencias de friccion, calibracion de sensores o latencia.
- No reproducibilidad bit a bit: el propio autor advierte que reentrenar con la misma semilla produce una politica comparable, no identica.
- Sin datos de robustez: no se publican evaluaciones de estabilidad ante perturbaciones, caidas, terrenos irregulares o fallos de sensores.
- Trazabilidad limitada: checkpoint 5250 de 6000 iteraciones maximas, sin curvas de aprendizaje ni metricas de convergencia publicadas.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-f
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (Microduck Arena, iMundo): https://www.imundo.ch/quackpack/
