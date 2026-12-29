# MARL-BattleGrounds/tdm-season-1-pqn-vdn

## Resumen

PQN-VDN (Team Deathmatch, Season 1) es un conjunto de diez equipos de agentes entrenados con aprendizaje por refuerzo multiagente (MARL) para el modo Team Deathmatch de MARL-BattleGrounds, un banco de pruebas en JAX donde dos equipos de cinco agentes —Mage, Warrior, Hunter, Rogue y Priest— se enfrentan. Lo desarrolla MARL-BattleGrounds (repositorio en GitHub bajo el usuario Ulixes-8) y se publica como referencia de la temporada 1 del benchmark, asociada al artículo arXiv 2610.14883.

El método combina PQN (Parallel Q-Network) con VDN (Value Decomposition Networks), una descomposicion de la funcion de valor que permite ejecucion descentralizada: cada agente decide de forma independiente y no existen mensajes entre companeros de equipo. El repositorio de 8,8 GB contiene 513 puntos de guardado repartidos en diez ejecuciones de entrenamiento (semillas 20261201 a 20261210), desde el paso 0 hasta el paso 250.675.200, con una instantanea aproximadamente cada 5 millones de pasos.

Su relevancia es metodologica: ofrece diez ejecuciones reproducibles con hiperparametros fijados, tablas de validacion por ejecucion y puntos de guardado intermedios para inicializar nuevos entrenamientos o como rivales en torneos. Un paso equivale a una transicion de entorno (un tick de partida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal Q por agente con descomposicion de valor VDN (Deep Q-Learning mejorado, PQN); aprendizaje por refuerzo multiagente con ejecucion descentralizada y sin mensajes entre companeros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica ventana de contexto; el estado es la observacion del entorno por tick) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Instantaneas por carpeta `seed-<seed>/step-<step>/` con los pesos y una descripcion; el repositorio almacena 513 guardados en miles de archivos pequenos |

## Arquitectura y entrenamiento

Cada equipo se compone de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) que actuan de forma descentralizada dentro de un entorno de equipo de cinco contra cinco. El algoritmo es PQN-VDN: redes Q entrenadas con el metodo PQN y agregadas mediante la descomposicion de valor de VDN, sin canal de comunicacion entre agentes. El codigo del learner deriva de JaxMARL, con los commits, licencias y cambios documentados en el fichero `method_sources.md` del repositorio de GitHub.

Se publican diez ejecuciones independientes (semillas 20261201 a 20261210), cada una de 250 millones de transiciones de entorno. El entrenamiento se realiza contra el propio equipo y contra guardados propios del pasado sin seleccion de mejor instantanea; los ficheros de lanzamiento de los experimentos del articulo anaden los oponentes de las diez ejecuciones: 36 guardados de los seis modelos de la temporada 0 y tres equipos scripted anteriores. Tras el entrenamiento, las dos mejores instantaneas y la ultima de cada ejecucion juegan 480 partidas adicionales en los mapas de validacion 42 a 46 contra los seis modelos de temporada 0; la de mayor margen de puntos se designa guardado de temporada 1. No se publica el estado del optimizador ni del critico o mixer, por lo que no es posible reanudar una ejecucion original: solo inicializar una nueva a partir de sus pesos.

## Capacidades

- Control politico multiagente en un entorno de combate por turnos/ticks de un juego de Team Deathmatch 5v5 con cinco roles diferenciados.
- Ejecucion descentralizada: el modelo decide para cada agente por separado, sin comunicacion entre companeros.
- Inferencia y evaluacion de equipos mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Inicializacion de nuevos entrenamientos de RL desde los pesos de cualquier guardado (`training.tuned_config("pqn_vdn", seed=1, initial_actor=...)`).
- Uso de los guardados como oponente o companero de entrenamiento y como participante en torneos.
- Entrenamiento completo reproducible con `python -m marl_battlegrounds.experiments.train method=pqn_vdn seed=1 output_dir=...`.
- No es un modelo de lenguaje: no genera texto, no hace tool calling ni razonamiento simbolico, ni procesa vision o audio.

## Casos de uso

- Investigacion en MARL: lineas base reproducibles de PQN-VDN para comparar nuevos metodos de descomposicion de valor en un entorno 5v5 con roles asimetricos (tanque, mago, arquero, asesino y sanador).
- Ablacion de comunicacion entre agentes: al ser una referencia sin mensajes entre companeros, sirve como control experimental frente a variantes con canales de mensajes.
- Torneos y evaluacion cruzada: los guardados pueden cargarse como rivales en torneos junto a los seis modelos de temporada 0 y los tres equipos scripted.
- Analisis de semilla y estabilidad: diez ejecuciones con el mismo conjunto de hiperparametros permiten estudiar la varianza del aprendizaje; los margenes de validacion van de -0,62 a 4,22 puntos por partida.
- Inicializacion de nuevos entrenamientos (pretraining en RL): partir de un guardado intermedio reduce el coste frente a entrenar 250 millones de pasos desde cero, dejando el critico y el mixer reiniciados.
- Estudio de curvas de aprendizaje: 513 instantaneas hasta el paso 250.675.200 permiten caracterizar el rendimiento por fase de entrenamiento.
- Integracion en pipelines de investigacion JAX: el paquete `marl-battlegrounds[training]` (con extra `cuda13` para NVIDIA) expone carga y evaluacion mediante `huggingface_hub.snapshot_download`.
- Docencia y replicacion: el flujo completo de descarga, evaluacion y lanzamiento de entrenamiento esta documentado, lo que facilita reproducir el experimento en cursos de RL.

