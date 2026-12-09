# GinDuck/microduck-sprint-2m-sprint-2-d

## Resumen

microduck-sprint-2m-sprint-2-d es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo de código abierto microduck, desarrollado por GinDuck y publicado en Hugging Face. No se trata de un modelo de lenguaje, sino de una política de control motor que mapea observaciones de 61 dimensiones a 14 acciones a una frecuencia de 50 Hz, empaquetada en formato ONNX para su despliegue directo en el robot.

El modelo surge del segundo sprint de entrenamiento del autor, bajo la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio de retos de Pollen Robotics. La receta de entrenamiento es compartida por TheSauceman y está orientada a maximizar la velocidad bruta de marcha: según la model card, la política completa cada carrera en aproximadamente 1,2 segundos. Es una política "perpetua", es decir, ejecuta la marcha de forma continua hasta que se le indique lo contrario.

La relevancia de este checkpoint es acotada pero específica: sirve como ejemplo reproducible de un pipeline completo de RL para robótica (entrenamiento con mjlab, exportación a ONNX con normalizador de observaciones embebido y carga en el daemon del robot mediante `robotctl`). El repositorio ocupa 0,0 GB, lo que sugiere un artefacto muy ligero, coherente con una política de red neuronal pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal) exportada a ONNX; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones o número de parámetros). Lo que sí se conoce es el contrato de interfaz: la política consume observaciones crudas de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones embebido dentro de `policy.onnx`, de modo que el robot alimenta observaciones sin preprocesar.

El entrenamiento se realizó con el framework mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`), tarea `Mjlab-Sprint2m-MicroDuck`, rama `race-2`, commit `b44f7ffc9`, checkpoint 2250, semilla 1, iniciado el 2026-11-02. Se usaron 4096 entornos paralelos y un máximo de 3000 iteraciones del agente, con registro en TensorBoard. El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: misma receta y semilla producen una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor de sprint: ejecuta una marcha de carrera de alta velocidad sobre el robot microduck, con un tiempo de finalización de carrera de aproximadamente 1,2 segundos según la model card.
- Política perpetua: la marcha se mantiene de forma continua hasta que se detiene externamente.
- Interfaz estandarizada: 61 observaciones de entrada y 14 acciones de salida a 50 Hz, compatible con el daemon de microduck.
- Normalización integrada: el normalizador de observaciones va embebido en el ONNX, simplificando la integración.
- Despliegue en robot: carga directa mediante `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-d`.
- No soporta tool calling, agentes, multilingüismo, visión, audio ni generación de texto: no es un modelo de lenguaje.

## Casos de uso

- Demostración de locomoción rápida en microduck: cargar la política en una ranura del daemon y ejecutar la marcha de sprint para exhibir la velocidad máxima alcanzable con la receta `race-2`.
- Benchmarking de políticas en la Microduck Arena: comparar esta política frente a otros checkpoints del mismo sprint usando los tiempos de carrera y las repeticiones 3D de QuackPack.
- Reproducción de experimentos de RL: servir como referencia para validar el pipeline de entrenamiento (mjlab, 4096 entornos, 3000 iteraciones) y comprobar la variabilidad entre ejecuciones.
- Base para fine-tuning o currículos de velocidad: partir de esta política como inicialización para entrenar variantes con restricciones de estabilidad o terreno.
- Integración en pruebas de CI del daemon: usar el manifiesto y el ONNX como caso de prueba de carga de políticas y compatibilidad de esquema 2.
- Docencia y divulgación en robótica: ejemplo ligero y reproducible de un flujo completo desde entrenamiento simulado hasta despliegue en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por la model card es el tiempo de finalización de carrera de aproximadamente 1,2 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que indica un artefacto muy pequeño que probablemente quepa en cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponible. Para el entrenamiento se usaron 4096 entornos paralelos, lo que requiere hardware de simulación de gama alta, pero no se especifica el modelo de GPU.
- Compatibilidad con GPU de consumo: probable dada la ausencia de datos de tamaño, pero no confirmada en la información disponible.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon de microduck mediante `robotctl`.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es 50 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de microduck ni políticas comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de reutilizarla en productos.
- Especialización extrema: solo sirve para la tarea de sprint en microduck; no es un modelo general ni transferible sin reentrenamiento.
- No reproducible bit a bit: el propio autor advierte que el entrenamiento en GPU no produce los mismos pesos entre máquinas.
- Sin datos de robustez: no se documenta comportamiento ante terrenos irregulares, perturbaciones o fallos del robot.
- Riesgo de sobreajuste a la receta `race-2`: la política prioriza velocidad bruta, lo que puede comprometer estabilidad.
- Sin información sobre sesgos, alucinación o idiomas: no aplica al no ser un modelo de lenguaje, pero tampoco hay evaluación de seguridad en hardware real.
- Repositorio con pocas descargas (23) y cero likes: escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-d
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos: https://github.com/pollen-robotics/microduck-challenges
- Microduck Arena / QuackPack: https://www.imundo.ch/quackpack/
