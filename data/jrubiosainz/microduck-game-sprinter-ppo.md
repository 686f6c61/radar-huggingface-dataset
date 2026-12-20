# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

`microduck-game-sprinter-ppo` es una política de control para el robot cuadrúpedo Microduck de Pollen Robotics, publicada por el usuario `jrubiosainz` como participante en la prueba de Sprint de 2 m de la Microduck Arena. Se trata de un fine-tune de la política de referencia `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`), entrenada adicionalmente con PPO (Proximal Policy Optimization) en CPU dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner versión 4), sin GPU ni datos nuevos.

La red conserva la arquitectura de la referencia: un perceptrón multicapa de 61 entradas, capas ocultas de 512, 256 y 128 neuronas con activación ELU, y 14 salidas de acción, ejecutándose a 50 Hz. El resultado es una política que completa el sprint de 2 m en 1,452 s de media sobre las semillas oficiales (1-5), con 200/200 finalizaciones y 0 caídas en las semillas 1-200.

Su relevancia es acotada pero clara: es un ejemplo reproducible de entrenamiento por refuerzo de bajo coste (solo CPU) sobre un entorno de simulación robótica abierto, útil como referencia metodológica y como participante de benchmark. No es un modelo de lenguaje ni un modelo de propósito general: es una política de control que ignora por completo la velocidad comandada y solo debe ejecutarse en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (61 → 512 → 256 → 128 → 14, activación ELU), política de control robótico |
| Parametros totales | no disponible (el repo ocupa 0.0 GB; el modelo base se denomina "2m reference", sin desglose de parámetros publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones por paso, 50 Hz) |
| Tipos de cuantizacion | no disponible (exportado en ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | no disponible (el repo base de Pollen Robotics no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política es un MLP de cuatro capas (61 entradas, 512, 256, 128 ocultas y 14 salidas) con activación ELU, heredado de la referencia de Pollen Robotics. Mantiene congelado el normalizador de entradas de la referencia (integrado en el grafo ONNX, de modo que la entrada `obs` `[1, 61]` son observaciones en bruto) y produce `actions` `[1, 14]` a 50 Hz. Además, escribe un comando interno fijo (velocidad frontal 0,55 m/s, velocidad lateral nula, yaw rate, cabeza y cuerpo a cero) en los 13 slots de comando de la observación dentro del grafo, por lo que el twist comandado externamente se ignora.

El entrenamiento consistió en 2250 iteraciones de PPO sobre el circuito de sprint de 2 m, con 192 copias paralelas del entorno en las iteraciones 0-474 y 96 a partir de la 475 (el run se reanudó desde su checkpoint de la iteración 475 con menos workers), 64 pasos de control por iteración y la perturbación de inicio propia de la Arena. La función de recompensa premia el progreso frontal mientras corre el reloj de carrera y aplica penalizaciones pequeñas por velocidad lateral, yaw rate, deriva hacia las paredes y caída. El checkpoint seleccionado fue `it02250`, de la ejecución r1, validado primero en las semillas oficiales 1-5 y en 20 semillas reservadas (1001-1020) sin caídas.

## Capacidades

- Control locomotor de un robot cuadrúpedo simulado (Microduck) en la tarea de sprint de 2 m.
- Política reactiva a observaciones en bruto de 61 dimensiones, sin normalización externa necesaria.
- Ejecución determinista a 50 Hz mediante un único archivo ONNX con una entrada y una salida.
- Tolerancia a ruido gaussiano en observaciones: con σ = 1e-04 y σ = 1e-03 (4 ejecuciones por semilla en semillas 1-5) completa 20/20 en ambos casos, con tiempos entre 1,444 y 1,460 s.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No responde a comandos de velocidad: ignora el twist comandado y corre siempre hacia adelante a su propio ritmo.

## Casos de uso

- Benchmark de referencia en la Microduck Arena: la política puede inscribirse en la prueba de Sprint de 2 m y compararse con otras entradas usando las semillas oficiales 1-5, con un tiempo esperado de 1,452 s y 5/5 finalizaciones.
- Estudio de robustez numérica en simulación: las filas de ruido de la model card (σ = 1e-04 y 1e-03) permiten evaluar cómo un gait caótico amplifica diferencias de redondeo en coma flotante entre máquinas, útil para diseñar protocolos de reproducibilidad en RL.
- Línea base para experimentos de PPO en CPU: el run completo (2250 iteraciones, sin GPU ni datos nuevos) sirve como punto de partida documentado para probar cambios de recompensa, número de workers o perturbaciones de inicio en el mismo entorno.
- Validación de pipelines de publicación de políticas microduck: el repo incluye `manifest.json` schema 2 generado con el código `microduck_rl` de Pollen, por lo que es un ejemplo real de empaquetado y metadatos de procedencia (`microduck_game_*`).
- Docencia y divulgación de RL aplicado a robótica: el caso ilustra de forma compacta el ciclo completo (política base, fine-tune PPO, selección de checkpoint, evaluación en semillas held-out y análisis de ruido) con coste de cómputo mínimo.
- Pruebas de integración del runner de la Arena: al ser una política ONNX autocontenida con normalizador integrado, sirve para verificar que un runner (MuJoCo 3.10.0, versión 4) carga correctamente observaciones en bruto y produce acciones a 50 Hz.

## Benchmarks y rendimiento

Resultados publicados en la model card (runner de la Arena; puntuación con no-finalización = 50 s):

| Ejecución local (runner de la Arena) | Puntuación | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,452 s | 1,452 s (peor 1,48) | 5/5 |
| Semillas 1-200 | 1,455 s | 1,455 s (p90 1,48, peor 1,58) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 runs por semilla | 1,444-1,460 s (rango) | no disponible | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 runs por semilla | 1,444-1,456 s (rango) | no disponible | 20/20 |

Barrido de `arena score --event sprint-2m`: las 21 velocidades comandadas entre 0,20 y 1,20 m/s dan el mismo tiempo (1,46 s), porque el comando se ignora; el sweep puntúa a 0,20 m/s. Desglose por semilla: seed 1 = 1,46 s, seed 2 = 1,42 s, seed 3 = 1,44 s, seed 4 = 1,46 s, seed 5 = 1,48 s; puntuación 1,452 s, 5/5 finalizados. El autor advierte de que los tiempos locales son indicativos y pueden variar unas centésimas entre máquinas.

## Requisitos de hardware

- Inferencia en CPU: el entrenamiento se realizó íntegramente en CPU y la política es un MLP de 61 → 512 → 256 → 128 → 14 ejecutado a 50 Hz; la carga computacional de la red es despreciable frente a la simulación física.
- VRAM estimada: no disponible; al ser un ONNX pequeño, no requiere GPU y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU ni en entrenamiento ni en inferencia.
- GPU de consumo: irrelevante para la política; el cuello de botella es el simulador MuJoCo 3.10.0 (runner versión 4), no la red.
- Opciones de despliegue: carga del `policy.onnx` mediante el runner de la Microduck Arena o cualquier runtime ONNX compatible con una entrada `[1, 61]` y una salida `[1, 14]` a 50 Hz; el repo incluye `manifest.json` schema 2 para el flujo de publicación de `microduck_rl`.
- Latencia y throughput: no se publican cifras de latencia de inferencia; el único dato temporal es el tiempo de carrera en simulación (1,452 s de media en semillas 1-5).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-sprinter-ppo` | Política RL (MLP, ONNX) | no disponible (MLP 61-512-256-128-14) | Entrada fija de 61 observaciones, 50 Hz | 1,452 s en semillas 1-5; 200/200 en semillas 1-200 | no disponible | Hugging Face, 476 descargas |
| `pollen-robotics/microduck-sprint-2m-reference` | Política de referencia (base del fine-tune) | no disponible | Entrada fija de 61 observaciones, 50 Hz | no disponible en la información proporcionada | no disponible (el repo base no declara licencia) | Hugging Face |
| Otras entradas de la Microduck Arena | Políticas RL para el mismo entorno | no disponible | no disponible | no disponible | no disponible | Hugging Face Spaces de la Arena |

No se dispone de datos de benchmarks de la política de referencia ni de otras entradas de la Arena en la información proporcionada, por lo que la comparación numérica se limita al resultado propio del modelo.

## Limitaciones y advertencias

- No apta para robot real: la política ignora el twist comandado, corre siempre hacia adelante a su propio ritmo, nunca se detiene por sí sola y se entrenó sin randomización sim-to-real. El autor indica explícitamente que no debe cargarse en un Microduck físico.
- Solo simulación: ha sido ejecutada únicamente en el simulador de la Arena (MuJoCo 3.10.0, runner versión 4).
- Licencia no disponible: ni este repo ni el modelo base de Pollen Robotics declaran licencia, lo que impide determinar condiciones de uso comercial o redistribución.
- Sin capacidad de seguimiento de comandos: cualquier velocidad comandada entre 0,20 y 1,20 m/s produce el mismo tiempo de carrera (1,46 s en el sweep), por lo que no sirve para tareas que requieran control de velocidad.
- Reproducibilidad sensible: el autor señala que un gait caótico amplifica las diferencias de redondeo en coma flotante entre máquinas, con variaciones de unas centésimas de segundo; las filas de ruido gaussiano son un sustituto de ese efecto.
- Sin datos de sesgo ni de alucinación aplicables (no es un modelo de lenguaje), pero tampoco hay evaluación fuera del circuito de sprint de 2 m ni en otras condiciones de terreno.
- Metadatos incompletos: no se publican número de parámetros, licencia, idiomas (no aplica) ni resultados de la política base para comparar la mejora del fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
