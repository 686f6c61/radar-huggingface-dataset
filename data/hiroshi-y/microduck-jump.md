# hiroshi-y/microduck-jump

## Resumen

microduck-jump es una política de control por refuerzo (reinforcement learning) para el robot bípedo microduck de Pollen Robotics, entrenada para ejecutar un salto vertical desde parado por encima de un pequeño obstáculo (un escalón de 6–12 mm o un bolígrafo tumbado) y aterrizar manteniéndose de pie. No es un modelo de lenguaje ni de visión: es un policy network exportado a ONNX que mapea 65 observaciones de propriocepción a 15 consignas de articulación a 50 Hz. Lo desarrolla hiroshi-y como proyecto personal no oficial, sin respaldo de Pollen Robotics.

La relevancia de esta ficha es acotada: se trata de un artefacto de robótica de código abierto bajo licencia Apache 2.0, con evaluación exclusivamente en simulación (MuJoCo Warp para entrenamiento y una réplica en CPU de MuJoCo con modelo de servo para validación). No se ha probado en un robot físico. El repositorio ocupa 0,1 GB e incluye los pesos ONNX, checkpoints reanudables de rsl_rl y las configuraciones de entrenamiento.

La versión recomendada es `v11/jump_v11_model_5250.onnx`, pensada para ejecutarse durante unos 1,5 s desde la pose de pie y luego ceder el control a la política `velstand.onnx` de Pollen Robotics, que devuelve el tronco a la posición erguida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal) exportada a ONNX; entrenada con PPO en rsl_rl sobre mjlab (MuJoCo Warp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 65 valores por paso a 50 Hz |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión de exportación) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia) y checkpoints `.pt` de rsl_rl (reanudación) |

Interfaz de la política (todas las versiones):

| Campo | Valor |
|---|---|
| Tarea | `Mjlab-Jump-Flat-MicroDuck` (código de entrenamiento no publicado) |
| Entrada | `obs [1, 65]`, layout `mouth-v1` |
| Salida | `actions [1, 15]`: objetivos articulares = pose por defecto + acción (escala de acción 0 en articulaciones de cabeza) |
| Frecuencia | 50 Hz |

Orden de observaciones (índices):

| Rango | Contenido |
|---|---|
| 0–2 | Velocidad angular del IMU |
| 3–5 | Gravedad proyectada |
| 6–20 | Posición articular menos pose por defecto |
| 21–35 | Velocidad articular, con un paso de política de retraso |
| 36–50 | Última acción |
| 51–63 | Comandos (twist, pose de cabeza, pose de cuerpo): todos a cero para el salto |
| 64 | Comando de boca (cerrada) |

Orden de articulaciones: `left_hip_yaw, left_hip_roll, left_hip_pitch, left_knee, left_ankle, neck_pitch, head_pitch, head_yaw, head_roll, mouth, right_hip_yaw, right_hip_roll, right_hip_pitch, right_knee, right_ankle`. La pose por defecto y otros detalles de exportación están en los metadatos de cada archivo ONNX.

## Arquitectura y entrenamiento

La política se entrena con PPO de rsl_rl dentro de mjlab (MuJoCo Warp), con 256 entornos en paralelo y episodios de 3 s, en CPU local. La aleatorización de dominio cubre el modelo de servo, el retraso de comandos, el voltaje de la batería, el centro de masa y el ruido de observación. Cada versión se reanuda desde una anterior: v11 parte de v7/5000 y se entrena mayoritariamente con escalones de 8–11 mm, con un coste de altura del tronco limitado a 6 cm.

La tarea de salto se escribió sobre `microduck_rl` (commit `29fe1f1a5`) como cambios locales que no se han publicado: el repositorio público de microduck_rl no contiene la tarea `Mjlab-Jump-Flat-MicroDuck`, por lo que reanudar desde un checkpoint `.pt` requiere ese código de entrenamiento no disponible. Los archivos ONNX, en cambio, son autónomos.

Un detalle técnico crítico: la velocidad articular de entrada está retrasada un paso de política en el entrenamiento. Un runner que alimente la velocidad actual en lugar de la del paso anterior degrada notablemente la política. Además, `velstand` usa la interfaz antigua de 61 a 14 (sin articulación de boca), por lo que no puede compartir manifiesto con estas políticas de 65 a 15.

## Capacidades

- Salto vertical desde parado por encima de un obstáculo de 6–12 mm (escalón o bolígrafo) colocado 8–12 mm por delante de la línea de los dedos; la política no ve el obstáculo.
- Aterrizaje y mantenimiento de la postura tras el salto, con el tronco en torno a 9,4 cm de altura (en cuclillas).
- Control de 15 articulaciones a 50 Hz con observaciones de IMU, gravedad proyectada, posiciones y velocidades articulares, última acción y comandos.
- Integración con la política `velstand` de Pollen Robotics para recuperar la altura erguida del tronco (de ≈ 9,8 a ≈ 11,4 cm) tras 1,5 s de salto.
- No incluye visión, lenguaje, tool calling ni razonamiento multi-paso; es una política de control motor pura.

## Casos de uso

