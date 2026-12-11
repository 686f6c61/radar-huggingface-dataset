# jrubiosainz/microduck-game-sprinter-ppo

## Resumen

microduck-game-sprinter-ppo es una política de control para el robot cuadrúpedo Microduck de Pollen Robotics, presentada como participante del evento Sprint de 2 m de la Microduck Arena. No es un modelo de lenguaje: es una red neuronal pequeña que mapea observaciones proprioceptivas y de comando (61 entradas) a acciones motoras (14 salidas) a 50 Hz, empaquetada en ONNX. La desarrolla el proyecto independiente MICRODUCK GAME (usuario jrubiosainz) a partir de la política de referencia pollen-robotics/microduck-sprint-2m-reference, sobre la que aplica un ajuste fino con PPO.

El interés técnico está en que demuestra un ciclo completo de entrenamiento por refuerzo ejecutado íntegramente en CPU, dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner versión 4), sin GPU, sin datos nuevos y sin cómputo de pago. El resultado declarado es 1,432 s en las semillas oficiales 1-5 y 200/200 llegadas sin caídas en las semillas 1-200.

La política ignora deliberadamente el twist comandado: escribe un comando interno fijo (0,55 m/s de avance, velocidad lateral, yaw, cabeza y cuerpo a cero) en las 13 ranuras de comando de la observación, dentro del grafo. Por tanto solo sirve para simulación y no debe cargarse en un robot físico. El repositorio ocupa 0,0 GB y contiene únicamente `policy.onnx` y `manifest.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) 61 → 512 → 256 → 128 → 14 con activación ELU |
| Parametros totales | no disponible (el repo ocupa 0,0 GB; la red es de tamaño reducido) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en precisión original) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | no disponible (el repo base de Pollen Robotics tampoco declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), más `manifest.json` con esquema 2 del manifiesto de políticas microduck |
| Entrada / salida | `obs` [1, 61] → `actions` [1, 14], a 50 Hz, observaciones en crudo (normalizador incluido en el grafo) |
| Frecuencia de control | 50 Hz |
| Modelo base | pollen-robotics/microduck-sprint-2m-reference (revisión `3e59e802`) |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La red conserva la forma exacta de la referencia de Pollen Robotics: un MLP de cuatro capas (61 → 512 → 256 → 128 → 14) con activaciones ELU. El normalizador de entrada de la referencia se mantiene congelado y queda embebido en el grafo ONNX, de modo que la política consume observaciones en crudo. El ajuste fino se realizó con PPO sobre la propia política de referencia, usando el runner y la física de la Microduck Arena (MuJoCo 3.10.0, runner versión 4) sobre el circuito del evento sprint-2m.

El entrenamiento consistió en 2.850 iteraciones PPO (run r1) con un comando interno de avance de 0,55 m/s. Se usaron 192 copias paralelas del circuito para las iteraciones 0-474 y 96 copias desde la iteración 475 en adelante (la ejecución se reanudó desde su checkpoint de la iteración 475 con menos workers), con 64 pasos de control por iteración y la perturbación de arranque propia de la Arena. La función de recompensa combina progreso hacia delante mientras corre el reloj de carrera, con penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caída. El checkpoint seleccionado fue `it02850`, validado primero en las semillas oficiales 1-5 y en 20 semillas reservadas (1001-1020) sin caídas, y después en las 200 semillas de la tabla de resultados. No se emplearon GPU, datos nuevos ni cómputo de pago.

## Capacidades

- Locomoción de sprint en línea recta sobre el circuito de 2 m de la Microduck Arena, en simulación.
- Control a 50 Hz con observaciones en crudo y normalizador integrado en el grafo ONNX.
- Robustez declarada frente a ruido gaussiano en las observaciones: con σ = 1e-04 y σ = 1e-03, 20/20 llegadas en cada caso sobre las semillas 1-5.
- Estabilidad: 200/200 llegadas y 0 caídas en las semillas 1-200.
- Inferencia en CPU, sin requisitos de acelerador.
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento: no es un modelo generativo de texto.
- No responde al comando de velocidad: el twist comandado se sobrescribe dentro del grafo con un valor fijo.

## Casos de uso

- Participación en el evento Sprint de 2 m de la Microduck Arena: el archivo se evalúa con `arena score --event sprint-2m` y sirve como entrada lista para la clasificación del evento, con 1,432 s en las semillas oficiales.
- Referencia de línea base para PPO en CPU: sirve para reproducir un ciclo de ajuste fino completo sobre una política de locomotion sin GPU, útil en docencia o investigación con recursos limitados.
- Estudio de robustez frente a ruido de observación: las filas con σ = 1e-04 y σ = 1e-03 permiten analizar cómo un gait caótico amplifica diferencias de redondeo en coma flotante entre máquinas.
- Pruebas de regresión del runner y la física de la Arena: al ser determinista por semilla y con tiempos declarados por semilla, permite detectar cambios en MuJoCo 3.10.0 o en el runner versión 4.
- Evaluación de estrategias de selección de checkpoints: el autor documenta la elección de `it02850` tras validar en semillas reservadas, un caso práctico de separación entre validación y evaluación.
- Integración en pipelines de simulación con ONNX Runtime: el contrato de entrada/salida ([1, 61] → [1, 14] a 50 Hz) permite conectarlo a un bucle de control propio en CPU para experimentos de comparación de políticas.
- Análisis de sensibilidad al comando: el barrido de 21 velocidades comandadas (0,20-1,20 m/s) que devuelve siempre 1,42 s documenta el comportamiento de una política que ignora la consigna.

## Benchmarks y rendimiento

Resultados declarados por el autor con el runner de la Arena (puntuación con no-llegada = 50 s):

| Ejecución local, runner de la Arena | Puntuación | Media de finalistas | Llegadas |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,432 s | 1,432 s (peor 1,46) | 5/5 |
| Semillas 1-200 | 1,411 s | 1,411 s (p90 1,44, peor 1,50) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 1,420-1,440 s (rango) | — | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 1,408-1,432 s (rango) | — | 20/20 |

Salida de `arena score --event sprint-2m` sobre el archivo: barrido de 21 velocidades comandadas entre 0,20 y 1,20 m/s, todas con 1,42 s; puntuado a 0,20 m/s, semilla 1: 1,42 s; semilla 2: 1,44 s; semilla 3: 1,40 s; semilla 4: 1,44 s; semilla 5: 1,46 s; puntuación 1,432 s, 5/5 finalizadas. El autor advierte que los tiempos locales son indicativos y pueden diferir en centésimas en la máquina de la Arena.

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible, ni serían aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: ninguna; el autor entrenó y evaluó sin GPU.
- Cabe en cualquier GPU de consumo e incluso en CPU sin acelerador, dado el tamaño reducido de la red (61 → 512 → 256 → 128 → 14).
- Opciones de despliegue: ONNX Runtime con el contrato `obs` [1, 61] → `actions` [1, 14] a 50 Hz; el runner de la Microduck Arena (`arena score --event sprint-2m`) para evaluación oficial; el ecosistema `microduck` / `microduck_rl` de Pollen Robotics para publicación y validación del manifiesto.
- Latencia y throughput estimados: no disponibles de forma numérica; el control opera a 50 Hz y el tiempo de episodio declarado es de 1,432 s en las semillas oficiales.
- Requiere el simulador MuJoCo 3.10.0 y el runner versión 4 de la Arena para reproducir los resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en sprint-2m | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-sprinter-ppo | no disponible (MLP 61→512→256→128→14) | no aplica | 1,432 s en semillas 1-5; 200/200 llegadas en semillas 1-200 | no disponible | Hugging Face, ONNX, 303 descargas |
| pollen-robotics/microduck-sprint-2m-reference | no disponible | no aplica | no disponible en la información proporcionada | no disponible (el repo base no declara licencia propia) | Hugging Face, modelo base del anterior |
| Otras entradas de la Microduck Arena | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Hugging Face Spaces de la Arena |

No se dispone de datos de benchmarks de las alternativas en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda limitada al modelo base y a las entradas de la Arena, sin cifras publicadas.

## Limitaciones y advertencias

- Solo simulación: la política nunca se ha ejecutado en un robot físico y se entrenó sin aleatorización sim-to-real. El autor indica explícitamente que no debe cargarse en un Microduck real.
- Ignora el twist comandado: siempre avanza en línea recta a su propio ritmo y nunca se detiene por sí sola; el barrido de 21 velocidades devuelve el mismo tiempo.
- Licencia no disponible: ni este repositorio ni el modelo base de Pollen Robotics declaran licencia propia, lo que impide determinar las condiciones de uso comercial.
- Sesgos conocidos: no aplica en el sentido de sesgos lingüísticos, pero la política está sobreajustada al circuito y a las condiciones del evento sprint-2m de la Arena.
- Riesgo de alucinación: no aplica; el riesgo equivalente es la fragilidad ante cambios de física, runner o versión de MuJoCo distintos de los usados en el entrenamiento.
- Los tiempos locales son indicativos y pueden variar en centésimas de segundo en la máquina de la Arena.
- El gait es caótico y amplifica diferencias de redondeo en coma flotante entre máquinas; el autor usa ruido gaussiano como aproximación a ese efecto.
- El repositorio no incluye datos de entrenamiento ni scripts de entrenamiento, solo `policy.onnx` y `manifest.json`, lo que limita la reproducibilidad completa del ajuste PPO.
- El ajuste se realizó con ayuda de GitHub Copilot según los créditos del autor; no se detalla el alcance de esa asistencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-sprinter-ppo
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
