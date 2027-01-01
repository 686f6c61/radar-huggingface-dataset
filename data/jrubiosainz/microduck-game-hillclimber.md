# jrubiosainz/microduck-game-hillclimber

## Resumen

microduck-game-hillclimber es una política de control para robótica desarrollada por jrubiosainz como participante en la prueba de subida de 1,5 m de la Microduck Arena, un espacio de competición en simulación impulsado por Pollen Robotics. Se trata de un fine-tune de la política de referencia `pollen-robotics/microduck-sprint-2m-reference`, llevado a cabo con PPO sobre CPU y dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner versión 4).

La red conserva la arquitectura exacta del modelo base: un perceptrón multicapa de 61 entradas a 14 salidas con capas ocultas de 512, 256 y 128 neuronas y activación ELU, exportado en ONNX y ejecutado a 50 Hz. Su relevancia radica en que demuestra que es posible obtener una política competitiva sin GPU ni datos nuevos: completa los 200 semillas de evaluación con un tiempo medio de 1,044 s, 200/200 finalizaciones y cero caídas.

No obstante, la política está diseñada exclusivamente para simulación: ignora la velocidad comandada e incrusta en el grafo un comando interno fijo (0,55 m/s hacia delante), por lo que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (61 → 512 → 256 → 128 → 14, activación ELU) |
| Parametros totales | No disponible (la red base se denomina sprint-2m, pero no se explicita el recuento en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control: observación de 61 valores por paso, 50 Hz) |
| Tipos de cuantizacion | No disponible (pesos ONNX flotantes) |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política hereda la forma de la red de referencia `pollen-robotics/microduck-sprint-2m-reference` (revisión `3e59e802`, `policy.onnx` sha256 `adbc1594ccfc…`): un MLP de 61 entradas, tres capas ocultas de 512, 256 y 128 unidades con ELU y 14 salidas. El normalizador de entrada del modelo base se mantiene congelado y queda incrustado en el grafo ONNX, de modo que la entrada son observaciones en bruto de 61 valores y la salida son 14 acciones. Se añaden 13 ranuras de comando de observación fijas dentro del grafo (velocidad de avance 0,55 m/s, velocidad lateral cero, yaw rate, cabeza y cuerpo), lo que hace que la velocidad comandada se ignore en la práctica.

El entrenamiento se realizó mediante PPO en CPU dentro del runner y la física de la Arena, en una cadena de tres ejecuciones: la referencia sprint-2m con 375 iteraciones de PPO (run r1, cuyas 15 primeras iteraciones solo entrenaron un crítico nuevo); 4.925 iteraciones sobre hill-climb-1m5 repartidas entre run h1 (hasta la iteración 1049), run h2 (desde el checkpoint 1049, hasta 2799) y run h4 (desde el checkpoint 2799, con 25 iteraciones iniciales de crítico). La recompensa combina progreso hacia delante mientras corre el reloj de la carrera, penalizaciones por velocidad lateral, yaw rate, deriva hacia las paredes y caídas; desde la iteración 2800 se añade un bonus único al cruzar la línea equivalente a correr a 1,5 m/s durante los pasos restantes hasta el horizonte de 2,5 s. Se usaron 144 copias paralelas del circuito (h1) y 96 desde la iteración 1050 (h2 y h4), con 64 pasos de control por iteración y la perturbación de arranque propia de la Arena. El checkpoint seleccionado fue `it04925`. No se usó GPU, ni datos nuevos, ni cómputo de pago.

## Capacidades

- Control de locomoción en simulación para la prueba de subida de 1,5 m del circuito `hill-climb-1m5` de la Microduck Arena.
- Ejecución determinista a 50 Hz con una única entrada `obs` de forma `[1, 61]` y una única salida `actions` de forma `[1, 14]`.
- Finalización robusta: 200/200 semillas completadas sin caídas, con tiempo medio de 1,044 s y peor caso de 1,16 s.
- Tolerancia a ruido en observación: con σ = 1e-04 y σ = 1e-03 (4 ejecuciones por semilla, semillas 1–5) completa 20/20 en ambos casos, con rangos de 1,040–1,044 s y 1,044–1,056 s respectivamente.
- No soporta comandos de velocidad: todas las velocidades del barrido (0,15–1,00 m/s) producen el mismo tiempo, porque el comando interno está fijado en el grafo.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes: es una política de control numérico.
- No incluye parada autónoma: siempre avanza hasta finalizar el episodio o agotar el horizonte.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: la política puede cargarse directamente en el runner oficial (`arena score --event hill-climb-1m5`) para reproducir el tiempo de 1,040 s en las semillas 1–5 y comparar frente a otros participantes.
- Referencia de reproducibilidad para experimentos de RL en CPU: sirve como línea base completa y documentada (cadena de runs, checkpoints e hiperparámetros de paralelismo) para validar pipelines PPO en entornos MuJoCo sin acelerador.
- Estudio de robustez frente a ruido numérico: las filas de ruido gaussiano en observación permiten medir cómo se degrada una marcha caótica al trasladarla a otra máquina con diferencias de redondeo en coma flotante.
- Análisis de transferencia entre circuitos: al partir de la referencia sprint-2m y continuar sobre hill-climb-1m5, el modelo permite estudiar qué se conserva y qué se reespecializa al cambiar de recorrido.
- Generación de trayectorias sintéticas para aprendizaje por imitación: las 14 acciones a 50 Hz sobre 200 semillas pueden registrarse como demostraciones para entrenar políticas más ligeras o destiladas.
- Pruebas de integración del manifiesto de políticas microduck: el `manifest.json` (esquema 2, generado con el código de publicación de `microduck_rl`) permite validar herramientas de carga, metadatos y firma de modelos dentro del ecosistema Pollen.
- Evaluación comparativa de coste de cómputo: al haberse entrenado íntegramente en CPU, sirve como cota inferior de recursos para justificar o descartar el uso de GPU en experimentos similares.

