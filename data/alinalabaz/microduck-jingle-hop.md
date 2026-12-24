# alinalabaz/microduck-jingle-hop

## Resumen

MicroDuck Jingle Hop es una política de control robótico en formato ONNX desarrollada por el usuario alinalabaz como entrada para el concurso "MicroDuck Got a Talent" de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje, sino una red neuronal pequeña (792 kB) que controla un coro de siete robots pato simulados que cantan "Jingle Bells" en tres voces mientras bailan al ritmo de la canción. El modelo fue entrenado desde cero mediante PPO en el entorno de entrenamiento que publica Pollen Robotics, sin cargar pesos de terceros.

La política recibe 61 observaciones y produce 14 acciones, con tres capas ocultas de 512, 256 y 128 unidades y un normalizador de observaciones integrado. Es de uso exclusivamente simulado: el autor advierte explícitamente que no sirve como controlador para un robot real. Su relevancia radica en mostrar el ecosistema de políticas robóticas ligeras para simulación y benchmark dentro de la Microduck Arena, un espacio comunitario de evaluación de controladores.

La ficha describe una política especializada en una coreografía concreta de aproximadamente 20 segundos, con métricas de estabilidad y precisión medidas en el simulador de la Arena. No hay información sobre idiomas, cuantización ni benchmarks de lenguaje, ya que no es un modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully connected con 3 capas ocultas (512, 256, 128 unidades) y normalizador de observaciones integrado |
| Parametros totales | No disponible (archivo ONNX de 792 kB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es modelo de lenguaje; entrada de 61 observaciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa pequeño con entrada de 61 observaciones y salida de 14 acciones. Las tres capas ocultas tienen 512, 256 y 128 unidades, y el normalizador de observaciones está integrado en el propio grafo ONNX. El archivo pesa 792 kB. El modelo controla un robot pato simulado en el entorno de la Arena y se aplica de forma idéntica a los siete patos del coro, cada uno con su propia curva de profundidad y de cabeza definida en `timeline.json`.

El entrenamiento se realizó desde cero con PPO sobre el entorno `microduck_challenges.got_a_talent` de Pollen Robotics (commit `5cee942`), con 4096 patos simulados, 3000 iteraciones y aproximadamente una hora en una GPU. La modificación clave respecto al entorno original es la del comando: en lugar de una orden binaria de "sentarse" o "levantarse", el número que lee la política (`twist[0]`) es la profundidad de sentadilla objetivo en tiempo real, de 0 (de pie) a 1 (sentado), con rampas a distintas velocidades y rebotes de 0,8 a 2,5 por segundo. La recompensa de quietud solo se computa cuando el objetivo está en reposo, y la recompensa de subida solo cuando el tronco está por debajo del objetivo. El comando de cabeza (cabeceo, inclinación, guiñada y alabeo) se mantiene sin cambios. Se entrenaron dos semillas y se compararon replayando la actuación en el simulador de la Arena; la semilla 2, iteración 2999, fue la más estable.

## Capacidades

- Control de postura de sentadilla con profundidad variable entre 0 y 1, siguiendo curvas de profundidad objetivo.
- Seguimiento de rebotes rítmicos a frecuencias de 0,8 a 2,5 por segundo, aunque con menor amplitud que la solicitada.
- Control de cabeza: cabeceo (neck pitch, head pitch), guiñada (yaw) y alabeo (roll).
- Ejecución de coreografías sincronizadas de ~20 segundos para un coro de siete patos.
- Coordinación multi-agente sincronizada: los siete patos ejecutan la misma política con guiones temporales distintos.
- Coreografía de "Jingle Bells" en tres voces (melodía, tercera y bajo) con baile de sentadillas al ritmo.
- Uso exclusivamente en simulación; no es un controlador para robot real.
- No soporta tool calling, agentes, generación de texto, código, matemáticas ni visión.

## Casos de uso

- Investigación en control robótico simulado: la política sirve como caso de estudio de PPO aplicado a tareas de postura y sincronización rítmica en un entorno de benchmark reproducible (Microduck Arena).
- Evaluación comparativa dentro de la Arena: los participantes pueden contrastar políticas especializadas en coreografías concretas frente a políticas generalistas de caminar o sentarse.
- Demostraciones de robótica de entretenimiento: el modelo puede ejecutar una actuación completa de ~20 segundos con siete agentes coordinados en un simulador para vídeos o divulgação.
- Aprendizaje de técnicas de recompensa basada en objetivos continuos: el caso muestra cómo sustituir un comando binario por un objetivo continuo de profundidad y condicionar las recompensas al reposo del objetivo y a la altura del tronco.
- Desarrollo de curricula de coreografías: el archivo `timeline.json` demuestra cómo componer curvas de profundidad y de cabeza por agente para producir secuencias sincronizadas.
- Reproducción y verificación de entrenamiento: el repositorio proporciona los hiperparámetros y commits necesarios para reproducir la política y medir la estabilidad de los patos en el simulador.
- Referencia para pipelines de exportación ONNX de políticas de pequeño tamaño (sub-megabyte) integradas en simuladores robóticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar en la información disponible. El autor reporta métricas medidas en el simulador de escena de la Arena con siete patos durante 20 segundos:

| Metrica | Valor |
|---|---|
| Caídas de patos | Ninguna |
| Inclinación máxima de un pato | 11 grados |
| Desviación final respecto a la marca | 8 a 9 cm |
| Rotación final respecto a la marca | 0 a 23 grados |
| Distancia mínima entre dos patos | 26 cm (centro a centro; inicio 31 cm) |

## Requisitos de hardware

- No aplica VRAM de GPU para inferencia de lenguaje; el modelo es un archivo ONNX de 792 kB y puede ejecutarse en CPU sin problemas.
- El entrenamiento se realizó con 4096 patos simulados en paralelo y aproximadamente una hora en una GPU única, aunque el autor no especifica el modelo de GPU.
- Al ser una red muy pequeña, la inferencia es viable en cualquier hardware con soporte ONNX, incluido CPU de portátil o Raspberry Pi.
- Opciones de despliegue: runtime ONNX dentro del simulador de la Microduck Arena (la librería `microduck`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que son orientados a modelos de lenguaje.
- No se dispone de datos de latencia ni throughput publicados; al tratarse de una red de tres capas con 512-256-128 unidades, la inferencia es del orden de sub-milisegundo en CPU.

## Comparativa con modelos similares

No hay modelos comparables identificables en la información proporcionada. Las políticas del entorno Microduck Arena de otros participantes no se documentan en la ficha del autor; el único material mencionado es el entorno de referencia de Pollen Robotics `microduck_challenges` (tarea `got_a_talent` de sentarse/levantarse), pero no es una política publicada con la que comparar métricas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| MicroDuck Jingle Hop | No disponible (ONNX 792 kB) | No aplica | Apache 2.0 | Disponible |
| Otras políticas de Microduck Arena | No disponible | No aplica | No disponible | No disponible |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor advierte explícitamente que no es un controlador para un robot real.
- La política sigue un rebote de dos por segundo a aproximadamente la mitad de la profundidad solicitada.
- Sostiene profundidades hasta aproximadamente la mitad del recorrido, pero no entre ese punto y el asiento: si se le pide esa zona intermedia, baja hasta el asiento.
- La coreografía está escrita en torno a estas dos limitaciones, por lo que otros usos fuera de la actuación diseñada no están validados.
- No soporta lenguaje natural, ni tool calling, ni visión: cualquier aplicación fuera de control robótico simulado de la coreografía descrita no es viable.
- Sin datos de sesgo lingüístico o cultural, ya que no es un modelo de texto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero al tratarse de una política entrenada por el autor sobre el entorno de Pollen Robotics, conviene verificar los términos del entorno y del concurso de la Microduck Arena antes de reutilizarla.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, además de un tamaño de repo de 0.0 GB; la validación comunitaria es inexistente.
- No se han publicado resultados de benchmarks estándar ni métricas de generalización fuera del simulador de la Arena.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-jingle-hop
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entorno de entrenamiento de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges
- Pollen Robotics (organización): https://huggingface.co/pollen-robotics
