# MARL-BattleGrounds/tdm-season-1-feedforward-ippo

## Resumen

`tdm-season-1-feedforward-ippo` es un conjunto de politicas de aprendizaje por refuerzo multiagente (MARL) entrenadas con Independent PPO en su variante feedforward (`ff_ippo`) para el escenario Team Deathmatch de MARL-BattleGrounds, un benchmark en JAX donde dos equipos de cinco agentes, uno por cada clase especialista (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan entre si. Lo desarrolla la organizacion MARL-BattleGrounds y se publica bajo licencia Apache 2.0.

El repositorio no contiene un modelo de lenguaje, sino 10 equipos entrenados (uno por semilla, de 20261201 a 20261210) con 525 checkpoints intermedios que cubren desde el paso 0 hasta los 250.675.200 pasos de entorno. Cada checkpoint corresponde al mejor guardado de su semilla en la temporada 1, con Elo entre 954 y 1.208 y margenes de puntos por partida de entre 1,71 y 3,24.

Su relevancia es como linea base reproducible de referencia para investigacion en MARL: la ejecucion es descentralizada, sin mensajes entre companeros de equipo, y el codigo del learner deriva de Mava con ValueNorm del repositorio oficial de MAPPO. El tamano total del repositorio es de aproximadamente 1,3 GB repartidos en miles de ficheros pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas feedforward (redes neuronales densas) entrenadas con Independent PPO; no es un transformer |
| Parametros totales | No disponible (no se publica el recuento de parametros; el repo ocupa 1,3 GB con 525 checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; decide por tick de juego) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints propios de la libreria `marl-battlegrounds`, organizados en carpetas `seed-<seed>/step-<step>/` con `config.json`; no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El metodo es Feedforward Independent PPO (`ff_ippo`): cada agente dispone de una politica propia que decide de forma descentralizada, sin intercambio de mensajes con sus companeros. El learner esta adaptado de Mava (InstaDeep) e incorpora ValueNorm tomada del codigo oficial de MAPPO de on-policy (marlbenchmark). El entorno de simulacion y el entrenamiento se ejecutan en JAX, y la entrega incluye el codigo de inferencia y evaluacion mediante el paquete `marl-battlegrounds`.

Se entrenaron 10 semillas independientes (20261201 a 20261210), una ejecucion por semilla, con 250 millones de pasos de entorno por ejecucion (un paso equivale a un tick de juego). Se almacenaron 525 checkpoints, aproximadamente uno cada 5 millones de pasos. El entrenamiento es self-play contra el propio equipo y sus saves pasados; los scripts de lanzamiento del articulo anaden como oponentes y validacion 36 checkpoints de los seis modelos de la temporada 0 y tres equipos scriptados anteriores. No se libera el estado completo del entrenamiento (critico, optimizador), por lo que no se puede reanudar una ejecucion original, solo iniciar una nueva desde cualquier checkpoint.

## Capacidades

- Control descentralizado de equipos de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) en partidas de Team Deathmatch.
- Toma de decisiones por tick de juego, sin memoria recurrente (politica feedforward) y sin mensajes entre companeros.
- Evaluacion mediante la API `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=N)`.
- Uso como oponente o companero en torneos y como inicializacion de pesos (`initial_actor`) para nuevos entrenamientos.
- Reentrenamiento completo con configuracion ajustada (`training.tuned_config("ff_ippo", ...)`).
- No dispone de generacion de texto, codigo, vision ni capacidades linguisticas.

## Casos de uso

- Linea base de comparacion en investigacion MARL: evaluar metodos nuevos (por ejemplo, variantes con comunicacion o con politicas recurrentes) contra los Elo y margenes de puntos publicados de estos 10 equipos en Team Deathmatch.
- Entrenamiento de politicas por self-play desde cero: reproducir la configuracion `tuned_config("ff_ippo", seed=N)` para validar pipelines de entrenamiento en JAX con unos 250 millones de pasos.
- Inicializacion de pesos para experimentos de transferencia: cargar un checkpoint como `initial_actor` y reentrenar con otro algoritmo o con mensajes entre companeros, partiendo de una politica ya competente.
- Torneos y evaluacion automatizada: inscribir los checkpoints de cada semilla como oponentes en ligas del benchmark y medir Elo frente a los modelos de la temporada 0.
- Estudio de la contribucion de la comunicacion: al ser ejecucion descentralizada y sin mensajes, sirven como control frente a variantes que si permiten mensajes entre companeros.
- Reproduccion de resultados de temporada: los ficheros `runs.csv` y `saves.csv` permiten recuperar exactamente el save usado por cada semilla en la temporada 1 (Elo 954-1.208) y verificar la evaluacion con `tdm-alpha-v2`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card si proporciona resultados de temporada y de validacion, que se reproducen a continuacion.

