# dafrost22/microduck-rosscomp-shuffle-v1

## Resumen

`microduck-rosscomp-shuffle-v1` es una política de refuerzo (reinforcement learning) para el robot bípedo Microduck de Pollen Robotics, entrenada por el usuario dafrost22 y publicada en Hugging Face bajo el identificador `dafrost22/microduck-rosscomp-shuffle-v1`. El modelo resuelve la generación de una marcha de tipo "shuffle" destinada a una carrera de sprint de 2 metros, pensada para ser cargada en el slot `walk` del robot.

La política es permanente ("perpetual"): una vez cargada, ejecuta el ciclo de marcha de forma indefinida hasta que se le indique lo contrario. Trabaja a 50 Hz con observaciones de 61 dimensiones y 14 acciones, y se distribuye en formato ONNX con el normalizador de observaciones ya embebido en el grafo `policy.onnx`, por lo que la entrada es cruda y no requiere preprocesado externo por parte del usuario.

El repositorio tiene un tamaño de 0.0 GB (no se almacenan pesos en el propio repo más allá de los artefactos ONNX) y no registra descargas ni likes en el momento de la consulta. La información técnica disponible es muy limitada: no hay datos de licencia, idiomas, benchmarks ni detalles de arquitectura de red más allá del manifiesto y los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política reactiva a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La información proporcionada indica que se trata de una política de reinforcement learning exportada a ONNX, entrenada en el repositorio `pollen-robotics/microduck_rl`. El modelo consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que la inferencia recibe observaciones sin normalizar. No se detalla el tipo de red neuronal, el algoritmo de RL, el número de parámetros ni la composición del dataset o del entorno de simulación.

El `manifest.json` acompaña al artefacto ONNX y sigue el schema 2 del manifiesto de políticas de Microduck, definido en `docs/policy-manifest.md` del repositorio del daemon. El tag `microduck-slot:walk` indica que la política se asigna al slot de marcha `walk` del robot. No hay información sobre innovaciones adicionales (por ejemplo, curator o decodificación especulativa), ya que no aplica a este tipo de política robótica.

## Capacidades

- Ejecución de una marcha "shuffle" permanente para el Microduck, orientada a un sprint de 2 m.
- Control robótico de bípedo a 50 Hz con 61-D de observación y 14-D de acción.
- Actuación continua hasta que el operador detenga la política (comportamiento "perpetual").
- Carga directa en el slot `walk` mediante `robotctl policy load walk ...`.
- Inferencia autocontenida: normalzador de observaciones embebido en el ONNX.
- No se declaran capacidades de visión, lenguaje natural, tool calling, agentes ni multilingüismo.

## Casos de uso

- Carrera de sprint de 2 m: se carga la política en el slot `walk` y se deja ejecutar hasta cruzar la línea; el carácter permanente del ciclo encaja con carreras cortas repetibles.
- Demostración de marcha en laboratorio: como gait de referencia para comparar estabilidad y velocidad frente a otras políticas del mismo slot.
- Evaluación de controladores RL en el robot físico: permite medir comportamiento a 50 Hz sin preprocesado de observaciones, gracias al normalizador embebido.
- Análisis de sim-to-real: útil para comprobar cómo transfiere una política entrenada con `microduck_rl` a hardware real.
- Benchmarking interno de slots: al cargarse por `robotctl`, sirve como línea base de la variante "shuffle" frente a otras marchas del catálogo.
- Educación y talleres sobre robótica: el flujo `robotctl policy load` simplifica la puesta en marcha de una marcha completa en una sola línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no declara tamaño de pesos; el artefacto ONNX es de tamaño no documentado).
- GPU recomendadas: no disponible; para inferencia a 50 Hz en un bípedo pequeño, la política ONNX es presumiblemente ligera, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el paquete se ejecuta a través de `robotctl` del daemon de Microduck (librería `microduck`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; la observación se emite a 50 Hz según la model card.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-rosscomp-shuffle-v1 | no disponible | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras políticas Microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: no se conoce si se permite uso comercial o derivados; conviene contactar con el autor antes de integrarla en productos.
- No hay benchmarks ni métricas de rendimiento publicadas (velocidad, estabilidad, tasa de caída) pese a estar orientada a un sprint de 2 m.
- Al ser una política "perpetua" asignada a un slot concreto (`walk`), no se documenta cómo se detiene o se cambia de política más allá de las instrucciones de `robotctl`.
- No se especifica la arquitectura de red, el algoritmo de RL, el entorno de entrenamiento ni el rango de sim-to-real, lo que dificulta reproducir o auditar el comportamiento.
- Al depender de ONNX y del manifest schema 2, la compatibilidad podría requerir una versión concreta del daemon de Microduck.
- Riesgo de alucinación no aplicable a este tipo de modelo; sí existe riesgo de comportamientos inesperados en hardware real si las condiciones del entorno difieren de las de entrenamiento.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia pública de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Proyecto Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (referenciado en la model card)
