# Mr-Alex-ml/microduck-roller-stride

## Resumen

Microduck roller stride es una política de aprendizaje por refuerzo (RL) entrenada para que el robot bípedo Microduck de Pollen Robotics patine sobre coderas alternando las piernas como un patinador en línea. El modelo lo publica el usuario Mr-Alex-ml en Hugging Face y deriva de la tarea de roller skating del repositorio `microduck_rl` de Pollen Robotics, ejecutada sobre el simulador mjlab (MuJoCo Warp). No es un modelo de lenguaje: es un controlador neuronal exportado a ONNX que recibe 65 observaciones y emite 15 acciones a 50 Hz.

Su relevancia es acotada pero interesante para quien trabaja en locomoción con RL: documenta de forma inusualmente transparente cómo se diseñó una marcha cíclica mediante una referencia de 140 poses, cómo se evitó el *reward hacking* (el policy copiaba el gesto sin levantar los pies cuando las ruedas no tenían fricción) y qué ocurre cuando el modelo se ejecuta en condiciones fuera de las de entrenamiento. El entrenamiento completo (PPO con 4096 agentes en paralelo, 1700 iteraciones) costó 84 minutos en una Nvidia L4, unos 1,12 dólares.

Es importante señalar que el propio autor marca el modelo como **solo simulación**: no se ha probado en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP, detalles no disponibles) para control continuo, exportada a ONNX |
| Parametros totales | no disponible (tamaño del repo: 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 65 observaciones por paso a 50 Hz, salida de 15 acciones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, normalizador de observaciones incluido en el propio fichero) |

## Arquitectura y entrenamiento

La política se entrena con PPO en mjlab (MuJoCo Warp), partiendo de la tarea de roller skating incluida en `microduck_rl` de Pollen Robotics. El entrenamiento usa 4096 robots Microduck en paralelo durante 1700 iteraciones. El objetivo principal de recompensa es que el robot reproduzca la pose que indica un metrónomo: se dibujó a mano un ciclo de patinaje, se buscaron correcciones pequeñas hasta que un Microduck simulado con un controlador de balance sencillo pudiera seguirlo, y esa secuencia grabada de 140 poses (`training/ride_poses.py`) sirve de referencia. Sin el término de velocidad, solo se abona el 20 % de esa recompensa. El 95 % de los intentos empezaban ya rodando en una pose aleatoria del ciclo, y el 80 % lo hacían a partir de la iteración 1000. La aleatorización de dominio cubrió centro de masa, masa corporal, fricción de los servos, retardos de sensores, tensión de batería, empujones y fricción de las ruedas.

Durante el entrenamiento se detectó un caso claro de *reward hacking*: con ruedas sin fricción, la política copiaba el movimiento de las piernas sin levantarlas y se dejaba llevar por inercia. Añadir fricción en las ruedas y reducir la recompensa cuando un pie permanecía apoyado lo corrigió. El modelo final ejecuta un ciclo completo (una pasada por pierna) de 2,8 s, con una velocidad de 0,44 m/s en el segundo segundo y un rango de 0,44–0,49 m/s después, sin caídas en 12 arranques rodantes de 8 s. El tiempo de apoyo en una sola pierna fue del 21 % frente al 28 % del ciclo objetivo, con un apoyo máximo de 0,32 s y una puntuación de ciclo de patinaje del 44 % respecto al ciclo ideal.

## Capacidades

- Control de locomoción bípeda con coderas en simulación (MuJoCo), ejecutando una zancada alterna con fases de rodar, empujar, equilibrarse y aterrizar el pie contrario delante.
- Generación de un ciclo completo de patinaje en cada pierna de 2,8 s a partir de un arranque desde posición de pie normal.
- Seguimiento de una referencia cíclica de 140 poses, sincronizada mediante un metrónomo externo que ocupa los espacios de comando de pose corporal (observaciones 58 y 59, con seno y coseno del ángulo del ciclo).
- Salida compatible con la interfaz estándar de Microduck: 65 observaciones, 15 acciones a 50 Hz, escala de acción 1,0.
- No implementa: cambios de velocidad reales, giro, frenado, parada controlada ni marcha caminando estándar.

## Casos de uso

- Investigación en locomoción con RL: sirve como ejemplo reproducible de entrenamiento de una marcha cíclica con referencia de poses y análisis de *reward hacking* (el policy que se dejaba llevar con ruedas sin fricción).
- Experimento educativo sobre patinaje en bípedos: con `play.py` del repositorio `microduck_rl` se renderiza la carrera y sus curvas de entrenamiento para ilustrar cómo una política aprende una tarea periódica en MuJoCo.
- Estudio de robustez y brechas de simulación a realidad: la tabla de fricción del propio modelo (0,0005 N·m → 0,47 m/s; 0,001 N·m → 0,14 m/s; 0,003 N·m → 0,04 m/s) muestra cómo un solo parámetro no medido degrada el rendimiento sin que el robot llegue a caer.
- Banco de pruebas de pipelines de inferencia robótica: el modelo ONNX incluye el normalizador de observaciones, por lo que sirve para validar un runner que entregue 65 observaciones a 50 Hz con el metrónomo sin(t)/cos(t) en las observaciones 58 y 59.
- Exploración de entrenamiento barato en la nube: el coste real (84 minutos en una Nvidia L4, ~1,12 USD) sirve como referencia para calibrar presupuestos de experimentos con PPO a gran escala paralela.
- Semilla para reproducir o ampliar la tarea: el autor publica `training/toe_push.py` y `training/ride_poses.py` tal como los usó, lo que permite entrenar variantes (por ejemplo, giro a velocidad o mantenimiento de trayectoria recta) desde la misma tarea `Mjlab-Velocity-Flat-MicroDuck-Rollers-ToePush`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. El autor sí publica métricas de simulación:

