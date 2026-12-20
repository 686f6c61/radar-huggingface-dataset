# hiroshi-y/microduck-jump

## Resumen

microduck-jump es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta: desde posición estática, ejecutar un salto vertical único para superar un obstáculo pequeño (un escalón de 6–12 mm o un bolígrafo en el suelo) colocado 8–12 mm por delante de la línea de los dedos, aterrizar y mantenerse erguido. No hay carrera de impulso y la política no puede ver el obstáculo.

Se trata de un proyecto personal no oficial, no respaldado por Pollen Robotics, entrenado y evaluado únicamente en simulación (MuJoCo Warp para entrenamiento y MuJoCo CPU con modelo de servo para verificación). No se ha probado en un robot físico. La política se exporta en formato ONNX con una interfaz de observación de 65 dimensiones y 15 acciones a 50 Hz.

El modelo es relevante porque demuestra un flujo completo de entrenamiento RL en simulación para robótica de bajo coste, con políticas exportadas a ONNX ejecutables en el runtime de microduck, e incluye checkpoints reanudables (rsl_rl) y configuraciones de entrenamiento para reproducir o continuar el desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (detalles de capas no disponibles; entrenada con rsl_rl sobre MuJoCo Warp) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | No disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (inferencia) y checkpoints `.pt` de rsl_rl (reanudación) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en la tarea `Mjlab-Jump-Flat-MicroDuck` usando MuJoCo Warp para el entrenamiento y una verificación posterior en MuJoCo CPU con modelo de servo. El código de entrenamiento de la tarea de salto no está publicado, por lo que reanudar desde un checkpoint `.pt` requiere ese código; los archivos ONNX son autónomos.

La interfaz de observación es un vector de 65 dimensiones con layout `mouth-v1`: velocidad angular IMU (índices 0–2), gravedad proyectada (3–5), posición articular menos pose por defecto (6–20), velocidad articular retardada un paso de política (21–35), última acción (36–50), comandos a cero para el salto (51–63) y comando de boca cerrada (64). La salida son 15 acciones a 50 Hz que definen objetivos articulares como pose por defecto más acción, con escala de acción cero en las articulaciones de la cabeza. La velocidad articular se retrasa un paso en entrenamiento; alimentar la velocidad actual empeora notablemente la política.

El desarrollo iteró por versiones (v5 a v15) ajustando costes de recompensa: altura del tronco tras el aterrizaje, quietud, postura de piernas y proximidad de la planta al borde superior del escalón antes del despegue. La versión recomendada es v15 (modelo 5499), con objetivo de altura tras el aterrizaje rebajado a 9 cm y un coste adicional por acercar la planta a la esquina superior del escalón antes del despegue.

## Capacidades

- Control de locomoción bípeda: salto vertical único desde posición estática sin carrera de impulso.
- Superación de obstáculos pequeños no observados (escalón de 6–12 mm o bolígrafo) colocados 8–12 mm por delante de los dedos.
- Aterrizaje y mantenimiento de postura erguida tras el salto; la política v15 se queda quieta tras aterrizar (tronco ≈ 9,8–10,7 cm, estable hacia 2,5–3 s).
- Control de la boca: la acción 9 mueve el servo de la boca (apertura de unos 19–28° durante el salto), necesario para aterrizar correctamente. El metadato ONNX `mouth = "policy"` indica al runtime que la política controla la boca.
- Interfaz de 65 observaciones y 15 acciones a 50 Hz, con orden articular documentado.
- No incluye visión, lenguaje, tool calling ni capacidades de agente; es una política de control pura.

## Casos de uso

