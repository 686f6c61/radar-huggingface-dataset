# jrubiosainz/microduck-game-hillclimber

## Resumen

microduck-game-hillclimber es una política de control para robótica entrenada por refuerzo, publicada por el usuario jrubiosainz como participación en la prueba de subida de 1,5 m de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal pequeña que genera comandos de articulaciones a 50 Hz para el robot cuadrúpedo Microduck en simulación. Parte de la política de referencia pollen-robotics/microduck-sprint-2m-reference y la afina con PPO sobre el circuito de ascenso.

El interés técnico reside en que todo el entrenamiento se realizó en CPU, sin GPU ni datos nuevos, dentro del propio simulador de la Arena (MuJoCo 3.10.0, runner versión 4). La política resultante completa las 200 semillas de evaluación sin caídas y con un tiempo medio de 1,028 s, lo que la convierte en una referencia útil para estudiar dinámicas de marcha y robustez frente a ruido de observación en entornos simulados.

Es relevante ahora porque documenta un flujo completo de fine-tuning con PPO sobre una política preentrenada, con selección de checkpoint, evaluación con ruido gaussiano y trazabilidad de procedencia en los metadatos ONNX. Su alcance es estrictamente de simulación: ignora el comando de velocidad y no incorpora aleatorización sim-to-real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con activación ELU, topología 61 → 512 → 256 → 128 → 14 |
| Parametros totales | no disponible (red pequeña; el repositorio ocupa 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 61 observaciones, salida de 14 acciones) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX sin cuantización declarada) |
| Idiomas soportados | no aplica (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | no disponible (el repositorio base tampoco declara licencia propia) |
| Formato de pesos | ONNX (policy.onnx) y manifest.json (esquema 2 del manifiesto de microduck) |

## Arquitectura y entrenamiento

La red conserva la forma de la referencia de Pollen Robotics: una MLP de tres capas ocultas (512, 256 y 128 unidades) con activación ELU, que recibe 61 observaciones crudas y emite 14 acciones a 50 Hz. El normalizador de entrada de la referencia queda congelado y embebido en el grafo ONNX, de modo que la entrada es la observación en bruto. Un detalle relevante es que el comando de velocidad se escribe dentro del grafo en las 13 ranuras de comando de la observación, con un valor fijo de 0,55 m/s hacia delante, velocidad lateral y tasa de guiñada nulas; por eso el modelo ignora la orden externa.

El entrenamiento es una cadena de fine-tunes con PPO ejecutados íntegramente en CPU: 375 iteraciones sobre sprint-2m (run r1, con las 15 primeras dedicadas solo a un crítico nuevo) y 5.475 iteraciones sobre hill-climb-1m5 repartidas en tres runs (h1 hasta la iteración 1049, h2 ramificado desde ese checkpoint hasta la 2799 y h4 ramificado desde la 2799). La recompensa combina progreso hacia delante mientras corre el reloj de carrera, penalizaciones pequeñas por velocidad lateral, tasa de guiñada, deriva hacia las paredes y caída, y desde la iteración 2800 un bonus único al cruzar la meta equivalente a correr a 1,5 m/s durante los pasos restantes del horizonte de 2,5 s. Se usaron 144 copias paralelas del circuito hasta la iteración 1049 y 96 a partir de la 1050, con 64 pasos de control por iteración y la perturbación de arranque de la propia Arena. El checkpoint elegido es it05475, seleccionado tras completar 20 semillas reservadas (1001-1020) sin caídas.

## Capacidades

- Locomoción cuadrúpeda simulada: marcha hacia delante estable a 0,55 m/s interno sobre el circuito de subida de 1,5 m.
- Finalización fiable de la prueba: 200 de 200 semillas completadas sin caídas en la evaluación local.
- Robustez a ruido de observación: mantiene la finalización con ruido gaussiano σ = 1e-04 y σ = 1e-03 sobre todas las observaciones.
- Inferencia en CPU a 50 Hz con un único fichero ONNX de entrada [1, 61] y salida [1, 14].
- Trazabilidad de procedencia en los metadatos ONNX (claves microduck_game_*) y manifiesto compatible con el código de publicación microduck_rl de Pollen.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No responde a comandos de velocidad, parada ni giro; la política es autónoma y no se detiene por sí misma.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: sirve como entrada de referencia para la prueba de subida de 1,5 m y permite comparar tiempos y tasas de finalización con otras políticas.
- Estudio de fine-tuning con PPO en CPU: el historial de runs (r1, h1, h2, h4) y la selección de checkpoint documentan un procedimiento reproducible para ajustar políticas preentrenadas con recursos limitados.
- Análisis de robustez frente a ruido: las filas de evaluación con σ = 1e-04 y σ = 1e-03 permiten medir cómo un gait caótico amplifica diferencias de redondeo entre máquinas.
- Docencia de aprendizaje por refuerzo: la topología pequeña (61 → 512 → 256 → 128 → 14) y el uso de MuJoCo facilitan experimentos de laboratorio sobre recompensas y curriculum.
- Pruebas de integración del runner: al ser un ONNX con manifiesto esquema 2, se puede usar para validar pipelines de carga, reproducción de replays y herramientas de la Arena.
- Investigación en locomoción de cuadrúpedos: el bonus de cruce de meta y las penalizaciones laterales sirven de base para diseñar funciones de recompensa en circuitos con pendiente.
- Benchmark interno de simulación: comparar tiempos entre semillas y configuraciones de ruido para detectar regresiones en el simulador o en el runner.

## Benchmarks y rendimiento

| Evaluación local (runner de la Arena) | Puntuación (no finalizar = 60 s) | Media de finalizadores | Finalizados |
|---|---|---|---|
| Semillas 1-5 (conjunto oficial) | 1,028 s | 1,028 s (peor 1,04) | 5/5 |
| Semillas 1-200 | 1,028 s | 1,028 s (p90 1,04, peor 1,18) | 200/200, 0 caídas |
| Semillas 1-5 con ruido σ = 1e-04, 4 ejecuciones por semilla | 1,028-1,036 s | no disponible | 20/20 |
| Semillas 1-5 con ruido σ = 1e-03, 4 ejecuciones por semilla | 1,024-1,036 s | no disponible | 20/20 |

El barrido de 18 velocidades comandadas entre 0,15 y 1,00 m/s devuelve 1,04 s en todos los casos, lo que confirma que la política ignora el comando. La puntuación final reportada por `arena score --event hill-climb-1m5` es 1,028 s con 5/5 finalizados. Los tiempos locales son indicativos: la máquina de la Arena puede diferir en algunas centésimas de segundo.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia se ejecuta en CPU y el modelo es una MLP pequeña con entrada de 61 valores.
- GPU recomendadas: no se requiere GPU; el propio entrenamiento se realizó en CPU.
- Cabe en cualquier ordenador de consumo: el coste computacional es mínimo (50 Hz, una sola inferencia ONNX por paso de control).
- Opciones de despliegue: ONNX Runtime para cargar policy.onnx, el runner de la Microduck Arena y las herramientas de microduck_rl para publicar y validar el manifiesto.
- Latencia y throughput: no se publican cifras de latencia; el contrato del modelo es de 50 Hz, es decir, 20 ms por paso de control como máximo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-game-hillclimber | no disponible (MLP 61 → 512 → 256 → 128 → 14) | 61 observaciones, 14 acciones | 1,028 s, 200/200 sin caídas en semillas 1-200 | no disponible | Hugging Face, 351 descargas |
| pollen-robotics/microduck-sprint-2m-reference | no disponible (misma topología) | 61 observaciones, 14 acciones | no disponible en la información proporcionada | no disponible | Hugging Face, modelo base |
| Otras entradas de la Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con la referencia sprint-2m no es posible con los datos disponibles: la model card solo indica que esta política parte de ella y la afina, sin publicar métricas de la referencia en el circuito de subida.

## Limitaciones y advertencias

- No debe cargarse en un robot Microduck físico: solo se ha entrenado y evaluado en simulación, sin aleatorización sim-to-real.
- Ignora el comando de velocidad: siempre avanza a su ritmo interno de 0,55 m/s y nunca se detiene por sí misma, lo que invalida su uso en tareas que requieran control de parada o giro.
- Sesgos conocidos: la política está sobreajustada al circuito de subida de 1,5 m y a la dinámica concreta de MuJoCo 3.10.0 con el runner versión 4; su comportamiento en otros circuitos o versiones del simulador no está documentado.
- Riesgo de degradación por diferencias numéricas: la model card advierte que el gait es caótico y que diferencias de redondeo entre máquinas pueden alterar los tiempos en algunas centésimas; las pruebas con ruido mitigan pero no eliminan este riesgo.
- Licencia no disponible: ni este repositorio ni el modelo base declaran licencia, por lo que el uso comercial queda sin marco legal explícito.
- Idiomas y capacidades de lenguaje: no aplica; no es un modelo de texto y no debe evaluarse con benchmarks de NLP.
- Los tiempos reportados son locales e indicativos; la máquina oficial de la Arena puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-game-hillclimber
- Modelo base: https://huggingface.co/pollen-robotics/microduck-sprint-2m-reference
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Organización Pollen Robotics en Hugging Face: https://huggingface.co/pollen-robotics