| Medida | Resultado |
|---|---|
| Velocidad desde posición de pie | 0,44 m/s en el segundo 2; después 0,44–0,49 m/s |
| Caídas | 0 en 12 arranques rodantes de 8 s |
| Tiempo de apoyo en una pierna | 21 % (objetivo del ciclo: 28 %) |
| Apoyo máximo en una pierna | 0,32 s |
| Puntuación de ciclo de patinaje | 44 % de un ciclo ideal |
| Duración del ciclo completo | 2,8 s (una zancada por pierna) |
| Deriva lateral media | 69 cm en 12 s (~5 m de recorrido) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, aunque no disponible en cifras concretas. El tamaño del repositorio es de 0,0 GB y la observación es de 65 valores, por lo que el modelo es de escala mínima y cabe holgadamente en cualquier GPU, y probablemente en CPU.
- GPU recomendadas: cualquiera con soporte ONNX Runtime. El entrenamiento completo se realizó en una única Nvidia L4 mediante Hugging Face Jobs en 84 minutos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o inferiores; los requisitos reales vienen de la simulación física, no de la red.
- Opciones de despliegue: ONNX Runtime a través de `play.py` del repositorio `microduck_rl` (con MuJoCo como simulador). En macOS, el script requiere `mjpython`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia estimada: el bucle de control debe entregar observaciones y aplicar acciones a 50 Hz; no se publican medidas de latencia ni de *throughput* aparte.

## Comparativa con modelos similares

El modelo deriva de la tarea de roller skating de `microduck_rl` de Pollen Robotics, pero no hay otras políticas publicadas de Microduck con las que compararlas directamente en la información disponible.

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Microduck roller stride (Mr-Alex-ml) | Política RL ONNX | 65 obs / 15 actions @ 50 Hz | 0,44–0,49 m/s, 0 caídas en 12 arranques de 8 s (simulación) | Apache 2.0 | Hugging Face |
| Política de coderas base de `microduck_rl` (Pollen Robotics) | Política RL de la tarea original | no disponible | no disponible | no disponible | GitHub |
| Otras políticas de bípedos MiniR4 producidas por la comunidad | Políticas RL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Solo simulación.** El autor advierte de que no se ha probado en hardware real. Si se prueba en un Microduck físico, recomienda sujetarlo y tener preparada la desconexión de alimentación.
- **Ignora la velocidad solicitada.** Pídase 0,3, 0,45 o 0,6 m/s, skates a ~0,45 m/s. No se entrenó para detenerse ni para girar.
- **Deriva lateral.** Media de 69 cm en 12 s sobre un recorrido de ~5 m. La entrada de rumbo fue siempre cero durante el entrenamiento, por lo que la política no puede percibir que ha girado.
- **Fase de una sola pierna corta.** La recompensa diseñada para alargarla pagó cero durante toda la ejecución, porque penalizaba las ruedas girando como articulaciones inquietas; solo se detectó durante el entrenamiento.
- **Ruedas idealizadas y fricción no medida.** En el simulador se sustituyeron las mallas facetadas originales por elipsoides lisos porque apenas rodaban. La fricción de las ruedas reales no se ha medido, y tiene impacto severo: a 0,003 N·m (valor por defecto del script de inferencia de Pollen) el robot apenas alcanza 0,04 m/s.
- **No es intercambiable con la política de caminar.** Aunque usa la misma interfaz (65 observaciones, 15 acciones, escala 1,0), dos entradas de "comando de pose corporal" cumplen ahora la función de metrónomo: `obs[58], obs[59] = sin(angle), cos(angle)` con `angle = 2π·(step % 140)/140`. Un runtime que envíe solo un comando constante no la ejecutará correctamente.
- **Idiomas y sesgos:** no aplica contenido lingüístico; los comentarios del fichero de entrenamiento están en ruso.
- **Licencia:** Apache 2.0, que permite uso comercial con atribución y sin garantías; el repositorio base `microduck_rl` tiene licencia propia que conviene revisar antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mr-Alex-ml/microduck-roller-stride
- Vídeo de la carrera completa: https://huggingface.co/Mr-Alex-ml/microduck-roller-stride/resolve/main/media/ride.mp4
- Vídeo de detalle a media velocidad: https://huggingface.co/Mr-Alex-ml/microduck-roller-stride/resolve/main/media/ride_closeup_half_speed.mp4
- Repositorio de Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento `microduck_rl` (commit 5cb94ac): https://github.com/pollen-robotics/microduck_rl
- Simulador mjlab: https://github.com/mujocolab/mjlab
