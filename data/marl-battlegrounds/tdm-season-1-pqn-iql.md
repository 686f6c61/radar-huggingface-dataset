# MARL-BattleGrounds/tdm-season-1-pqn-iql

## Resumen

PQN-IQL (Team Deathmatch, Season 1) es una colección de diez equipos de agentes entrenados con aprendizaje por refuerzo multiagente (MARL) que compitieron en la temporada 1 del entorno de referencia MARL-BattleGrounds (MARL-BGs), un simulador escrito en JAX en el que dos equipos de cinco agentes, cada uno perteneciente a una de cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan en partidas de Team Deathmatch.

El repositorio publicado por MARL-BattleGrounds contiene un equipo por semilla (diez semillas, de 20261201 a 20261210), cada uno con su configuración y sus pesos en formato de carpetas por paso de entrenamiento. El método, denominado PQN-IQL, parte del baseline PQN-VDN de JaxMARL y se modifica para que cada agente aprenda su propia función de valor a partir de su recompensa individual, con ejecución descentralizada y sin mensajes entre compañeros de equipo.

La relevancia práctica es doble: por un lado, sirve como referencia reproducible para comparar algoritmos MARL en un entorno de combate por equipos con clases heterogéneas; por otro, los pesos publicados pueden cargarse como oponentes, como equipo inicial para ajuste fino o como punto de partida para reproducir experimentos de la temporada 1. El repositorio ocupa unos 8,9 GB repartidos en miles de ficheros pequeños y suma 521 checkpoints, uno aproximadamente cada 5 millones de pasos hasta 250.675.200 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor por agente, entrenada con PQN e IQL sobre el simulador JAX MARL-BattleGrounds; ejecución descentralizada sin comunicación entre agentes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entorno de simulación por ticks, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos de redes de política, no de un LLM) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Carpetas por semilla y paso (`seed-<seed>/step-<step>/`) con pesos y fichero de descripción, cargables con `marl_battlegrounds.training.load_system`; no se indica formato estándar tipo safetensors o GGUF |
| Tarea | reinforcement-learning (Team Deathmatch, 5 agentes por equipo, 5 clases) |
| Equipos publicados | 10 (uno por semilla, de 20261201 a 20261210) |
| Checkpoints | 521, desde el paso 0 hasta 250.675.200, aproximadamente uno cada 5 millones de pasos |
| Semillas de entrenamiento | 10 (20261201 a 20261210), una ejecución por semilla |
| Mensajes entre compañeros | Ninguno |
| Biblioteca | `marl-battlegrounds` (requiere `>=1.1.0`) |
| Tamano del repositorio | 8,9 GB |

## Arquitectura y entrenamiento

Cada equipo está formado por cinco agentes especialistas: Mage, Warrior, Hunter, Rogue y Priest. La política se aprende con PQN-IQL, un algoritmo derivado del baseline PQN-VDN de JaxMARL en el que se modifica el bucle de aprendizaje para que cada agente calcule su propia función de valor a partir de su recompensa individual, en lugar de una señal compartida de equipo. La ejecución es completamente descentralizada: cada agente decide su acción por separado y no existen mensajes entre compañeros de equipo. El entorno está implementado en JAX y optimizado para ser rápido, lo que permite completar ejecuciones de 250 millones de transiciones de entorno en GPU.

Cada ejecución se entrenó durante 250 millones de pasos del entorno, donde un paso corresponde a una transición (un tick de una partida en curso). Se entrenaron diez ejecuciones independientes (semillas 20261201 a 20261210) con la misma configuración de ajuste (`training.tuned_config("pqn_iql")`). En la configuración por defecto el equipo se entrena contra sí mismo y contra sus propios checkpoints anteriores; para las ejecuciones del artículo se añadieron como oponentes de entrenamiento y validación 36 checkpoints de los seis modelos de la temporada 0 y los tres equipos scriptados anteriores, idénticos para las diez semillas. No se conserva el estado del optimizador ni el estado de entrenamiento: solo se publican los pesos de la política, por lo que no es posible reanudar las ejecuciones originales, únicamente inicializar nuevas ejecuciones desde un checkpoint.

## Capacidades

