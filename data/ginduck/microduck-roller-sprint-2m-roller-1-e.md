# GinDuck/microduck-roller-sprint-2m-roller-1-e

## Resumen

`microduck-roller-sprint-2m-roller-1-e` es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal exportado a ONNX que traduce observaciones del robot (61 dimensiones) en acciones de control (14 dimensiones) a 50 Hz para que el robot avance sobre ruedas (rollers). El autor, GinDuck, lo describe como el checkpoint de su primera ejecución de entrenamiento con la receta estándar de Pollen, sin ajustes posteriores.

El modelo resuelve el problema concreto de generar una marcha (gait) estable y perpetua sobre rollers: según la model card, rueda de forma constante y alcanzó la meta en las cinco pruebas realizadas por el autor. Es relevante como ejemplo de política de locomotion entrenada con mjlab y publicada de forma reproducible (commit, semilla y comando de entrenamiento documentados), lo que facilita su replicación por parte de la comunidad.

El repositorio es de tamaño prácticamente nulo (0.0 GB) y no tiene descargas ni likes en el momento de la consulta. Se enmarca en el ecosistema microduck-challenges y en la plataforma de seguimiento de carreras QuackPack del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de reinforcement learning exportada a ONNX (arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; normalizador de observaciones integrado en `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, tamaño, tipo de política). Lo que sí se documenta es el pipeline de entrenamiento: la tarea `Mjlab-RollerSprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`), ejecutada con mjlab-microduck 0.1.0 (commit `1efd853be`), 4096 entornos paralelos, 3000 iteraciones máximas, semilla 1 y logging a TensorBoard. El checkpoint publicado corresponde a la iteración 2500, iniciada el 2026-11-01.

El modelo opera sobre rollers (ruedas) con un espacio de observación de 61 dimensiones y 14 acciones a 50 Hz. El normalizador de observaciones está integrado en el propio fichero ONNX, de modo que el robot puede alimentar observaciones en bruto. La política es de tipo perpetuo: se ejecuta de forma continua hasta que se le indique lo contrario. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas, por lo que repetir el comando con la misma semilla produce una política comparable, pero no idéntica.

## Capacidades

- Locomoción sobre rollers: genera una marcha estable que avanza de forma continua.
- Política perpetua: se ejecuta indefinidamente hasta recibir una orden de parada o sustitución.
- Control reactivo a 50 Hz a partir de 61 observaciones del robot.
- Salida de 14 acciones de control de las articulaciones.
- Integración con el daemon de microduck mediante `robotctl policy load`.
- Normalización de observaciones incluida, sin preprocesado externo.
- No incluye tool calling, agentes, capacidades multilingües ni visión: no es un modelo de lenguaje.

## Casos de uso

- Demostración de locomotion sobre rollers: cargar la política en un microduck físico para mostrar una marcha estable en ferias o vídeos de producto, gracias a que alcanzó la meta en las cinco pruebas del autor.
- Punto de partida para fine-tuning: usar este checkpoint como base en `microduck-challenges` para entrenar variantes con recompensas o terrenos distintos, partiendo de una receta ya validada.
- Reproducción de experimentos de RL en robótica: replicar el entrenamiento con el commit, semilla y comando documentados para estudiar la variabilidad entre ejecuciones.
- Docencia en reinforcement learning aplicado: ejemplo reproducible de extremo a extremo (entrenamiento en mjlab, exportación a ONNX y despliegue en robot).
- Pruebas de integración del daemon: validar el flujo `robotctl policy load` y el esquema 2 del manifiesto de políticas en un entorno real.
- Benchmark interno de políticas: comparar esta marcha base con políticas posteriores del mismo autor o de la comunidad sobre la misma tarea `Mjlab-RollerSprint2m-MicroDuck`.
- Integración en competiciones o carreras: el autor vincula el modelo con la plataforma QuackPack para el seguimiento de carreras y copas en iPhone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cualitativa aportada por el autor es que la política alcanzó la meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible para inferencia; para reentrenar, el comando documentado usa 4096 entornos paralelos, lo que requiere una GPU de gama alta (el autor no especifica el modelo).
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio es probable que la inferencia sea viable en CPU, pero no está confirmado.
- Opciones de despliegue: runtime ONNX y el daemon microduck mediante `robotctl policy load <slot>`.
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas microduck comparables ni sus especificaciones.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Entrenado únicamente para locomotion sobre rollers; no es válido para otras configuraciones del robot ni terrenos.
- Sin datos de arquitectura, número de parámetros ni benchmarks: difícil de evaluar objetivamente frente a alternativas.
- La validación se limita a cinco pruebas del propio autor; no hay evaluación independiente.
- El entrenamiento no es bit-reproducible: la misma semilla en otra máquina produce pesos distintos.
- Repositorio sin descargas ni likes: sin señal de uso o mantenimiento por parte de la comunidad.
- Riesgo de alucinación no aplica (no es un modelo generativo de lenguaje), pero sí puede haber comportamientos no previstos fuera de las condiciones de entrenamiento.
- La model card incluye un enlace externo a una plataforma de terceros (QuackPack); no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-1-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Plataforma QuackPack (enlace del autor): https://www.imundo.ch/quackpack/
