# cagataydev/microduck-arena-starting-pistol

## Resumen

Starting Pistol es una política de control entrenada para el reto MicroDuck Arena, una competición de simulación de robótica con un robot bípedo tipo MicroDuck. El modelo resuelve una tarea concreta: ejecutar un sprint recto de 2 metros desde una postura de pie perturbada, sin derivar hacia la pared. Lo desarrolla el usuario cagataydev y se publica como exportación ONNX congelada para su evaluación en el simulador Arena 0.7.0.

La política parte de un actor entrenado con PPO (transferido desde la tarea Sock Heist en el update 1200) y se ajusta mediante búsqueda por entropía cruzada sobre 15 coeficientes de entrada y motor. La entrada tiene 61 valores y la salida especifica 14 objetivos articulares a 50 Hz. El resultado oficial en Arena es de 1,458 s con 5/5 llegadas, y en una validación independiente de 256 salidas nuevas logra 254/256 llegadas con una mediana de 1,435 s en los éxitos.

Es relevante como ejemplo de política de control robótico reproducible y evaluable en simulación, con artefactos de evaluación, manifiesto y checksums publicados, aunque no está validada para robots físicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor PPO congelado) para control robótico; detalles de capas no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible para el modelo; el clip renderizado local se comparte bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es un actor de PPO congelado, transferido desde el actor de Sock Heist en el update 1200 y reentrenado para esta carrera. El entrenamiento se realizó en 4.096 mundos de mjlab sobre Hugging Face Jobs, con una recompensa basada en velocidad hacia delante y un objetivo de frenado separado. La entrada consta de 61 valores y la salida produce 14 objetivos articulares a 50 Hz.

Sobre la política congelada se aplicó una búsqueda por entropía cruzada que ajustó 15 coeficientes de entrada y motor: petición de avance, postura y lecturas de sensores, ganancias de piernas y cuello, y offsets articulares. El mismo controlador de realimentación sirve para todas las salidas y no emplea tabla de trayectorias. El comando de avance seleccionado es de 1,20 m/s, como entrada de control independiente de la velocidad real.

## Capacidades

- Control de locomoción bípeda en simulación para un sprint recto de 2 m.
- Arranque desde postura de pie perturbada sin derivar hacia la pared.
- Control de realimentación único para todas las salidas, sin tabla de trayectorias.
- Salida de 14 objetivos articulares a 50 Hz a partir de 61 valores de entrada.
- Exportación en ONNX lista para evaluación en el simulador Arena.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Evaluación comparativa de políticas en MicroDuck Arena: la política se puntúa con el comando `uv run arena score policy.onnx --event sprint-2m`, lo que permite comparar resultados de forma reproducible frente a otras políticas publicadas.
- Investigación en control de locomoción bípeda: sirve como línea base congelada para estudiar la transferencia de actores PPO entre tareas y el efecto del ajuste de coeficientes por entropía cruzada.
- Validación de pipelines de simulación: los artefactos `evaluation.json`, `manifest.json`, `SHA256SUMS` y `paired.json` permiten verificar reproducibilidad y comparar ejecuciones entre máquinas (Linux x86-64 y Apple silicon).
- Benchmarking de robustez ante perturbaciones: las 256 salidas nuevas y el panel adicional en Apple silicon (63/64 llegadas) permiten medir la tolerancia a perturbaciones de postura y retardo motor.
- Estudio de estrategias de frenado: el entrenamiento incluye un objetivo de frenado separado, útil para analizar el compromiso entre velocidad y estabilidad tras la línea de meta.
- Docencia y demostraciones de refuerzo aplicado a robótica: el repositorio incluye vídeos, replays y datos de evaluación que facilitan explicar el ciclo entrenamiento-evaluación en simulación.

## Benchmarks y rendimiento

| Modelo | Arena | Llegadas | Mediana en éxitos | Media en todas las salidas |
|---|---:|---:|---:|---:|
| Starting Pistol | 1,458 s | 254/256 | 1,435 s | 1,818 s |
| Breakaway | 1,313 s | 250/256 | 1,305 s | 2,446 s |

Datos adicionales de validación:

| Prueba | Resultado |
|---|---|
| Evaluación Linux, 5 salidas estándar | 1,458 s, 5/5 llegadas |
| Validación separada | 30/30 llegadas, media 1,445 s |
| Panel Apple silicon | 63/64 llegadas, media con penalizaciones 2,206 s |
| Continuación de 1 s, comando mantenido | 1/5 caídas |
| Continuación de 1 s, comando liberado | 0/5 caídas |

Las pruebas de 256 salidas se ejecutaron en Arena 0.7.0, runner 5, sobre Linux x86-64, con salidas 8668201 a 8668456. La media incluye la penalización de tiempo de Arena por cada salida fallida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto principal es un ONNX de política pequeña.
- GPU recomendadas: no disponible; al ser una política de control de red pequeña, la inferencia puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no disponible explícitamente, pero el tamaño del artefacto sugiere que cabe en cualquier equipo.
- Opciones de despliegue: evaluación mediante el CLI de Arena (`uv run arena score policy.onnx --event sprint-2m`) con Python 3.12 y runner versión 5; el modelo está pensado para el simulador, no para despliegue en robot físico.
- Latencia y throughput: no disponibles; la salida se especifica a 50 Hz.

## Comparativa con modelos similares

| Modelo | Arena | Llegadas (256) | Mediana en éxitos | Media con penalizaciones | Licencia |
|---|---:|---:|---:|---:|---|
| Starting Pistol | 1,458 s | 254/256 | 1,435 s | 1,818 s | no disponible |
| Breakaway | 1,313 s | 250/256 | 1,305 s | 2,446 s | no disponible |

Starting Pistol es más lento en las salidas completadas, pero falla menos y obtiene mejor media una vez incluidas las penalizaciones. No se dispone de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una exportación de competición para simulación y no ha sido validado en robots físicos.
- La licencia del modelo no está disponible, lo que impide confirmar condiciones de uso comercial.
- El clip renderizado local se comparte bajo CC BY-NC-SA 4.0, con restricción de uso no comercial.
- La tarea está acotada a un sprint recto de 2 m desde postura perturbada; no hay evidencia de generalización a otros recorridos o tareas.
- El comando de avance de 1,20 m/s es una entrada de control y no equivale a la velocidad real; el CLI de Arena puede seleccionar otro valor al buscar velocidades.
- El rendimiento depende del entorno de simulación (Arena 0.7.0, runner 5, Linux x86-64) y del panel de Apple silicon, con medias distintas entre plataformas.
- No se han publicado datos sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-starting-pistol
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/evaluation.json
- Checksums: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/SHA256SUMS
- Resultados emparejados: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/paired.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/blob/main/official.json
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-starting-pistol/tree/0aa4937dbe13a6b4fbc465351ab11423f93c2152
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado en Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABA1X4XM19RAZ4H7496
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Modelo Breakaway: https://huggingface.co/cagataydev/microduck-arena-breakaway/tree/03d184030ebc1e9d20ea32173d46853a16d101c1
