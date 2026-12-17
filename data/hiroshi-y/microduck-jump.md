# hiroshi-y/microduck-jump

## Resumen

microduck-jump es una política de control por refuerzo (reinforcement learning) para el robot bípedo microduck de Pollen Robotics, entrenada para ejecutar un salto vertical desde parado por encima de un pequeño obstáculo (un escalón de 6–12 mm o un bolígrafo tumbado) y aterrizar manteniéndose en pie. El autor, hiroshi-y, la publica como proyecto personal no oficial, sin respaldo de Pollen Robotics.

La política se entrenó en simulación con MuJoCo Warp (tarea `Mjlab-Jump-Flat-MicroDuck`) y se exporta en formato ONNX con una interfaz de observación de 65 dimensiones y 15 acciones a 50 Hz. El repositorio ocupa 0,1 GB e incluye los ONNX de cada versión, checkpoints reanudables de rsl_rl (`model_<iter>.pt`) y las configuraciones de entrenamiento (`params/env.yaml`, `params/agent.yaml`).

Su relevancia radica en que documenta de forma muy detallada el proceso de iteración (v5, v7, v8, v9, v11 y v15) y las métricas de evaluación en simulación, lo que permite evaluar rápidamente la fiabilidad de la política antes de considerarla para un robot real. No obstante, el autor advierte explícitamente de que no se ha probado en hardware físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control; arquitectura interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia) y checkpoints `.pt` de rsl_rl (reanudación) |
| Entrada | `obs [1, 65]`, layout `mouth-v1` |
| Salida | `actions [1, 15]`, objetivos articulares = pose por defecto + acción |
| Frecuencia de control | 50 Hz |
| Tarea de entrenamiento | `Mjlab-Jump-Flat-MicroDuck` (código de entrenamiento no publicado) |

## Arquitectura y entrenamiento

La política es una red neuronal entrenada con aprendizaje por refuerzo en MuJoCo Warp, dentro del entorno de simulación mjlab. El autor no publica la arquitectura interna de la red ni el número de parámetros. El entrenamiento se estructura en iteraciones sucesivas (v5 a v15), donde cada versión añade o ajusta costes de recompensa: coste de altura del tronco tras el aterrizaje (v7), coste de postura de piernas (v8), coste de quietud (v9), y en v15 un objetivo de altura post-aterrizaje rebajado a 9 cm más un coste por acercar la planta a la esquina superior del escalón antes del despegue.

La observación de 65 dimensiones se compone de velocidad angular del IMU (índices 0–2), gravedad proyectada (3–5), posición articular menos pose por defecto (6–20), velocidad articular con un paso de retardo (21–35), última acción (36–50), comandos de twist/pose de cabeza y cuerpo (51–63) y comando de boca (64). Las acciones de 15 dimensiones controlan las articulaciones en el orden `left_hip_yaw, left_hip_roll, left_hip_pitch, left_knee, left_ankle, neck_pitch, head_pitch, head_yaw, head_roll, mouth, right_hip_yaw, right_hip_roll, right_hip_pitch, right_knee, right_ankle`. Un detalle técnico importante: la velocidad articular se entrena con un retardo de un paso de política; alimentar la velocidad actual degrada notablemente el rendimiento.

## Capacidades

- Salto vertical desde parado por encima de un escalón de 6–12 mm o un bolígrafo tumbado, sin carrera previa.
- Aterrizaje y mantenimiento de la postura erguida tras el salto (tronco a 9,8–10,7 cm, estable en torno a 2,5–3 s en la versión v15).
- Control de 15 articulaciones a 50 Hz mediante objetivos de posición.
- Política ciega al obstáculo: el operador debe colocar el obstáculo entre 8 y 12 mm por delante de la línea de los dedos del pie.
- Compatibilidad con la política `velstand.onnx` de Pollen Robotics para mantener el robot en pie tras el salto (interfaz 61 → 14, sin articulación de boca, incompatible con el manifiesto de 65 → 15).
- Ejecución autónoma en ONNX sin necesidad del código de entrenamiento.

## Casos de uso

- Validación de políticas de locomoción en simulación: usar `v15/jump_v15_model_5499.onnx` en un bucle de MuJoCo CPU con el modelo del servo para reproducir los resultados de evaluación del autor y comparar versiones antes de modificar la recompensa.
- Investigación en control de robots bípedos de bajo coste: el repositorio sirve como referencia reproducible de cómo iterar costes de recompensa (altura, postura, quietud) para eliminar comportamientos indeseados como la sentadilla profunda o el tambaleo.
- Desarrollo de runners personalizados: la especificación detallada de la interfaz (orden de observaciones, retardo de velocidad articular, orden de articulaciones) permite integrar la política en un pipeline propio de control a 50 Hz.
- Pruebas de robustez ante obstáculos de altura y separación variables: el autor evalúa combinaciones de 6/9/12 mm de altura × 8/10/12 mm de separación, útil para diseñar protocolos de evaluación de políticas de salto.
- Experimentación con aprendizaje por refuerzo en mjlab: los checkpoints `.pt` y los YAML de configuración permiten estudiar los hiperparámetros de entrenamiento, aunque reanudar requiere el código de la tarea, que no está publicado.
- Prototipado en robot físico con supervisión: el autor documenta precauciones (superficie blanda, mano lista para sujetar, parada si los servos se calientan, cambio a velstand a los 1,5 s) para quien quiera probar la política en un microduck real bajo su propio riesgo.
- Generación de vídeos de demostración en simulación: los clips de éxito y fallo incluidos en el repositorio sirven como material de comparación visual entre versiones.

