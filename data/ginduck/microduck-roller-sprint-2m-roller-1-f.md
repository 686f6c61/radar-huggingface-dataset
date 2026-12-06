# GinDuck/microduck-roller-sprint-2m-roller-1-f

## Resumen

`microduck-roller-sprint-2m-roller-1-f` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck de Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador neuronal que mapea observaciones de 61 dimensiones a 14 acciones de actuación, ejecutado a 50 Hz sobre un robot equipado con ruedas (rollers). Lo publica el usuario GinDuck como primer checkpoint de una serie de experimentos de locomoción con ruedas.

El checkpoint corresponde al entrenamiento con la receta base sin ajustes posteriores (`Mjlab-RollerSprint2m-MicroDuck`), ejecutado sobre 4096 entornos paralelos durante 3000 iteraciones máximas, con checkpoint guardado en la iteración 2750 y semilla 1. Según la model card, la política rueda de forma estable y completó la meta en las cinco pruebas realizadas por el autor.

Su relevancia es acotada: se trata de un artefacto de investigación temprana publicado en un repositorio de tamaño 0.0 GB, sin descargas ni likes, orientado a la comunidad que trabaja con la plataforma microduck y el framework mjlab. El interés principal está en que documenta de forma reproducible (commit, seed, comando exacto) el pipeline de entrenamiento de políticas RL para robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal RL (red de política para control robótico; topología interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones embebido; metadatos en `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo sobre el simulador mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`), dentro del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `dc73b9237`). La tarea `Mjlab-RollerSprint2m-MicroDuck` entrena al robot sobre rollers con 4096 entornos paralelos, hasta 3000 iteraciones, con semilla 1 y logging a TensorBoard. El checkpoint publicado corresponde a la iteración 2750.

El artefacto se distribuye como `policy.onnx` con el normalizador de observaciones ya integrado, de modo que el robot alimenta observaciones en crudo. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck. El autor advierte explícitamente que el entrenamiento RL en GPU no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. No se detalla la composición del dataset (no aplica, es RL en simulación) ni el número de tokens.

## Capacidades

- Control de locomoción sobre ruedas (rollers) para el robot microduck: política perpetua que se ejecuta hasta recibir orden de parada.
- Mapeo directo de 61 observaciones a 14 acciones a 50 Hz.
- Marcha estable: según el autor, completó la meta en las cinco pruebas realizadas.
- Despliegue en robot mediante `robotctl policy load <slot> GinDuck/microduck-roller-sprint-2m-roller-1-f`.
- Inferencia ONNX con normalización de observaciones integrada (admite observaciones en bruto).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni visión: no es un modelo generativo.

## Casos de uso

- Investigación en locomoción con ruedas: usar la política como línea base para comparar recetas de entrenamiento posteriores sobre la misma tarea `Mjlab-RollerSprint2m-MicroDuck`.
- Reproducción de experimentos RL: el commit, la semilla y el comando exactos permiten replicar el pipeline y medir la variabilidad entre ejecuciones.
- Demostraciones educativas con microduck: cargar la política en un slot y mostrar una marcha estable sobre rollers en talleres o ferias.
- Pruebas de integración del daemon: validar la carga de manifiestos schema 2 y el flujo `robotctl policy load` con un artefacto ONNX real.
- Benchmark interno de despliegue: medir latencia de inferencia ONNX a 50 Hz en el hardware del robot frente a otras políticas.
- Punto de partida para ajuste fino o destilación: reentrenar con la misma receta cambiando semilla o hiperparámetros y comparar contra este checkpoint (iteración 2750).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica cualitativamente que la política "rueda de forma estable y alcanzó la meta en las cinco pruebas del autor". No hay métricas de recompensa, velocidad, tasa de éxito agregada ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un modelo de política pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible. Para inferencia ONNX en el robot no se requiere GPU dedicada según la información disponible.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del artefacto es plausible, pero no está confirmado.
- Opciones de despliegue: ONNX Runtime (formato `policy.onnx`) y el daemon microduck mediante `robotctl policy load`.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms) sobre el robot; no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint inicial ("very first roller run") entrenado con la receta base sin ajustes; el autor lo presenta como punto de partida, no como política optimizada.
- Entrenamiento RL no bit-reproducible: misma semilla y mismo código producen pesos distintos en máquinas diferentes.
- Solo válido para el robot microduck con rollers; no es transferible a otras morfologías sin reentrenamiento.
- Sin licencia declarada: no se especifican condiciones de uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Sin datos de benchmarks ni de robustez ante perturbaciones, terrenos variables o fallos de sensores.
- Repositorio sin descargas ni validación externa; madurez y soporte limitados.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier expectativa en ese sentido es un error de categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-1-f
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo citado en la model card (QuackPack): https://www.imundo.ch/quackpack/
