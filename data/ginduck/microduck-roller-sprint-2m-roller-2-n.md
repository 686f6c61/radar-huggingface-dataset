# GinDuck/microduck-roller-sprint-2m-roller-2-n

## Resumen

microduck-roller-sprint-2m-roller-2-n es una política de control entrenada por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El checkpoint pertenece a la segunda tanda de entrenamiento del autor (GinDuck) para una tarea de locomoción sobre ruedas ("roller"), y en esta iteración abandona la marcha tipo patinaje para priorizar velocidad. Según la model card, completa el recorrido en aproximadamente 1,5 a 1,6 segundos en las pruebas del autor.

El modelo no es un modelo de lenguaje: es una política perpetua que se ejecuta en bucle hasta que se le indique lo contrario, con observaciones de 61 dimensiones, 14 acciones y una frecuencia de control de 50 Hz. Se distribuye como un archivo ONNX con el normalizador de observaciones ya integrado, de modo que el robot puede alimentar observaciones en bruto directamente. El repositorio es de tamaño prácticamente nulo (0,0 GB), coherente con una política de red neuronal compacta.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline de reinforcement learning aplicado a robótica de bajo coste, con receta de entrenamiento abierta, commit y semilla documentados, y un ecosistema de competición (Microduck Arena) donde se comparan políticas por tiempo de recorrido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política reactiva por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Frecuencia de control | 50 Hz |
| Tarea | `Mjlab-RollerSprint2m-MicroDuck` |
| Checkpoint | 2750 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de capa). Lo que sí se documenta es el proceso: la política se entrena con `mjlab-microduck 0.1.0` (commit `1efd853be`), sobre el repositorio `microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. La receta es compartida por TheSauceman y se ejecuta con 2048 entornos en paralelo, un máximo de 6000 iteraciones del agente y semilla 1, registrando con TensorBoard bajo el nombre de ejecución `roller-2`.

El entrenamiento se realizó en simulación física (entorno mjlab) y el resultado se exporta a ONNX con el normalizador de observaciones embebido, lo que elimina la necesidad de preprocesar las observaciones en el robot. El autor advierte explícitamente de que el entrenamiento con RL en GPU no es reproducible bit a bit entre máquinas: repetir la receta con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no idéntica. No se documentan datos sobre composición del dataset de simulación, recompensas ni técnicas de ajuste fino posteriores.

## Capacidades

- Locomoción sobre ruedas (rollers) del robot microduck, con una marcha orientada a velocidad y no a estilo de patinaje.
- Política perpetua: se ejecuta de forma continua hasta que se detiene o se sustituye por otra política en la ranura correspondiente.
- Control a 50 Hz con observaciones en bruto de 61 dimensiones y 14 acciones de salida.
- Normalización de observaciones integrada en el propio ONNX, lo que simplifica la integración en el daemon del robot.
- Carga en el robot mediante `robotctl policy load <slot> <id>`.
- Completar el recorrido de la tarea RollerSprint2m en aproximadamente 1,5 a 1,6 segundos según las pruebas del autor.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso; es exclusivamente una política de control motor.

## Casos de uso

- Competición en la Microduck Arena: cargar la política en una ranura del robot y competir por el mejor tiempo en el circuito RollerSprint2m, aprovechando el objetivo de velocidad del checkpoint.
- Base de referencia para experimentos de RL en robótica: sirve como línea base reproducible (commit, semilla y comando documentados) contra la que comparar nuevas políticas entrenadas con la misma receta.
- Demostración educativa de simulación a realidad: permite ilustrar el flujo completo de entrenamiento en mjlab, exportación a ONNX y despliegue en un robot físico de bajo coste.
- Sustitución rápida de comportamientos en el robot: al cargarse como política en una ranura, permite cambiar entre marchas (patinaje, sprint) sin recompilar firmware.
- Evaluación de robustez en hardware: útil para medir cómo se comporta una política entrenada en simulación sobre rollers reales, con observaciones sin preprocesar.
- Punto de partida para ajuste fino o currículo de entrenamiento: el autor documenta la rama `race-2` y la tarea, de modo que otros pueden partir de ese entorno para probar variantes de recompensa o velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el tiempo de recorrido reportado por el autor en sus propias pruebas: aproximadamente 1,5 a 1,6 segundos en la tarea RollerSprint2m.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) se trata de una política muy pequeña que cabe holgadamente en cualquier GPU y probablemente en CPU.
- GPU recomendadas para entrenamiento: no especificadas; el entrenamiento usa 2048 entornos paralelos, lo que en la práctica requiere una GPU de gama alta (A100, H100 o similar), aunque el autor no indica modelo concreto.
- GPU de consumo: no disponible; la inferencia en el robot no depende de una GPU de escritorio, sino del cómputo embebido del microduck.
- Opciones de despliegue: runtime ONNX más el daemon de microduck (`robotctl`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 50 Hz (20 ms por paso); no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni resultados comparables de modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento, código o matemáticas.
- La licencia no está indicada, por lo que no puede confirmarse el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- El rendimiento reportado (1,5 a 1,6 s) procede de las pruebas del propio autor y no de una evaluación independiente.
- El entrenamiento no es reproducible bit a bit: repetir la receta produce pesos distintos, lo que dificulta la auditoría exacta del comportamiento.
- Política perpetua: una vez cargada, se ejecuta de forma continua hasta que se detiene o se reemplaza, lo que exige mecanismos de parada seguros en el robot.
- Entrenada para una tarea y morfología concretas (microduck sobre rollers); no es transferible a otros robots ni a configuraciones sin ruedas.
- No se documentan análisis de sesgos, alucinación ni comportamiento fuera de distribución; en robótica, el riesgo equivalente es la pérdida de estabilidad ante condiciones no vistas en simulación.
- El checkpoint corresponde a la iteración 2750 de una tanda de hasta 6000, por lo que puede existir una versión posterior con mejor rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-n
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Microduck Arena (QuackPack, iMundo): https://www.imundo.ch/quackpack/