- Juego por equipos de cinco agentes con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest) en el modo Team Deathmatch de MARL-BattleGrounds.
- Toma de decisiones descentralizada: cada agente selecciona su acción de forma independiente a partir de su observación.
- Aprendizaje de política y valor con PQN-IQL, adecuado para escenarios con recompensas individuales y cooperación acoplada.
- Uso como oponente de entrenamiento, compañero de equipo o participante en torneos dentro de MARL-BattleGrounds.
- Inicialización de nuevas ejecuciones de ajuste fino mediante `training.tuned_config("pqn_iql", seed=..., initial_actor=...)`.
- Evaluación directa en el entorno `tdm-alpha-v2` con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- No se documentan capacidades de generación de texto, visión, audio, tool calling ni razonamiento multilingüe; el artefacto es un sistema de control de agentes, no un modelo de lenguaje.

## Casos de uso

- Investigación comparativa de algoritmos MARL: el repositorio ofrece diez ejecuciones completas con la misma configuración y un método bien definido (PQN-IQL), lo que permite reproducir resultados y medir varianza entre semillas en un entorno de combate por equipos.
- Generación de oponentes para entrenamiento: los checkpoints publicados de la temporada 0 y de la temporada 1 se usan como `validation_opponents` o como oponentes de entrenamiento para evaluar nuevas políticas frente a dificultad diversa.
- Ajuste fino desde una política preentrenada: cargando un checkpoint como `initial_actor` se puede arrancar una nueva ejecución con menos pasos que desde cero, útil para experimentar con variantes del entorno o con otras configuraciones de recompensa.
- Selección de hiperparámetros y currículum de oponentes: las tablas `saves.csv` y `runs.csv` documentan 521 checkpoints a lo largo del entrenamiento, lo que permite elegir oponentes de dificultad intermedia para planes de entrenamiento progresivos.
- Participación en torneos y rankings del benchmark: la carpeta de un checkpoint sirve directamente como participante en torneos de MARL-BattleGrounds, lo que permite comparar equipos con reglas homogéneas (ejecución descentralizada y sin mensajes).
- Análisis de estrategias por clase: al ser diez equipos con clases fijas y métricas por partida (margen de puntos, bajas, muertes y Elo), se pueden estudiar diferencias de rendimiento entre políticas entrenadas con distintas semillas.
- Pruebas de infraestructura de simulación en JAX: la ejecución de 250 millones de ticks y el uso de `marl-battlegrounds[cuda13]` sirven para validar rendimiento de entrenamiento en GPU, incluida la instalación con soporte CUDA 13.

## Benchmarks y rendimiento

Resultados de la temporada 1 por semilla (Elo de la temporada; margen de puntos, bajas y muertes por partida en validación):

| Semilla | Checkpoint de la temporada 1 | Margen de puntos | Bajas | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 240.159.744 | 0,98 | 15,2 | 14,3 | 1.090 |
| 20261202 | 240.159.744 | −0,43 | 12,7 | 13,6 | 1.102 |
| 20261203 | 250.675.200 | −1,70 | 12,7 | 14,6 | 1.111 |
| 20261204 | 240.159.744 | 0,38 | 13,6 | 14,4 | 1.108 |
| 20261205 | 240.159.744 | −0,98 | 13,3 | 14,3 | 1.109 |
| 20261206 | 240.159.744 | 0,33 | 13,8 | 14,4 | 1.080 |
| 20261207 | 250.675.200 | −0,65 | 13,6 | 14,4 | 1.123 |
| 20261208 | 240.159.744 | −0,68 | 12,8 | 13,9 | 1.084 |
| 20261209 | 229.641.216 | −0,68 | 13,9 | 14,7 | 1.077 |
| 20261210 | 250.675.200 | 0,21 | 13,6 | 14,2 | 1.122 |

Según la model card, estos equipos ocupan las posiciones 3 a 9 de 9 en la tabla de la temporada 1. Procedimiento de validación: tras el entrenamiento, los dos mejores checkpoints de cada ejecución y el último jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de la temporada 0; el checkpoint con mayor puntuación se eligió como checkpoint de la temporada 1 (la descripción de la model card se corta en este punto). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un entorno de simulación y no de un modelo de lenguaje.

## Requisitos de hardware

