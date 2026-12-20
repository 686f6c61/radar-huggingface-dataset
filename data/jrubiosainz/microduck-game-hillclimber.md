# jrubiosainz/microduck-game-hillclimber

## Resumen

`jrubiosainz/microduck-game-hillclimber` es una política de control para robótica entrenada mediante aprendizaje por refuerzo (PPO) y empaquetada en formato ONNX. Se trata de un fine-tune de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` de Pollen Robotics, especializada en recorrer el circuito de subida de 1,5 m del evento Hill Climb de la Microduck Arena. El modelo resuelve el problema de generar una marcha estable y rápida sobre terreno inclinado a partir de observaciones crudas de 61 dimensiones, produciendo 14 acciones de control a 50 Hz.

Su relevancia radica en que demuestra que es posible obtener resultados competitivos (1,044 s en el conjunto oficial de semillas, 200/200 finalizaciones sin caídas en las semillas 1-200) entrenando exclusivamente en CPU, sin GPU, sin datos nuevos y sin cómputo de pago, reutilizando el simulador y el runner de la propia Arena (MuJoCo 3.10.0). La red mantiene la arquitectura de la referencia: un perceptrón multicapa de 61 → 512 → 256 → 128 → 14 con activación ELU y normalizador de entrada congelado.

Es importante señalar que se trata de un modelo de simulación pura: ignora la velocidad comandada (escribe un comando interno fijo de 0,55 m/s en el grafo) y no incorpora aleatorización sim-to-real, por lo que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) 61 → 512 → 256 → 128 → 14, activación ELU |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB; no se declara el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos ONNX en precisión nativa) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | No disponible (el repo base de Pollen Robotics no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La política es un MLP de cuatro capas (61 → 512 → 256 → 128 → 14) con activación ELU, heredado de la referencia `microduck-sprint-2m-reference` (revisión `3e59e802`, `policy.onnx` sha256 `adbc1594ccfc…`). La entrada es un vector de observación de 61 dimensiones y la salida son 14 acciones de control, ejecutadas a 50 Hz. El normalizador de entrada de la referencia se mantiene congelado y está integrado dentro del grafo ONNX, de modo que el modelo consume observaciones crudas. Además, el grafo escribe un comando interno fijo (velocidad frontal 0,55 m/s, velocidad lateral, velocidad de guiñada, cabeza y cuerpo a cero) en las 13 ranuras de comando de la observación, por lo que la velocidad comandada externamente se ignora.

El entrenamiento se realizó con PPO en CPU dentro del runner y la física de la propia Arena (MuJoCo 3.10.0, versión 4 del runner), en una cadena de tres fases: 375 iteraciones PPO sobre sprint-2m (run r1), 5250 iteraciones sobre hill-climb-1m5 (runs h1, h2 y h4, con ramificaciones desde los checkpoints de las iteraciones 1049 y 2799) y selección del checkpoint `it05250`. La función de recompensa premia el progreso frontal mientras corre el reloj de carrera, con penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caídas; a partir de la iteración 2800 se añade un bonus único al cruzar la línea equivalente a correr a 1,5 m/s durante los pasos restantes hasta el horizonte de 2,5 s. Se usaron 144 copias paralelas del circuito (iteraciones 0-1049) y 96 a partir de la 1050, con 64 pasos de control por iteración y la perturbación de arranque propia de la Arena.

## Capacidades

- Control locomotor en simulación: genera una marcha estable para recorrer el circuito de subida de 1,5 m a una velocidad propia fija de aproximadamente 0,55 m/s.
- Inferencia en tiempo real: salida de 14 acciones a 50 Hz a partir de observaciones crudas de 61 dimensiones, con normalización integrada en el grafo ONNX.
- Robustez a ruido de observación: finaliza 20/20 ejecuciones con ruido gaussiano σ = 1e-04 y σ = 1e-03 sobre las semillas oficiales.
- Reproducibilidad determinista en simulación: 200/200 finalizaciones sin caídas en las semillas 1-200.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No responde a comandos de velocidad: ignora el twist comandado y no se detiene por sí mismo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede registrarse como participante del evento Hill Climb de 1,5 m y ejecutarse con `arena score --event hill-climb-1m5`, obteniendo 1,044 s en las semillas oficiales 1-5.
- Investigación en aprendizaje por refuerzo en CPU: sirve como caso de estudio reproducible de una cadena de fine-tuning PPO (r1 → h1 → h2 → h4) con currículo de checkpoints y selección tardía, útil para comparar metodologías de entrenamiento sin GPU.
- Benchmark de robustez numérica: las filas de ruido gaussiano (σ = 1e-04 y 1e-03) permiten medir cómo un gait caótico amplifica diferencias de redondeo en coma flotante entre máquinas, un problema relevante para portabilidad de políticas ONNX.
- Docencia y divulgación de robótica: el modelo ilustra de forma concreta el ciclo observación-acción a 50 Hz, la integración de normalizadores en el grafo y el empaquetado con el manifiesto de políticas de microduck.
- Desarrollo de herramientas de simulación: puede usarse como política de referencia para validar runners, versiones de MuJoCo o cambios en el simulador de la Arena, comparando tiempos contra el valor publicado de 1,044 s.
- Pruebas de integración de ONNX Runtime: al ser un grafo pequeño (0,1 GB) con una entrada `[1, 61]` y una salida `[1, 14]`, es adecuado para verificar pipelines de inferencia ONNX en CPU y metadatos de procedencia (`microduck_game_*`).
- Línea base para experimentos de sim-to-real: aunque no está destinado a un robot físico, puede servir como punto de partida para estudiar qué aleatorizaciones serían necesarias antes de transferir una política de este tipo.

## Benchmarks y rendimiento

| Ejecución local (runner de Arena) | Puntuación (no finalizar = 60 s) | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,044 s | 1,044 s (peor 1,06) | 5/5 |
| Semillas 1-200 | 1,037 s | 1,037 s (p90 1,06, peor 1,16) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 1,040-1,044 s (rango) | — | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 1,032-1,044 s (rango) | — | 20/20 |

La salida de `arena score --event hill-climb-1m5` sobre este archivo barre 18 velocidades comandadas (0,15-1,00 m/s) y todas reportan 1,06 s, porque el comando se ignora; la puntuación final se calcula a 0,15 m/s: semilla 1 = 1,06 s, semilla 2 = 1,02 s, semilla 3 = 1,06 s, semilla 4 = 1,04 s, semilla 5 = 1,04 s, con puntuación global de 1,044 s y 5/5 finalizados. El autor advierte que los tiempos locales son indicativos y que la máquina de la Arena puede diferir en unas centésimas de segundo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU. El repositorio completo ocupa 0,1 GB y el grafo ONNX es un MLP pequeño.
- GPU recomendadas: no se requiere GPU; el entrenamiento PPO se realizó íntegramente en CPU según el autor.
- Cabe en cualquier equipo consumer: sí, al ser un MLP de 61 → 512 → 256 → 128 → 14, la inferencia es trivial para cualquier CPU moderna.
- Opciones de despliegue: ONNX Runtime para inferencia directa; el runner de la Microduck Arena y las herramientas `microduck_rl` de Pollen Robotics para el flujo de evaluación (`arena score`).
- Latencia y throughput estimados: la política está diseñada para 50 Hz de control (20 ms por paso); no se publican mediciones de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en Hill Climb 1,5 m | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-hillclimber` | Política RL (MLP, ONNX) | No disponible | No aplica | 1,044 s (semillas 1-5), 200/200 finalizados | No disponible | Hugging Face (656 descargas) |
| `pollen-robotics/microduck-sprint-2m-reference` | Política RL de referencia (MLP, ONNX) | No disponible | No aplica | No disponible para Hill Climb; entrenada para sprint-2m | No disponible (el autor indica que el repo base no declara licencia) | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas RL (ONNX) | No disponible | No aplica | No disponible | No disponible | Hugging Face Spaces de la Arena |

