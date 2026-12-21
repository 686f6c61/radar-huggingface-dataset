# cagataydev/microduck-arena-breakaway

## Resumen

Breakaway es una política de control robótico entrenada para el evento "2 m Sprint" de MicroDuck Arena, una competición de simulación impulsada por el framework de Pollen Robotics. El modelo, publicado por el usuario cagataydev bajo el identificador `cagataydev/microduck-arena-breakaway`, resuelve una tarea concreta: ejecutar un sprint recto de 2 metros desde una postura inicial perturbada, sin desviarse contra la pared del recinto.

Se trata de una política neuronal exportada en formato ONNX que consume 61 valores de entrada (lecturas de sensores y comandos) y produce 14 objetivos articulares a 50 Hz. El resultado oficial registrado en la Arena es de 1,313 segundos con 5/5 llegadas a meta, y en validación independiente alcanzó 30/30 llegadas con una media de 1,304 segundos.

Su relevancia es acotada: no es un modelo de lenguaje sino una política de locomoción para un robot cuadrúpedo simulado (MicroDuck), y el propio autor advierte de que esta exportación de competición no ha sido validada para robots físicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal (actor PPO congelado) para control robótico |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 61 valores, salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico) |
| Licencia | No disponible para el modelo; el clip renderizado se comparte bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor entrenado con PPO (Proximal Policy Optimization) que fue transferido desde otra tarea del mismo autor ("Sock Heist actor") en la actualización 1500 de PPO. El entrenamiento se realizó sobre 4.096 mundos de simulación en mjlab, ejecutados en Hugging Face Jobs, con una recompensa que premia la velocidad hacia delante y un objetivo de frenado independiente. La red quedó congelada tras el entrenamiento.

Sobre esa política congelada se aplicó una búsqueda por entropía cruzada para ajustar 15 coeficientes de entrada y de motor específicos para esta pista: ajustan la petición de avance, la postura y las lecturas de sensores, las ganancias de piernas y cuello, y los offsets articulares. El mismo controlador de realimentación sirve para todos los arranques y no emplea ninguna tabla de trayectorias precalculada. La geometría simulada y el framework de entrenamiento provienen de Pollen Robotics (`microduck_rl`), y la evaluación usa el evaluador de la Arena con Python 3.12 y la versión 5 del runner.

## Capacidades

- Control de locomoción: ejecuta un sprint recto de 2 metros desde una postura de pie perturbada.
- Control reactivo: el mismo controlador de realimentación gestiona todos los arranques sin tabla de trayectorias.
- Entrada de 61 valores y salida de 14 objetivos articulares a 50 Hz.
- Comando de avance seleccionado de 1,20 m/s como entrada de control (independiente de la velocidad real).
- Exportación en ONNX para inferencia en simulación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Evaluación comparativa en MicroDuck Arena: la política se puntúa con `uv run arena score policy.onnx --event sprint-2m` en el checkout de la Arena, lo que permite compararla con otras políticas en el mismo evento.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de transferencia de actor PPO entre tareas (de Sock Heist a sprint) y de ajuste posterior con búsqueda por entropía cruzada.
- Estudio de robustez ante perturbaciones: el panel adicional de Apple silicon con 63/64 llegadas y perturbaciones de postura y retardo de motor permite analizar la sensibilidad del controlador.
- Análisis de frenado y estabilidad: las continuaciones de un segundo tras la línea de meta (caídas en 2/5 con comando mantenido y 1/5 con comando liberado) son un caso de estudio sobre el comportamiento post-carrera.
- Benchmark de simulación en mjlab: la política puede usarse como línea base en experimentos de entrenamiento masivo (4.096 mundos) para medir tiempos de convergencia.
- Validación de pipelines de exportación ONNX para control robótico: el paquete incluye `manifest.json`, `evaluation.json` y `SHA256SUMS`, útil para verificar reproducibilidad de despliegues.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Resultado oficial en Arena (5 arranques estándar) | 1,313 s, 5/5 llegadas |
| Validación independiente en Linux (5 arranques) | 1,313 s, 5/5 llegadas |
| Ejecución de validación separada | 30/30 llegadas, media de 1,304 s |
| Panel adicional en Apple silicon | 63/64 llegadas, media con penalizaciones por timeout de 2,074 s |
| Continuación de 1 s tras meta, comando mantenido | 2/5 caídas |
| Continuación de 1 s tras meta, comando liberado | 1/5 caídas |
| Comando de avance seleccionado | 1,20 m/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un único `policy.onnx` de tamaño reducido, por lo que cabe en CPU.
- GPU recomendadas: no se especifican; la inferencia es de una red pequeña a 50 Hz y no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, y también en CPU; el autor ejecutó evaluaciones en Linux y en Apple silicon.
- Opciones de despliegue: evaluador de MicroDuck Arena (`uv run arena score policy.onnx --event sprint-2m`), runtime ONNX estándar y el framework `microduck_rl` de Pollen Robotics.
- Latencia y throughput estimados: no disponibles; la salida se emite a 50 Hz por requisito del entorno de simulación.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del evento `sprint-2m` ni resultados de modelos comparables en la misma categoría.

## Limitaciones y advertencias

- Solo simulación: el propio autor indica que esta exportación de competición no ha sido validada para robots físicos.
- Tarea muy específica: solo cubre el sprint recto de 2 m desde postura perturbada; no es un controlador general de locomoción.
- Estabilidad post-carrera limitada: en continuaciones de 1 s tras la línea de meta se producen caídas en 2/5 arranques con comando mantenido.
- Dependencia de la pista: los 15 coeficientes ajustados por entropía cruzada son específicos de este recorrido; el CLI de la Arena puede seleccionar una velocidad de comando distinta en carreras.
- Licencia del modelo no disponible: no se indica licencia para los pesos, lo que impide confirmar condiciones de uso comercial; el clip renderizado sí está bajo CC BY-NC-SA 4.0 (no comercial).
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo generativo; el riesgo equivalente es el fallo de control ante perturbaciones no vistas.
- Sin datos de parámetros ni de cuantización: no es posible estimar el coste computacional exacto a partir de la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-breakaway
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-breakaway/blob/main/policy.onnx
- Manifest: https://huggingface.co/cagataydev/microduck-arena-breakaway/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-breakaway/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-breakaway/blob/main/SHA256SUMS
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-breakaway/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-breakaway/tree/03d184030ebc1e9d20ea32173d46853a16d101c1
- Arena de MicroDuck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