- GPU necesaria para entrenar: la model card indica explícitamente que una ejecución completa de 250 millones de pasos requiere GPU.
- VRAM estimada para inferencia: no disponible; el tamaño de cada checkpoint individual no se detalla, solo el total del repositorio (8,9 GB repartidos en 521 checkpoints y miles de ficheros).
- GPU recomendadas: no disponibles de forma explícita; la instalación soporta `marl-battlegrounds[training,cuda13]`, lo que implica compatibilidad con CUDA 13 en GPU NVIDIA.
- Encaje en GPU de consumo: no disponible; dado que el simulador está en JAX y la evaluación se ejecuta en lotes de episodios, conviene validar la memoria real con el checkpoint elegido.
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza con la biblioteca `marl-battlegrounds` (`pip install "marl-battlegrounds[training]>=1.1.0"` o con extra `cuda13`), cargando el sistema desde la carpeta local del checkpoint.
- Latencia y throughput: no disponibles; la model card no publica tiempos de evaluación ni de entrenamiento.
- Advertencia de descarga: descargar un checkpoint cada vez, porque el repositorio tiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos; el ejemplo emplea `snapshot_download` con `allow_patterns` para traer solo `config.json` y la carpeta del checkpoint.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PQN-IQL Season 1 (este repo) | MARL, 10 equipos de 5 agentes, descentralizado, sin mensajes | no disponible | no aplica | Posiciones 3-9 de 9 en la temporada 1; Elo entre 1.077 y 1.123 | Apache 2.0 | Hugging Face, repo de 8,9 GB |
| Seis modelos de la temporada 0 (MARL-BGs) | MARL | no disponible | no aplica | Usados como oponentes de validación | no disponible en la información proporcionada | Enlazados desde la documentación de MARL-BattleGrounds |
| Tres equipos scriptados anteriores | Políticas scriptadas | no disponible | no aplica | Usados como oponentes de entrenamiento | no disponible | Incluidos en el entorno MARL-BattleGrounds |
| Baseline PQN-VDN (JaxMARL) | MARL, baseline de referencia | no disponible | no aplica | Base de la que deriva PQN-IQL | no disponible | Repositorio JaxMARL |

No se dispone de datos de benchmarks de otros algoritmos MARL en este entorno en la información proporcionada, por lo que la comparación se limita a los equipos y baselines citados en la propia model card.

## Limitaciones y advertencias

- Los equipos ocupan las posiciones 3 a 9 de 9 en la temporada 1: el rendimiento está por debajo de los dos mejores participantes del torneo.
- El margen de puntos por partida es negativo en seis de las diez semillas (hasta −1,70 en la semilla 20261203) y las muertes superan a las bajas en todas las semillas, lo que indica un balance desfavorable en el modo evaluado.
- Alta varianza entre semillas: el Elo oscila entre 1.077 y 1.123 y el margen de puntos entre −1,70 y 0,98 con la misma configuración y el mismo número de pasos.
- No se publica el estado del optimizador ni el estado de entrenamiento: no es posible reanudar las ejecuciones originales, solo inicializar ejecuciones nuevas desde un checkpoint.
- La evaluación está restringida a los mapas de validación 42 a 46 y a 480 partidas por ejecución; no hay datos de generalización a otros mapas o configuraciones.
- Los equipos no usan mensajes entre compañeros y la ejecución es descentralizada, por lo que no se cubren estrategias cooperativas basadas en comunicación explícita.
- El modelo solo es utilizable dentro del ecosistema MARL-BattleGrounds (biblioteca `marl-battlegrounds>=1.1.0`, entorno `tdm-alpha-v2`); no es un modelo de lenguaje ni un generador de texto.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias (JaxMARL y el propio benchmark) según la documentación de fuentes de métodos del repositorio.
- El tamaño del repositorio (8,9 GB en miles de ficheros) y los límites de peticiones de Hugging Face obligan a descargar checkpoint a checkpoint.
- No hay información sobre sesgos, idiomas ni alucinaciones, por tratarse de un sistema de control de agentes en un simulador.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-pqn-iql
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de métodos y licencias: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos del artículo (baselines TDM): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Tabla de resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Reglas de clasificación: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Artículo asociado: arXiv 2610.14883 (referenciado en los tags del repositorio)
