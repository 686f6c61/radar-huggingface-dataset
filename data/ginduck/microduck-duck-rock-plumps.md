# GinDuck/microduck-duck-rock-plumps

## Resumen

Duck-rock-plumps es una política de control entrenada por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal exportado a ONNX que traduce observaciones del robot (61 dimensiones) en comandos de actuación (14 dimensiones) a 50 Hz, con el objetivo de ejecutar una coreografía de acrobacias —volteretas laterales, giros hacia atrás y un giro sobre la cabeza— sincronizada con una canción rock.

La política se entrena con el framework mjlab (basado en MuJoCo) dentro del repositorio microduck-challenges, bajo la tarea `Mjlab-GotATalent-MicroDuck`. El autor publica los metadatos completos de entrenamiento (commit `dc73b9237`, checkpoint 4, semilla 1, 4096 entornos paralelos, hasta 3000 iteraciones), lo que permite reproducir el proceso aunque no obtener pesos idénticos, ya que el entrenamiento por refuerzo en GPU no es determinista bit a bit.

El modelo es relevante como ejemplo de política de refuerzo "perpetua" (se ejecuta de forma continua hasta que se detiene) empaquetada en el formato de manifiesto de políticas del demonio microduck, con normalizador de observaciones integrado en el propio ONNX. Su público es la comunidad de robótica de bajo coste y quienes exploran el despliegue de políticas RL en hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de control por refuerzo (exportada a ONNX); arquitectura interna de la red no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (pesos en ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

Parámetros de control adicionales:

| Parámetro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Política | perpetua (se ejecuta hasta que se detiene) |
| Tarea de entrenamiento | `Mjlab-GotATalent-MicroDuck` |
| Base de entrenamiento | mjlab-microduck 0.1.0 @ `1efd853be` |
| Commit | `dc73b9237` (rama `main`) |
| Checkpoint | 4 |
| Semilla | 1 |
| Entornos paralelos | 4096 |
| Iteraciones máximas | 3000 |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada en simulación con mjlab (entorno basado en MuJoCo) sobre el robot microduck. El pipeline de entrenamiento está definido en el repositorio microduck-challenges, con la tarea `Mjlab-GotATalent-MicroDuck`, que aparentemente corresponde a un reto de "talento" acrobático con recompensas asociadas a la ejecución de maniobras concretas (voltereta lateral, giro hacia atrás y giro sobre la cabeza) sincronizadas con una pista musical.

El entrenamiento se realizó con 4096 entornos paralelos, hasta 3000 iteraciones, semilla 1 y registro en TensorBoard, partiendo del checkpoint 4. El autor indica explícitamente que la reproducibilidad es funcional pero no exacta: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, no los mismos pesos, porque el entrenamiento RL en GPU no es reproducible bit a bit entre máquinas. El artefacto distribuido es un `policy.onnx` con el normalizador de observaciones integrado (se le pasan observaciones en bruto) más un `manifest.json` conforme al esquema 2 descrito en `docs/policy-manifest.md` del repositorio del demonio microduck.

No se dispone de información sobre la arquitectura interna de la red (capas, tamaño, tipo de MLP o recurrente), la composición del dataset de entrenamiento (generado en simulación) ni el uso de técnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control locomotor y acrobático del robot microduck: ejecución de volteretas laterales, giros hacia atrás y un giro sobre la cabeza ("headspin").
- Generación de una marcha perpetua a 50 Hz que se mantiene hasta que se detiene explícitamente.
- Consumo de observaciones en bruto de 61 dimensiones con normalización integrada en el ONNX.
- Emisión de 14 acciones de control por paso.
- Carga como política en una ranura del demonio microduck mediante `robotctl policy load`.
- Sincronización coreográfica con una pista musical (según la descripción del autor).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión, audio ni otras modalidades más allá de las observaciones propioceptivas del robot.

## Casos de uso

- Demostración de acrobacias en el robot microduck: cargar la política en una ranura y reproducir la coreografía rock en exhibiciones o vídeos de la comunidad, aprovechando que la política es perpetua y no requiere reinicio.
- Investigación en aprendizaje por refuerzo sim-a-real: servir como referencia reproducible (commit, semilla y comando publicados) para estudiar la transferencia de políticas entrenadas en mjlab/MuJoCo a hardware de bajo coste.
- Desarrollo de retos comunitarios: usar la tarea `Mjlab-GotATalent-MicroDuck` como plantilla para diseñar nuevas tareas de talento acrobático y comparar políticas en la Microduck Arena.
- Pruebas de integración del demonio microduck: validar el cargador de políticas, el esquema 2 de manifiestos y el pipeline `robotctl` con un artefacto ONNX real y pequeño (repo de 0,0 GB).
- Educación y divulgación en robótica: ilustrar de forma tangible cómo una red neuronal entrenada en simulación controla articulaciones reales a 50 Hz con observaciones propioceptivas.
- Evaluación de robustez en hardware: analizar cómo se comporta una política entrenada con 4096 entornos paralelos ante perturbaciones reales (fricción, latencias, desgaste de servos) en el microduck.
- Base para entrenamiento de variantes: partir de la configuración y los hiperparámetros publicados para entrenar políticas con otras coreografías o recompensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política de control de 61 entradas y 14 salidas exportada a ONNX, la huella es mínima y previsiblemente ejecutable en CPU.
- GPU recomendadas: no aplica para inferencia; para reentrenar, se usaron 4096 entornos paralelos, lo que requiere una GPU de altas prestaciones (modelo concreto no disponible).
- ¿Cabe en GPU de consumo? Sí, con alta probabilidad, dado el reducido tamaño del artefacto (repo de 0,0 GB) y la naturaleza de la tarea; no se especifica el modelo mínimo.
- Opciones de despliegue: el demonio microduck mediante `robotctl policy load <slot> GinDuck/microduck-duck-rock-plumps`; el ONNX puede ejecutarse con ONNX Runtime en el propio robot.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas para microduck ni modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de propósito general: cualquier uso fuera del control del robot microduck carece de sentido.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Solo 21 descargas y 0 likes: modelo muy reciente y con validación comunitaria mínima.
- La política está entrenada para una tarea y coreografía concretas; no se documenta su robustez ante cambios de terreno, carga o estado del robot.
- Riesgo de brecha sim-a-real: el entrenamiento se realizó en simulación (mjlab/MuJoCo) y no se publican métricas de éxito en hardware real.
- Reproducibilidad limitada: el propio autor advierte que reentrenar con la misma semilla produce pesos distintos.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas por no ser un modelo de lenguaje; los sesgos relevantes serían los del entorno simulado y las recompensas diseñadas.
- El normalizador de observaciones está integrado en el ONNX: alimentar observaciones ya normalizadas produciría un comportamiento incorrecto.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-duck-rock-plumps
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
