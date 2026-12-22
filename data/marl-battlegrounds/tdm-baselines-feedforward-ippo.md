# MARL-BattleGrounds/tdm-baselines-feedforward-ippo

## Resumen

tdm-baselines-feedforward-ippo es un repositorio de politicas entrenadas mediante Feedforward IPPO (Independent PPO con criticos independientes y sin comunicacion entre companeros de equipo) para MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente escrito en JAX. El entorno simula combates de Team Deathmatch entre dos equipos de cinco agentes con roles heterogeneos: Mage, Warrior, Hunter, Rogue y Priest. El repositorio lo publica la organizacion MARL-BattleGrounds y acompana al articulo arXiv:2610.14883.

No es un modelo de lenguaje, sino un conjunto de diez equipos entrenados de forma independiente (semillas 20261201 a 20261210), cada uno durante 250.675.200 pasos de entorno, con 525 checkpoints almacenados en total. La ejecucion es descentralizada: cada agente decide por separado y no intercambia mensajes con sus companeros, lo que lo convierte en una linea base de referencia para comparar metodos con comunicacion, planificacion centralizada o arquitecturas mas complejas en el mismo benchmark.

Su relevancia actual radica en que fija una linea base reproducible y publica (codigo de aprendizaje adaptado de Mava, ValueNorm tomado del codigo oficial de MAPPO, licencia Apache-2.0) contra la que medir avances en MARL cooperativo-competitivo heterogeneo. El repositorio ocupa 1,3 GB y se distribuye con la libreria `marl-battlegrounds`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica feedforward (red neuronal densa) por agente, entrenada con IPPO descentralizado; sin memoria recurrente y sin mensajes entre companeros |
| Parametros totales | No disponible (no se publica el recuento de parametros; el repositorio contiene 525 checkpoints de equipo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la observacion es por tick del entorno) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Carpetas `seed-<seed>/step-<step>/` con pesos y descripcion del equipo; el optimizador y el critico no se incluyen |

## Arquitectura y entrenamiento

Cada equipo esta formado por cinco agentes con roles distintos (Mage, Warrior, Hunter, Rogue y Priest) que actuan de forma descentralizada. La politica es feedforward: no hay estado recurrente ni memoria a largo plazo, y tampoco se transmiten mensajes entre companeros de equipo. El algoritmo es IPPO (Independent PPO), con criticos independientes por agente. El codigo de aprendizaje deriva de Mava, con ValueNorm incorporado desde el codigo oficial de MAPPO; el repositorio de MARL-BattleGrounds documenta los commits exactos, licencias y modificaciones en `docs/method_sources.md`.

Se entrenaron diez ejecuciones independientes con semillas 20261201 a 20261210, cada una de 250.675.200 pasos de entorno (un paso equivale a una transicion: un tick de juego). Se guardaron 525 checkpoints: el save elegido de cada ejecucion, su ultimo save y aproximadamente uno cada 5 millones de pasos. Tras el entrenamiento, los dos mejores saves y el ultimo de cada ejecucion jugaron 480 partidas adicionales en los mapas de validacion 42 a 46 frente a los seis modelos de Season 0; el save elegido es el de mayor margen de puntos en esa validacion. La puntuacion otorga 1 punto por baja y 2 si el enemigo cae en la Red Zone junto a su borde de aparicion, por lo que el margen no equivale a bajas menos muertes.

## Capacidades

- Control decentralizado de cinco agentes heterogeneos por equipo en partidas de Team Deathmatch 5 contra 5.
- Toma de decisiones por tick del entorno a partir de observaciones locales, sin comunicacion entre companeros.
- Politica puramente feedforward: no mantiene memoria entre ticks ni modela explicitamente la intencion de los companeros.
- Ejecucion en JAX, con instalacion mediante `pip install "marl-battlegrounds[training]"` (y extra `cuda13` para GPU NVIDIA).
- Evaluacion integrada contra equipos scriptados del benchmark, por ejemplo `tdm-alpha`, con metricas de prioridad como `team_a_win` y `score_difference`.
- No dispone de generacion de texto, codigo, vision, audio, tool calling ni modo de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Linea base de referencia en investigacion MARL: sirve para comparar cualquier metodo nuevo (recurrente, con comunicacion, con atencion o centralizado) en el mismo entorno y con las mismas semillas, midiendo margen de puntos, bajas y muertes.
- Reproduccion de experimentos: los 525 checkpoints y los ficheros `saves.csv` y `runs.csv` permiten reconstruir curvas de aprendizaje cada 5 millones de pasos y verificar resultados con los digests de pesos.
- Estudio de la varianza entre semillas: diez ejecuciones completas permiten analizar la sensibilidad del algoritmo IPPO al inicializacion y a la semilla, con margenes de puntos que van de 1,71 a 3,24.
- Evaluacion de generalizacion a mapas no vistos: los saves se seleccionan por rendimiento en los mapas de validacion 42 a 46, lo que permite estudiar sobreajuste al mapa de entrenamiento.
- Analisis de equipos heterogeneos sin comunicacion: util para medir cuanto se pierde al eliminar los mensajes entre companeros frente a metodos que si los usan, dentro de las reglas de ejecucion y mensajes del leaderboard.
- Docencia y prototipado en MARL: el ejemplo de carga y evaluacion contra `tdm-alpha` con 20 episodios permite montar una practica funcional en pocas lineas de Python.
- Referencia para despliegue en JAX: el codigo de carga (`training.load_system`) y evaluacion (`marl_bgs.evaluate`) sirve como plantilla para integrar politicas entrenadas en pipelines de evaluacion propios.

