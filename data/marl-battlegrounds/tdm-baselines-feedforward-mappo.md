# MARL-BattleGrounds/tdm-baselines-feedforward-mappo

## Resumen

`tdm-baselines-feedforward-mappo` es un conjunto de políticas de referencia (baseline) para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno multiagente en JAX donde dos equipos de cinco agentes, repartidos en cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest), se enfrentan en modalidad Team Deathmatch. Lo publica la organización MARL-BattleGrounds y contiene 10 equipos entrenados con MAPPO feedforward (`ff_mappo`), uno por semilla, con 528 checkpoints por ejecución (desde el paso 0 hasta 250.675.200, aproximadamente cada 5 millones de pasos).

El repositorio resuelve la necesidad de reproducir y comparar resultados en un benchmark de MARL: incluye las políticas finales de cada semilla que participaron en la Season 1, junto con los ficheros `config.json`, `saves.csv` y `runs.csv` que documentan semillas, pasos, carpetas y métricas. Es relevante para quienes investigan algoritmos multiagente porque sirve como línea base reproducible y como oponente o compañero de entrenamiento, además de punto de partida para continuar entrenando desde pesos invariantes (actor) mientras el resto del estado del learner (crítico, mezclador y optimizador) se inicializa de cero.

El modelo no es un LLM: no genera texto ni tiene contexto lingüístico. Es un controlador de política para los cinco agentes de un equipo, con ejecución descentralizada (cada agente decide por separado) y sin mensajes entre compañeros. La licencia es Apache 2.0 y el repositorio ocupa 1,4 GB repartidos en miles de ficheros pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política feedforward de MAPPO, ejecución descentralizada por agente (sin red recurrente ni mensajes entre compañeros) |
| Parametros totales | no disponible (solo se indica el tamaño del repo, 1,4 GB, con pesos y descripción por save) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de reinforcamiento, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (weights dentro de carpetas `seed-<seed>/step-<step>/` con descripción y los ficheros `config.json`, `saves.csv`, `runs.csv`) |

## Arquitectura y entrenamiento

El método es MAPPO feedforward (`ff_mappo`) con ejecución descentralizada. El código del learner está adaptado de Mava, con `ValueNorm` tomado del código oficial de MAPPO. Se publican 10 ejecuciones, una por semilla (de 20261201 a 20261210), con 528 saves por ejecución desde el paso 0 hasta 250.675.200, aproximadamente cada 5 millones de pasos. El entrenamiento usa el entorno `tdm-alpha-v2`, y los ficheros de lanzamiento documentados incluyen 36 saves de los seis modelos de Season 0 (cargados por nombre) y tres equipos scripted anteriores como oponentes. Los resultados de validación de cada ejecución se evalúan con 480 partidas adicionales en los mapas 42 a 46 contra los seis modelos de Season 0.

En la evaluación final (Season 1), los saves elegidos obtienen Elo entre 1.011 y 1.281, con un margen de puntos por partida entre 2,89 y 4,16, 16,2–17,7 kills y 13,1–14,5 deaths. Los diez equipos ocupan las posiciones 3 a 9 de 9 en la tabla de Season 1. El repositorio no incluye el estado completo del learner (optimizador y crítico), por lo que no se puede reanudar la ejecución original; en su lugar, se indica empezar una nueva ejecución desde cualquier save.

## Capacidades

- Control descentralizado de los cinco agentes del equipo, con una política feedforward por agente.
- Juego en Team Deathmatch sobre el entorno `marl-battlegrounds` (`tdm-alpha-v2`), con clases Mage, Warrior, Hunter, Rogue y Priest.
- Soporte de evaluación integrada: `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=...)`.
- Uso como oponente o compañero de entrenamiento en torneos del benchmark.
- Punto de partida para nuevos entrenamientos (`training.tuned_config("ff_mappo", seed=..., initial_actor=...)`), conservando los pesos del actor y reiniciando crítico, mezclador y optimizador.
- No soporta tool calling, function calling, razonamiento lingüístico, visión, audio ni capacidades multilingües: no es un modelo lingüístico.

## Casos de uso

- Evaluación reproducible de algoritmos MARL: cargar un save de `seed-<seed>/step-<step>` y lanzar `marl_bgs.evaluate` sobre `tdm-alpha-v2` para medir Elo, margen de puntos, kills y deaths frente a los modelos de Season 0.
- Línea base en experimentos de investigación: comparar un algoritmo nuevo (por ejemplo, MAPPO recurrente, QMIX o métodos con comunicación) contra los 10 equipos feedforward de este repositorio en los mismos mapas de validación (42 a 46) y el mismo protocolo de 480 partidas.
- Oponente de entrenamiento en un pipeline de self-play: usar rutas de saves como `validation_opponents` o como adversario para un algoritmo en desarrollo, replicando el esquema de 36 saves de Season 0.
- Entrenamiento de continuación desde pesos publicados: usar `initial_actor` para iniciar una ejecución nueva con el actor de un save concreto y así probar configuraciones o hiperparámetros alternativos.
- Torneos y rankings internos de MARL: agregar varios equipos a las tablas del benchmark para medir tiradas de generalización frente a políticas no vistas.
- Reproducción de ablaciones de MAPPO: comparar el efecto de `ValueNorm` o de distintas semillas (20261201 a 20261210) reentrenando con `training.tuned_config` y contrastando con los resultados de `runs.csv`.
- Análisis de comportamiento de agentes por clase: inspeccionar cómo distribuye acciones un equipo feedforward sobre las cinco clases y su impacto en kills y deaths, usando los saves intermedios disponibles cada ~5 millones de pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el sentido de MMLU, HumanEval o GSM8K (el modelo no es lingüístico). Los resultados publicados en la model card son métricas del entorno de MARL-BattleGrounds:

| Semilla | Save (step) | Margen de puntos | Kills | Deaths | Elo (Season 1) |
|---|---:|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 3,09 | 17,1 | 14,5 | 1.172 |
| 20261202 | 250.675.200 | 3,98 | 17,7 | 14,3 | 1.228 |
| 20261203 | 240.156.672 | 3,17 | 17,0 | 14,4 | 1.132 |
| 20261204 | 229.621.760 | 3,71 | 16,9 | 14,1 | 1.061 |
| 20261205 | 229.621.760 | 2,89 | 16,8 | 14,2 | 1.154 |
| 20261206 | 250.675.200 | 3,49 | 16,5 | 13,1 | 1.187 |
| 20261207 | 113.819.648 | 3,30 | 16,2 | 13,4 | 1.011 |
| 20261208 | 240.156.672 | 3,79 | 16,7 | 13,2 | 1.185 |
| 20261209 | 240.156.672 | 3,58 | 17,1 | 13,7 | 1.281 |
| 20261210 | 240.156.672 | 4,16 | 16,5 | 13,3 | 1.104 |

Los diez equipos ocupan las posiciones 3 a 9 de 9 en la tabla de Season 1, lo que indica que hay al menos dos equipos (o entradas) con Elo superior en esa temporada. El save seleccionado de cada semilla aparece marcado como `chosen` en `saves.csv`; no se publica un ranking completo de todos los saves intermedios.

## Requisitos de hardware

- No se especifica VRAM ni GPU recomendada en la información disponible; el modelo es una política de RL en JAX, no un LLM, por lo que la memoria de inferencia es muy inferior a la de un modelo lingüístico.
- Entrenamiento: se indica explícitamente que el run completo de 250 millones de pasos de juego requiere GPU, y se recomienda la extra `marl-battlegrounds[training,cuda13]` para GPU NVIDIA.
- Inferencia/evaluación: el entorno corre en JAX (`marl-battlegrounds`), con soporte para CUDA 13 en GPU NVIDIA; no se detalla el dispositivo mínimo para solo evaluación.
- Opciones de despliegue: instalación vía `pip install "marl-battlegrounds[training]>=1.1.0"` (o con `cuda13`), carga con `marl_bgstraining.load_system(folder)` y evaluación con `marl_bgs.evaluate(...)`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Nº de ficheros: 1,4 GB en miles de ficheros pequeños; Hugging Face limita el número de ficheros solicitados en 5 minutos, por lo que se recomienda descargar un save por vez con `snapshot_download(..., allow_patterns=["config.json", f"{save}/*"], ...)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Método | Ejecución | Mensajes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tdm-baselines-feedforward-mappo | MAPPO feedforward (10 semillas, 528 saves) | Descentralizada | No | Apache 2.0 | Hugging Face, 23 descargas |
| Season 0 models (6 modelos, 36 saves) | Distintos métodos del benchmark (no detallado en la información) | no disponible | no disponible | no disponible | Referenciados por nombre |
| Equipos scripted anteriores (3) | Scripted | no disponible | no disponible | no disponible | Incluidos en scripts de lanzamiento |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento frente a alternativas concretas; la única comparación cuantitativa publicada es el posicionamiento (puestos 3 a 9 de 9) en la tabla de Season 1.

## Limitaciones y advertencias

- No es un modelo lingüístico: no ofrece generación de texto, contexto en tokens, vision, audio ni capacidades multilingües.
- Ejecución descentralizada y sin mensajes entre compañeros: no puede compartir información ni coordinar explícitamente a los cinco agentes más allá del entrenamiento compartido.
- Política feedforward: sin memoria recurrente explícita más allá del estado que el propio entorno exponga en cada observación.
- No se publica el estado completo del learner (crítico, mezclador, optimizador), por lo que la ejecución original no se puede reanudar; solo iniciar una nueva desde un save.
- Rendimiento relativo limitado en Season 1: puestos 3 a 9 de 9; el mejor Elo es 1.281 (semilla 20261209) y el peor 1.011 (semilla 20261207), con variabilidad entre semillas de hasta ~205 puntos de Elo.
- No se documentan sesgos de comportamiento, riesgos de alucinación (fuera de lugar en RL) ni restricciones particulares de uso comercial más allá de la licencia Apache 2.0, que permite uso comercial.
- Descarga potencialmente frustrada si se solicitan todos los ficheros de una vez: hay que descargar un save por vez.
- La carga no es por nombre de modelo: las políticas se cargan desde una ruta de carpeta `seed-<seed>/step-<step>`.
- Las métricas de `runs.csv` corresponden a validación en mapas 42 a 46 contra los modelos de Season 0; no garantizan generalización a oponentes nuevos.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-mappo
- Dataset de resultados de Season 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Reglas del leaderboard (ejecución y mensajes entre compañeros): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes del método: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de lanzamiento de experimentos: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava (base del learner): https://github.com/instadeepai/Mava
- Código oficial de MAPPO (ValueNorm): https://github.com/marlbenchmark/on-policy
- Referencia arXiv: 2610.14883