| Semilla | Save temporada 1 (paso) | Margen de puntos | Kills | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 176.979.968 | 1,71 | 15,3 | 13,6 | 1.028 |
| 20261202 | 187.514.880 | 2,52 | 15,7 | 13,3 | 1.011 |
| 20261203 | 250.675.200 | 2,65 | 16,6 | 13,9 | 1.196 |
| 20261204 | 250.675.200 | 2,90 | 17,1 | 14,0 | 1.197 |
| 20261205 | 240.156.672 | 2,02 | 16,0 | 14,2 | 1.194 |
| 20261206 | 250.675.200 | 3,24 | 17,0 | 14,1 | 1.197 |
| 20261207 | 240.156.672 | 2,69 | 16,7 | 14,3 | 1.171 |
| 20261208 | 250.675.200 | 2,51 | 16,8 | 14,6 | 1.155 |
| 20261209 | 145.391.616 | 2,94 | 15,7 | 13,4 | 954 |
| 20261210 | 250.675.200 | 2,12 | 16,5 | 14,6 | 1.208 |

Estos equipos ocupan las posiciones 3 a 9 de 9 en la tabla de la temporada 1. Tras el entrenamiento, los dos mejores saves de cada ejecucion y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 contra los seis modelos de la temporada 0 (resultados en `runs.csv`).

## Requisitos de hardware

- Entrenamiento: el model card indica explicitamente que una ejecucion completa de 250 millones de pasos requiere GPU. Se ofrece extra opcional `cuda13` para GPU NVIDIA (`pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`).
- Inferencia: no se especifica VRAM; al tratarse de politicas feedforward de un benchmark en JAX con carpetas de saves pequeñas, la evaluacion se ejecuta sobre el entorno `tdm-alpha-v2`.
- GPU consumer: no se indica compatibilidad ni modelo concreto (no disponible).
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el despliegue es mediante `training.load_system(f"{folder}/{save}")` y `marl_bgs.evaluate(...)` o `training.train(...)`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repo ocupa unos 1,3 GB en miles de ficheros; el model card recomienda descargar un save a la vez por los limites de peticiones de Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-season-1-feedforward-ippo | Politicas MARL feedforward (IPPO) | 10 semillas, 525 saves, 1,3 GB de repo | No disponible | Elo 954-1.208; posiciones 3-9 de 9 en temporada 1 | Apache 2.0 | Hugging Face |
| Modelos de la temporada 0 (MARL-BattleGrounds) | Politicas MARL | No disponible | No disponible | Referencia de validacion (480 partidas, mapas 42-46) | No disponible | GitHub de MARL-BattleGrounds |
| Equipos scriptados de MARL-BattleGrounds | Reglas programadas | No aplica | No aplica | Usados como oponentes de entrenamiento | No disponible | GitHub de MARL-BattleGrounds |

No se han localizado en la informacion disponible otros modelos MARL publicados para el mismo benchmark que permitan una comparativa numerica adicional.

## Limitaciones y advertencias

- Politicas feedforward sin memoria: la decision depende del estado actual, sin historial recurrente, lo que limita la coordinacion a largo plazo.
- Ejecucion descentralizada sin mensajes entre companeros: los agentes no se comunican explicitamente.
- No se libera el estado de entrenamiento (critico, mezclador, optimizador); solo se puede reanudar iniciando una ejecucion nueva desde un checkpoint.
- El repositorio pesa unos 1,3 GB en miles de ficheros; Hugging Face limita el numero de peticiones en cinco minutos, por lo que conviene descargar un save cada vez.
- El rendimiento es especifico del escenario Team Deathmatch de MARL-BattleGrounds y de la version `tdm-alpha-v2`; no es trasladable a otros dominios.
- Riesgo de sobreajuste a los mapas y oponentes del benchmark; los resultados de validacion se miden en mapas 42 a 46 contra los seis modelos de la temporada 0.
- Licencia Apache 2.0: permite uso comercial con atribucion; el model card no anade restricciones de uso, pero si recomienda consultar las fuentes de metodo y sus licencias (Mava, MAPPO).
- Idiomas y sesgos: no disponible, al no ser un modelo linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-feedforward-ippo
- Datos de resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio del benchmark: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del articulo: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Leaderboard y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Codigo de Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Articulo referenciado: arXiv:2610.14883
