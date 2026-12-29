# MARL-BattleGrounds/tdm-season-1-pqn-iql

## Resumen

tdm-season-1-pqn-iql es un repositorio de politicas de aprendizaje por refuerzo multiagente (MARL) publicadas por MARL-BattleGrounds para el modo Team Deathmatch (TDM) de su benchmark MARL-BGs, implementado en JAX. Cada politica controla a un equipo de cinco agentes con roles diferenciados (Mage, Warrior, Hunter, Rogue y Priest) frente a otro equipo de cinco, en un entorno de combate por turnos/ticks. El modelo se entrenó con el metodo PQN-IQL, una variante descentralizada del baseline PQN-VDN adaptada desde JaxMARL, en la que cada agente aprende su propia funcion de valor a partir de su recompensa individual, sin mensajes entre companeros de equipo.

El repositorio agrupa diez ejecuciones de entrenamiento independientes (semillas 20261201 a 20261210), cada una de 250 millones de pasos de entorno, y 521 checkpoints liberados aproximadamente cada 5 millones de pasos. Para cada ejecucion se selecciona un "Season 1 save" mediante validacion contra los modelos de Season 0. El interes actual radica en que constituye una referencia reproducible de una linea base descentralizada de MARL en un benchmark complejo, con codigo, hiperparametros y resultados de validacion publicados junto con los pesos.

