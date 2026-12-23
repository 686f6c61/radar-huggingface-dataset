# jrubiosainz/microduck-game-hillclimber

## Resumen

`jrubiosainz/microduck-game-hillclimber` es una política de control robótico en formato ONNX desarrollada por el usuario `jrubiosainz` (proyecto MICRODUCK GAME) como participante en la prueba de subida de 1,5 m de la Microduck Arena de Pollen Robotics. Se trata de un fine-tune con PPO de la política de referencia `pollen-robotics/microduck-sprint-2m-reference`, entrenada íntegramente en CPU dentro del simulador de la propia Arena (MuJoCo 3.10.0, runner versión 4), sin GPU ni datos nuevos.

La red conserva la arquitectura de la referencia: un MLP de 61 entradas, capas ocultas de 512, 256 y 128 neuronas con activación ELU, y 14 salidas de acción a 50 Hz. El entrenamiento encadena 375 iteraciones de PPO sobre `sprint-2m` y 5150 iteraciones adicionales sobre el circuito `hill-climb-1m5`, con selección del checkpoint `it05150`.

Su relevancia radica en que demuestra que es posible obtener una política competitiva (1,036 s en las semillas oficiales, 200/200 finalizaciones sin caídas en las semillas 1-200) con recursos de cómputo mínimos. Es un modelo estrictamente de simulación: ignora la velocidad comandada y no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (61 → 512 → 256 → 128 → 14, activación ELU) con normalizador de entrada congelado e integrado en el grafo |
| Parametros totales | no disponible (el tamaño del repositorio es de 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible (el repo base de Pollen Robotics tampoco declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La política es un perceptrón multicapa que mapea una observación de 61 valores a 14 acciones a 50 Hz. Hereda la forma y el normalizador de entrada de `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`), que se mantiene congelado. Los pesos se actualizaron mediante PPO en CPU dentro del runner y la física de la Microduck Arena (MuJoCo 3.10.0, runner versión 4).

La cadena de entrenamiento parte de la referencia `sprint-2m`, sobre la que se ejecutan 375 iteraciones de PPO (run r1, con las 15 primeras iteraciones dedicadas solo a entrenar un crítico nuevo). Después se pasa al circuito `hill-climb-1m5` con 5150 iteraciones adicionales repartidas en tres runs: h1 (hasta la iteración 1049, 144 copias paralelas del circuito), h2 (ramificado desde el checkpoint de la iteración 1049 de h1, hasta la 2799, 96 copias paralelas) y h4 (ramificado desde la iteración 2799 de h2, con las 25 primeras iteraciones entrenando solo el crítico). Cada iteración ejecuta 64 pasos de control por copia con la perturbación de arranque propia de la Arena.

La función de recompensa premia el avance hacia delante mientras corre el reloj de carrera y aplica penalizaciones pequeñas por velocidad lateral, velocidad de giro (yaw rate), deriva hacia las paredes y caídas. A partir de la iteración 2800 (run h4), un episodio también termina cuando el pato cruza la línea de meta, con una bonificación única equivalente a la recompensa de correr a 1,5 m/s por cada paso restante hasta el horizonte de 2,5 s. La velocidad comandada se fija internamente en 0,55 m/s (velocidad lateral, yaw rate, cabeza y cuerpo a cero) escribiéndola en los 13 slots de comando de la observación dentro del grafo, de modo que la orden externa se ignora.

## Capacidades

- Control de locomoción bípeda en simulación para el circuito de subida de 1,5 m (`hill-climb-1m5`) de la Microduck Arena.
- Ejecución de una marcha fija hacia delante a una velocidad interna de 0,55 m/s, sin responder a comandos de velocidad externos.
- Inferencia en CPU a 50 Hz con una única entrada `obs` de forma `[1, 61]` y una única salida `actions` de forma `[1, 14]`.
- Robustez a ruido gaussiano en la observación: con σ = 1e-4 y σ = 1e-3, 4 ejecuciones por semilla en las semillas 1-5, completa 20/20 finalizaciones en ambos casos con tiempos entre 1,036 y 1,040 s.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; es una política de control pura.

## Casos de uso

- Evaluación de referencia en la Microduck Arena: el modelo sirve como entrada de la prueba `hill-climb-1m5` mediante `arena score --event hill-climb-1m5`, permitiendo comparar tiempos y tasas de finalización frente a otras políticas.
- Estudio de entrenamiento con PPO en CPU: la cadena documentada (r1 → h1 → h2 → h4, con iteraciones iniciales solo de crítico y ramificación desde checkpoints intermedios) es un ejemplo reproducible de cómo escalar una política de referencia con recursos mínimos.
- Análisis de sensibilidad al ruido numérico: las filas de ruido σ = 1e-4 y 1e-3 permiten estudiar cómo una marcha caótica amplifica diferencias de redondeo en coma flotante entre máquinas.
- Benchmark de robustez de marcha: con 200/200 finalizaciones y 0 caídas en las semillas 1-200 (peor tiempo 1,10 s, p90 1,06 s), sirve como línea base de fiabilidad para políticas de locomoción en el circuito de subida.
- Investigación sobre recompensas con bonificación de meta: la modificación introducida en la iteración 2800 (terminación al cruzar la línea con bonificación equivalente a correr a 1,5 m/s por paso restante) es un caso práctico de diseño de recompensa para tareas cronometradas.
- Docencia y divulgación de RL aplicado a robótica: el modelo y su model card documentan de forma completa el pipeline (simulador, número de copias paralelas, pasos por iteración, criterios de selección de checkpoint) sin necesidad de GPU ni de datos adicionales.

## Benchmarks y rendimiento

| Ejecución local (runner de la Arena) | Puntuación (no finalizar = 60 s) | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,036 s | 1,036 s (peor 1,04) | 5/5 |
| Semillas 1-200 | 1,033 s | 1,033 s (p90 1,06, peor 1,10) | 200/200, 0 caídas |
| Semillas 1-5 con ruido de observación σ = 1e-4, 4 ejecuciones por semilla | 1,036-1,040 s (rango) | no disponible | 20/20 |
| Semillas 1-5 con ruido de observación σ = 1e-3, 4 ejecuciones por semilla | 1,036-1,040 s (rango) | no disponible | 20/20 |

En el barrido de `arena score --event hill-climb-1m5` sobre 18 velocidades comandadas entre 0,15 y 1,00 m/s, todas las velocidades producen 1,04 s, ya que el comando se ignora y el barrido informa del valor más bajo. Puntuado a 0,15 m/s: semilla 1 → 1,04 s, semilla 2 → 1,02 s, semilla 3 → 1,04 s, semilla 4 → 1,04 s, semilla 5 → 1,04 s; puntuación total 1,036 s con 5/5 finalizados. Los tiempos locales son indicativos: la máquina de la Arena puede diferir en unas centésimas de segundo.

## Requisitos de hardware

- VRAM estimada: no aplica; el entrenamiento se realizó íntegramente en CPU y la inferencia es un MLP de 61 → 512 → 256 → 128 → 14, ejecutable en CPU a 50 Hz.
- GPU recomendadas: ninguna; no se requiere GPU ni para entrenar ni para inferir según la model card.
- Cabe en cualquier equipo con CPU; el tamaño del repositorio es de 0,1 GB.
- Opciones de despliegue: runtime ONNX para cargar `policy.onnx` (entrada `obs` `[1, 61]`, salida `actions` `[1, 14]`), manifiesto `manifest.json` (schema 2 de microduck policy manifest) y el runner de la Microduck Arena con `arena score --event hill-climb-1m5`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: inferencia a 50 Hz (paso de control de 20 ms); no se publican cifras de latencia por inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `jrubiosainz/microduck-game-hillclimber` | MLP de control (ONNX) | no disponible | no aplica | 1,036 s en semillas 1-5; 200/200 en semillas 1-200 | no disponible | Hugging Face (707 descargas) |
| `pollen-robotics/microduck-sprint-2m-reference` | MLP de control (ONNX), modelo base | no disponible | no aplica | no disponible en la información proporcionada | no disponible (el repo base no declara licencia) | Hugging Face, referenciado como `base_model` |
| Otras entradas de la Microduck Arena | Políticas de control | no disponible | no aplica | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos de benchmarks de otros participantes de la Arena en la información proporcionada, por lo que la comparación cuantitativa con alternativas de la misma prueba no está disponible.

## Limitaciones y advertencias

- El modelo ignora la velocidad comandada: siempre corre hacia delante a su propio ritmo (comando interno fijo de 0,55 m/s) y nunca se detiene por sí mismo.
- Solo se ha ejecutado en simulación y se entrenó sin ninguna aleatorización sim-to-real. La model card advierte explícitamente de que no debe cargarse en un Microduck físico.
- La licencia no está disponible; el repositorio base de Pollen Robotics tampoco declara licencia propia, lo que deja sin resolver los términos de uso comercial y redistribución.
- La marcha es caótica y amplifica las diferencias de redondeo en coma flotante entre máquinas; los tiempos locales pueden variar en unas centésimas de segundo respecto a la máquina de la Arena.
- El modelo está especializado exclusivamente en el circuito `hill-climb-1m5`; no se documenta generalización a otros circuitos o eventos.
- El checkpoint seleccionado (`it05150`) es un checkpoint tardío del run h4; no se documenta un análisis de degradación por sobreentrenamiento más allá de los resultados reportados.
- No es un modelo de lenguaje: carece de capacidades de generación de texto, razonamiento, código, visión o multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
