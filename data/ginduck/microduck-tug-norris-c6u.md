# GinDuck/microduck-tug-norris-c6u

## Resumen

Tug Norris es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. Lo publica el usuario GinDuck en Hugging Face como un *weight blend* o mezcla de pesos: un 90 % de los pesos de DenRakEiw/microduck-songkran-duck-tug13 y un 10 % de DenRakEiw/microduck-songkran-duck-tug12. No es un modelo de lenguaje, sino una política perpetua que genera una marcha (gait) para el robot y se ejecuta de forma continua hasta que se le indique lo contrario.

El modelo resuelve el problema de dotar al microduck de una habilidad motora concreta (tirar o arrastrar, *tug*) dentro del contexto de competición de la app QuackPack. La política consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, y se distribuye en formato ONNX con el normalizador de observaciones ya integrado en el fichero `policy.onnx`, de modo que el robot recibe observaciones en bruto.

Su relevancia es acotada pero clara: demuestra el flujo de trabajo de mezcla de pesos (*model merging*) aplicado a políticas de RL para robótica de bajo coste, y ofrece un artefacto listo para cargar en una ranura de política del daemon `robotctl`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se especifican licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje); observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de encoder, etc.). Se sabe que es una política de RL entrenada con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3`, commit `debcfcae0`, y que fue exportada desde un *checkout* con cambios sin confirmar. La política opera a 50 Hz con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones, y está diseñada como política perpetua (se ejecuta de forma continua).

El modelo publicado no es un entrenamiento original: es una mezcla de pesos de dos políticas previas de DenRakEiw (90 % de `songkran-duck-tug13` y 10 % de `songkran-duck-tug12`). El autor atribuye toda la habilidad de *tug* al trabajo de DenRakEiw. El normalizador de observaciones está integrado en el propio `policy.onnx`, lo que simplifica el despliegue al eliminar un paso de preprocesado en el robot.

## Capacidades

- Generación de una marcha (gait) perpetua para el robot microduck orientada a la habilidad de tirar/arrastrar (*tug*).
- Control a 50 Hz con observaciones en bruto de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en el fichero ONNX.
- Carga directa en una ranura de política mediante `robotctl policy load`.
- Compatible con el manifiesto de políticas schema 2 del daemon microduck.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política motora, no un modelo generativo.

## Casos de uso

- Competición QuackPack: cargar la política en el robot para participar en carreras y copas de la app, ya que la habilidad de *tug* está específicamente entrenada para ese contexto.
- Demostración de mezcla de pesos en RL robótico: usar el artefacto como ejemplo reproducible de cómo combinar dos políticas entrenadas para obtener un comportamiento híbrido.
- Pruebas de despliegue en microduck: validar el flujo `robotctl policy load <slot> GinDuck/microduck-tug-norris-c6u` en un robot real o simulado.
- Investigación en robótica de bajo coste: emplear la política como línea base para comparar estrategias de control en un cuadrúpedo económico.
- Educación y talleres: ilustrar el ciclo completo de entrenamiento con `microduck_rl`, exportación a ONNX y carga en el daemon.
- Integración en pipelines de evaluación: servir la política en un entorno simulado para medir estabilidad de la marcha y robustez ante perturbaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de RL exportada a ONNX de un robot de bajo coste, es previsible que el modelo sea muy pequeño, pero no se confirma el tamaño.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por el tipo de artefacto (ONNX para control a 50 Hz) es plausible que funcione en CPU, pero no se especifica.
- Opciones de despliegue: daemon `robotctl` del ecosistema microduck (carga en ranura de política); ejecución de ONNX en el propio robot o en un host compatible con ONNX Runtime.
- Latencia y throughput estimados: no disponibles; el único dato es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-c6u | Mezcla de pesos (90/10) | 61-D | 14 | 50 Hz | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug13 | Política base (fine-tune) | 61-D | 14 | 50 Hz | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug12 | Política base | 61-D | 14 | 50 Hz | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Es una política motora específica para el robot microduck; no es reutilizable como modelo de lenguaje ni para otras tareas.
- La habilidad está limitada a la tarea de *tug*; no se documenta su comportamiento en otras habilidades.
- El modelo se exportó desde un *checkout* con cambios sin confirmar, lo que reduce la reproducibilidad exacta del entrenamiento.
- No se especifica licencia, por lo que el uso comercial queda sin garantías legales claras.
- No hay datos de sesgos, robustez ante perturbaciones ni tasas de fallo en el robot real.
- El repositorio tiene 0 descargas y 0 likes, y no hay validación externa publicada.
- No se documentan idiomas ni contexto porque no aplican a este tipo de artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-c6u
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- App QuackPack: https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
