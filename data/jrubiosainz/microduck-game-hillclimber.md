# jrubiosainz/microduck-game-hillclimber

## Resumen

Microduck Game Hill Climber es una política de control para el robot cuadrúpedo de bajo coste Microduck, desarrollada por el usuario independiente jrubiosainz como participación en la prueba de subida de 1,5 m de la Microduck Arena. Se trata de un fine-tune de la política de referencia pollen-robotics/microduck-sprint-2m-reference, reentrenada mediante PPO sobre la propia física y el runner de la Arena (MuJoCo 3.10.0), sin GPU y sin datos nuevos. El modelo resuelve un problema muy concreto: completar el circuito de colinas de la Arena en el menor tiempo posible dentro de la simulación.

La red conserva la forma exacta de la referencia (61 → 512 → 256 → 128 → 14 con activaciones ELU) y su normalizador de entrada congelado, de modo que la única diferencia respecto al modelo base son los pesos del actor, ajustados a lo largo de una cadena de más de 10 000 iteraciones PPO distribuidas en varias ejecuciones sobre las pistas sprint-2m y hill-climb-1m5. El resultado reportado es de 0,964 s en las semillas oficiales, con 200/200 llegadas y cero caídas en las semillas 1-200.

Es relevante ahora porque demuestra que es posible obtener políticas competitivas para un robot educativo con recursos mínimos (solo CPU, sin computación de pago) reutilizando el simulador y las herramientas de publicación de Pollen Robotics. La contrapartida es que la política ignora por completo el comando de velocidad: siempre corre hacia delante a su propio ritmo y solo ha sido validada en simulación, por lo que no debe cargarse en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (perceptrón multicapa), 61 → 512 → 256 → 128 → 14, activación ELU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX de precisión nativa) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible (el repo base no declara licencia propia) |
| Formato de pesos | ONNX (`policy.onnx`), acompañado de `manifest.json` (schema 2) |
| Entrada / salida | `obs` [1, 61] → `actions` [1, 14], a 50 Hz |
| Modelo base | pollen-robotics/microduck-sprint-2m-reference (revisión 3e59e802) |
| Frecuencia de control | 50 Hz |

## Arquitectura y entrenamiento

La arquitectura es una red densa de tres capas ocultas (512, 256 y 128 neuronas) con activación ELU que mapea una observación de 61 dimensiones a 14 acciones de control articular. No hay mecanismos de atención, memoria recurrente ni componentes de tipo transformer: es una política reactiva de tipo MLP, habitual en control de robots cuadrúpedos por aprendizaje por refuerzo. El normalizador de entrada del modelo de referencia se mantiene congelado y va integrado en el grafo ONNX, de modo que la política consume observaciones crudas.

El entrenamiento consistió en una cadena de fine-tunes con PPO ejecutados íntegramente en CPU dentro del simulador de la Arena: 375 iteraciones sobre sprint-2m, 3075 sobre hill-climb-1m5, 350 de nuevo sobre sprint-2m y 6825 adicionales sobre hill-climb-1m5, con reanudaciones tras reinicios de máquina y cambios de semilla, de objetivo KL (0,02 → 0,01) y de suelo de learning rate (1e-5 → 1e-6). La función de recompensa combina progreso hacia delante mientras corre el cronómetro de carrera, penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caída, más un bonus único al cruzar la línea equivalente a correr a 1,5 m/s durante los pasos restantes hasta el horizonte de 2,5 s. Se usaron entre 96 y 192 copias paralelas del circuito por iteración, con 64 pasos de control cada una, y la perturbación de arranque propia de la Arena. El checkpoint seleccionado fue `it06825`, de la ejecución hl1, elegido sin haber sido probado previamente en las semillas oficiales.

Una innovación destacable es la inyección de un comando interno fijo (velocidad frontal 0,55 m/s, velocidad lateral, guiñada, cabeza y cuerpo a cero) directamente en las 13 ranuras de comando de la observación dentro del grafo, lo que hace que la política ignore la orden de giro que recibe del entorno. Esto explica que el barrido de velocidades de la Arena devuelva siempre el mismo tiempo.

## Capacidades

- Locomoción cuadrúpeda simulada: carrera hacia delante estable sobre terreno plano y con colinas.
- Completado del circuito de subida de 1,5 m de la Microduck Arena con tiempos de alrededor de 0,96 s.
- Robustez a ruido en las observaciones: mantiene 20/20 llegadas con ruido gaussiano σ = 1e-04 y σ = 1e-03.
- Generalización a semillas no vistas: 200/200 llegadas y cero caídas en las semillas 1-200.
- Inferencia en CPU a 50 Hz mediante un único fichero ONNX de entrada [1, 61] y salida [1, 14].
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es exclusivamente una política de control motor.
- No responde a comandos de velocidad ni de dirección: la orden de twist se ignora por diseño.

## Casos de uso

