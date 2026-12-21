# cagataydev/microduck-arena-slipstream

## Resumen

Slipstream es una política de control entrenada para el robot MicroDuck de Pollen Robotics, presentada al evento "2 m Roller Sprint" de la MicroDuck Arena. El modelo resuelve un problema de locomoción concreta: generar propulsión con las articulaciones de las patas mientras mantiene los patines alineados sobre ruedas pasivas, una tarea de control dinámico con restricciones de fricción lateral. Se distribuye como un grafo ONNX de inferencia (no como un modelo de lenguaje) y se evalua exclusivamente en simulación.

La relevancia es acotada pero específica: es un ejemplo reproducible de entrenamiento de políticas de robótica con PPO en simulación masiva (4.096 mundos paralelos con mjlab sobre Hugging Face Jobs) y de exportación a ONNX para evaluación determinista. El resultado oficial publicado es de 2,750 s con 5/5 llegadas a meta, y una validación independiente de 10/10 llegadas con media de 2,770 s. No es un modelo de propósito general: su interfaz es de 61 entradas y 14 objetivos articulares a 50 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal entrenada con PPO (mjlab); red congelada de 10 tensores originales más una corrección articular acotada |
| Parametros totales | No disponible (el repo ocupa 0.0 GB y no se publica el recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada de 61 valores por paso) |
| Tipos de cuantizacion | No disponible (exportación ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json`, `evaluation.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La política se entrenó desde cero con PPO en mjlab sobre 4.096 mundos simulados en paralelo, ejecutados en Hugging Face Jobs, dentro de la tarea Mjlab-RollerSprint2m-MicroDuck de Pollen Robotics, con semilla 1. El checkpoint 750 proporcionó la red congelada. Sobre esa base, un trabajo separado en CPU buscó durante 64 generaciones de 36 candidatos una corrección articular acotada partiendo de cero, usando realimentación de giroscopio y gravedad proyectada. Los diez tensores originales del PPO permanecen sin cambios y no se incorporaron pesos de terceros.

La interfaz de control recibe 61 valores de entrada y produce 14 objetivos articulares a 50 Hz. El comando forward seleccionado para la puntuación oficial es de 0,50 m/s, que es una entrada de control independiente de la velocidad real alcanzada. La evaluación se realizó con Python 3.12 y la versión 5 del runner de la Arena, usando el challenge y el evaluador oficiales de Pollen Robotics.

## Capacidades

- Control locomotor de sprint de 2 m sobre ruedas pasivas, generando propulsión con las articulaciones de las patas.
- Mantenimiento de alineación de los patines durante la propulsión.
- Inferencia determinista en formato ONNX con salida de 14 objetivos articulares a 50 Hz.
- Realimentación sensorial basada en giroscopio y gravedad proyectada para la corrección articular.
- Evaluación reproducible mediante el comando `uv run arena score policy.onnx --event roller-sprint-2m`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- No validado para robots físicos; su ámbito es exclusivamente la simulación.

## Casos de uso

- Evaluación comparativa en la MicroDuck Arena: la política se puntúa con el evaluador oficial sobre los cinco arranques estándar del evento roller-sprint-2m, lo que permite compararla con otras políticas en condiciones idénticas.
- Reproducción de experimentos de RL en robótica: sirve como referencia de un pipeline completo (entrenamiento PPO con mjlab, congelado de checkpoint, búsqueda de corrección articular en CPU y exportación a ONNX) que otros equipos pueden replicar.
- Estudio de control híbrido PPO más corrección acotada: el diseño deja intactos los diez tensores originales y añade una corrección de bajo dimensionalidad, un patrón útil para analizar cómo ajustar políticas congeladas sin reentrenar.
- Validación de robustez en simulación: el autor reporta 32/32 llegadas en 32 arranques adicionales con media de 2,776 s, lo que permite usar la política como baseline de fiabilidad en barras de evaluación propias.
- Análisis de estabilidad post-meta: en una simulación separada de un segundo tras cruzar la meta en arm64, el robot cayó en 1/5 ejecuciones con el comando mantenido y 0/5 tras liberarlo; este comportamiento es un caso de estudio para diseño de transiciones de control.
- Integración en bucles de control simulados a 50 Hz: la salida de 14 objetivos articulares a 50 Hz encaja en simuladores físicos que consuman políticas ONNX, siempre que se respete el alcance de simulación.
- Referencia docente sobre exportación ONNX para robótica: el repositorio incluye manifiesto, datos de evaluación y sumas de verificación, lo que facilita trazar la procedencia de los artefactos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Puntuación oficial en Arena (5 arranques estándar) | 2,750 s, 5/5 llegadas a meta |
| Validación independiente en Linux (5 arranques) | 2,750 s, 5/5 llegadas a meta |
| Validación separada (10 arranques) | 10/10 llegadas, media 2,770 s |
| Barrido ampliado (32 arranques) | 32/32 llegadas, media 2,776 s (40 s contabilizados por cada fallo) |
| Estabilidad tras meta (1 s de simulación, arm64) | Caída en 1/5 con comando mantenido; 0/5 tras liberar el comando |
| Comando forward seleccionado | 0,50 m/s (entrada de control, no velocidad real) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un grafo ONNX pequeño, pero no se publica el tamaño exacto del fichero.
- GPU recomendadas: no se especifica ninguna; el entrenamiento se ejecutó en Hugging Face Jobs con 4.096 mundos simulados, y la búsqueda de la corrección articular se hizo en CPU.
- Compatibilidad con GPU de consumo: no documentada; por el tipo de artefacto (ONNX de una política de control) es previsible que quepa en cualquier GPU de consumo, pero no hay confirmación en la información disponible.
- Opciones de despliegue: evaluación mediante el runner de la MicroDuck Arena (`uv run arena score policy.onnx --event roller-sprint-2m`) con Python 3.12 y runner versión 5; el fichero ONNX puede cargarse con cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; la política produce salidas a 50 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas del mismo evento ni resultados de modelos comparables en la MicroDuck Arena, por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Ámbito exclusivamente de simulación: el autor indica explícitamente que la exportación de competición no ha sido validada para robots físicos.
- Licencia no disponible: no se especifica la licencia del repositorio, lo que impide determinar las condiciones de uso comercial o de redistribución.
- Tarea muy acotada: la política resuelve un sprint de 2 m sobre ruedas pasivas con un comando forward de 0,50 m/s; no es extensible a otras tareas de locomoción sin reentrenamiento.
- Dependencia del entorno de evaluación: la puntuación oficial solo la fija la Arena, y el CLI de carreras puede seleccionar una velocidad de comando distinta a la usada en la puntuación.
- Estabilidad post-meta limitada: se registró una caída en 1 de 5 ejecuciones tras cruzar la meta con el comando mantenido en arm64.
- Riesgo de sobreajuste a los arranques de evaluación: el autor señala que el barrido en Linux y diez arranques adicionales se usaron para cribado de release, aunque el barrido ampliado de 32 arranques dio 32/32.
- Sin datos de sesgo, alucinación o multilingüismo: no aplican a este tipo de modelo, pero tampoco se documentan análisis de robustez ante variaciones de parámetros físicos del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-slipstream
- Arena de MicroDuck (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB7XAN6KW7SK6GGS782
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-slipstream/tree/2785ed3dc09942b2d99c7afe48358166771e2d6f
- Challenge de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Evaluador de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Artefactos del repositorio: `policy.onnx`, `manifest.json`, `evaluation.json`, `official.json`, `SHA256SUMS`, `replay.mp4`, `poster.png` (todos bajo https://huggingface.co/cagataydev/microduck-arena-slipstream)
