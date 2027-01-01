# MARL-BattleGrounds/tdm-season-1-recurrent-mappo

## Resumen

Recurrent MAPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos de agentes entrenados con aprendizaje por refuerzo multiagente (MARL) para el benchmark MARL-BattleGrounds (MARL-BGs), mantenido por la organizacion MARL-BattleGrounds. Cada equipo esta formado por cinco agentes de cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest) que combaten en partidas de Team Deathmatch 5 contra 5, y existe un checkpoint por semilla de entrenamiento (diez semillas distintas).

El modelo resuelve el problema de control descentralizado en entornos multiagente parcialmente observables: cada agente decide de forma independiente, sin comunicacion entre companeros de equipo, a partir de su observacion local y de su historial, gestionado mediante una politica recurrente. La implementacion es en JAX, con un learner adaptado de Mava al que se anadio ValueNorm procedente del codigo oficial de MAPPO.

Su relevancia actual reside en que forma parte de la temporada 1 del benchmark MARL-BattleGrounds, un entorno disenado para ser "rico pero rapido" en JAX, y sus resultados ocupan las posiciones 3 a 9 de 9 en la tabla de la temporada 1. El repositorio pesa aproximadamente 1,6 GB y contiene 527 checkpoints por semilla, desde el paso 0 hasta los 250.675.200 pasos. La model card no documenta parametros totales ni longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica recurrente (recurrent MAPPO) para MARL; arquitectura de red concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de observacion/historial definida en el entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control por refuerzo, sin salida en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos JAX; el cargador es `marl_battlegrounds.training.load_system`) |

## Arquitectura y entrenamiento

El metodo es Recurrent MAPPO (`mappo`), una variante de MAPPO con politica recurrente. La ejecucion es descentralizada: cada agente decide por separado sin mensajes entre companeros de equipo. El codigo del learner esta adaptado de Mava y se le anadio ValueNorm siguiendo la implementacion oficial de MAPPO; el repositorio de MARL-BattleGrounds documenta los commits exactos, licencias y cambios aplicados.

El entrenamiento se realizo en JAX con diez semillas (20261201 a 20261210), una ejecucion por semilla, de 250 millones de pasos de entorno (donde un paso es un tick de juego). Se generaron 527 checkpoints por semilla, aproximadamente cada 5 millones de pasos. El entrenamiento se hace contra el propio equipo y contra checkpoints propios anteriores, sin seleccion de mejor checkpoint en el `tuned_config` por defecto; los ficheros de lanzamiento del paper anaden validacion y como oponentes de entrenamiento los 36 checkpoints de seis modelos de la temporada 0 y tres equipos scripteados anteriores, identicos para las diez semillas. Tras el entrenamiento, los dos mejores checkpoints y el ultimo de cada ejecucion jugaron 480 partidas adicionales de validacion en mapas 42 a 46 contra los seis modelos de la temporada 0.

## Capacidades

