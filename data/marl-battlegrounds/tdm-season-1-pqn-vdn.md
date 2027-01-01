# MARL-BattleGrounds/tdm-season-1-pqn-vdn

## Resumen
PQN-VDN (Team Deathmatch, Season 1) es un paquete de 10 equipos entrenados con aprendizaje por refuerzo multiagente (MARL) para el banco de pruebas MARL-BattleGrounds (MARL-BGs), un entorno de Team Deathmatch en JAX en el que dos equipos de cinco agentes, repartidos en cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), combaten entre si. Lo desarrolla el proyecto MARL-BattleGrounds y el repositorio publicado contiene un equipo por semilla (10 semillas de entrenamiento), con un total de 513 checkpoints guardados desde el paso 0 hasta el paso 250.675.200, aproximadamente cada 5 millones de transiciones.

El metodo combina una variante de Q-learning para cada agente con un descomposicion de valor centralizada (VDN) durante el entrenamiento, pero la ejecucion es descentralizada: cada agente decide por separado sin mensajes entre companeros de equipo. Los equipos publicados participan en la clasificacion Season 1 de MARL-BattleGrounds, donde ocupan las posiciones 3 a 9 de 9. El modelo es relevante como referencia reproducible y de bajo coste de evaluacion para investigacion en MARL cooperativo con agentes heterogeneos y para experimentos de autoenfrentamiento.

