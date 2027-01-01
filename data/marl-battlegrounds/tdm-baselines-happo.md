# MARL-BattleGrounds/tdm-baselines-happo

## Resumen

HAPPO (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con el algoritmo HAPPO (Heterogeneous-Agent Proximal Policy Optimization) para el modo Team Deathmatch del banco de pruebas MARL-BattleGrounds (MARL-BGs). Lo publica la organización MARL-BattleGrounds y está implementado en JAX sobre el código de aprendizaje recurrente MAPPO adaptado de Mava, con la actualización secuencial de HAPPO escrita a partir de su paper (arXiv:2109.11251) y contrastada con HARL. El problema que resuelve es el de coordinación descentralizada de cinco agentes heterogéneos —una clase por agente: Mage, Warrior, Hunter, Rogue y Priest— frente a otro equipo de cinco, sin intercambio de mensajes entre compañeros.

El repositorio contiene 526 saves de diez semillas de entrenamiento (una ejecución por semilla, de la 20261201 a la 20261210), desde el paso 0 hasta el paso 250.675.200, con un guardado aproximadamente cada 5 millones de pasos. Cada save incluye los pesos del equipo y una descripción; no se publica el estado del optimizador ni el resto del estado de entrenamiento, por lo que no es posible reanudar una ejecución original, aunque sí arrancar una nueva desde cualquier save.

Es relevante ahora porque fija una línea base reproducible y comparable para MARL cooperativo heterogéneo: la ejecución es descentralizada (cada agente decide por separado), sin mensajes entre compañeros, y en la tabla de la Season 1 el método ocupa el puesto 2 de 9. El repositorio ocupa 7,8 GB repartidos en miles de ficheros pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas recurrentes por agente (actor-crítico) con actualización secuencial HAPPO; librería `marl-battlegrounds` sobre JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; entorno de simulación) |
| Licencia | apache-2.0 |
| Formato de pesos | Saves propios de `marl-battlegrounds` en carpetas `seed-<seed>/step-<step>/`, con `config.json`, `saves.csv` y `runs.csv` como metadatos |

## Arquitectura y entrenamiento

Se trata de un sistema de aprendizaje por refuerzo multiagente, no de un modelo de lenguaje. El learner es el baseline MAPPO recurrente adaptado de Mava, con ValueNorm tomado del código oficial de MAPPO y la actualización secuencial característica de HAPPO escrita desde el paper del método y verificada contra la implementación de referencia de los autores en HARL. La ejecución es descentralizada: el modelo decide para cada agente por separado y no hay mensajes entre compañeros. Cada equipo lo forman cinco agentes, uno por clase especialista (Mage, Warrior, Hunter, Rogue y Priest), que se enfrentan a otro equipo de cinco en el modo Team Deathmatch.

El entrenamiento se ejecutó con diez semillas (20261201 a 20261210), una ejecución por semilla, con los mismos hiperparámetros en todas. Cada ejecución completa suma 250 millones de pasos de entorno, donde un paso equivale a una transición: un juego avanzando un tick. Los scripts de lanzamiento añaden los mismos oponentes de validación y de entrenamiento para las diez semillas: 36 saves de los seis modelos de la Season 0, cargados por nombre, y los tres equipos scripted anteriores. El equipo se entrena contra sí mismo y contra sus propios saves pasados, y no se selecciona automáticamente el mejor save salvo que se indique `validation_opponents` en `tuned_config`. Al terminar, los dos mejores saves de cada ejecución y el último juegan 480 partidas adicionales de validación.

## Capacidades