No se dispone de datos públicos de rendimiento de otras entradas de la Arena en la información proporcionada, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Simulación pura: el modelo solo ha ejecutado en simulación y se entrenó sin aleatorización sim-to-real. El autor indica explícitamente que no debe cargarse en un Microduck físico.
- Ignora el comando: escribe un comando interno fijo de 0,55 m/s en las 13 ranuras de comando de la observación, por lo que la velocidad comandada externamente no tiene efecto; siempre corre hacia adelante a su propio ritmo y nunca se detiene por sí mismo.
- Sensibilidad a diferencias numéricas: el gait es caótico y amplifica diferencias de redondeo en coma flotante entre máquinas; los tiempos locales pueden variar unas centésimas de segundo respecto a la máquina de la Arena.
- Licencia no disponible: ni este repositorio ni el modelo base de Pollen Robotics declaran licencia, lo que deja sin resolver las condiciones de uso comercial y redistribución.
- Alcance restringido: es una política específica para el circuito hill-climb-1m5 de la Arena; no se ha validado en otros circuitos, terrenos ni tareas.
- Sin capacidades de lenguaje: no procesa texto, no soporta tool calling ni agentes; cualquier uso fuera del pipeline de control robótico en simulación no está contemplado.
- Sesgos: no se han documentado sesgos específicos en la información disponible, aunque al tratarse de una política entrenada en un simulador concreto, su comportamiento está sesgado hacia la dinámica y las condiciones de ese simulador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics: https://huggingface.co/pollen-robotics