- Investigación en RL para robótica: servir como referencia de entrenamiento de políticas de salto en simulación con MuJoCo Warp y exportación a ONNX, útil para estudiar recompensas y currículos de obstáculos.
- Desarrollo de controladores para microduck: integrar la política en el runtime de microduck ejecutando el ONNX durante 1,5–2 s desde la pose de pie y cambiando después a `velstand.onnx` con comando cero.
- Pruebas de robustez en simulación: evaluar el efecto de retrasos en la observación (velocidad articular retardada un paso) y de la colocación del obstáculo (8–12 mm por delante de los dedos).
- Benchmark de políticas de salto: comparar versiones (v5–v15) y checkpoints para analizar el compromiso entre altura, quietud y estabilidad tras el aterrizaje.
- Educación y demostraciones: vídeos y políticas ONNX para ilustrar control bípedo con RL en un robot de bajo coste.
- Base para transferencia sim-a-real: punto de partida para quien quiera probar en hardware físico con las precauciones indicadas (superficie blanda, mano lista para sujetar, parada si los servos se calientan).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card reporta resultados cualitativos en simulación: v15/model_5499 con éxito en bolígrafo de 12 mm y escalón de 9 mm colocados 10 mm por delante de los dedos; v11/model_5250 con éxito en bolígrafo de 9 mm y escalón de 9 mm, y un fallo en escalón de 9 mm. También indica que, sin el metadato `mouth = "policy"`, v15/5499 aterriza pero cae hacia delante en todas las pruebas (0 de 108 saltos con éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la política es un ONNX pequeño, ejecutable en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia, ya que el entrenamiento usó MuJoCo Warp y la verificación se hizo en MuJoCo CPU.
- Cabe en cualquier equipo consumer: sí, al ser un ONNX de política de control de tamaño reducido.
- Opciones de despliegue: runtime de microduck (daemon-v0.24.0 o superior) para el robot; ONNX Runtime en CPU para simulación o pruebas.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz (paso de 20 ms).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-jump (hiroshi-y) | Política RL para salto bípedo | No disponible | No aplica | Cualitativo en simulación (v15/5499) | Apache 2.0 | Hugging Face |
| microduck-policies (Pollen Robotics) | Políticas de control para microduck (incluye velstand) | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| Alternativas de políticas de salto para bípedos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo simulación: las políticas se entrenaron y evaluaron en MuJoCo Warp y MuJoCo CPU; no se han probado en un robot físico.
- Proyecto no oficial: no es un lanzamiento de Pollen Robotics ni está respaldado por el fabricante.
- Riesgo físico si se prueba en hardware: el salto carga mucho los servos de las piernas y un aterrizaje fallido puede provocar una caída; usar superficie blanda, tener una mano lista para sujetar el robot, parar si los servos se calientan y cambiar a velstand alrededor de 1,5 s.
- Dependencia del control de boca: la política debe controlar el servo de la boca (acción 9); sin el metadato `mouth = "policy"` el runtime mantiene la boca y la política falla (0/108 saltos con éxito en la prueba citada). Los archivos descargados antes del 2026-12-18 no llevan el metadato.
- Retardo de observación: alimentar la velocidad articular actual en lugar de la del paso anterior empeora notablemente la política.
- Obstáculo no observado: la política no ve el obstáculo; el operador debe colocarlo 8–12 mm por delante de la línea de los dedos.
- Incompatibilidad de interfaz: velstand usa la interfaz antigua 61 → 14 (sin articulación de boca) y no puede compartir manifiesto con las políticas 65 → 15.
- Código de entrenamiento no publicado: reanudar desde checkpoints `.pt` requiere el código de la tarea de salto, que no está disponible.
- Sesgos y alucinación: no aplica (no es un modelo de lenguaje).
- Licencia: Apache 2.0, permite uso comercial con las obligaciones de atribución correspondientes; no obstante, el aviso de proyecto no oficial y de uso bajo riesgo propio se mantiene.

## Enlaces

- Hugging Face: https://huggingface.co/hiroshi-y/microduck-jump
- Políticas de Pollen Robotics (velstand): https://huggingface.co/pollen-robotics/microduck-policies
- Vídeo v15 bolígrafo 12 mm: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/v15_jump_pen_12mm_success_front.mp4
- Vídeo v15 escalón 9 mm: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/v15_jump_step_9mm_success_front.mp4
- Vídeo v11 bolígrafo 9 mm: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_pen_9mm_success.mp4
- Vídeo v11 escalón 9 mm éxito: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_success.mp4
- Vídeo v11 escalón 9 mm fallo: https://huggingface.co/hiroshi-y/microduck-jump/resolve/main/media/jump_step_9mm_fail.mp4
