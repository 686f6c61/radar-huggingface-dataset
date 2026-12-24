# cagataydev/microduck-sock-pick

## Resumen

MicroDuck sock-pick es una política de aprendizaje por refuerzo para el robot bípedo MicroDuck de Pollen Robotics, entrenada por el usuario cagataydev. Su tarea es concreta: el robot se agacha, agarra con el pico un calcetín suelto en el suelo y vuelve a incorporarse. Una única política controla simultáneamente las patas, la cabeza y el pico, lo que evita diseñar controladores separados por articulación.

El modelo parte del checkpoint `pollen-robotics/microduck-object-grasp-v3` y se ha afinado con RL en MuJoCo Warp, lo que permite entrenar miles de robots simulados en paralelo. Es relevante porque demuestra que una política entrenada íntegramente en simulación puede resolver una tarea de manipulación con deformables (tela) y, además, se distribuye en ONNX con la normalización integrada para ejecutarse a 50 Hz en el propio robot.

No obstante, conviene subrayar que es un checkpoint intermedio (el 400 de un entrenamiento en curso) y que nunca se ha probado en un robot físico. El repositorio, no obstante, aparece con un tamaño de 0.0 GB y cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por RL (MLP de política, red de observaciones/acciones típica de la familia MicroDuck); no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: control reactivo con 65 observaciones por paso a 50 Hz) |
| Tipos de cuantizacion | ONNX cuantizado; el modelo base es `pollen-robotics/microduck-object-grasp-v3` (tag `base_model:quantized`) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida textual) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política recibe los 65 valores de observación de la familia de políticas de MicroDuck y emite 15 objetivos articulares a 50 Hz. La normalización se aplica dentro del modelo exportado, por lo que el consumidor debe pasar el vector de observaciones sin preprocesar. La arquitectura concreta (número de capas y neuronas) no está detallada en la model card.

El entrenamiento se realizó mediante aprendizaje por refuerzo en MuJoCo Warp con 4096 robots y calcetines de tela simulados, usando el código de entrenamiento de Pollen Robotics (`microduck_rl`) y partiendo de `microduck-object-grasp-v3`. El checkpoint publicado es el número 400 de una ejecución que continúa. Se incorporan en simulación el modelo de servomotor, el retardo de comandos y el filtro de objetivos propio del robot. El pico simulado usa una fricción de 1.0; por debajo de ~0.8 el calcetín se satisface que resbale, y la fricción real del pico no se ha medido.

## Capacidades

- Tarea principal: agacharse, sujetar un calcetín y levantarse, con una sola política para patas, cabeza y pico.
- Pico cerrado tras la tarea (se mantiene cerrado al terminar).
- Ejecución abierta a 50 Hz con 15 objetivos articulares.
- Objetivo fijo por defecto: 9 cm por delante del centro del cuerpo y 2 cm por detrás del borde cercano del calcetín; configurable entre 0.065 y 0.12 m por delante y hasta ±0.04 m lateralmente.
- No es un modelo de lenguaje ni de visión: no tiene capacidades de texto, código, matemáticas ni visión semántica.
- No soporta tool calling, agentes multi-paso ni razonamiento lingüístico; su "razonamiento" es puramente reactivo en espacio de observaciones.

## Casos de uso

- Demostración de manipulación de deformables en robots bípedos de bajo coste: el robot ejecuta una tarea de recogida de tela con una sola política, útil para validar entornos de RL con objetos deformables.
- Investigación en transferencia sim-to-real: el checkpoint sirve como línea base para medir la brecha entre simulación y hardware real (fricción, latencia, servo real).
- Benchmark de comparación de checkpoints: al ser el checkpoint 400 de una serie, permite comparar versiones sucesivas del mismo entrenamiento y verificar mejoras en tasa de agarre.
- Educación y robótica DIY: adecuado para que estudiantes carguen `policy.onnx` y observen la ejecución de una política entrenada por RL en un robot de escritorio.
- Pruebas de fricción y materiales: con el pico modificado se pueden repetir los ensayos de agarre con fricción variable, ya que la model card documenta que el agarre se deteriora bajo 0.8.
- Evaluación de robustez frente a variación de la posición del objetivo: la capacidad de reconfigurar el objetivo (±4 cm lateral, 6.5–12 cm frontal) permite testear generalización espacial.
- Validación de pipelines de RL escalables: sirve como referencia de configuración de MuJoCo Warp con 4096 entornos paralelos para el entrenamiento de otras tareas.

## Benchmarks y rendimiento

Resultados en simulación (MuJoCo con modelo de servomotor, retardo de comandos y filtro de objetivos), sobre 48 calcetines no vistos en entrenamiento:

| Categoría | Calcetines | Sujetados |
|---|---|---|
| Planos, < 15 mm de altura | 7 | 4 |
| 15–30 mm de altura | 15 | 4 |
| Arrugados, > 30 mm | 26 | 17 |
| **Total** | **48** | **25** |

Todos los 48 calcetines fueron mordidos y el robot no cayó. "Sujetado" significa mantener el calcetín entre ambas mitades del pico y a al menos 3 cm del suelo durante un segundo. No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos; no se dispone de MMLU, HumanEval ni métricas análogas (no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero ONNX es pequeño (el repositorio ocupa 0.0 GB) y no requiere GPU para inferencia.
- GPU recomendadas: ninguna; puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso en dispositivo embebido junto al robot.
- Opciones de despliegue: ONNX Runtime (método recomendado), ejecución directa en el robot con la librería `microduck`, y cualquier runtime con soporte ONNX.
- Latencia y throughput: 50 Hz nominales por diseño (periodo de 20 ms); no se han publicado mediciones reales de latencia, solo el diseño de la familia. La ejecución completa de la tarea dura 4 segundos.
- Requiere control de seguridad en hardware: mantener al robot supervisado y listo para sujetarlo durante las pruebas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| cagataydev/microduck-sock-pick | Política RL (ONNX) | Agarre de calcetín con MicroDuck | no disponible | Hugging Face |
| pollen-robotics/microduck-object-grasp-v3 | Política RL (base) | Agarre genérico de objetos | no disponible | Hugging Face |
| MicroDuck other policies (familia Pollen) | Políticas RL | Otras tareas en MicroDuck | no disponible | Hugging Face / GitHub |

## Limitaciones y advertencias

- Nunca se ha ejecutado en un robot físico: solo entrenamiento y validación en simulación. La model card pide explícitamente supervisión y estar listo para sujetar al robot.
- La fricción del pico simulado es 1.0; por debajo de ~0.8 el calcetín resbala. La fricción real del pico con tela no está medida, por lo que el rendimiento real puede ser peor.
- Es el checkpoint 400 de una ejecución en curso: se esperan versiones posteriores y posibles cambios en el rendimiento.
- Tasa de éxito en simulación moderada: 25 de 48 calcetines (52 %); los calcetines planos (< 15 mm) tienen un éxito de 4/7 y los de 15–30 mm de 4/15.
- Licencia no declarada: restricciones de uso comercial no disponibles; debe consultarse al autor antes de uso comercial.
- No es un modelo de lenguaje: no admite texto, idiomas, visión ni razonamiento simbólico.
- Depende de una colocación concreta del calcetín (borde cercano a 3–4 cm de la punta de los dedos); desviaciones grandes fuera del rango configurable probablemente fallen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-pick
- Modelo base: https://huggingface.co/pollen-robotics/microduck-object-grasp-v3
- Repositorio MicroDuck: https://github.com/pollen-robotics/microduck
- Código de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl
