# MARL-BattleGrounds/tdm-season-1-qmix

## Resumen

`tdm-season-1-qmix` es el repositorio de pesos publicado por MARL-BattleGrounds con las diez políticas QMIX entrenadas para la Temporada 1 del modo Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un entorno de aprendizaje por refuerzo multiagente escrito en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan entre sí.

Cada política es un equipo descentralizado: el modelo decide la acción de cada agente de forma independiente, sin mensajes entre compañeros, y se apoya en QMIX como método de entrenamiento centralizado con ejecución descentralizada. El repositorio contiene 524 checkpoints repartidos en diez ejecuciones (semillas 20261201 a 20261210), desde el paso 0 hasta el paso 250.675.200, con un checkpoint aproximadamente cada 5 millones de pasos de entorno.

Es relevante ahora porque la Temporada 1 se publica el 1 de enero de 2027 y el repositorio ya expone los diez checkpoints elegidos, las tablas de validación (`runs.csv`, `saves.csv`) y las utilidades de carga y reentrenamiento del paquete `marl-battlegrounds >= 1.1.0`. No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural, sino que produce acciones de política para agentes del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de valores Q por agente con mezclador QMIX (aprendizaje por refuerzo multiagente, ejecucion descentralizada); codigo de aprendizaje adaptado de Mava, entrenamiento en JAX |
| Parametros totales | no disponible (no se publica el recuento de parametros; el repositorio completo ocupa 3,6 GB en miles de ficheros) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; se describe un paso como una transicion de entorno (un tick de juego). Cada episodio es una partida de dos equipos de cinco agentes |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje; las etiquetas de idioma no aplican) |
| Licencia | Apache-2.0 |
| Formato de pesos | carpetas de checkpoint por ejecucion y paso (`seed-<seed>/step-<step>/`), con pesos y un fichero de descripcion; se cargan con `marl_battlegrounds.training.load_system` |

## Arquitectura y entrenamiento

QMIX combina una red de valores Q individual por agente con una red mezcladora que condiciona la suma de valores individuales al estado global, de modo que la política resultante se ejecuta de forma descentralizada (cada agente decide por separado) mientras el entrenamiento aprovecha información centralizada. En estos equipos no hay intercambio de mensajes entre compañeros, por lo que la coordinación debe emerger del aprendizaje. No se detalla en la información disponible la arquitectura interna de las redes (capas, dimensión de las representaciones, tipo de mezclador ni hiperparámetros), solo el método y la proveniencia del código.

El entrenamiento consta de diez ejecuciones independientes, una por semilla (20261201 a 20261210), con el mismo `tuned_config("qmix", ...)`. Cada ejecución cubre hasta 250 millones de pasos de entorno según el caso, con checkpoints aproximadamente cada 5 millones de pasos; en total 524 checkpoints. Las ejecuciones se entrenan contra el propio equipo y contra checkpoints anteriores propios, y los scripts de lanzamiento del paper añaden validación frente a 36 checkpoints de los seis modelos de Temporada 0 y tres equipos programados anteriores. Tras el entrenamiento, los dos mejores checkpoints y el último de cada ejecución juegan 480 partidas adicionales en los mapas de validación 42 a 46 frente a los seis modelos de Temporada 0; se elige como checkpoint de Temporada 1 el de mayor margen de puntos. El margen de puntos pondera igualmente todos los mapas y oponentes, y una baja vale 1 punto, o 2 si el enemigo cae en la Red Zone junto al borde de su spawn, por lo que el margen no equivale a bajas menos muertes. No se indica en la información disponible si se aplicaron técnicas como RLHF o DPO, que en este dominio no aplican.

## Capacidades

- Control de política para diez agentes simultáneos organizados en dos equipos de cinco roles fijos: Mage, Warrior, Hunter, Rogue y Priest.
- Ejecución descentralizada: cada agente selecciona su acción a partir de su observación, sin mensajes entre compañeros.
- Coordinación táctica aprendida para Team Deathmatch: captura y control de puntos, gestión de bajas, control de la Red Zone junto al borde del spawn enemigo.
- Evaluación integrada en el benchmark mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Uso como oponente o compañero en entrenamiento, torneos y validación, cargando el checkpoint desde carpeta.
- Reentrenamiento y continuación: `tuned_config("qmix", seed=1, initial_actor=...)` arranca una ejecución nueva con los pesos de un checkpoint dado; el crítico, el mezclador y el estado del optimizador se inicializan de cero.
- No dispone de capacidades de generación de texto, código, visión, audio, tool calling ni razonamiento en lenguaje natural.

## Casos de uso

- Benchmark de referencia para métodos MARL: el repositorio sirve como línea base QMIX con diez semillas y 524 checkpoints para comparar con otros métodos del líder de MARL-BattleGrounds en las mismas condiciones de ejecución descentralizada y sin mensajes.
- Entrenamiento contra adversarios preentrenados: cargar un checkpoint como oponente en `validation_opponents` o en una configuración de entrenamiento propia para evaluar la robustez de a una política frente a estilos de juego ya consolidados.
- Continual learning desde un checkpoint conocido: arrancar una ejecución nueva con `initial_actor` apuntando a un checkpoint concreto (por ejemplo, `seed-20261207/step-250_675_200`, el de mayor margen de validación, 4,59 puntos por partida) para estudiar fine-tuning o reentrenamiento parcial sin partir de cero.
- Investigación sobre coordinación sin comunicación: el ajuste sin mensajes entre compañeros permite estudiar cómo emergen roles y coordinación en equipos de cinco agentes con roles heterogéneos.
- Análisis de robustez y varianza entre semillas: las diez semillas con distinto margen de validación (de 0,91 a 4,59 puntos por partida) permiten medir la dispersión del método QMIX en el entorno sin necesidad de reentrenar.
- Evaluación de estrategias y análisis de repeticiones: usar `saves.csv` y `runs.csv` para relacionar paso de entrenamiento con rendimiento en validación (puntos, bajas y muertes por partida) y localizar el punto de saturación de cada ejecución.
- Integración en torneos y harnesses de evaluación: al cargarse desde carpeta mediante `snapshot_download` y `training.load_system`, los checkpoints se pueden insertar directamente en los torneos del benchmark y en los scripts de experimentos de `tdm_baselines`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de Temporada 1 en la información disponible: los resultados de la Temporada 1 se publican el 1 de enero de 2027. Los datos disponibles son los de validación de cada una de las diez ejecuciones (480 partidas por checkpoint en mapas 42 a 46 frente a los seis modelos de Temporada 0), expresados por partida:

| Semilla | Checkpoint de Temporada 1 (paso) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,75 | 17,0 | 14,9 |
| 20261202 | 250.675.200 | 1,79 | 16,6 | 15,8 |
| 20261203 | 113.811.456 | 2,46 | 15,3 | 13,7 |
| 20261204 | 219.095.040 | 0,91 | 16,5 | 16,3 |
| 20261205 | 250.675.200 | 1,94 | 14,6 | 14,5 |
| 20261206 | 250.675.200 | 2,05 | 16,5 | 15,2 |
| 20261207 | 250.675.200 | 4,59 | 17,8 | 14,2 |
| 20261208 | 219.095.040 | 1,71 | 16,7 | 16,1 |
| 20261209 | 208.576.512 | 1,61 | 15,3 | 15,0 |
| 20261210 | 250.675.200 | 2,85 | 16,9 | 15,1 |

No se proporcionan cifras de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia: el tamaño del repositorio (3,6 GB en miles de ficheros) corresponde al conjunto de 524 checkpoints más tablas y descripciones, no a la memoria de un único equipo; la VRAM necesaria para cargar un checkpoint aislado no está cuantificada en la información disponible.
- GPU recomendadas: no disponible. El benchmark está escrito en JAX y el paquete ofrece extras `cuda13` para GPU NVIDIA (`pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`), orientados al entrenamiento.
- GPU de consumo: no disponible. No se publica cuantificación ni pistas de consumo en VRAM para tarjetas como la RTX 4090.
- Despliegue: no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la vía de despliegue es el paquete `marl-battlegrounds >= 1.1.0` con `snapshot_download` más `marl_battlegrounds.training.load_system`, y la ejecución de partidas con `marl_bgs.evaluate`.
- Entrenamiento: reentrenar una ejecución completa implica 250 millones de pasos de entorno y el autor indica explícitamente el uso de GPU.
- Latencia y throughput: no disponible.
- Descarga: se recomienda descargar un único checkpoint cada vez (patrón `config.json` más `seed-<seed>/step-<step>/*`) porque el repositorio tiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en ventanas de cinco minutos.

## Comparativa con modelos similares

| Modelo | Metodo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `MARL-BattleGrounds/tdm-season-1-qmix` | QMIX, descentralizado, sin mensajes | no disponible | no disponible | Margen de validación de 0,91 a 4,59 puntos por partida según semilla | Apache-2.0 | Repositorio público en Hugging Face; carga por carpeta con `marl-battlegrounds >= 1.1.0` |
| Seis modelos de Temporada 0 (MARL-BattleGrounds) | no disponible | no disponible | no disponible | no disponible | no disponible | 36 checkpoints citados en los scripts de lanzamiento; detalle en el fichero de modelos publicados del proyecto |
| Tres equipos programados anteriores (MARL-BattleGrounds) | Guiones heurísticos | no disponible | no disponible | no disponible | no disponible | Citados en los scripts de lanzamiento del proyecto |

No se dispone de datos publicados de otros métodos comparables en la misma temporada, porque los resultados de la Temporada 1 se publican el 1 de enero de 2027.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a instrucciones ni tiene interfaz de prompt; cualquier uso fuera del entorno MARL-BGs requiere adaptación a medida.
- Las diez ejecuciones muestran una dispersión notable en validación (de 0,91 a 4,59 puntos de margen por partida), por lo que elegir un checkpoint concreto cambia mucho el comportamiento.
- El estado del entrenamiento no se publica: no se puede reanudar la ejecución original, solo iniciar una nueva con los pesos del actor.
- La política se ejecuta de forma descentralizada y sin mensajes entre compañeros; no hay capacidad de coordinación explícita por comunicación.
- `saves.csv` y `runs.csv` son la única fuente de resultados; los resultados de la Temporada 1 todavía no están disponibles en el momento de la información.
- La descarga masiva del repositorio puede fallar por los límites de peticiones de Hugging Face en miles de ficheros pequeños; hay que cargar un checkpoint cada vez.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias del código de aprendizaje derivan de Mava y otras fuentes; conviene revisar `docs/method_sources.md` para las licencias y cambios exactos.
- No se han publicado avisos sobre sesgos ni riesgo de alucinación, que no aplican; en su lugar, el riesgo principal es la sobreajuste al mapa y al pool de oponentes del benchmark.
- El uso de modelos de Temporada 0 como oponentes de validación está acoplado a los mapas 42 a 46; el rendimiento fuera de ese conjunto no está cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-qmix
- Repositorio MARL-BattleGrounds en GitHub: https://github.com/Ulixes-8/MARL-BattleGrounds
- Página del benchmark, definiciones del líder de MARL-BGs y reglas de ejecución y mensajes entre compañeros: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de métodos (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos del paper (`tdm_baselines`): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava, base del código de aprendizaje: https://github.com/instadeepai/Mava