- Participación en la prueba de subida de 1,5 m de la Microduck Arena: el modelo está entrenado específicamente para ese circuito y puede presentarse como entrada en la clasificación de la Arena con un tiempo esperado de 0,96 s en las semillas oficiales.
- Referencia docente en cursos de aprendizaje por refuerzo: sirve como ejemplo reproducible de fine-tune PPO en CPU sobre un simulador MuJoCo, con una cadena de entrenamiento documentada iteración a iteración.
- Estudio de sensibilidad al ruido en políticas de locomoción: las filas de ruido de la model card permiten analizar cómo un patrón de marcha caótico amplifica diferencias de redondeo entre máquinas.
- Base para nuevos fine-tunes en la Arena: al compartir forma y normalizador con la referencia de Pollen, puede reutilizarse como punto de partida para otras pistas o eventos del simulador.
- Evaluación de robustez de checkpoints: útil para comparar estrategias de selección de checkpoint (este se eligió sin haber sido probado en las semillas oficiales) frente a otras políticas del ecosistema.
- Docencia sobre transferencia de políticas en robótica: permite ilustrar el concepto de sim-to-real y sus límites, ya que el propio autor advierte explícitamente de que no debe cargarse en un robot físico.
- Pruebas de integración del runner de la Arena: el par `policy.onnx` + `manifest.json` (schema 2) generado con el código de publicación `microduck_rl` de Pollen sirve para validar pipelines de despliegue en el simulador.

## Benchmarks y rendimiento

Los resultados publicados corresponden a ejecuciones locales con el runner de la Arena (puntuación con no-llegada = 60 s):

| Ejecución | Puntuación | Media de finalistas | Llegadas |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 0,964 s | 0,964 s (peor 0,98) | 5/5 |
| Semillas 1-200 | 0,964 s | 0,964 s (p90 0,98, peor 1,02) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 0,956-0,960 s | no disponible | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 0,956-0,960 s | no disponible | 20/20 |

El barrido de `arena score --event hill-climb-1m5` sobre 18 velocidades comandadas (0,15-1,00 m/s) devuelve 0,96 s en todos los casos, coherente con el hecho de que la política ignora el comando. No se han publicado resultados de benchmarks comparativos con otras políticas en la información disponible. Los tiempos locales son indicativos y pueden diferir en unas centésimas en la máquina de la Arena.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU y el modelo es una MLP de tres capas ocultas.
- GPU recomendadas: no se requiere GPU; el propio entrenamiento se realizó en CPU.
- Cabe en cualquier GPU consumer e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (formato nativo del fichero `policy.onnx`), o el runner de la Microduck Arena que consume el par `policy.onnx` + `manifest.json`.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso), holgado para ejecución en CPU; no se publican cifras de latencia por inferencia.
- Tamaño del repositorio: 0,0 GB según Hugging Face, consistente con un modelo de pesos muy reducidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | no disponible (MLP 61→512→256→128→14) | no aplica | 0,964 s en semillas 1-5; 200/200 llegadas en semillas 1-200 | no disponible | Hugging Face, 475 descargas |
| pollen-robotics/microduck-sprint-2m-reference | misma arquitectura (modelo base) | no aplica | no disponible en esta ficha | no disponible (el repo base no declara licencia) | Hugging Face, mantenido por Pollen Robotics |
| Otras entradas de la Microduck Arena | no disponible | no aplica | no disponible | no disponible | Hugging Face Spaces de la Arena |

La comparación cuantitativa con otras políticas de la Arena no está disponible en la información proporcionada; el modelo base es el único punto de referencia documentado y comparte arquitectura exacta con este fine-tune.

## Limitaciones y advertencias

- La política ignora el comando de twist: siempre corre hacia delante a su propio ritmo (comando interno fijo de 0,55 m/s) y nunca se detiene por sí sola.
- Solo ha sido entrenada y evaluada en simulación, sin ninguna aleatorización sim-to-real; el autor advierte explícitamente de que no debe cargarse en un Microduck físico.
- El rendimiento depende del simulador y la versión del runner (MuJoCo 3.10.0, runner versión 4); diferencias de máquina pueden alterar los tiempos en unas centésimas.
- El patrón de marcha es caótico y amplifica diferencias de redondeo en coma flotante entre máquinas, lo que justifica las pruebas con ruido gaussiano.
- La licencia no está disponible: el repositorio base no declara licencia propia y el fine-tune tampoco especifica una, por lo que el uso comercial queda sin marco legal claro.
- No dispone de capacidades lingüísticas, de razonamiento ni de tool calling; cualquier uso fuera del control motor simulado queda fuera de su alcance.
- Los resultados de 200/200 llegadas corresponden a semillas 1-200 del simulador y no garantizan comportamiento en circuitos distintos del de subida de 1,5 m.
- El checkpoint se seleccionó sin haber sido probado previamente en las semillas oficiales, lo que reduce el riesgo de sobreajuste a esas semillas pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