## Benchmarks y rendimiento

Resultados de los saves elegidos en 480 partidas de validacion (mapas 42 a 46, promediado sobre mapas y rivales de Season 0). Valores por partida:

| Semilla | Paso elegido | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 176.979.968 | 1,71 | 15,3 | 13,6 |
| 20261202 | 187.514.880 | 2,52 | 15,7 | 13,3 |
| 20261203 | 250.675.200 | 2,65 | 16,6 | 13,9 |
| 20261204 | 250.675.200 | 2,90 | 17,1 | 14,0 |
| 20261205 | 240.156.672 | 2,02 | 16,0 | 14,2 |
| 20261206 | 250.675.200 | 3,24 | 17,0 | 14,1 |
| 20261207 | 240.156.672 | 2,69 | 16,7 | 14,3 |
| 20261208 | 250.675.200 | 2,51 | 16,8 | 14,6 |
| 20261209 | 145.391.616 | 2,94 | 15,7 | 13,4 |
| 20261210 | 250.675.200 | 2,12 | 16,5 | 14,6 |

No se han publicado resultados de benchmarks de modelos de lenguaje en la informacion disponible (no aplica a este repositorio).

## Requisitos de hardware

- Inferencia en CPU o GPU mediante JAX; el repositorio indica el extra `cuda13` para GPU NVIDIA.
- VRAM estimada: no disponible. Las politicas feedforward por agente son pequenas, pero no se publica el numero de parametros ni el consumo medido; el tamano del repositorio (1,3 GB) corresponde a 525 checkpoints, no a un unico modelo en memoria.
- GPU recomendadas: no disponibles; al ser un benchmark JAX, cualquier GPU con soporte CUDA 13 deberia poder ejecutar la evaluacion.
- Cabe en GPU de consumo: previsiblemente si, dado que se trata de redes feedforward por agente, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: libreria `marl-battlegrounds` con `training.load_system` y `marl_bgs.evaluate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles. La evaluacion de referencia usa 20 episodios contra `tdm-alpha` en el ejemplo de la model card.
- Nota de descarga: conviene descargar un equipo cada vez con `allow_patterns`, porque el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en cinco minutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-baselines-feedforward-ippo | IPPO feedforward descentralizado, sin mensajes | No disponible | No aplica | Margen de puntos 1,71 a 3,24 en 480 partidas de validacion | Apache-2.0 | Hugging Face, 10 ejecuciones y 525 saves |
| Otros metodos de MARL-BattleGrounds (ocho metodos en total, un repositorio por metodo) | Varios (recurrentes, con comunicacion, etc.) | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | Repositorios separados del mismo benchmark |
| Modelos de Season 0 de MARL-BattleGrounds (seis modelos) | Equipos de referencia del benchmark | No disponible | No aplica | Usados como rivales en la validacion de este repositorio | No disponible | Documentados en `docs/released_models.md` del repositorio de MARL-BattleGrounds |

No se dispone de cifras comparativas detalladas de los otros metodos en la informacion proporcionada; la comparacion completa esta en el leaderboard de MARL-BattleGrounds.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso fuera de MARL-BattleGrounds requiere reentrenamiento.
- Politica feedforward sin memoria: no puede mantener informacion entre ticks ni recordar interacciones pasadas, lo que limita la coordinacion a largo plazo.
- Sin mensajes entre companeros: los agentes no comparten informacion explicita, lo que penaliza la coordinacion en roles de soporte como Priest.
- Ejecucion descentralizada: no hay control centralizado ni planificacion conjunta.
- Los pesos publicados excluyen optimizador y critico, por lo que no se puede reanudar el entrenamiento desde estos checkpoints sin reconstruir el estado.
- Los margenes de puntos varian de 1,71 a 3,24 entre semillas, lo que indica una varianza notable entre ejecuciones; conviene reportar medias y desviaciones sobre las diez semillas.
- El rendimiento se mide en mapas de validacion 42 a 46 y frente a los seis modelos de Season 0; no hay garantia de generalizacion a otros mapas, reglas o rivales.
- La licencia Apache-2.0 permite uso comercial, pero el codigo de aprendizaje deriva de Mava y de MAPPO; deben revisarse las licencias y atribuciones documentadas en `docs/method_sources.md`.
- El repositorio tiene miles de ficheros pequenos; descargarlo completo puede fallar por los limites de peticiones de Hugging Face.
- No se publican datos de sesgo, alucinacion ni seguridad, porque no aplican a un modelo de lenguaje; en su lugar, el riesgo principal es el sobreajuste al benchmark y a los rivales de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-ippo
- Repositorio MARL-BattleGrounds: https://github.com/arm-2-lab/MARL-BattleGrounds
- Articulo: https://arxiv.org/abs/2610.14883
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes de metodos: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos de Season 0: https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Contacto: t.hawili@sms.ed.ac.uk