## Benchmarks y rendimiento

Evaluación en simulación (ensayo en CPU con MuJoCo), política de salto durante 1,5 s y luego velstand:

| Métrica | v15 / 5499 | v11 / 5250 |
|---|---|---|
| Todos los obstáculos, 72 ensayos cada uno (alturas 6/9/12 mm × separaciones 8/10/12 mm): bolígrafo / escalón / ninguno | 62 / 31 / 70 | 55 / 35 / 57 |
| Caídas en esos 216 ensayos | 16 | 36 |
| Bolígrafo, 4 semillas adicionales (/288) | 241 | 215 |
| Escalón de 9 mm, 5 semillas, separaciones 8/10/12 mm (/120 cada una) | 47 / 78 / 107 | 37 / 71 / 95 |
| Balanceo lateral tras el aterrizaje (mediana de velocidad de guiñada, política sola) | 0,14 rad/s | 0,84 rad/s |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la política se exporta en ONNX, por lo que la inferencia es ligera y cabe en CPU.
- GPU recomendadas: no disponible; el autor menciona entrenamiento con MuJoCo Warp y ensayos en CPU con MuJoCo, pero no especifica GPU.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del repositorio; no se detalla modelo concreto.
- Opciones de despliegue: inferencia ONNX con el runner propio del usuario; ensayo en CPU con MuJoCo y el modelo del servo; entrenamiento en MuJoCo Warp.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz según la interfaz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-jump (hiroshi-y) | no disponible | no disponible | 62/72 bolígrafo, 31/72 escalón, 70/72 sin obstáculo (v15/5499) | Apache 2.0 | Hugging Face |
| microduck-policies (Pollen Robotics) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`pollen-robotics/microduck-policies`) |
| Alternativas de salto bípedo en mjlab | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa identificable en la información proporcionada es el repositorio oficial de políticas de Pollen Robotics, que incluye `velstand.onnx` y se usa como complemento tras el salto; no se dispone de datos comparativos de rendimiento entre ambos.

## Limitaciones y advertencias

- Solo simulación: las políticas se entrenaron y evaluaron en simulación y no se han probado en un robot real; los vídeos son de simulación.
- Proyecto no oficial: no es un lanzamiento oficial de Pollen Robotics ni está respaldado por la empresa.
- Política ciega al obstáculo: no percibe el obstáculo; el operador debe colocarlo entre 8 y 12 mm por delante de la línea de los dedos del pie.
- Requiere cambio a velstand: la política de salto no mantiene al robot en pie por sí sola a largo plazo; el runner debe cambiar a `velstand.onnx` en torno a 1,5 s (el autor indica que los fallos en el ensayo ocurren antes de 1,5 s).
- Retardo obligatorio en la velocidad articular: alimentar la velocidad actual en lugar de la del paso anterior degrada notablemente la política.
- Incompatibilidad de interfaces: velstand usa 61 → 14 (sin boca) y no puede compartir manifiesto con las políticas 65 → 15.
- Código de entrenamiento no publicado: reanudar desde los checkpoints `.pt` requiere el código de la tarea de salto, que no está disponible.
- Riesgo en hardware: un salto carga mucho los servos de las piernas y un aterrizaje fallido puede provocar caída; el autor recomienda superficie blanda, mano lista para sujetar, parar si los servos se calientan y probar bajo propio riesgo.
- Tasa de éxito limitada en escalones: en la evaluación de v15, el escalón de 9 mm obtiene 31/72 frente a 62/72 del bolígrafo y 70/72 sin obstáculo.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo de lenguaje).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto es no oficial y no cuenta con respaldo de Pollen Robotics.

## Enlaces

- Hugging Face: https://huggingface.co/hiroshi-y/microduck-jump
- Vídeo v15, bolígrafo 12 mm, éxito: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/v15_jump_pen_12mm_success_front.mp4
- Vídeo v15, escalón 9 mm, éxito: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/v15_jump_step_9mm_success_front.mp4
- Vídeo v11, bolígrafo 9 mm, éxito: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_pen_9mm_success.mp4
- Vídeo v11, escalón 9 mm, éxito: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_success.mp4
- Vídeo v11, escalón 9 mm, fallo: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_fail.mp4
- Políticas oficiales de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