## Benchmarks y rendimiento

Resultados publicados por el autor con el runner de la Arena (puntuación de no finalización = 60 s):

| Ejecución local (Arena runner) | Puntuación | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1–5 (conjunto oficial) | 1,040 s | 1,040 s (peor 1,06) | 5/5 |
| Semillas 1–200 | 1,044 s | 1,044 s (p90 1,06, peor 1,16) | 200/200, 0 caídas |
| Semillas 1–5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 1,040–1,044 s (rango) | — | 20/20 |
| Semillas 1–5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 1,044–1,056 s (rango) | — | 20/20 |

Salida de `arena score --event hill-climb-1m5` sobre el archivo: el barrido de 18 velocidades comandadas (0,15–1,00 m/s) devuelve 1,06 s en todas ellas y se puntúa a 0,15 m/s; por semilla, 1,06 s (semilla 1), 1,02 s (semilla 2), 1,04 s (semilla 3), 1,04 s (semilla 4) y 1,04 s (semilla 5), con resultado de 1,040 s, 5/5 finalizados y replay desde la semilla 4. El autor advierte de que los tiempos locales son indicativos y pueden diferir en unas centésimas en otra máquina.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: la política es un MLP de 61 a 14 con tres capas ocultas; no requiere GPU.
- VRAM estimada: 0 GB (ejecución en CPU a 50 Hz sobre una observación de 61 valores por paso).
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente y el entrenamiento también se completó en CPU.
- Cabe en cualquier máquina, incluidos equipos de consumo sin acelerador gráfico.
- Opciones de despliegue: el runner de la Microduck Arena (MuJoCo 3.10.0, runner versión 4), carga directa del ONNX con ONNX Runtime y el ecosistema de la librería `microduck` a partir del `manifest.json`; el repositorio ocupa 0,1 GB.
- Latencia y throughput: 50 Hz fijos por diseño; no se han publicado mediciones de throughput más allá de la ejecución en el simulador.
- No disponible: requisitos para despliegue en hardware robótico físico, ya que el modelo no está pensado para ello.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observación | Rendimiento en hill-climb-1m5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | No disponible (MLP 61 → 512 → 256 → 128 → 14) | Observación de 61 valores, 50 Hz | 1,040 s en semillas 1–5; 1,044 s de media en semillas 1–200, 200/200 | No disponible | ONNX + manifiesto en Hugging Face (751 descargas) |
| pollen-robotics/microduck-sprint-2m-reference | No disponible | Observación de 61 valores, 50 Hz | No disponible (modelo base, entrenado para sprint-2m) | No disponible (el repo base no declara licencia propia) | Modelo de referencia de Pollen Robotics en Hugging Face |
| Otros participantes de la Microduck Arena (evento hill-climb-1m5) | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

## Limitaciones y advertencias

- No apta para robot real: la política ignora la velocidad comandada, siempre corre hacia delante a su propio ritmo y nunca se detiene por sí misma; además, solo ha ejecutado en simulación y se entrenó sin ninguna aleatorización de sim-to-real. El autor indica explícitamente que no debe cargarse en un Microduck físico.
- Sin control de parada ni de twist: las 13 ranuras de comando quedan fijadas en el grafo, por lo que no es posible modular velocidad, giro ni postura desde la observación.
- Sensibilidad numérica: al tratarse de una marcha caótica, diferencias de redondeo en coma flotante entre máquinas pueden amplificarse; el propio autor lo cuantifica con ruido σ = 1e-03, donde el tiempo empeora hasta 1,056 s.
- Licencia no disponible: ni el modelo base ni este fine-tune declaran licencia, por lo que el uso comercial queda sin marco legal explícito y requiere consulta previa.
- Sin datos de idiomas, sesgos ni alucinación: no aplican al ser una política de control numérico, pero tampoco hay auditoría publicada sobre comportamientos fuera del circuito de entrenamiento.
- Rendimiento acotado al evento: los resultados (1,040 s) corresponden a `hill-climb-1m5`; no hay evidencia de generalización a otros circuitos, perturbaciones físicas o cambios de horizonte temporal.
- Los tiempos locales son indicativos y pueden variar unas centésimas según la máquina del evaluador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Pollen Robotics: https://huggingface.co/pollen-robotics
- Archivos del repositorio: `policy.onnx` y `manifest.json` (0,1 GB en total)