- Control descentralizado de equipos de cinco agentes heterogéneos en Team Deathmatch, con una política por agente y sin canal de comunicación entre compañeros.
- Toma de decisiones por tick de simulación en el entorno `tdm-alpha-v2`.
- Evaluación integrada mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Uso como oponente de entrenamiento o como compañero de equipo en torneos, pasando la ruta de la carpeta del save.
- Reentrenamiento desde cualquier save: `training.tuned_config("happo", seed=1, initial_actor=f"{folder}/{save}")` inicializa el actor con esos pesos y arranca el resto del learner desde cero.
- Entrenamiento completo reproducible con `python -m marl_battlegrounds.experiments.train method=happo seed=1 output_dir=runs/happo`.
- Registro de métricas por ejecución en `runs.csv` (margen de puntos, kills, deaths, Elo y número de partidas de validación) y por save en `saves.csv` (semilla, paso, carpeta, marca `chosen` y digest de los pesos).
- No dispone de generación de texto, visión, audio, tool calling ni razonamiento multilingüe: el pipeline declarado es `reinforcement-learning`.

## Casos de uso

- Línea base para investigación en MARL cooperativo heterogéneo: los diez equipos permiten comparar un método nuevo contra HAPPO en igualdad de condiciones, usando los mismos oponentes de validación y el mismo protocolo de 480 partidas.
- Evaluación de robustez entre semillas: al haber diez ejecuciones independientes con hiperparámetros idénticos, se puede medir la varianza del método; los Elo de la Season 1 van de 1.059 a 1.443.
- Entrenamiento de un equipo nuevo contra oponentes fuertes: los saves se cargan por ruta como `validation_opponents` u oponentes de entrenamiento, de modo que un método candidato se mide contra políticas ya entrenadas en lugar de contra sí mismo.
- Currículo de auto-juego: los 526 saves, desde el paso 0 hasta 250.675.200, permiten construir una escalera de oponentes de dificultad creciente para entrenar políticas desde cero.
- Análisis de curvas de aprendizaje y del efecto del paso de guardado: `saves.csv` y `runs.csv` permiten relacionar el paso del save elegido (`chosen`) con el rendimiento en validación y en la Season 1.
- Integración en torneos y benchmarking de agentes: el formato de carpeta con pesos y descripción, más el digest de pesos en `saves.csv`, hace que un save sea una unidad canjeable en torneos de MARL-BGs.
- Estudio de la contribución de la actualización secuencial de HAPPO frente a MAPPO: al compartir arquitectura recurrente y ValueNorm, las diferencias observables se pueden atribuir a la regla de actualización.

## Benchmarks y rendimiento

Resultados de la Season 1 y métricas de validación por semilla (margen de puntos, kills y deaths por partida; Elo de la Season 1):

| Semilla | Save Season 1 (paso) | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 229.621.760 | 6,27 | 18,4 | 12,3 | 1.346 |
| 20261202 | 250.675.200 | 4,56 | 17,7 | 13,4 | 1.311 |
| 20261203 | 229.621.760 | 5,17 | 17,7 | 12,7 | 1.314 |
| 20261204 | 250.675.200 | 5,35 | 17,6 | 12,9 | 1.314 |
| 20261205 | 229.621.760 | 6,44 | 18,4 | 12,4 | 1.443 |
| 20261206 | 250.675.200 | 5,73 | 17,8 | 12,1 | 1.302 |
| 20261207 | 240.156.672 | 5,56 | 18,0 | 12,3 | 1.344 |
| 20261208 | 208.568.320 | 5,67 | 18,0 | 12,3 | 1.305 |
| 20261209 | 176.979.968 | 3,96 | 16,3 | 12,7 | 1.059 |
| 20261210 | 250.675.200 | 5,52 | 17,9 | 12,6 | 1.322 |

Clasificación global: puesto 2 de 9 en la tabla de la Season 1. La semilla 20261205 es la mejor (Elo 1.443, margen 6,44) y la 20261209 la peor (Elo 1.059, margen 3,96, con el save elegido en un paso notablemente anterior). Tras el entrenamiento, los dos mejores saves y el último de cada ejecución disputan 480 partidas adicionales de validación cuyos resultados se registran en `runs.csv`. No se han publicado resultados de MMLU, HumanEval, GSM8K ni equivalentes, por no ser un modelo de lenguaje.

## Requisitos de hardware

