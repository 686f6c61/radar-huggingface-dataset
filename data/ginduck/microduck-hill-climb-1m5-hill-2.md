# GinDuck/microduck-hill-climb-1m5-hill-2

## Resumen

microduck-hill-climb-1m5-hill-2 es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de locomoción: subir una rampa de 1,5 metros persiguiendo la máxima velocidad y manteniendo la trayectoria recta. Lo publica el usuario GinDuck en Hugging Face como su segunda incursión en la competición de retos de microduck (rama `race-2` del repositorio de desafíos).

La política es perpetua: se ejecuta de forma continua hasta que se le indica lo contrario, funcionando como una marcha cargada en una ranura de política del demonio `robotctl`. Trabaja a 50 Hz con observaciones de 61 dimensiones y 14 acciones de control. El artefacto distribuido es un fichero ONNX con el normalizador de observaciones integrado, de modo que acepta observaciones en crudo.

Por su naturaleza, no es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador especializado de extremo a extremo para una tarea de locomoción concreta. Su relevancia radica en que ejemplifica el flujo de trabajo de robótica con refuerzo reproducible sobre simulación (mjlab), con receta de entrenamiento compartida y despliegue directo en hardware real mediante el ecosistema microduck.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo (arquitectura de red no especificada en la model card) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantización | no disponible; se distribuye como ONNX |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado; `manifest.json` según esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal de la política. Se sabe que opera a 50 Hz, consume observaciones de 61 dimensiones y emite 14 acciones, y que el normalizador de observaciones está embebido en el fichero ONNX, por lo que la política recibe observaciones sin procesar. El despliegue se realiza cargando la política en una ranura del demonio `robotctl` del robot microduck.

El entrenamiento se llevó a cabo con refuerzo por GPU sobre el entorno `Mjlab-HillClimb1m5-MicroDuck`, usando el repositorio `microduck-challenges` (rama `race-2`, commit `b44f7ffc9`), base `mjlab-microduck 0.1.0 @ 1efd853be`, semilla 1, checkpoint 2250, con 4096 entornos paralelos y un máximo de 3000 iteraciones del agente. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir la receta produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción de subida de rampa: sube una pendiente de 1,5 metros manteniendo la línea recta.
- Control a alta frecuencia: opera a 50 Hz con 14 acciones de control.
- Política perpetua: se ejecuta de forma continua hasta que se le indica lo contrario.
- Integración con el ecosistema microduck: se carga como marcha en una ranura de política mediante `robotctl policy load`.
- Inferencia autocontenida: el normalizador de observaciones va incluido en el ONNX, por lo que acepta observaciones en crudo.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión.

## Casos de uso

- Demostración de subida de rampa en el robot microduck: cargar la política en una ranura y ejecutar la marcha para mostrar locomoción rápida y estable en pendiente de 1,5 m.
- Competición de retos microduck: participar en la categoría de subida de rampa (rama `race-2`) con una política entrenada según la receta compartida por TheSauceman.
- Reproducción de experimentos de refuerzo: usar la receta y el commit documentados para reentrenar y comparar políticas sobre el mismo entorno `Mjlab-HillClimb1m5-MicroDuck`.
- Base para ajuste fino o continuación de entrenamiento: partir del checkpoint 2250 o de la receta para explorar variantes de velocidad y trayectoria.
- Evaluación de despliegue sim-a-real: comparar el comportamiento en simulación con la ejecución en hardware mediante el demonio `robotctl`.
- Benchmarking interno de controladores: usar los aproximadamente 1,3 segundos por carrera como referencia de velocidad frente a otras políticas de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la política completa cada carrera en aproximadamente 1,3 segundos, sin tabla comparativa de métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se distribuye como ONNX y el tamaño del repositorio figura como 0.0 GB, lo que sugiere un artefacto muy pequeño.
- GPU recomendadas: no disponible en la model card.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del artefacto es plausible que quepa en hardware de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: demonio `robotctl` del robot microduck (carga en ranura de política) e inferencia ONNX.
- Latencia y throughput: frecuencia de control de 50 Hz; no se publican cifras de latencia ni de throughput de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni modelos comparables con datos de parámetros, contexto o rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Especialización extrema: solo resuelve la tarea de subida de rampa de 1,5 m; no es un modelo de propósito general.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Idiomas no aplicables: el modelo no procesa texto ni lenguaje natural.
- Reproducibilidad: el entrenamiento con refuerzo por GPU no es bit-reproducible; los pesos no se pueden regenerar de forma idéntica.
- Dependencia de hardware y entorno: el rendimiento depende del robot microduck y del demonio `robotctl`; fuera de ese ecosistema su utilidad es limitada.
- Sin datos de benchmarks ni de sesgos: no se han publicado métricas comparativas ni análisis de fallos.
- Advertencia de la model card: el contenido citado es material de referencia del autor y no debe interpretarse como instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (iMundo): https://www.imundo.ch/quackpack/
