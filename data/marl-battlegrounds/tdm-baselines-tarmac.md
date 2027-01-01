# MARL-BattleGrounds/tdm-baselines-tarmac

## Resumen

TarMAC (Team Deathmatch, Season 1) es un conjunto de políticas de aprendizaje por refuerzo multiagente entrenadas con el método TarMAC (multi-agent communication basado en atención) sobre el entorno MARL-BattleGrounds. Lo desarrolla el proyecto MARL-BattleGrounds y resuelve el problema de coordinación y comunicación entre equipos de cinco agentes heterogéneos (Mage, Warrior, Hunter, Rogue y Priest) en modos de combate por equipos (Team Deathmatch). El repositorio no contiene un modelo de lenguaje, sino pesos de redes neuronales en JAX para control de agentes en simulación.

El paquete publicado reúne una carpeta por cada guardado (save) liberado de 10 semillas, con 423 guardados desde el paso 0 hasta el paso 250.675.200, aproximadamente cada 5 millones de pasos. Cada semilla produce un guardado seleccionado para la temporada 1, con resultados de validación entre 4,33 y 9,07 de margen de puntos por partida y entre 1.342 y 1.665 de Elo. En la tabla de Season 1 ocupa el puesto 1 de 9.

Su relevancia actual reside en que proporciona baselines reproducibles y comparables para benchmarks de MARL en JAX, algo poco común en entornos de investigación de refuerzo multiagente. El modelo aprende en ejecución descentralizada y con mensajes entre compañeros de equipo de un tick de retraso, lo que permite estudiar el efecto de la comunicación y la atención bajo un protocolo común.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal con módulo de comunicación TarMAC (atención entre agentes) sobre un agente clave-valor, entrenada con MAPPO recurrente |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (los agentes procesan observaciones por tick del entorno; sin ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Guardados de MARL-BattleGrounds por paso (step), acompañados de descripción del guardado; no se especifica un formato estándar como safetensors o GGUF |
| Ejecución | Descentralizada, decisión por agente |
| Mensajes entre compañeros | Siguiente tick (cada agente recibe los mensajes enviados por sus compañeros en el tick anterior) |
| Algoritmo de entrenamiento | MAPPO recurrente con normalización de valor (ValueNorm) |
| Entorno | Team Deathmatch sobre MARL-BattleGrounds; equipos de cinco agentes de cinco clases: Mage, Warrior, Hunter, Rogue y Priest |
| Repositorio | 1,3 GB en miles de ficheros pequeños |

## Arquitectura y entrenamiento

El método TarMAC combina actores-críticos multiagente (MAPPO recurrente) con un módulo de comunicación que utiliza atención: cada agente incorpora mensajes de sus compañeros y calcula la atención sobre ellos. La ejecución es descentralizada y los mensajes se reciben con un tick de retraso. El aprendizaje está disponible en el código de Mava, adaptado para el crítico y la norma de valor de MAPPO, y el módulo de mensajes se implementó a partir del artículo de TarMAC y se verificó contra XuanCe.

El entrenamiento se realizó con 10 semillas, de la 20261201 a la 20261210, con una ejecución por semilla y 250 millones de pasos de juego (un paso equivale a una transición del entorno, es decir, un tick de una partida). Cada 5 millones de pasos se guarda un estado, sumando 423 guardados; las semillas 20261201 y 20261202 solo conservan su guardado de temporada 1. En el entrenamiento los equipos se enfrentan a sí mismos y a sus propios guardados anteriores; los lanzamientos de los experimentos añaden validación y componentes de entrenamiento homogéneos para las 10 semillas, con 36 guardados de los seis modelos de la temporada 0 y tres equipos programados.previos. No se publica el estado completo del entrenamiento (optimizador y otros estados), por lo que no se puede reanudar una ejecución original desde un guardado, aunque sí se puede iniciar una nueva ejecución con los pesos del actor.

## Capacidades

- Control de agentes en entornos de combate por equipos, con decisión ex-ante por agente y sin comunicación en tiempo real.
- Comunicación entre agentes mediante mensajes autoatencionales, observados con un retraso de un tick.
- Coordinación de equipos heterogéneos de cinco clases distintas (Mage, Warrior, Hunter, Rogue y Priest).
- Aprendizaje por refuerzo multiagente con MAPPO recurrente y normalización de valor (ValueNorm).
- Ejecución e inferencia en JAX, con evaluación reproducible en `marl_bgs.evaluate` y soporte para entrenamiento contra otros guardados.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión ni audio.

## Casos de uso

- Investigación comparativa de algoritmos de MARL: el repositorio ofrece 10 semillas con curvas de 250 millones de pasos y guardados intermedios, lo que permite reproducir baselines y comparar TarMAC con otros métodos en el mismo entorno y protocolo.
- Estudio de comunicación multiagente: la ejecución descentralizada con mensajes retrasados un tick permite analizar cómo de importante es el canal de comunicación y cómo afecta la atención a la coordinación.
- Evaluación de generalización frente a otros guardados: los guardados pueden cargarse como oponente o compañero en torneos y partidas de evaluación (`marl_bgs.evaluate`), útil para medir robustez ante equipos vistos y no vistos.
- Desarrollo de nuevos métodos de MARL en JAX: los scripts de lanzamiento y el código del entrenador de TarMAC sirven de plantilla para implementar y validar variantes de MAPPO o de módulos de mensaje.
- Arranque de entrenamientos desde guardados existentes (`initial_actor`), para estudiar la transferencia de pesos y el ajuste fino de políticas de un subconjunto específico de semillas.
- Entrenamiento de equipos rivales: los guardados de la temporada 1 pueden usarse como componentes de entrenamiento (los lanzamientos de los experimentos usan 36 guardados de la temporada 0 y tres equipos programados), lo que permite curar curriculum de oponentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido de MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje. El autor sí publica resultados de evaluación del entorno. La tabla siguiente recoge los datos de validación y Elo de la temporada 1 por semilla (margen de puntos, muertes y muertes por partida, Elo de la temporada 1):

| Semilla | Guardado (paso) | Margen de puntos | Muertes | Muertes sufridas | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 5,89 | 17,3 | 11,6 | 1.493 |
| 20261202 | 145.391.616 | 8,19 | 18,5 | 11,1 | 1.529 |
| 20261203 | 250.675.200 | 8,15 | 18,1 | 10,8 | 1.665 |
| 20261204 | 250.675.200 | 5,42 | 17,2 | 11,8 | 1.347 |
| 20261205 | 240.156.672 | 7,29 | 18,0 | 11,2 | 1.520 |
| 20261206 | 155.926.528 | 4,33 | 17,2 | 12,6 | 1.342 |
| 20261207 | 250.675.200 | 7,43 | 18,3 | 12,0 | 1.539 |
| 20261208 | 229.621.760 | 6,55 | 17,7 | 11,6 | 1.610 |
| 20261209 | 155.926.528 | 7,78 | 18,1 | 11,6 | 1.525 |
| 20261210 | 240.156.672 | 9,07 | 18,1 | 10,3 | 1.650 |

Clasificación en temporada 1: puesto 1 de 9 en la tabla de temporada 1.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de 1,3 GB incluye 423 guardados, no un único modelo; el tamaño de un guardado individual no se declara.
- GPU: el entrenamiento completo (250 millones de pasos) requiere GPU. Para un único guardado, la inferencia en JAX puede ejecutarse en CPU o GPU; no se publican requisitos mínimos.
- GPU de consumo: no se indica si cabe en una RTX 4090 u otras GPU de consumo. La evaluación de una partida por tick en JAX es ligera, pero no hay cifras publicadas.
- Despliegue: la librería es `marl-battlegrounds[training]>=1.1.0` (con extra `cuda13` para GPU NVIDIA) y `marl-battlegrounds[training,hydra]` para lanzamientos por shell. La carga se realiza desde una carpeta local con `training.load_system` y `snapshot_download`, no por nombre.
- Latencia y throughput estimados: no disponibles. Se recomienda descargar un único guardado a la vez porque el repositorio contiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TarMAC (MARL-BattleGrounds) | Política MARL para Team Deathmatch | No disponible | No aplica | Puesto 1 de 9 en temporada 1; margen de puntos 4,33–9,07 | Apache 2.0 | Repositorio de Hugging Face con 10 semillas y 423 guardados |
| MAPPO recurrente (línea base de entrenamiento) | Política MARL sin comunicación | No disponible | No aplica | No disponible | Media licencia de Mava y de on-policy | Código en el repositorio MARL-BattleGrounds |
| Equipos programados de la temporada 0 | Políticas guionizadas | No disponible | No aplica | Usados como entrenamiento y validación | No disponible | Seis modelos de la temporada 0 |
| XuanCe (implementación de TarMAC) | Implementación de referencia de MARL | No disponible | No aplica | No disponible | No disponible | Repositorio público |

No se dispone de cifras comparativas publicadas de estos métodos en el entorno de la temporada 1 más allá del ranking de 9 equipos de la tabla de resultados.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo: no admite prompts de texto, chat, código, visión ni audio; solo actúa sobre observaciones del entorno MARL-BattleGrounds.
- La carga se hace desde una carpeta local, no por nombre de modelo, y se debe usar `snapshot_download` con `allow_patterns` para no bajar todo el repositorio (miles de ficheros pequeños).
- Límite de peticiones de Hugging Face: conviene descargar un único guardado a la vez.
- No se publica el estado de entrenamiento (optimizador y otros estados), por lo que no se puede reanudar la ejecución original; solo se puede iniciar un nuevo entrenamiento desde los pesos del actor.
- Las semillas 20261201 y 20261202 solo conservan el guardado de temporada 1, y no todos los guardados tienen el mismo paso final.
- Los resultados de validación (margen de puntos, muertes, Elo) corresponden al entorno y temporada evaluados; no se abalan conclusiones fuera de ese contexto.
- Riesgos de uso comercial: la licencia Apache 2.0 permite uso comercial, pero no se declaran advertencias específicas sobre datos de entrenamiento ni sobre los entornos.
- No se han publicado sesgos conocidos en la model card; el modelo se evalúa únicamente en simulaciones de combate por equipos.
- La reproducción del entrenamiento completo requiere GPU y 250 millones de pasos; ajustar el número de pasos sin comprender su efecto puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-tarmac
- Repositorio de código: https://github.com/Ulixes-8/MARL-BattleGrounds
- Resultados de temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Tabla de clasificación de temporada 1: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos (commits, licencias y cambios): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de lanzamiento de los experimentos: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Artículo de TarMAC: https://arxiv.org/abs/1810.11187
- Artículo relacionado (arXiv:2610.14883): https://arxiv.org/abs/2610.14883
- Mava: https://github.com/instadeepai/Mava
- MAPPO on-policy: https://github.com/marlbenchmark/on-policy
- XuanCe: https://github.com/agi-brain/xuance
- Paquete en PyPI: https://pypi.org/project/marl-battlegrounds/