## Benchmarks y rendimiento

Los resultados publicados son de validacion dentro de la propia ejecucion (`runs.csv` en el repositorio de GitHub). El margen de puntos es la diferencia de puntos a favor menos puntos del oponente por partida; los valores se promedio sobre mapas y oponentes con igual peso. Un kill vale 1 punto, o 2 si el enemigo cae en la Red Zone en el borde de su propio spawn.

| Semilla | Guardado temporada 1 (paso) | Margen de puntos | Kills/partida | Muertes/partida |
|---|---:|---:|---:|---:|
| 20261201 | 166.530.048 | -0,62 | 15,7 | 16,0 |
| 20261202 | 240.159.744 | 4,22 | 18,1 | 14,5 |
| 20261203 | 240.159.744 | 1,07 | 16,5 | 15,7 |
| 20261204 | 250.675.200 | 3,61 | 17,9 | 14,5 |
| 20261205 | 229.641.216 | 3,31 | 17,9 | 15,1 |
| 20261206 | 250.675.200 | 2,00 | 16,6 | 14,7 |
| 20261207 | 229.641.216 | 2,46 | 16,9 | 14,6 |
| 20261208 | 240.159.744 | 3,26 | 17,7 | 14,7 |
| 20261209 | 219.122.688 | 2,63 | 17,5 | 14,8 |
| 20261210 | 219.122.688 | 1,76 | 17,4 | 15,7 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K: el modelo no es de lenguaje. Los resultados de la temporada 1 estan anunciados para el 1 de enero de 2027. No se dispone de datos de benchmarking comparativo con otros metodos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,8 GB, pero ese tamano corresponde a 513 guardados y miles de archivos, no a un unico modelo cargado. Con diez agentes por equipo y redes Q pequenas, la inferencia por guardado individual es presumiblemente ligera; no se publican cifras.
- GPU recomendadas: se indica explicitamente GPU para entrenar (250 millones de pasos) y existe el extra `cuda13` para NVIDIA; no se detallan modelos concretos como A100, H100 o RTX 4090.
- Encaje en GPU de consumo: no disponible. La evaluacion de un guardado con `marl_bgs.evaluate` y 20 episodios se plantea sin requisitos explicitos; no se especifica si funciona en GPU de consumo.
- Opciones de despliegue: paquete Python `marl-battlegrounds` (extras `training`, `cuda13`, `hydra`); ejecucion via `python -m marl_battlegrounds.experiments.train`; descarga selectiva con `huggingface_hub.snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles.
- Advertencia operativa: descargar un solo guardado cada vez, porque el limite de peticiones de Hugging Face en cinco minutos se alcanza con el numero de archivos pequenos del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PQN-VDN temporada 1 (este) | no disponible | no disponible | Margen de validacion -0,62 a 4,22 por partida | Apache 2.0 | Hugging Face, 513 guardados en 10 ejecuciones |
| Modelos de temporada 0 de MARL-BattleGrounds (6 modelos) | no disponible | no disponible | Usados como oponentes de validacion | no disponible en la informacion proporcionada | Repositorio de GitHub de MARL-BattleGrounds; 36 guardados citados |
| Equipos scripted de MARL-BattleGrounds (3 equipos) | no disponible | no disponible | Usados como oponentes de entrenamiento | no disponible en la informacion proporcionada | Repositorio de GitHub de MARL-BattleGrounds |

No se dispone de comparativas con metodos MARL ajenos al benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, no soporta tool calling, ni vision, ni audio. Solo produce politicas de accion en el entorno de MARL-BattleGrounds.
- El estado de entrenamiento (critico, mixer, optimizador) no se publica: no se puede reanudar una ejecucion original, solo inicializar una nueva desde un guardado.
- No se selecciona automaticamente el mejor guardado durante el entrenamiento; para evaluar hace falta declarar `validation_opponents` o usar los ficheros de lanzamiento del articulo.
- La semilla 20261201 tiene margen negativo (-0,62) con su guardado de temporada 1: el resultado final depende fuertemente de la semilla.
- Carga por ruta de carpeta, no por nombre del modelo, lo que exige gestionar rutas y descargas parciales.
- Tamano del repositorio y numero de archivos pequenos provocan limitaciones de tasa de descarga en Hugging Face.
- No se publican sesgos, tasas de alucinacion ni evaluaciones fuera del entorno del benchmark; los resultados de la temporada 1 no se conoceran hasta el 1 de enero de 2027.
- Licencia Apache 2.0 permite uso comercial del codigo y los pesos, pero el codigo del learner deriva de JaxMARL y las fuentes de metodo (commits y cambios) deben revisarse en `method_sources.md` antes de reutilizarlo en produccion.
- Los ficheros de lanzamiento dependen de guardados de temporada 0 y equipos scripted del propio benchmark, lo que limita la portabilidad fuera de MARL-BattleGrounds.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-pqn-vdn
- Repositorio MARL-BattleGrounds en GitHub: https://github.com/Ulixes-8/MARL-BattleGrounds
- Web del benchmark: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodo: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Ficheros de lanzamiento (baseline TDM): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Articulo: arXiv 2610.14883 (https://arxiv.org/abs/2610.14883)