El repositorio tiene un tamano de 8,8 GB, repartido en miles de ficheros pequenos, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica por agente entrenada con Q-learning (PQN) y descomposicion de valor (VDN); ejecucion descentralizada, sin mensajes entre companeros |
| Parametros totales | no disponible (no se publica el numero de parametros de las redes; el repo ocupa 8,8 GB por los 513 checkpoints) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (agentes de decision por tick sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible (los checkpoints se guardan en el formato nativo de MARL-BattleGrounds/JAX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints nativos de `marl-battlegrounds` por carpeta `seed-<seed>/step-<step>/`; `saves.csv` incluye un digest de los pesos |

## Arquitectura y entrenamiento
La arquitectura es PQN-VDN: un agente base entrenado con Q-learning parametrizado (PQN) para cada una de las cinco clases especialistas, con descomposicion de valor VDN que descompone la Q global del equipo en la suma de las Q individuales durante el entrenamiento. En inferencia la ejecucion es descentralizada: cada agente elige su accion a partir de su observacion local y no intercambia mensajes con sus companeros. El codigo del learner esta adaptado de JaxMARL y se ejecuta en JAX; el repositorio documenta los commits, licencias y cambios exactos en `docs/method_sources.md`.

Hubo 10 ejecuciones, una por semilla, de las semillas 20261201 a 20261210, cada una de 250 millones de pasos de entorno (un paso equivale a un tick de juego). Se generaron 513 checkpoints entre el paso 0 y el paso 250.675.200. El entrenamiento usa autoenfrentamiento contra el propio equipo y contra guardados anteriores; los scripts de lanzamiento de los experimentos del articulo anaden enfrentamientos de validacion y entrenamiento comunes a las 10 semillas: 36 checkpoints de los seis modelos de Season 0 y los tres equipos programados previos. Tras el entrenamiento, los dos mejores checkpoints y el ultimo de cada ejecucion jugaron 480 partidas adicionales en mapas de validacion 42 a 46 contra los seis modelos de Season 0, y se selecciono como checkpoint de Season 1 el de mayor margen de puntos.

## Capacidades
- Control cooperativo decentralizado en un entorno de Team Deathmatch con cinco clases especialistas por equipo y cinco agentes por equipo.
- Decision por agente sin intercambio de mensajes entre companeros (configuracion sin comunicacion).
- Evaluacion integrada con `marl_bgs.evaluate` sobre entornos como `tdm-alpha-v2`, por ejemplo 20 episodios.
- Uso como oponente o companero en entrenamiento y torneos: la ruta de carpeta de un checkpoint sirve como `validation_opponents` o pareja.
- Reanudacion de entrenamiento desde los pesos de un checkpoint (`initial_actor`), reiniciando critico, mixer y estado del optimizador.
- Reentrenamiento completo del metodo con `training.tuned_config("pqn_vdn", seed=...)` o desde linea de comandos con Hydra.
- Evaluacion multi-semilla (10 semillas) con tablas de resultados en `runs.csv` y `saves.csv`.
- No dispone de generacion de texto, codigo, vision, audio ni razonamiento simbolico; no es un modelo de proposito general.

## Casos de uso
- Investigacion en MARL cooperativo: usar los 10 equipos publicados como linea base reproducible de PQN-VDN frente a metodos propios, con evaluacion directa mediante `marl_bgs.evaluate` y 20 episodios o mas.
- Entrenamiento con autoenfrentamiento: cargar un checkpoint como `initial_actor` o como oponente en `validation_opponents` para acelerar el aprendizaje de un metodo nuevo en el entorno TDM.
- Torneos y clasificaciones: integrar los checkpoints por semilla en torneos del proyecto y comparar Elo, margen de puntos, muertes y bajas contra otros metodos.
- Estudio de robustez entre semillas: las 10 semillas con Elo entre 947 y 1332 y margen de puntos entre −0,62 y 4,22 permiten analizar varianza de rendimiento y sensibilidad a la semilla.
- Analisis de politicas descentralizadas: evaluar el coste de prescindir de mensajes entre companeros comparando frente a metodos con comunicacion en la misma clasificacion Season 1.
- Referencia para instalaciones de investigacion en JAX/CUDA: el flujo de instalacion con extras `marl-battlegrounds[training]>=1.1.0` o `[training,cuda13]>=1.1.0` facilita reproducir la evaluacion sin reentrenar.
- Generacion de datos de partidas: ejecutar partidas con los checkpoints para construir conjuntos de trayectorias y estudiar comportamiento de las clases especialistas.

## Benchmarks y rendimiento
Los resultados publicados en la model card son de Season 1 (Elo) y de validacion (margen de puntos, bajas y muertes por partida, sobre 480 partidas por ejecucion en los mapas 42 a 46 contra los seis modelos de Season 0):

| Semilla | Checkpoint Season 1 (paso) | Margen de puntos | Bajas | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 166.530.048 | −0,62 | 15,7 | 16,0 | 947 |
| 20261202 | 240.159.744 | 4,22 | 18,1 | 14,5 | 1.284 |
| 20261203 | 240.159.744 | 1,07 | 16,5 | 15,7 | 1.158 |
| 20261204 | 250.675.200 | 3,61 | 17,9 | 14,5 | 1.164 |
| 20261205 | 229.641.216 | 3,31 | 17,9 | 15,1 | 1.332 |
| 20261206 | 250.675.200 | 2,00 | 16,6 | 14,7 | 1.301 |
| 20261207 | 229.641.216 | 2,46 | 16,9 | 14,6 | 1.033 |
| 20261208 | 240.159.744 | 3,26 | 17,7 | 14,7 | 1.117 |
| 20261209 | 219.122.688 | 2,63 | 17,5 | 14,8 | 1.100 |
| 20261210 | 219.122.688 | 1,76 | 17,4 | 15,7 | 993 |

En la tabla Season 1, los equipos PQN-VDN comparten las posiciones 3 a 9 de un total de 9. No se publican resultados de MMLU, HumanEval, GSM8K ni equivalentes, ya que no es un modelo de lenguaje; la metrica relevante es la clasificacion Elo y las metricas por partida arriba indicadas. Rango de margen de puntos en validacion: de −0,62 a 4,22; rango de Elo en Season 1 de 947 a 1332.

## Requisitos de hardware
- No se publica cuantizacion ni VRAM estimada. El repositorio ocupa 8,8 GB e incluye 513 checkpoints de 10 ejecuciones; un checkpoint individual debe descargarse por separado, por lo que el espacio en disco necesario para evaluar un equipo es muy inferior a 8,8 GB.
- GPU recomendada: NVIDIA GPU con CUDA; la model card indica la instalacion `marl-battlegrounds[training,cuda13]>=1.1.0`. No se publican requisitos de VRAM concretos.
- No hay informacion sobre ejecucion en GPU de consumo (RTX 4090, etc.); el sistema se ejecuta en JAX y la documentacion recomienda GPU para entrenar la ejecucion completa de 250 millones de pasos, pero no detalla inferencia.
- Opciones de despliegue: libreria `marl-battlegrounds` (version >=1.1.0) con extras de entrenamiento; evaluacion con `marl_bgs.evaluate`; entrenamiento con `training.train` o `python -m marl_battlegrounds.experiments.train` con Hydra. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Aviso practico: el repositorio tiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en cinco minutos; se recomienda descargar un checkpoint cada vez con `snapshot_download` y `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PQN-VDN (Season 1) | MARL descentralizado, PQN + VDN | no disponible (repo 8,8 GB, 513 checkpoints) | no disponible | Elo 947-1332 en Season 1; posiciones 3-9 de 9 | Apache 2.0 | Hugging Face, libreria marl-battlegrounds |
| Modelos de Season 0 (MARL-BattleGrounds) | MARL, seis modelos distintos | no disponible | no disponible | Referencia de validacion frente a los cuales se miden estos equipos | no disponible | Github (docs/released_models.md) |
| Equipos programados (scripted) | Reglas programadas | no aplica | no aplica | Oponentes de entrenamiento | no disponible | Github |
| Otros metodos de Season 1 | MARL (metodos de la clasificacion) | no disponible | no disponible | Ocupan las posiciones 1 y 2 no cubiertas por PQN-VDN | no disponible | Hugging Face (dataset tdm-season-1-results) |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no tiene idiomas, contexto textual ni capacidades generativas; cualquier uso fuera de MARL-BattleGrounds no aplica.
- Sesgos y alucinacion no son aplicables en el sentido habitual; en su lugar, existe el riesgo de sobreajuste al metajuego de los seis modelos de Season 0 y a los mapas 42 a 46 usados para seleccionar checkpoints.
- El estado de entrenamiento (critico, mixer, optimizador) no se libera; no se puede continuar una ejecucion original desde un checkpoint, solo iniciar una ejecucion nueva desde los pesos de la politica (`initial_actor`).
- La variabilidad entre semillas es alta: Elo de 947 a 1332 y un margen de puntos negativo (−0,62) en la semilla 20261201; elegir un solo checkpoint puede dar resultados muy distintos.
- El entrenamiento completo (250 millones de pasos por ejecucion, 10 semillas) requiere GPU; no se documenta el coste ni las horas de GPU.
- El repositorio tiene 8,8 GB en miles de ficheros; descargarlo entero o por lotes grandes puede chocar con los limites de peticiones de Hugging Face.
- La licencia Apache 2.0 permite uso comercial del codigo y los checkpoints, pero no se documenta ningun comportamiento fuera del entorno de evaluacion; no hay garantias de robustez frente a reglas o mapas no vistos.
- No se publican requisitos de hardware ni rendimiento en produccion (latencia, throughput), por lo que no debe asumirse ningun nivel de servicio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-pqn-vdn
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos (tdm_baselines): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Clasificacion Season 1 (reglas): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Dataset de resultados Season 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- JaxMARL (base del codigo learner): https://github.com/bold-lab-ai/JaxMARL
- Referencia del articulo: arXiv:2610.14883 (enlace no disponible en la informacion proporcionada)