- Investigación en locomoción bípeda: sirve como política de referencia para estudiar saltos desde parado en robots de patas pequeñas, con interfaz ONNX documentada y observaciones de 65 valores que facilitan reproducir el pipeline.
- Benchmark de entrenamiento con RL: el repositorio incluye checkpoints `.pt` y configuraciones `params/env.yaml` y `params/agent.yaml`, útiles para comparar variantes de coste (altura, postura de piernas, quietud) entre versiones v5, v7, v8, v9 y v11.
- Validación de simuladores: la evaluación en réplica CPU de MuJoCo con modelo de servo permite contrastar la transferencia simulación-a-simulación frente al simulador de entrenamiento (MuJoCo Warp).
- Pruebas de robustez a retrasos y ruido: la aleatorización de dominio sobre retraso de comandos, voltaje y centro de masa hace de esta política un caso de estudio para pipelines de sim-to-real en robots de bajo coste.
- Prototipado de controladores híbridos: combinar `jump_v11_model_5250.onnx` durante 1,5 s con `velstand.onnx` demuestra un patrón de conmutación entre políticas con interfaces distintas (65→15 frente a 61→14).
- Educación y divulgación en robótica: los vídeos de simulación (éxito y fallo) y las métricas por obstáculo permiten ilustrar el comportamiento de una política RL en condiciones límite.

## Benchmarks y rendimiento

Evaluación en réplica CPU de MuJoCo (simulación), 72 ensayos por obstáculo (alturas 6/9/12 mm × huecos 8/10/12 mm), política de salto 1,5 s y luego velstand:

| Obstáculo | v11 / 5250 | v7 / 5000 |
|---|---|---|
| Bolígrafo | 42 / 72 | 38 / 72 |
| Escalón | 27 / 72 | 19 / 72 |
| Ninguno | 45 / 72 | 52 / 72 |

Tras la conmutación a velstand, ninguno de los saltos exitosos cayó (v11/5250: 0 / 114). El tronco sube de ≈ 9,8 a ≈ 11,4 cm.

Solo en escalón de 9 mm:

| | v11 / 5250 | v7 / 5000 |
|---|---|---|
| Réplica CPU (huecos 8/10/12 mm) | 24 / 72 | 12 / 72 |
| Simulador de entrenamiento | 114 / 256 | 107 / 256 |

Los escalones de 9–12 mm siguen siendo el punto débil. En la réplica CPU, los fallos más frecuentes son que los pies se muevan más de 8 mm antes del despegue (se juzga como carrerilla) y que toquen el escalón.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y la política es una red pequeña, por lo que la inferencia ONNX cabe holgadamente en CPU.
- GPU recomendadas: no aplica; el autor entrenó en CPU local (256 entornos en mjlab/MuJoCo Warp) y evaluó en CPU.
- Cabe en GPU consumer: sí, aunque no es necesario; también en CPU.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en el runner del robot; MuJoCo para simulación; mjlab (MuJoCo Warp) para entrenamiento. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponible; la política opera a 50 Hz con ventana de observación de 65 valores y salida de 15 acciones.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| microduck-jump (v11/5250) | Política RL de salto | obs 65 → acciones 15, 50 Hz | Apache 2.0 | Hugging Face (hiroshi-y) | Solo simulación; no oficial |
| microduck-policies (`velstand.onnx`, Pollen Robotics) | Política RL de mantenimiento | obs 61 → acciones 14 | no disponible en la información | Hugging Face (pollen-robotics) | Usada como complemento tras 1,5 s de salto |
| microduck_rl (Pollen Robotics) | Framework de entrenamiento | no aplica | no disponible en la información | GitHub (pollen-robotics) | Base sobre la que se escribió la tarea de salto; no incluye `Mjlab-Jump-Flat-MicroDuck` |

No se dispone de datos de benchmarks de otras políticas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: las políticas se entrenaron y evaluaron en simulación (MuJoCo Warp y réplica CPU) y no se han probado en un robot real.
- Proyecto no oficial: no es un lanzamiento de Pollen Robotics ni está respaldado por el fabricante.
- Riesgo físico si se prueba en robot: un salto carga los servos de las patas y un aterrizaje fallido puede provocar una caída; el autor recomienda superficie blanda, mano lista para sujetar el robot, parar si los servos se calientan y conmutar a velstand hacia 1,5 s.
- La política de salto no mantiene el robot de pie por sí sola: tras el aterrizaje queda en cuclillas (tronco ≈ 9,4 cm).
- Punto débil en escalones de 9–12 mm; fallos frecuentes por deslizamiento de pies antes del despegue (más de 8 mm, juzgado como carrerilla) y por contacto con el escalón.
- Dependencia crítica del retraso de un paso en la velocidad articular: alimentar la velocidad actual degrada la política.
- La política no ve el obstáculo; el operador debe colocarlo 8–12 mm por delante de la línea de los dedos.
- Incompatibilidad de interfaz con `velstand` (65→15 frente a 61→14), que impide compartir manifiesto.
- Código de entrenamiento de la tarea de salto no publicado: no se puede reanudar desde `.pt` sin él.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de "solo simulación" y la ausencia de garantías deben tenerse en cuenta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/hiroshi-y/microduck-jump
- Políticas de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Vídeos de simulación: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_pen_9mm_success.mp4, https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_success.mp4, https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_fail.mp4
