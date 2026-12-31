# dafrost22/microduck-how-we-roll-v1

## Resumen

`microduck-how-we-roll-v1` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot educativo microduck de Pollen Robotics. El modelo implementa la marcha (`walk`) orientada a la locomanía mediante ruedas del robot, actuando como un controlador que traduce observaciones de 61 dimensiones en 14 acciones a 50 Hz. Ha sido publicado por el usuario `dafrost22` en Hugging Face bajo la librería `microduck`.

La política se distribuye como un archivo `policy.onnx` con el normalizador de observaciones integrado, lo que simplifica su despliegue: basta alimentar observaciones en bruto. Las etiquetas indican una política perpetua, es decir, se ejecuta de forma continua hasta que se le indique lo contrario.

Su relevancia radica en que permite cargar y reproducir una política entrenada en un robot microduck real mediante un único comando (`robotctl policy load walk ...`), sirviendo como referencia para la comunidad del Microduck Arena que entrena y compara comportamientos de locomoción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para aprendizaje por refuerzo (no se especifica detalle interno; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política de control obtenida mediante aprendizaje por refuerzo, entrenada por el propio autor para la plataforma microduck de Pollen Robotics. La política consume una observación de 61 dimensiones y produce 14 acciones a una frecuencia de 50 Hz, específicas para la locomoción con ruedas del robot. El normalizador de observaciones (normalizer) está embebido en el archivo `policy.onnx`, por lo que el usuario debe pasar observaciones en bruto sin preprocesar.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`. Los detalles concretos sobre hiperparámetros, número de pasos de entrenamiento, algoritmo de RL o función de recompensa no están descritos en la model card.

## Capacidades

- Control de locomoción continua («perpetua») del robot microduck para la ranura (`slot`) `walk` con ruedas.
- Mapeo directo de 61 dimensiones de observación a 14 acciones a 50 Hz.
- Ejecución autónoma continua hasta que se requiera detenerla.
- Despliegue mediante `robotctl policy load walk dafrost22/microduck-how-we-roll-v1`.
- Compatibilidad con el formato de manifiesto de políticas microduck (esquema 2).
- Ejecución inferida mediante ONNX Runtime.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento simbólico.

## Casos de uso

- **Locomoción del robot microduck en el Microduck Arena**: cargar la política en la ranura `walk` y ejecutar la marcha con ruedas de forma continua durante una sesión del arena.
- **Referencia para entrenamiento de nuevas políticas**: usar el comportamiento observado como línea base para entrenar políticas propias con `pollen-robotics/microduck_rl`.
- **Experimentación en robótica educativa**: integrar la política en prácticas docentes para demostrar un flujo completo de entrenamiento con RL, exportación a ONNX y despliegue en hardware real.
- **Despliegue sobre el daemon robotctl**: probar el flujo de carga de políticas remotas mediante `robotctl policy load`, validando el esquema 2 de manifiesto.
- **Comparativa de arquitecturas de control**: contrastar gait resultantes de distintas políticas en el mismo robot y evaluar su regularidad a 50 Hz.
- **Prototipado de pruebas ONNX embebido**: validar integración de una política ONNX con normalizador embebido en un pipeline de inferencia ligero sobre el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0.0 GB; la política es muy pequeña y presumiblemente se ejecuta en CPU).
- GPU recomendadas: no disponible; por el formato ONNX y la naturaleza de la política, no se requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier dispositivo con soporte ONNX Runtime; la información de la model card no detalla requisitos específicos.
- Opciones de despliegue: ONNX Runtime en el propio robot microduck, mediante el comando `robotctl policy load walk dafrost22/microduck-how-we-roll-v1`.
- Latencia y throughput: no disponible; la política está diseñada para operar a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-how-we-roll-v1 | Política RL para microduck (`walk`) | 61-D obs / 14 acciones | 50 Hz | ONNX | no disponible | Hugging Face |
| Otras políticas entrenadas por la comunidad microduck | Política RL para microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables concretos en la documentación proporcionada.

## Limitaciones y advertencias

- No se especifica licencia; no se conoce si permite uso comercial, modificación o redistribución.
- La model card incluye una petición explícita del autor: no reenviar copias de las grabaciones de las ejecuciones de las políticas entrenadas por el autor ni copiar, editar o insertar el archivo en entradas de leaderboard de terceros.
- Solo está entrenada para la ranura `walk` sobre ruedas; no cubre otras tareas de locomoción del microduck.
- No se describen detalles de entrenamiento (algoritmo, número de pasos, distribución de entornos) ni límites de robustez fuera de las condiciones de entrenamiento.
- El rendimiento real depende del calibrado hardware del robot y de la integración a través de `robotctl`.
- Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- No apta para tareas fuera del control de locomoción.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-how-we-roll-v1
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL microduck: https://github.com/pollen-robotics/microduck_rl
