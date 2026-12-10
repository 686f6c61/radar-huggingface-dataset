# GinDuck/microduck-sprint-2m-sprint-2-b

## Resumen

microduck-sprint-2m-sprint-2-b es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El autor del checkpoint es el usuario GinDuck, que lo publica como parte de su "segundo sprint" de entrenamiento dentro de las competiciones de la Microduck Arena. No es un modelo de lenguaje: es una política de control motor que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, empaquetada como un grafo ONNX listo para cargarse en un slot de política del daemon del robot.

El checkpoint corresponde a la iteración 2750 de un entrenamiento con 4096 entornos paralelos, semilla 1, sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio microduck-challenges (rama race-2, commit b44f7ffc9). La receta de entrenamiento es compartida con otro autor de la comunidad (TheSauceman). La política es perpetua: ejecuta una marcha (gait) de forma continua hasta que se le indique lo contrario, y según la model card completa cada carrera en aproximadamente 1,2 segundos.

Su relevancia es acotada pero clara: sirve como referencia reproducible para quien quiera entrenar o comparar políticas de locomoción rápida en microduck, y como ejemplo de cómo se publican artefactos de RL en formato ONNX con normalizador de observaciones embebido para su despliegue directo en hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Checkpoint | 2750 |
| Semilla | 1 |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal (número de capas, anchura, tipo de activación). Lo que sí documenta es el pipeline de entrenamiento: se usó `mjlab-microduck 0.1.0` (commit 1efd853be) sobre la tarea `Mjlab-Sprint2m-MicroDuck`, con 4096 entornos simulados en paralelo, un máximo de 3000 iteraciones y semilla 1, registrando en TensorBoard bajo el nombre de run `sprint-2`. El entrenamiento comenzó el 2 de noviembre de 2026 y el checkpoint publicado corresponde a la iteración 2750, es decir, un estado ligeramente anterior al final del sprint.

Un detalle técnico relevante para el despliegue es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones crudas sin preprocesado adicional. El autor advierte explícitamente que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock`, semilla y configuración produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha (gait) continua para el robot microduck a partir de observaciones de 61 dimensiones.
- Política perpetua: se ejecuta de forma indefinida hasta que se le indique lo contrario, sin episodios autolimitados.
- Orientada a velocidad: la receta prioriza velocidad bruta y "se inclina hacia la carrera", completando cada carrera en aproximadamente 1,2 segundos según el autor.
- Despliegue directo: el normalizador de observaciones va embebido en el ONNX, por lo que acepta observaciones crudas del robot.
- Carga mediante el daemon: se integra en un slot de política con `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-b`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competiciones de la Microduck Arena: cargar la política en un slot y usarla como contrincante o referencia de velocidad en las carreras de la arena, ya que el autor la entrena específicamente para la tarea `Mjlab-Sprint2m-MicroDuck`.
- Baseline de locomoción rápida: servir como punto de comparación reproducible (mismo commit, misma semilla, mismo comando) para medir si una política propia mejora el tiempo de 1,2 segundos por carrera.
- Demostración de despliegue ONNX en hardware: ejemplo de extremo a extremo de cómo empaquetar una política de RL con normalizador embebido y manifiesto de esquema 2 para cargarla en un robot real.
- Investigación en sim-to-real: útil para estudiar cómo se transfiere una marcha entrenada con 4096 entornos en simulador (mjlab) al microduck físico.
- Docencia y talleres de RL aplicado a robótica: el repositorio microduck-challenges y este checkpoint permiten reproducir el pipeline completo de entrenamiento con `uv` y TensorBoard.
- Pruebas de integración del daemon: validar el flujo `robotctl policy load` y el consumo de manifiestos de política en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y específico de la tarea: la política completa cada carrera en aproximadamente 1,2 segundos. No hay cifras de recompensa, velocidad media, tasa de caídas ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se distribuye como un único `policy.onnx`, por lo que la huella es mínima y probablemente quepa en cualquier GPU consumer, aunque no se publica la cifra.
- GPU recomendadas: no disponible. Para el entrenamiento, la configuración documentada usa 4096 entornos paralelos, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar); el autor no especifica el hardware empleado.
- Cabe en GPU consumer: muy probablemente sí para inferencia, dado el tamaño del artefacto, pero no está confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El control opera a 50 Hz (periodo de 20 ms), pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

No disponible. La model card no menciona otras políticas comparables de la misma categoría, y no se dispone de datos de benchmarks ni de especificaciones de checkpoints alternativos para establecer una comparación rigurosa. La única referencia indirecta es que la receta de entrenamiento es compartida con TheSauceman, pero no se aportan métricas de su política.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una política de control motor, los sesgos relevantes serían de comportamiento (por ejemplo, preferencia por la velocidad sobre la estabilidad), pero no se documentan.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es que la política genere acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar si se permite uso comercial. Conviene contactar con el autor antes de cualquier uso en producción.
- Reproducibilidad: el propio autor advierte que el entrenamiento no es bit-reproducible entre máquinas; repetir el comando da una política comparable, no idéntica.
- Especificidad de hardware: la política está entrenada para el microduck concreto (61 observaciones, 14 acciones, 50 Hz); no es transferible a otro robot sin reentrenamiento.
- Estado del checkpoint: corresponde a la iteración 2750 de un máximo de 3000, por lo que no es el estado final del sprint.
- Madurez: 20 descargas y 0 likes en el momento de la consulta; es un artefacto de comunidad sin validación externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-b
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (leaderboards y replays): https://www.imundo.ch/quackpack/
