# HashtagRobotics/tag-quadruped-policies

## Resumen

`HashtagRobotics/tag-quadruped-policies` es una coleccion de 43 politicas de locomocion y movimiento para **#TAG Quadruped**, un perro robot de codigo abierto con un brazo SO-101 montado en el lomo, disenado por Hashtag Robotics sobre servos Feetech STS3215 de bajo coste. Cada politica es una red neuronal pequena en formato ONNX (menos de 1 MB por fichero) que transforma las lecturas de los sensores del propio robot en consignas de servo a 50 Hz.

El problema que resuelve es el control de bajo nivel de un cuadrupedo de bajo coste: en lugar de disenar controladores clasicos para cada gait, el repositorio entrega politicas entrenadas por refuerzo (PPO) en simulacion con MuJoCo y mjlab, cubriendo desde marcha y giro hasta acrobacias como handstand, apoyo en tres patas o danza. Su relevancia actual radica en que el robot completo y su pila de simulacion son abiertos y reproducibles, y las politicas se distribuyen en un formato (ONNX) pensado para ejecutarse embebido con muy pocos recursos.

Un caveat capital: se trata de politicas **solo de simulacion**. Todos los videos y metricas del repositorio provienen de MuJoCo y ninguna politica ha sido ejecutada todavia en un robot fisico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales pequenas (politicas de control) entrenadas con reinforcement learning (PPO); arquitectura interna no detallada en la model card |
| Parametros totales | No disponible (tamano del fichero ONNX inferior a 1 MB por politica; el repo completo ocupa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las politicas operan sobre observaciones por paso en tiempo real, no tienen ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada politica es una red neuronal ligera exportada a ONNX que implementa un bucle de control reactivo: recibe como entrada las observaciones del robot (sensores propios) y emite objetivos de posicion para los servos a una frecuencia de 50 Hz. El entrenamiento se realizo mediante aprendizaje por refuerzo con PPO en entornos simulados con MuJoCo, usando el framework mjlab, tal como reflejan las etiquetas del repositorio (reinforcement-learning, ppo, mujoco, mjlab, simulation).

El repositorio agrupa 43 politicas especializadas por tarea: marcha (`walk`), giro (`spin`), sentarse/tumbarse/levantarse (`sitstand`), patadas con pata derecha e izquierda (`kick_right`, `kick_left`), dar la pata (`paw`), saludo (`wave`), reverencia (`bow`), baile (`dance`), alcanzar el suelo (`ground_pick`), flexiones (`pushup`), marcha en terreno irregular (`walk_rough`), sigilo (`sneak`), marcha y levantada (`velstand`), marcha en arena (`walk_sand`), apoyo en patas traseras (`rear`), pino (`handstand`), marcha a tres patas (`tripod`), marcha en pendiente (`walk_hill`), marcha suave (`walk_soft`) y gateo (`crawl`), ademas de variantes adicionales hasta completar las 43. No se documenta el numero de pasos de entrenamiento, la composicion exacta de los dominios aleatorizados ni si hubo fases posteriores de ajuste.

El hardware objetivo, #TAG Quadruped, emplea servos Feetech STS3215 de bajo coste y monta un brazo SO-101 en el lomo; la model card no detalla como interactuan las politicas de locomocion con dicho brazo.

## Capacidades

- Generacion de consignas de control de locomocion para un cuadrupedo de 4 patas a 50 Hz a partir de observaciones de sensores.
- Repertorio de 43 comportamientos entrenados: marcha, giro, crawl, sneak, marcha suave, marcha en terreno irregular, arena y pendiente.
- Habilidades de transicion postural: sentarse, tumbarse, levantarse, levantarse tras caminar y apoyo en patas traseras.
- Acrobacias y gestos: handstand, apoyo en tres patas, patadas izquierda/derecha, dar la pata, saludo, reverencia, flexiones, baile y alcanzar el suelo.
- Ejecucion embebible: modelos ONNX de menos de 1 MB, aptos para hardware con recursos limitados.
- Integracion con el entorno de simulacion MuJoCo/mjlab para validacion y entrenamiento.
- Sin soporte de tool calling, agentes, razonamiento simbolico, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Simulacion de controladores en MuJoCo: cargar cualquiera de las politicas ONNX en mjlab para reproducir los comportamientos (marcha, handstand, tripod) y validar la pila de control antes de pasar al hardware.
- Educacion e investigacion en robotica: usar el repertorio como banco de pruebas reproducible para comparar tecnicas de RL (PPO) y estudiar transferencia sim-a-real en un robot de bajo coste.
- Prototipado de robots cuadrupedos DIY: el perro robot #TAG con servos Feetech STS3215 permite construir una plataforma open source y emplear las politicas como base de partida para control basico.
- Demostraciones y contenido divulgativo: las 43 habilidades (danza, saludo, baile, flexiones) sirven para grabar demos en simulacion sin riesgo fisico.
- Investigacion en acrobacias y locomocion en terrenos: comparar `walk_rough`, `walk_sand`, `walk_hill` y `crawl` para estudiar robustez en dominios distintos dentro del simulador.
- Desarrollo de aplicaciones con el brazo SO-101: usar las politicas de postura (por ejemplo `ground_pick` o `tripod`) como estados base sobre los que coordinar maniobras de manipulacion, aunque la model card no documenta esa integracion.
- Evaluacion de despliegue embebido: probar la latencia y el consumo de los ficheros ONNX (<1 MB) en microcontroladores o SBC con inferencia de 50 Hz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que todas las metricas y videos proceden de MuJoCo y no de un robot fisico.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula en GPU; con ficheros ONNX de menos de 1 MB por politica, la inferencia es viable en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna puede ejecutar las politicas a 50 Hz. Para entrenamiento con PPO en MuJoCo/mjlab se requerira, en general, una GPU (no se especifica en la informacion disponible).
- Cabe en GPU de consumo: si, y tambien en microcontroladores o SBC (Raspberry Pi, etc.) por el tamano inferior a 1 MB de cada modelo.
- Opciones de despliegue: ONNX Runtime (libreria declarada: `onnx`); simulacion en MuJoCo/mjlab.
- Latencia y throughput estimados: no disponibles; el requisito de control es de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- **Solo simulacion**: todos los resultados y videos provienen de MuJoCo; ninguna politica ha sido probada en un robot fisico, por lo que la transferencia sim-a-real es una incognita.
- Riesgo de alucinacion: no aplica (no es un modelo de lenguaje), pero no se garantiza que las politicas generalicen fuera de los dominios de entrenamiento.
- No se documentan sesgos, limites de idioma ni de contexto textual porque el modelo no procesa lenguaje.
- Licencia Apache 2.0, permisiva para uso comercial y modificacion, con atribucion y conservacion de avisos.
- La model card no detalla arquitectura interna de cada politica, hiperparametros de entrenamiento, dominios de aleatorizacion ni metricas cuantitativas de rendimiento.
- Advertencia de produccion: no desplegar estas politicas en un robot fisico sin una validacion previa y sin mecanismos de seguridad, dado la ausencia de pruebas reales.

## Enlaces

- Hugging Face: https://huggingface.co/HashtagRobotics/tag-quadruped-policies
- Sitio de Hashtag Robotics: https://hashtagrobotics.tr
- Videos de simulacion (ejemplos): https://huggingface.co/HashtagRobotics/tag-quadruped-policies/resolve/main/media/walk.mp4 y https://huggingface.co/HashtagRobotics/tag-quadruped-policies/resolve/main/media/crowd_walk.mp4