No es un modelo de lenguaje: no genera texto ni codigo, no tiene ventana de contexto en el sentido habitual y su despliegue requiere el paquete `marl-battlegrounds` y el entorno de simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal por agente entrenada con MARL descentralizado; metodo PQN-IQL (variante de PQN-VDN de JaxMARL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es Mixture of Experts) |
| Longitud de contexto | no aplica / no disponible (entorno de simulacion por ticks, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpeta de checkpoint por semilla y paso (`seed-<seed>/step-<step>/`) con pesos y ficha descriptiva; tamano total del repo 8,9 GB |

## Arquitectura y entrenamiento

El entrenamiento usa PQN-IQL, una adaptacion del baseline PQN-VDN de JaxMARL en la que se modifica el aprendizaje para que cada agente estime su propia funcion de valor a partir de su recompensa individual. La ejecucion es descentralizada: cada agente decide de forma independiente y no existe intercambio de mensajes entre companeros de equipo. El codigo del learner procede de JaxMARL, con commits, licencias y cambios detallados en la documentacion del proyecto.

Se entrenaron diez ejecuciones con semillas 20261201 a 20261210, una por semilla, hasta 250.675.200 pasos de entorno (un paso equivale a una transicion del entorno, es decir, un tick de partida). Se liberan 521 checkpoints, aproximadamente uno cada 5 millones de pasos. El entrenamiento es auto competitivo: el equipo se enfrenta a si mismo y a sus propios checkpoints anteriores. Los scripts de lanzamiento de los experimentos del paper anaden validacion y los oponentes de las diez ejecuciones: 36 checkpoints de los seis modelos de Season 0 y tres equipos scripted anteriores. El estado del optimizador y del critico no se libera, por lo que las ejecuciones originales no se pueden reanudar, aunque si se puede iniciar un nuevo entrenamiento desde cualquier checkpoint.

## Capacidades

- Control de politicas para cinco agentes por equipo con roles diferenciados (Mage, Warrior, Hunter, Rogue, Priest) en el entorno Team Deathmatch.
- Decision descentralizada por agente, sin comunicacion entre companeros.
- Inferencia y evaluacion dentro del simulador MARL-BGs (mapa y modo configurables, por ejemplo `tdm-alpha-v2`).
- Uso como oponente o companero de entrenamiento en el pipeline de entrenamiento del paquete `marl-battlegrounds`.
- Uso en torneos del benchmark.
- Punto de partida para ajuste fino: carga de los pesos del actor inicializado con un checkpoint y entrenamiento nuevo del resto del learner.
- Reproducibilidad de la linea base PQN-IQL mediante configuracion `tuned_config`.
- No ofrece generacion de texto, codigo, vision, audio ni tool calling.

## Casos de uso

- Investigacion de lineas base MARL: usar los diez checkpoints de Season 1 como referencia cuantitativa de PQN-IQL en Team Deathmatch para comparar nuevos algoritmos con el mismo protocolo de validacion (mapas 42 a 46, 480 partidas, seis oponentes de Season 0).
- Evaluacion reproducible de algoritmos propios: integrar el checkpoint como oponente en `validation_opponents` o en torneos para medir margen de puntos, kills y deaths por partida frente a un baseline descentralizado.
- Ajuste fino desde un actor preentrenado: iniciar un nuevo entrenamiento con `tuned_config("pqn_iql", seed=1, initial_actor=...)`, reduciendo el coste frente a entrenar desde cero y manteniendo pesos utiles de politica.
- Estudio de tecnicas de comunicacion: comparar esta configuracion sin mensajes entre companeros contra variantes con mensajes del leaderboard, partiendo de este baseline descentralizado.
- Analisis de robustez entre semillas: los diez entrenamientos (semillas 20261201 a 20261210) muestran una dispersion de margen de puntos de -1,70 a +0,98, lo que permite estudiar varianza y transferibilidad entre mapas y oponentes.
- Desarrollo de entornos de competicion: emplear el sistema junto con el benchmark para crear retos academicos o de evaluación comparativa bajo un protocolo publico y versionado.
- Referencia para entrenamiento auto competitivo: reutilizar el esquema de entrenamiento contra uno mismo y contra checkpoints anteriores para reproducir curvas de aprendizaje en 250 millones de pasos.

## Benchmarks y rendimiento

Resultados de validacion publicados en `runs.csv` (480 partidas por save frente a los seis modelos de Season 0, mapas 42 a 46, promedio con igual peso sobre mapas y oponentes; margen de puntos = puntos propios menos puntos del rival por partida):

| Semilla | Save de Season 1 (paso) | Margen de puntos | Kills | Deaths |
|---|---:|---:|---:|---:|
| 20261201 | 240.159.744 | 0,98 | 15,2 | 14,3 |
| 20261202 | 240.159.744 | -0,43 | 12,7 | 13,6 |
| 20261203 | 250.675.200 | -1,70 | 12,7 | 14,6 |
| 20261204 | 240.159.744 | 0,38 | 13,6 | 14,4 |
| 20261205 | 240.159.744 | -0,98 | 13,3 | 14,3 |
| 20261206 | 240.159.744 | 0,33 | 13,8 | 14,4 |
| 20261207 | 250.675.200 | -0,65 | 13,6 | 14,4 |
| 20261208 | 240.159.744 | -0,68 | 12,8 | 13,9 |
| 20261209 | 229.641.216 | -0,68 | 13,9 | 14,7 |
| 20261210 | 250.675.200 | 0,21 | 13,6 | 14,2 |

No se han publicado otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible. Los resultados oficiales de Season 1 se anuncian para el 1 de enero de 2027.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de los pesos por save no se desglosa; el repositorio completo ocupa 8,9 GB distribuidos en 521 checkpoints.
- GPU recomendadas: no disponible. El entrenamiento completo de 250 millones de pasos requiere GPU segun la documentacion; para NVIDIA se indica la extra `cuda13`.
- Cabe en GPU consumer: no disponible (no se especifica huella por checkpoint).
- Opciones de despliegue: `pip install "marl-battlegrounds[training]>=1.1.0"` (o `training,cuda13` para GPU NVIDIA); ejecucion via `marl_battlegrounds.training.load_system` y `marl_bgs.evaluate`; entrenamiento por CLI con `python -m marl_battlegrounds.experiments.train` tras instalar la extra `hydra`.
- Latencia y throughput: no disponibles.
- Nota de descarga: el repositorio contiene miles de archivos pequenos y Hugging Face limita el numero de peticiones en cinco minutos; se recomienda descargar un save a la vez con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Mensajes entre companeros | Parametros | Contexto | Licencia | Resultados de validacion |
|---|---|---|---|---|---|---|---|
| tdm-season-1-pqn-iql | PQN-IQL | Descentralizada | No | no disponible | no disponible | Apache 2.0 | Margen -1,70 a +0,98 por partida (diez semillas) |
| PQN-VDN baseline (JaxMARL) | PQN-VDN | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible | no disponible |
| Seis modelos de Season 0 de MARL-BGs | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | Oponentes de validacion de Season 1 (36 saves) |
| Equipos scripted previos (tres) | Scripted | no aplica | no disponible | no disponible | no disponible | no disponible | Oponentes de validacion |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generacion de texto, codigo, tool calling ni agentes conversacionales.
- El rendimiento es muy dependiente de la semilla: los diez entrenamientos oscilan entre -1,70 y +0,98 de margen de puntos; cinco de las diez semillas tienen margen negativo.
- El entorno de evaluacion es fijo (mapa y modo, por ejemplo `tdm-alpha-v2`); no hay garantia de transferencia a otros mapas, modos o reglas distintas de las documentadas.
- El estado de entrenamiento (critico, mezclador, optimizador) no se libera: no se pueden reanudar las ejecuciones originales, solo iniciar entrenamientos nuevos desde los pesos del actor.
- Las politicas se cargan desde una carpeta de checkpoint concreta, no por nombre de modelo; esto exige descargar cada save individualmente.
- Descargar el repositorio completo implica miles de ficheros y 8,9 GB, con limitaciones de tasa de peticiones en Hugging Face.
- La licencia Apache 2.0 permite uso comercial de los artefactos, pero el codigo del learner procede de JaxMARL y sus commits y licencias se documentan aparte; conviene revisar `docs/method_sources.md` antes de reutilizarlo en produccion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas por tratarse de politicas de control, no de modelos linguisticos.
- Los resultados oficiales de Season 1 no estan publicados hasta el 1 de enero de 2027; las cifras disponibles son de validacion interna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-pqn-iql
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guia de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodo (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del paper: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- JaxMARL: https://github.com/bold-lab-ai/JaxMARL
- Paper referenciado: arXiv:2610.14883 (https://arxiv.org/abs/2610.14883)
