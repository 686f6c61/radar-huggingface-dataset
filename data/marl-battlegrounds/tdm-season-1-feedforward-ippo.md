# MARL-BattleGrounds/tdm-season-1-feedforward-ippo

## Resumen

`tdm-season-1-feedforward-ippo` es un paquete de políticas entrenadas con IPPO feedforward (Independent Proximal Policy Optimization) para el modo Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un entorno de aprendizaje por refuerzo multiagente implementado en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan entre sí. Lo publica el colectivo MARL-BattleGrounds y reúne las diez ejecuciones de entrenamiento de la temporada 1, una por semilla (de 20261201 a 20261210), con 525 puntos de guardado que abarcan desde el paso 0 hasta los 250 675 200 pasos de entorno.

El modelo no es un modelo de lenguaje: es un conjunto de redes de política con ejecución descentralizada (cada agente decide de forma independiente) y sin mensajes entre compañeros de equipo. Su relevancia radica en que proporciona líneas base reproducibles y versionadas para investigación en MARL cooperativo-competitivo, además de servir como oponente o compañero en torneos y como punto de partida para entrenamientos posteriores. Cada guardado ocupa una fracción del repositorio, que suma unos 1,3-1,4 GB repartidos en miles de ficheros pequeños.

La ficha se basa únicamente en la información de la model card y de los metadatos de Hugging Face; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de política feedforward para PPO independiente (IPPO), una política por agente, ejecución descentralizada |
| Parametros totales | No disponible (no se indica el recuento de parámetros en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (entorno de simulación por ticks, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Guardados propios de `marl-battlegrounds` en carpetas `seed-<seed>/step-<step>/` (no se especifica safetensors ni GGUF) |
| Biblioteca | `marl-battlegrounds` (JAX) |
| Pipeline | `reinforcement-learning` |
| Tamaño del repositorio | ~1,3 GB (la model card indica ~1,4 GB en miles de ficheros) |
| Número de guardados | 525 (paso 0 a 250 675 200, aprox. cada 5 millones de pasos) |
| Semillas de entrenamiento | 20261201 a 20261210 (una ejecución por semilla) |

## Arquitectura y entrenamiento

El método es IPPO feedforward (`ff_ippo`): PPO independiente aplicado a cada agente sin compartir crítico ni usar mezclador centralizado en la ejecución, con políticas feedforward (sin memoria recurrente) y sin canal de comunicación entre compañeros de equipo. El código del learner está adaptado de Mava (InstaDeep) e incorpora ValueNorm procedente del código oficial de MAPPO (`marlbenchmark/on-policy`); el repositorio de GitHub documenta los commits, licencias y cambios exactos en `docs/method_sources.md`.

Cada una de las diez ejecuciones se entrenó durante 250 millones de pasos de entorno (un paso equivale a un tick de partida) con semillas distintas para medir la varianza del método. La configuración se obtiene con `training.tuned_config("ff_ippo", seed=...)` y los ficheros de lanzamiento de los experimentos del paper añaden la validación y los oponentes: 36 guardados de los seis modelos de la temporada 0 (cargados por nombre) y tres equipos programados anteriores. No se libera el estado de entrenamiento (optimizador, crítico, mezclador), por lo que no se puede reanudar una ejecución original, aunque sí inicializar un entrenamiento nuevo desde los pesos de cualquier guardado.

## Capacidades

- Control multiagente descentralizado de un equipo de cinco agentes con roles diferenciados (Mage, Warrior, Hunter, Rogue y Priest) en partidas de Team Deathmatch.
- Toma de decisiones por agente independiente, sin coordinación explícita por mensajes entre compañeros.
- Evaluación integrada en el entorno `tdm-alpha-v2` mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=N)`.
- Uso como oponente o compañero en torneos y como oponente de validación durante el entrenamiento de otros métodos.
- Inicialización de nuevos entrenamientos por transferencia de pesos del actor (`initial_actor`), con crítico, mezclador y optimizador reiniciados.
- Reentrenamiento completo desde cero con la configuración sintonizada del método (`tuned_config("ff_ippo")`).
- No dispone de tool calling, generación de texto, visión, audio ni capacidades lingüísticas.

## Casos de uso

- Línea base reproducible para investigación en MARL: las diez semillas y los 525 guardados permiten estudiar varianza entre semillas, curvas de aprendizaje y estabilidad de IPPO en un entorno competitivo de cinco contra cinco.
- Oponente de validación en entrenamiento de nuevos métodos: la model card indica que los equipos cargados desde carpeta funcionan como oponente o compañero, de modo que un método nuevo puede medirse contra estas políticas ya entrenadas durante su bucle de validación.
- Participación en torneos de MARL-BattleGrounds: cualquier guardado de los listados en `saves.csv` puede inscribirse en los torneos del proyecto, dado que la carga por carpeta es el mecanismo oficial.
- Estudio de ablaciones de arquitectura: al ser feedforward y sin mensajes, sirve como referencia frente a variantes recurrentes o con comunicación entre agentes, aislando el efecto de la memoria y del canal de mensajes.
- Aprendizaje por transferencia desde políticas entrenadas: iniciar un entrenamiento nuevo con `initial_actor` apuntando a un guardado de la temporada 1 reduce el coste de arranque frente a partir de pesos aleatorios.
- Reproducción de experimentos del paper: los ficheros de lanzamiento en `scripts/paper_experiments/tdm_baselines` reproducen las diez ejecuciones con sus oponentes y validación, útil para verificar resultados o extender el estudio con cambios controlados.

## Benchmarks y rendimiento

Resultados de validación publicados en `runs.csv`: cada ejecución evaluó sus dos mejores guardados y el último con 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de la temporada 0. El guardado de temporada 1 es el de mayor margen de puntos. Los valores son por partida y promediados sobre mapas y oponentes.

| Semilla | Guardado temporada 1 (paso) | Margen de puntos | Bajas | Muertes |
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

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no son aplicables a este tipo de modelo. Los resultados de la temporada 1 en torneo se publican el 1 de enero de 2027.

## Requisitos de hardware

- Entorno JAX; la model card recomienda GPU para el entrenamiento completo de 250 millones de pasos (`"marl-battlegrounds[training,cuda13]>=1.1.0"` para GPU NVIDIA).
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible (no se especifica hardware objetivo ni mínimo).
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; se carga mediante el paquete `marl-battlegrounds` con `training.load_system(...)` sobre una carpeta de guardado descargada de Hugging Face.
- Latencia y throughput: no disponibles.
- Advertencia de descarga: el repositorio tiene ~1,4 GB en miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos, por lo que la propia model card recomienda descargar un guardado cada vez con `allow_patterns`.

## Comparativa con modelos similares

| Modelo | Método | Agentes por equipo | Mensajes entre compañeros | Semillas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-season-1-feedforward-ippo | IPPO feedforward | 5 | No | 10 | Apache 2.0 | Hugging Face (`MARL-BattleGrounds/tdm-season-1-feedforward-ippo`) |
| Modelos de temporada 0 de MARL-BattleGrounds | No especificado en la información disponible | No disponible | No disponible | No disponible | No disponible en esta ficha | GitHub de MARL-BattleGrounds (cargados por nombre) |
| Equipos programados (scripted) | Guiones de comportamiento | No disponible | No disponible | No aplica | No disponible en esta ficha | Repositorio de MARL-BattleGrounds |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría fuera del ecosistema MARL-BattleGrounds.

## Limitaciones y advertencias

- Ejecución descentralizada y sin mensajes entre compañeros: la coordinación es implícita y limitada frente a métodos comunicativos o no feedforward.
- Políticas feedforward sin memoria recurrente: dependen únicamente de la observación actual del entorno.
- Solo se liberan pesos del actor y no el estado completo de entrenamiento; no es posible reanudar una ejecución original, solo iniciar una nueva desde un guardado.
- El repositorio contiene miles de ficheros pequeños (~1,4 GB) y puede provocar límites de tasa de Hugging Face si se solicita en bloque.
- La carga se hace por ruta de carpeta y no por nombre de modelo.
- Los resultados de validación usan únicamente los mapas 42 a 46 y los seis oponentes de temporada 0, por lo que la generalización a otros mapas u oponentes no está cuantificada en la información disponible.
- La model card no documenta sesgos, tasas de alucinación ni rendimiento más allá de las métricas de validación indicadas.
- Licencia Apache 2.0: no se indican restricciones adicionales para uso comercial en la información disponible, pero la licencia de los componentes derivados (Mava, código MAPPO) se documenta en `docs/method_sources.md`.
- Requisitos de cómputo del entrenamiento completo (250 millones de pasos) no cuantificados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-feedforward-ippo
- Repositorio GitHub de MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Lanzamientos de experimentos del paper (TDM baselines): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper (referencia arXiv en tags): arXiv:2610.14883
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
