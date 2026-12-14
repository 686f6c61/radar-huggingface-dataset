# Luis-Felipe-265/microduck-sprint-base

## Resumen

`microduck-sprint-base` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que, dada una observación de 61 dimensiones (estado de articulaciones, sensores, comandos), produce 14 acciones de control a 50 Hz para generar una marcha continua ("perpetual") que se ejecuta hasta que se le indica lo contrario.

El modelo se distribuye como `policy.onnx` con el normalizador de observaciones ya integrado, de modo que el robot puede alimentarlo directamente con observaciones en bruto. Se carga en una ranura de política del demonio `robotctl` del microduck mediante el identificador del repositorio de Hugging Face.

Fue entrenado con el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` de Pollen Robotics, usando 2048 entornos paralelos, 1000 iteraciones y semilla 1, con el framework `mjlab-microduck 0.1.0`. El repositorio está vacío (0,0 GB) y no tiene descargas ni likes, por lo que se trata de un artefacto recién publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con RL (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; cuantizaciones no especificadas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchuras, activaciones). Lo que sí se especifica es la interfaz: entrada de 61 dimensiones, salida de 14 dimensiones, ejecución a 50 Hz, con normalizador de observaciones embebido en el propio fichero ONNX. La política es "perpetual": una marcha que se mantiene indefinidamente hasta que se detiene explícitamente, pensada para cargarse en una ranura de política del demonio del robot.

El entrenamiento se realizó con el entorno `Mjlab-Sprint2m-MicroDuck` (repositorio `microduck-challenges`, rama `main`, commit `5cee942d8`), sobre `mjlab-microduck 0.1.0` (commit `1efd853be`), con checkpoint 999, semilla 1, 2048 entornos paralelos y 1000 iteraciones máximas. El autor advierte que el RL en GPU no es bit-reproducible entre máquinas: reproducir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Control locomotor continuo del robot microduck: genera una marcha perpetua a partir de observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en bruto sin preprocesado externo.
- Carga directa en el robot mediante `robotctl policy load <slot> Luis-Felipe-265/microduck-sprint-base`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck (`manifest.json`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente una política de robótica.

## Casos de uso

- Marcha base en el microduck: cargar la política en una ranura con `robotctl policy load` para que el robot camine de forma continua sin intervención, aprovechando su naturaleza "perpetual".
- Punto de partida para experimentos de RL: usar el checkpoint y el comando de reproducción documentados como línea base para comparar variantes de entrenamiento (semillas, número de entornos, iteraciones).
- Evaluación de políticas en simulación: ejecutar la política dentro de `mjlab-microduck` con el entorno `Mjlab-Sprint2m-MicroDuck` para medir el rendimiento de la marcha antes de desplegarla en hardware.
- Integración en pipelines de control del demonio: al seguir el schema 2 del manifiesto, la política encaja en el flujo de carga de ranuras de `robotctl` sin adaptadores adicionales.
- Benchmark interno de políticas: servir como referencia "base" frente a políticas derivadas (por ejemplo, variantes con distintas semillas) entrenadas con el mismo entorno y presupuesto.
- Despliegue en entornos con recursos limitados: al distribuirse como ONNX con normalizador embebido, la inferencia no requiere el stack de entrenamiento ni dependencias de Python pesadas en el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el número de parámetros de la política.
- GPU recomendadas: no disponible. La inferencia se ejecuta a 50 Hz en el propio robot (CPU), según el flujo de `robotctl`; el entrenamiento documentado usa RL en GPU con 2048 entornos paralelos.
- Cabe en GPU de consumo: no disponible como dato explícito, aunque una política de 61 entradas y 14 salidas a 50 Hz es compatible con ejecución en CPU.
- Opciones de despliegue: `robotctl policy load` en el demonio del microduck; ejecución en simulación con `mjlab-microduck` (repositorio `microduck-challenges`); inferencia ONNX con cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas publicadas para el microduck con las que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial ni condiciones de redistribución; conviene consultar al autor antes de usarla en producción.
- Repositorio vacío (0,0 GB) y sin descargas ni likes: el artefacto puede estar incompleto o recién publicado; verificar que `policy.onnx` y `manifest.json` están presentes antes de desplegar.
- Entrenamiento no bit-reproducible: el autor indica explícitamente que repetir el entrenamiento produce una política comparable, no los mismos pesos.
- Ámbito muy restringido: es una política de marcha para un robot concreto (microduck, 61 observaciones, 14 acciones, 50 Hz); no es transferible a otros robots ni tareas sin reentrenamiento.
- Sin datos de robustez: no se documentan pruebas ante terrenos irregulares, empujones, fallos de sensores ni cambios de carga.
- Sin información sobre sesgos ni alucinación: no aplica en el sentido habitual, pero tampoco hay evaluación de comportamientos inseguros en el robot.
- Dependencia de versiones: la reproducción exige el commit `5cee942d8` de `microduck-challenges`, `mjlab-microduck 0.1.0` (commit `1efd853be`) y el `uv.lock` original.

## Enlaces

- Hugging Face: https://huggingface.co/Luis-Felipe-265/microduck-sprint-base
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
