# HashtagRobotics/tag-quadruped-policies

## Resumen

HashtagRobotics/tag-quadruped-policies es un paquete de 13 políticas de locomoción y movimiento para #TAG Quadruped, un robot cuadrúpedo de código abierto con un brazo SO-101 montado en el lomo, disenado por Hashtag Robotics alrededor de servos Feetech STS3215 de bajo coste. Cada política es una red neuronal pequena en formato ONNX (menos de 1 MB) que convierte las lecturas de los sensores del propio robot en consignas para los servos a 50 Hz.

El paquete cubre tareas de locomoción (caminar, girar, caminar agachado), recuperación tras caída, gestos y maniobras (dar la pata, saludar, hacer la reverencia, bailar, flexiones, tocar el suelo con la pinza) y patadas a un balón. Todas las políticas comparten una pose de reposo, una escala de acción y un núcleo de observación comunes, lo que permite a un controlador cambiar entre ellas mientras el robot está de pie o caminando.

Es relevante porque demuestra un flujo de trabajo completo de refuerzo (PPO en simulación MuJoCo/mjlab) empaquetado como artefactos ONNX ligeros y desplegables, con métricas de evaluación publicadas tanto en robot nominal como perturbado. Advertencia importante: todo el contenido es exclusivamente de simulación; ninguna política se ha ejecutado todavía en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no disponible el detalle de capas); entrenada con PPO en simulación MuJoCo/mjlab |
| Parametros totales | No disponible (cada política ocupa menos de 1 MB en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control reactiva, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (artefactos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Frecuencia de control | 50 Hz (consignas a servos) |
| Número de políticas | 13 |
| Hardware objetivo | #TAG Quadruped con servos Feetech STS3215 y brazo SO-101 |
| Tamaño del repositorio | 0.0 GB (artefactos por debajo de 1 MB cada uno) |

## Arquitectura y entrenamiento

El paquete agrupa 13 políticas independientes de control, cada una entrenada mediante refuerzo con el algoritmo PPO en simulación sobre MuJoCo y mjlab. Cada política mapea las observaciones de los sensores del robot (estado de las articulaciones, velocidad, etc., según el núcleo de observación compartido) a objetivos de servo a 50 Hz. No se documenta en la model card el número exacto de capas, neuronas ni el número de pasos de entrenamiento.

La innovación principal es de ingeniería de despliegue: todas las políticas comparten una pose de reposo, una escala de acción y un núcleo de observación comunes, de modo que un controlador de alto nivel puede conmutar entre ellas en caliente mientras el robot permanece de pie o camina. La card describe un ciclo de recuperación: tras una caída, la política `standup` levanta el robot (con ayuda del brazo) y después `walk` retoma la marcha. La evaluación se reporta en dos condiciones, robot nominal y robot perturbado, con métricas concretas por política (errores de velocidad, tasas de éxito, empujones de 1.0 m/s).

## Capacidades

- Locomoción: `walk` trota hacia delante, atrás y lateralmente hasta 0.35 m/s, gira sobre el sitio y se queda quieto con consigna cero.
- Giro rápido: `spin` gira sobre el sitio a 1.8 rad/s (unos 100 grados por segundo).
- Locomoción sigilosa: `sneak` camina agachado, unos 4 cm más bajo que `walk`, hacia delante, atrás y girando (no lateralmente).
- Cambios de postura: `sitstand` se pone de pie, se sienta y se tumba bajo consigna, y se vuelve a levantar.
- Recuperación tras caída: `standup` se levanta desde cualquier caída con ayuda del brazo.
- Manipulación con patas: `kick_right` y `kick_left` lanzan un balón situado delante de la pata delantera correspondiente a unos 1.1 m/s (no detectan el balón).
- Gestos: `paw` (sentarse y dar la pata), `wave` (saludar sobre tres patas), `bow` (reverencia de juego), `dance` (baile con las cuatro patas apoyadas), `pushup` (dos flexiones).
- Brazo: `ground_pick` se inclina, toca el suelo con la pinza y vuelve a subir (todavía no agarra nada).
- Conmutación en caliente entre políticas gracias a la pose, escala y observaciones compartidas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas o multimodales.

## Casos de uso

- Investigación en locomoción cuadrúpeda: usar `walk` y `sneak` como referencia reproducible en MuJoCo para comparar algoritmos de RL o ajustar recompensas, gracias a las métricas publicadas de error de velocidad y resistencia a empujones.
- Desarrollo de controladores jerárquicos: integrar las 13 políticas en un controlador de alto nivel que conmute entre ellas en marcha, aprovechando la pose, escala y observaciones compartidas.
- Demostraciones y robótica educativa: secuencias de gestos (`paw`, `wave`, `bow`, `dance`, `pushup`) para exhibiciones con el robot #TAG Quadruped en ferias o aulas.
- Pruebas de robustez: evaluar la recuperación tras caída con `standup` (24 de 24 caídas en nominal, mediana 0.64 s) en escenarios con perturbaciones.
- Fútbol robótico de bajo coste: las patadas `kick_right` y `kick_left` (39-40 de 40 aciertos en simulación) sirven como base para pruebas de tiro en entorno simulado antes de portar a hardware.
- Validación de tuberías de despliegue ONNX en robótica: los artefactos por debajo de 1 MB a 50 Hz permiten probar inferencia embebida y medir latencias en placas de bajo consumo.
- Prototipado de manipulación con el brazo SO-101: `ground_pick` sirve de punto de partida para añadir agarre en versiones futuras.

## Benchmarks y rendimiento

La model card publica métricas de evaluación en simulación MuJoCo (robot nominal y robot perturbado):

| Política | Qué hace | Prueba: robot nominal | Prueba: robot perturbado |
|---|---|---|---|
| `walk` | Trote hasta 0.35 m/s, giro en el sitio, quieto a consigna cero | Error de velocidad hasta 0.01 m/s, sin caídas, aguanta empujones de 1.0 m/s | Error de velocidad hasta 0.07 m/s, sin caídas, aguanta empujones de 1.0 m/s |
| `spin` | Giro rápido a 1.8 rad/s | Error de tasa de giro hasta 0.14 rad/s, sin caídas | Error de tasa de giro hasta 0.30 rad/s, sin caídas |
| `sitstand` | De pie, sentado y tumbado bajo consigna | 8 de 8 cambios de postura | 8 de 8 cambios de postura |
| `standup` | Levantarse desde cualquier caída con ayuda del brazo | 24 de 24 caídas, mediana 0.64 s | 24 de 24 caídas, mediana 0.76 s |
| `kick_right` | Patada a balón delante de la pata delantera derecha, ~1.1 m/s | 39 de 40 patadas, balón a 1.2 m/s | 40 de 40 patadas, balón a 1.1 m/s |
| `kick_left` | Patada espejo con la pata delantera izquierda | 40 de 40 patadas, balón a 1.2 m/s | 40 de 40 patadas, balón a 1.1 m/s |
| `paw` | Sentarse y dar la pata | 6 de 6 ejecuciones | 6 de 6 ejecuciones |
| `wave` | Saludar sobre tres patas | 8 s sin caída | 8 s sin caída |
| `bow` | Reverencia de juego y volver a ponerse de pie | 6 de 6 ejecuciones | 6 de 6 ejecuciones |
| `dance` | Baile con las cuatro patas apoyadas | 8 s sin caída | 8 s sin caída |
| `ground_pick` | Tocar el suelo con la pinza y volver a subir | 6 de 6 ejecuciones | 6 de 6 ejecuciones |
| `pushup` | Dos flexiones | 6 de 6 ejecuciones | 6 de 6 ejecuciones |
| `sneak` | Caminar agachado ~4 cm más bajo | Error de velocidad hasta 0.02 m/s, sin caídas, aguanta empujones de 1.0 m/s | Error de velocidad hasta 0.06 m/s, sin caídas, aguanta empujones de 1.0 m/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada política ONNX ocupa menos de 1 MB, por lo que el consumo de memoria es mínimo (del orden de megas) y cabe en cualquier CPU o microcontrolador con soporte ONNX.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna puede ejecutar la inferencia a 50 Hz. No se documentan requisitos de A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, y también en CPU embebida; no se especifican modelos concretos de placa.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en el ordenador de control o en la placa del robot; el entrenamiento y la evaluación se realizan en MuJoCo/mjlab.
- Latencia y throughput estimados: la frecuencia de control es de 50 Hz (20 ms por paso); no se publican latencias medidas de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El paquete es específico del robot #TAG Quadruped y no se documentan alternativas de otros autores con las que compararlo (parámetros, contexto, rendimiento o licencia).

## Limitaciones y advertencias

- Exclusivamente simulación: ninguna política se ha ejecutado en un robot físico; los resultados en MuJoCo no garantizan transferencia al hardware real.
- Las patadas no detectan el balón: `kick_right` y `kick_left` asumen que el balón está en una posición fija delante de la pata; no hay percepción visual.
- `ground_pick` no agarra nada: solo toca el suelo con la pinza; la manipulación con agarre no está implementada.
- `sneak` no soporta desplazamiento lateral.
- Sin capacidades lingüísticas, de razonamiento ni multimodales; no es un modelo de propósito general.
- No se documentan sesgos ni riesgos de alucinación por tratarse de un modelo de control, pero sí existe el riesgo de fallo de la política ante perturbaciones fuera del rango evaluado (empujones superiores a 1.0 m/s, terrenos no simulados).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia antes de integrarlo en producto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/HashtagRobotics/tag-quadruped-policies
- Hashtag Robotics: https://hashtagrobotics.tr
- Vídeos de demostración (en el repositorio): media/crowd_walk.mp4, media/walk.mp4, media/spin.mp4, media/kick_right.mp4, media/kick_left.mp4, media/paw.mp4, media/wave.mp4, media/bow.mp4, media/dance.mp4, media/ground_pick.mp4, media/pushup.mp4, media/sneak.mp4
