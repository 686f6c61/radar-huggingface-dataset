# MARL-BattleGrounds/tdm-baselines-happo

## Resumen

MARL-BattleGrounds/tdm-baselines-happo es un repositorio de politicas entrenadas con HAPPO (Heterogeneous-Agent Proximal Policy Optimization) para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno competitivo de multi-agent reinforcement learning implementado en JAX donde dos equipos de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) combaten en modalidad Team Deathmatch. El repositorio lo publica el grupo MARL-BattleGrounds y contiene diez ejecuciones de entrenamiento independientes (semillas 20261201 a 20261210), con 526 checkpoints en total y un tamano de repositorio de 7,8 GB.

El modelo no es un modelo de lenguaje: es un conjunto de politicas neuronales para control de agentes en un simulador de combate por equipos. Cada equipo se ejecuta de forma descentralizada (cada agente decide por separado) y sin mensajes entre companeros de equipo. El entrenamiento se realizo con un learner MAPPO recurrente adaptado de Mava, con ValueNorm del codigo oficial de MAPPO y la actualizacion secuencial caracteristica de HAPPO, validada contra la implementacion de referencia HARL.

Su relevancia radica en que proporciona baselines reproducibles y comparables para investigacion en MARL cooperativo-competitivo con agentes heterogeneos, con 250.675.200 pasos de entorno por ejecucion y evaluacion sistematica sobre mapas de validacion (42 a 46).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas neuronales recurrentes por agente (aprendizaje por refuerzo multi-agente, HAPPO sobre learner MAPPO recurrente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entorno con observaciones por tick) |
| Tipos de cuantizacion | no disponible (pesos de redes de politica en JAX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints JAX por paso (`seed-<seed>/step-<step>/`), con `saves.csv` y `runs.csv` como indices |

## Arquitectura y entrenamiento

El metodo es HAPPO, una extension de PPO para equipos de agentes heterogeneos que aplica actualizaciones secuenciales por agente en lugar de simultaneas, lo que permite mejorar la coordinacion sin requerir un critico centralizado en ejecucion. El learner es un MAPPO recurrente adaptado de Mava, incorporando ValueNorm del codigo oficial de MAPPO, y la actualizacion secuencial de HAPPO se implemento a partir de su paper (arXiv:2109.11251) y se contrasto con la implementacion de referencia HARL (PKU-MARL).

Se entrenaron diez ejecuciones con semillas 20261201 a 20261210, cada una durante 250.675.200 pasos de juego (un paso equivale a una transicion de entorno, un tick de juego). Se guardaron 526 checkpoints: el save elegido de cada ejecucion, el ultimo save y aproximadamente uno cada 5 millones de pasos. Tras el entrenamiento, los dos mejores saves de cada ejecucion y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46; el save elegido es el de mayor margen de puntos en esa validacion. La ejecucion es descentralizada y sin mensajes entre companeros de equipo.

## Capacidades

- Control de politicas para cinco roles heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) en un equipo de cinco agentes.
- Toma de decisiones descentralizada por agente, sin comunicacion explicita entre companeros.
- Coordinacion implicita aprendida mediante actualizacion secuencial HAPPO.
- Evaluacion frente a equipos scripted integrados (por ejemplo, TDM-Alpha) y frente a los seis modelos de Season 0.
- Politicas recurrentes, con memoria a corto plazo dentro del episodio.
- No soporta tool calling, agentes de proposito general, vision ni capacidades multilingues: es un artefacto especifico de un entorno de simulacion.

## Casos de uso

- Investigacion en MARL heterogeneo: usar los diez checkpoints como baseline reproducible para comparar nuevos algoritmos de coordinacion en equipos con roles distintos, gracias a las semillas fijas y a los 250 millones de pasos por ejecucion.
- Reproduccion de resultados del paper: cargar los saves elegidos mediante `saves.csv` y evaluar con `marl_bgs.evaluate` para replicar las cifras de margen de puntos, kills y deaths publicadas.
- Estudio de robustez entre semillas: comparar los diez entrenamientos (margen de puntos entre 3,96 y 6,44) para analizar varianza de HAPPO en entornos competitivos.
- Desarrollo de curricula y mapas: usar los equipos entrenados como oponentes en mapas de validacion 42 a 46 para medir generalizacion a escenarios no vistos.
- Analisis de politicas por rol: inspeccionar el comportamiento aprendido de cada clase (Mage, Warrior, Hunter, Rogue, Priest) en ejecucion descentralizada y sin mensajes.
- Benchmarking de algoritmos rivales: enfrentar implementaciones propias contra estos equipos en Team Deathmatch para obtener metricas comparables de margen de puntos y ratio de bajas.
- Evaluacion de tecnicas de comunicacion: dado que estos equipos no usan mensajes entre companeros, sirven como control para medir la ganancia de metodos que si incorporan comunicacion.