- Control descentralizado de cinco agentes con clases especialistas (Mage, Warrior, Hunter, Rogue y Priest) en partidas Team Deathmatch 5 contra 5.
- Politica recurrente, que permite incorporar informacion del historial de observaciones del agente.
- Ejecucion sin comunicacion entre companeros de equipo (Teammate Messages: None).
- Uso como oponente o companero de equipo en entrenamiento y torneos de MARL-BattleGrounds.
- Reentrenamiento desde cualquier checkpoint liberado (`initial_actor`), con critico, mixer y estado del optimizador reiniciados.
- Evaluacion integrada con `marl_bgss.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues ni modos de razonamiento.

## Casos de uso

- Evaluacion de algoritmos MARL: el equipo sirve como linea base reproducible de Recurrent MAPPO en Team Deathmatch para comparar nuevos metodos de aprendizaje multiagente con el mismo entorno (`tdm-alpha-v2`).
- Entrenamiento de adversarios: los checkpoints pueden cargarse como oponentes en una configuracion de entrenamiento o torneo mediante la ruta de carpeta, lo que permite generar curricula de dificultad creciente.
- Warm start de politicas: reiniciar un entrenamiento desde un checkpoint concreto (`training.tuned_config("mappo", seed=1, initial_actor=...)`) para medir el efecto de la inicializacion sobre la velocidad de convergencia.
- Estudio de descentralizacion y sin comunicacion: comparar los resultados de esta variante descentralizada y sin mensajes frente a variantes centralizadas o con comunicacion en el mismo benchmark.
- Analisis de seeds y robustez: las diez semillas con saves intermedios cada 5 millones de pasos permiten estudiar varianza de entrenamiento, sensibilidad a la inicializacion y estabilidad del Elo (rango observado de 832 a 1.269).
- Investigacion sobre especializacion por clases: analizar la asignacion de roles (Mage, Warrior, Hunter, Rogue, Priest) y su impacto en el margen de puntos (2,71 a 5,39 en los saves de temporada 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no ser un modelo de lenguaje. Los datos de rendimiento disponibles son los de validacion por semilla:

| Seed | Save temporada 1 (paso) | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 4,22 | 17,7 | 13,7 | 1.269 |
| 20261202 | 187.514.880 | 3,36 | 16,4 | 12,6 | 1.064 |
| 20261203 | 198.033.408 | 4,65 | 16,9 | 12,8 | 1.090 |
| 20261204 | 229.621.760 | 3,99 | 16,6 | 13,5 | 1.077 |
| 20261205 | 219.103.232 | 5,03 | 17,7 | 13,4 | 1.263 |
| 20261206 | 240.156.672 | 4,08 | 15,9 | 13,6 | 981 |
| 20261207 | 155.926.528 | 4,49 | 12,7 | 11,8 | 832 |
| 20261208 | 250.675.200 | 5,39 | 17,3 | 12,4 | 1.178 |
| 20261209 | 250.675.200 | 2,71 | 17,2 | 15,1 | 1.216 |
| 20261210 | 250.675.200 | 3,69 | 17,7 | 14,9 | 1.190 |

Los margenes de puntos, kills y deaths son por partida y proceden de la validacion documentada en `runs.csv`; el Elo corresponde a la temporada 1. El conjunto ocupa las posiciones 3 a 9 de 9 en la tabla de la temporada 1 del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No se publica el numero de parametros ni el tamano de los tensores; el repositorio completo (527 checkpoints) ocupa aproximadamente 1,6 GB.
- GPU recomendadas: no especificadas. La ejecucion es en JAX y la instalacion con soporte NVIDIA es `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`; el modelo no fija una GPU recomendada.
- Cabe en GPU consumer: no disponible, al desconocerse la huella de memoria de inferencia.
- Opciones de despliegue: unicamente el paquete `marl-battlegrounds` (extra `training`), con carga mediante `training.load_system(f"{folder}/{save}")`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El entrenamiento completo son 250 millones de pasos de entorno y el autor indica que requiere una GPU.

## Comparativa con modelos similares

| Modelo | Metodo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-season-1-recurrent-mappo | Recurrent MAPPO | Confederacion descentralizada, 5 agentes, 5 clases | no disponible | Apache 2.0 | Hugging Face, 22 descargas |
| Seis modelos de temporada 0 del propio benchmark | no disponible en la informacion dada | no disponible | no disponible | no disponible | Documentos de MARL-BattleGrounds |
| Mava (framework learner base) | Framework MARL | Varios | no aplica | no disponible en la informacion dada | GitHub |
| MAPPO oficial (marlbenchmark/on-policy) | MAPPO baseline | Centralizador con criticas compartidas | no aplica | no disponible en la informacion dada | GitHub |

Las alternativas de la misma categoria (otros equipos del benchmark MARL-BGs) existen, pero la informacion proporcionada no detalla sus especificaciones ni sus resultados numericos, por lo que no es posible realizar una comparativa quantitativa.

## Limitaciones y advertencias

- Sesgos o comportamientos espurios conocidos: no documentados en la informacion disponible.
- La politica es especifica del entorno MARL-BattleGrounds; no es transferible fuera de el ni utilizable para modelos de lenguaje o tareas generales.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y aviso de cambios; el codigo derivado de Mava y de MAPPO conserva las licencias de sus origenes.
- Estado de entrenamiento no liberado: critico, mixer y estado del optimizador no se incluyen, por lo que no es posible reanudar la ejecucion original; solo reiniciar desde un checkpoint.
- Riesgo de sobreajuste al entorno y alta varianza entre semillas: el Elo observado oscila entre 832 y 1.269 y el margen de puntos entre 2,71 y 5,39; no se debe asumir un rendimiento uniforme.
- El conjunto no obtiene el primer puesto de la temporada 1: ocupa las posiciones 3 a 9 de 9, por lo que no es la referencia de mejor rendimiento.
- Descarga y almacenamiento: el repositorio contiene miles de ficheros pequenos y unas 1,6 GB; la model card advierte de que conviene descargar un solo save a la vez por los limites de peticiones de Hugging Face en cinco minutos.
- El uso requiere una version concreta del paquete (`marl-battlegrounds[training]>=1.1.0`); no se garantiza compatibilidad con versiones anteriores.
- No hay informacion sobre idiomas, cuantizacion ni hardware, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-recurrent-mappo
- Dataset de resultados de temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de metodos (commits y licencias): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Ficheros de lanzamiento de la temporada: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Paper (arXiv): 2610.14883
- Leaderboard y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (framework base): https://github.com/instadeepai/Mava
- MAPPO oficial: https://github.com/marlbenchmark/on-policy
