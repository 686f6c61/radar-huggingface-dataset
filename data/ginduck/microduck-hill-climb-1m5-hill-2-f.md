# GinDuck/microduck-hill-climb-1m5-hill-2-f

## Resumen

Microduck hill-climb 1m5 hill-2-f es un checkpoint de política de control obtenido mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal que genera comandos de articulación a 50 Hz para que el robot suba una rampa (hill climb) a máxima velocidad, completando cada episodio en torno a 1,4 segundos. Lo publica el usuario GinDuck bajo el framework de retos de la comunidad microduck-challenges.

El modelo se distribuye como un fichero ONNX con el normalizador de observaciones embebido, de modo que el usuario alimenta observaciones en crudo (61 dimensiones) y recibe 14 acciones. Se carga directamente en un slot de política del daemon del robot mediante `robotctl`, lo que lo hace desplegable en hardware real sin reentrenamiento. Pertenece a la segunda tanda de entrenamientos del autor (run "hill-2") y sigue una receta compartida por otro usuario de la comunidad (TheSauceman).

Su relevancia es acotada pero clara para quien trabaja con robótica de bajo coste y RL aplicado: demuestra un flujo completo de entrenamiento en simulación (mjlab) y transferencia a un cuadrúpedo real, con instrucciones de reproducción exactas (commit, seed, comando). No hay información sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para RL; red no descrita en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del microduck policy manifest) |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal (capas, activaciones, tamaño). Lo que sí se documenta es el pipeline de entrenamiento: la política se entrena con aprendizaje por refuerzo en simulación usando mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`), sobre la tarea `Mjlab-HillClimb1m5-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. El checkpoint publicado corresponde a la iteración 1500 de un entrenamiento configurado para 3000 iteraciones máximas, con 4096 entornos en paralelo y semilla 1.

El modelo opera como política perpetua a 50 Hz: recibe observaciones de 61 dimensiones y emite 14 acciones de forma continua hasta que se le indica lo contrario. El normalizador de observaciones está integrado en el propio `policy.onnx`, lo que simplifica la integración en el daemon. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: misma receta y misma semilla producen una política comparable, no idéntica. El objetivo de la tarea es la velocidad bruta de ascenso por la rampa manteniendo la línea.

## Capacidades

- Locomoción de ascenso por rampa (hill climb) a máxima velocidad, con episodios de aproximadamente 1,4 segundos.
- Control continuo a 50 Hz con 61 observaciones de entrada y 14 acciones de salida.
- Política perpetua: se ejecuta de forma indefinida hasta que se descarga o se reemplaza.
- Mantenimiento de trayectoria ("holds its line") durante el ascenso.
- Despliegue directo en el robot microduck mediante `robotctl policy load <slot>`.
- Normalización de observaciones embebida, sin preprocesado externo.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de visión o audio: es un controlador motor especializado.

## Casos de uso

- Investigación en RL aplicado a robótica: servir como checkpoint de referencia para comparar recetas de entrenamiento en la tarea HillClimb1m5 dentro de microduck-challenges.
- Benchmark de la comunidad Microduck Arena: evaluar y comparar el tiempo de ascenso (~1,4 s) frente a otras políticas del leaderboard.
- Validación de transferencia sim-a-real: cargar la política en un microduck físico y comprobar si el comportamiento entrenado en mjlab se mantiene en hardware.
- Base para fine-tuning: partir de este checkpoint y ajustar la recompensa para priorizar estabilidad o eficiencia energética en lugar de velocidad bruta.
- Docencia en robótica de bajo coste: demostrar un ciclo completo de entrenamiento con 4096 entornos, exportación a ONNX y despliegue con `robotctl`.
- Pruebas de integración del daemon: usar el manifest schema 2 y el ONNX como caso de prueba del sistema de slots de política del robot.
- Reproducción de experimentos: reejecutar el comando documentado con la misma semilla para estudiar la varianza entre políticas comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento documentado es cualitativo y específico de la tarea: cada ascenso se completa en aproximadamente 1,4 segundos. No hay métricas de recompensa, tasa de éxito ni comparación numérica con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no aplica para inferencia en el robot; el despliegue se realiza mediante ONNX en la computadora que ejecuta el daemon microduck. Para reentrenamiento, la receta usa 4096 entornos en paralelo, lo que requiere una GPU de gama alta (modelo concreto no disponible).
- Cabe en GPU de consumo: probablemente sí para inferencia dada la naturaleza de política de control, pero no está confirmado en la información disponible.
- Opciones de despliegue: `robotctl policy load <slot>` sobre el daemon microduck; el artefacto es `policy.onnx` con normalizador embebido.
- Latencia y throughput: frecuencia de control de 50 Hz; no se documentan latencias de inferencia ni throughput medido.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck hill-climb 1m5 hill-2-f (este) | Política RL (ONNX) | 61 obs / 14 acciones a 50 Hz | Ascenso de rampa a máxima velocidad | no disponible | Hugging Face, 27 descargas |
| Otros checkpoints de microduck-challenges | Políticas RL | no disponible | Tareas del benchmark microduck | no disponible | Repositorio de retos de Pollen Robotics |
| Políticas de locomotion de cuadrúpedos comerciales | Políticas RL propietarias | no disponible | Locomoción general | propietaria | no públicas |

No se dispone de datos numéricos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo resuelve la tarea de ascenso por rampa; no es un modelo general ni un modelo de lenguaje.
- Sin licencia declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no es bit a bit reproducible entre máquinas.
- Sin información sobre arquitectura ni parámetros: dificulta auditar el modelo o estimar su coste computacional.
- Riesgo de fallo en transferencia sim-a-real: no se documentan tasas de éxito en hardware físico ni condiciones de evaluación.
- Sin datos de sesgos, robustez ante perturbaciones ni comportamiento fuera de la distribución de entrenamiento.
- Solo probado, según la model card, en el entorno de la tarea HillClimb1m5; no hay garantías en otras rampas o superficies.
- El modelo depende del daemon microduck y del manifest schema 2; cambios de versión del daemon podrían romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-hill-climb-1m5-hill-2-f
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Aplicación QuackPack (leaderboard y replays): https://www.imundo.ch/quackpack/