## Benchmarks y rendimiento

Resultados de los saves elegidos en 480 partidas de validacion (mapas 42 a 46) frente a los seis modelos de Season 0. Las cifras son por partida, promediadas sobre mapas y oponentes; un kill vale 1 punto, o 2 si el enemigo cae en la Red Zone en el borde de su spawn.

| Semilla | Paso elegido | Margen de puntos | Kills | Deaths |
|---|---:|---:|---:|---:|
| 20261201 | 229.621.760 | 6,27 | 18,4 | 12,3 |
| 20261202 | 250.675.200 | 4,56 | 17,7 | 13,4 |
| 20261203 | 229.621.760 | 5,17 | 17,7 | 12,7 |
| 20261204 | 250.675.200 | 5,35 | 17,6 | 12,9 |
| 20261205 | 229.621.760 | 6,44 | 18,4 | 12,4 |
| 20261206 | 250.675.200 | 5,73 | 17,8 | 12,1 |
| 20261207 | 240.156.672 | 5,56 | 18,0 | 12,3 |
| 20261208 | 208.568.320 | 5,67 | 18,0 | 12,3 |
| 20261209 | 176.979.968 | 3,96 | 16,3 | 12,7 |
| 20261210 | 250.675.200 | 5,52 | 17,9 | 12,6 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio completo ocupa 7,8 GB, pero cada save individual es una fraccion de ese total.
- GPU recomendadas: el autor documenta instalacion con extra `cuda13` para NVIDIA GPU; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Ejecucion en consumer GPU: no disponible; el autor indica soporte CUDA 13 y no detalla requisitos minimos.
- Opciones de despliegue: paquete `marl-battlegrounds` en su rama de desarrollo `v1.1.0-dev` (no la version 1.0.4), con extra `[training]` o `[training,cuda13]`; carga mediante `training.load_system` y evaluacion con `marl_bgs.evaluate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.
- Nota operativa: descargar un equipo cada vez; el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en ventanas de cinco minutos.

## Comparativa con modelos similares

| Modelo | Metodo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-baselines-happo | HAPPO (descentralizado, sin mensajes) | no disponible | no aplica | Margen de puntos 3,96-6,44; kills 16,3-18,4 en 480 partidas | Apache-2.0 | Hugging Face, 10 semillas |
| Otros metodos de MARL-BattleGrounds | Ocho metodos entrenados diez veces cada uno (repositorios separados) | no disponible | no aplica | No disponible en la informacion proporcionada | Apache-2.0 (segun el repositorio) | Hugging Face, repositorios por metodo |
| Modelos de Season 0 (seis modelos) | Equipos de referencia del benchmark | no disponible | no aplica | Usados como oponentes en la evaluacion de los 480 juegos | no disponible | GitHub del proyecto |

No se dispone de cifras comparativas detalladas de los otros metodos en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad total al entorno MARL-BattleGrounds: las politicas no son transferibles a otras tareas, dominios ni a generacion de texto.
- Requiere la rama de desarrollo `v1.1.0-dev` del paquete; con la version 1.0.4 los equipos no funcionan, y hay que desinstalar antes de instalar la rama.
- Los checkpoints no incluyen optimizador ni critico, por lo que no permiten reanudar el entrenamiento tal cual.
- Ejecucion descentralizada y sin mensajes entre companeros: no explota comunicacion explicita, lo que puede limitar la coordinacion frente a metodos con mensajes.
- Varianza entre semillas apreciable: el margen de puntos oscila entre 3,96 y 6,44 en la misma configuracion.
- Evaluacion limitada a los mapas de validacion 42 a 46 y a los seis modelos de Season 0; no hay datos publicados de generalizacion a otros mapas u oponentes.
- Descarga fragmentada obligatoria por el limite de peticiones de Hugging Face y el gran numero de ficheros pequenos.
- No hay informacion sobre sesgos, alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-happo
- Repositorio GitHub MARL-BattleGrounds: https://github.com/arm-2-lab/MARL-BattleGrounds
- Documentacion de modelos publicados (Season 0): https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper MARL-BattleGrounds: https://arxiv.org/abs/2610.14883
- Paper HAPPO: https://arxiv.org/abs/2109.11251
- Implementacion de referencia HARL: https://github.com/PKU-MARL/HARL
- Learner Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Contacto: t.hawili@sms.ed.ac.uk
