# GinDuck/microduck-frere-quacques

## Resumen

`GinDuck/microduck-frere-quacques` es una política de control entrenada por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje ni un sistema multimodal: es un controlador de locomoción y coreografía que produce 14 acciones a 50 Hz a partir de observaciones de 61 dimensiones. El modelo se publica como un artefacto ONNX autocontenido, con el normalizador de observaciones ya incorporado en el grafo, de modo que el robot puede consumir observaciones en bruto sin preprocesado adicional.

La política implementa una coreografía concreta: ocho microducks cantan "Frère Jacques" en canon, cada pareja se incorpora cuando entra su voz (de izquierda a derecha), todos terminan en un acorde conjunto y hacen una reverencia, salvo uno que falla el final, sigue cantando, se da cuenta, grazna y hace la reverencia al final. Es, por tanto, un ejemplo de "talento" o comportamiento aprendido dentro del ecosistema de retos microduck, no un modelo de propósito general.

El interés técnico reside en que demuestra el pipeline completo de entrenamiento por refuerzo con mjlab (entorno de simulación física basado en MuJoCo) y su exportación a un formato desplegable en hardware real. El repositorio es de tamaño prácticamente nulo (0.0 GB), lo que confirma que el peso del artefacto es mínimo: un pequeño MLP de política, no una red de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por refuerzo (red neuronal de política, detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva sin memoria de contexto) |
| Tipos de cuantización | no disponible (exportación en ONNX, sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Frecuencia de control | 50 Hz |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Tipo de política | perpetua (se ejecuta hasta que se le indique lo contrario) |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-GotATalent-MicroDuck`, definido en el repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`). El entrenamiento se realizó sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`, con checkpoint 2750, semilla 1 y 4096 entornos en paralelo durante un máximo de 3000 iteraciones del agente, con registro en TensorBoard bajo el nombre de ejecución `run-1031-1415`. La fecha de inicio del entrenamiento registrada es 2026-10-31T13:18:19Z.

El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política "comparable, no los mismos pesos", porque el aprendizaje por refuerzo sobre GPU no es determinista entre máquinas. El artefacto desplegable es un único `policy.onnx` que integra el normalizador de observaciones, de forma que el robot alimenta observaciones sin normalizar y el grafo se encarga del resto. El `manifest.json` sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Generación de una marcha o "gait" perpetua para el robot microduck: la política se ejecuta de forma continua hasta que se descarga o se reemplaza.
- Control de locomoción a partir de observaciones proprioceptivas de 61 dimensiones, emitiendo 14 acciones de actuación a 50 Hz.
- Ejecución de una coreografía multi-robot coordinada: ocho unidades cantan "Frère Jacques" en canon con entradas escalonadas de izquierda a derecha.
- Comportamiento de sincronización temporal: cada pareja se incorpora en el momento en que entra su voz en el canon.
- Cierre coordinado en un acorde conjunto con reverencia simultánea de todos los robots.
- Comportamiento reactivo de "fallo y recuperación": uno de los robots no termina a tiempo, continúa cantando, detecta el desfase, grazna y hace su reverencia al final.
- Integración con el daemon del robot mediante `robotctl policy load <slot> GinDuck/microduck-frere-quacques`.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento: no es un modelo de lenguaje.

## Casos de uso

- Demostración de coreografía multi-robot en eventos y ferias: ocho microducks ejecutan el canon de "Frère Jacques" con entradas escalonadas y reverencia final, lo que sirve como pieza de exhibición reproducible en el stand de un laboratorio o en una feria de robótica educativa.
- Validación del pipeline de entrenamiento a despliegue: el artefacto permite comprobar de extremo a extremo el flujo mjlab → exportación ONNX → carga en el daemon del robot mediante `robotctl`, útil para equipos que quieran replicar el proceso con sus propias políticas.
- Material docente en cursos de aprendizaje por refuerzo: la política y su comando de reproducción documentado (con semilla, commit y `uv.lock` fijados) permiten a estudiantes reproducir un entrenamiento completo y discutir la no reproducibilidad bit a bit en RL sobre GPU.
- Prueba de integración del normalizador embebido: al incluir el normalizador dentro del grafo ONNX, el modelo sirve para verificar que el pipeline de inferencia del daemon entrega observaciones en bruto correctamente, sin preprocesado en el lado del robot.
- Base para variantes coreográficas: el mismo entorno `Mjlab-GotATalent-MicroDuck` y la misma receta de entrenamiento pueden reutilizarse para entrenar políticas con otras secuencias de movimiento o coordinaciones entre robots, partiendo de esta como referencia.
- Benchmark interno de políticas perpetuas: al ser una política que corre indefinidamente, permite medir estabilidad a largo plazo del controlador en hardware real, un aspecto que las políticas episódicas no ejercitan.
- Escenario de tolerancia a fallos en enjambres: el comportamiento del robot que falla el final y se recupera con un graznido y una reverencia tardía sirve como caso de estudio de recuperación ante desincronización en sistemas multiagente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que indica un artefacto de política de tamaño muy reducido, compatible con ejecución en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó con 4096 entornos en paralelo, lo que requiere una GPU de datacenter (A100, H100 o similar) para reproducir la receta, pero la inferencia del ONNX no necesita GPU.
- ¿Cabe en GPU de consumo? Sí, con total probabilidad, dado el tamaño mínimo del artefacto; también en CPU.
- Opciones de despliegue: el daemon del robot microduck mediante `robotctl policy load`; el artefacto es un ONNX estándar, por lo que puede ejecutarse con ONNX Runtime en otros contextos.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz por diseño, lo que fija un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas microduck comparables (parámetros, contexto, rendimiento) en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento, código, matemáticas ni visión.
- La licencia no está disponible en la información proporcionada; antes de cualquier uso comercial o redistribución debe consultarse al autor.
- El entrenamiento no es reproducible bit a bit: repetir la receta con la misma semilla produce una política comparable, no idéntica, por lo que el comportamiento exacto puede variar entre ejecuciones de entrenamiento.
- La política está acoplada a la morfología y a la interfaz de observación/acción del microduck (61 observaciones, 14 acciones, 50 Hz); no es transferible a otro robot sin reentrenamiento.
- El comportamiento coreográfico depende de la coordinación entre ocho unidades; desviaciones en el arranque o en la sincronización pueden alterar el resultado, aunque el propio diseño incorpora un robot que falla y se recupera.
- El modelo tiene 16 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por parte de la comunidad.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de artefacto; el riesgo relevante es de comportamiento físico inesperado en el robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-frere-quacques
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