- GPU recomendada: NVIDIA, instalando el extra `marl-battlegrounds[training,cuda13]>=1.1.0`; el entrenamiento completo de 250 millones de pasos está pensado para ejecutarse con GPU.
- Para solo cargar y evaluar un save (inferencia) la model card no detalla VRAM mínima; indica instalar `marl-battlegrounds[training]>=1.1.0` o el extra con CUDA.
- No se especifica si cabe en GPU de consumo; la dependencia declarada es CUDA 13 y JAX.
- Despliegue: exclusivamente mediante la librería `marl-battlegrounds` (`training.load_system`, `marl_bgs.evaluate`, `training.train`) y el módulo `marl_battlegrounds.experiments.train` con Hydra. No hay exportación a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.
- Almacenamiento y red: el repositorio ocupa 7,8 GB en miles de ficheros pequeños; la model card advierte de que conviene descargar un save cada vez porque Hugging Face limita el número de peticiones en cinco minutos, y propone `snapshot_download` con `allow_patterns=["config.json", f"{save}/*"]`.
- La ejecución se puede lanzar desde Python o desde shell con `python -m marl_battlegrounds.experiments.train method=happo seed=1 output_dir=runs/happo`.

## Comparativa con modelos similares

| Modelo | Método | Ejecución y mensajes | Semillas | Pasos de entrenamiento | Licencia | Season 1 |
|---|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-baselines-happo (este) | HAPPO | Descentralizada, sin mensajes | 10 | hasta 250.675.200 | apache-2.0 | Puesto 2 de 9 |
| MAPPO baseline recurrente (misma familia de baselines) | MAPPO | Descentralizada | no disponible | no disponible | no disponible en la información proporcionada | no disponible |
| HARL (implementación de referencia de HAPPO) | HAPPO | Código de entrenamiento, no equipo preentrenado | no disponible | no disponible | no disponible en la información proporcionada | no aplica |
| MARL-BattleGrounds Season 0 (seis modelos publicados) | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada | no aplica |

Los oponentes de validación de este repositorio son 36 saves de los seis modelos de la Season 0, más tres equipos scripted, lo que hace que la comparación directa contra ellos sea posible ejecutando `marl_bgs.evaluate` con la ruta del save correspondiente.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni tiene capacidades generativas o multilingües; sus salidas son acciones en el entorno `tdm-alpha-v2`.
- Estado de entrenamiento no publicado: no se incluyen optimizador, crítico, mixer ni el resto del learner, así que no se puede reanudar una ejecución original; solo iniciar una nueva desde un save.
- Los pesos no se cargan por nombre de repositorio, sino desde la ruta de una carpeta de save concreta; cargar por nombre no funciona.
- Descargar el repositorio completo puede fallar por los límites de peticiones de Hugging Face sobre miles de ficheros pequeños; hay que usar patrones de descarga.
- El entrenamiento por defecto se hace contra sí mismo y contra sus propios saves pasados, sin selección automática del mejor save; sin definir `validation_opponents` no hay comparación de saves.
- Los resultados de validación de `runs.csv` provienen de 480 partidas por ejecución; la varianza entre semillas es apreciable (Elo de 1.059 a 1.443), por lo que una única semilla no es representativa.
- La semilla 20261209 tiene un Elo de 1.059 frente a más de 1.300 en la mayoría, lo que indica sensibilidad a la semilla.
- La información disponible no incluye sesgos del sistema ni límites de longitud de contexto; no aplican como en un LLM, pero no hay datos publicados al respecto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- La model card no documenta latencia, throughput ni VRAM mínima para evaluación, algo a tener en cuenta antes de integrarlo en producción.
- Dependencia de versiones concretas: `marl-battlegrounds>=1.1.0` y CUDA 13 para GPU NVIDIA.

## Enlaces

- https://huggingface.co/MARL-BattleGrounds/tdm-baselines-happo
- https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- https://github.com/Ulixes-8/MARL-BattleGrounds
- https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- https://arxiv.org/abs/2610.14883
- https://arxiv.org/abs/2109.11251
- https://github.com/instadeepai/Mava
- https://github.com/marlbenchmark/on-policy
- https://github.com/PKU-MARL/HARL
