# MARL-BattleGrounds/tdm-season-1-tarmac

## Resumen

TarMAC (Team Deathmatch, Season 1) es un conjunto de equipos entrenados mediante aprendizaje por refuerzo multiagente (MARL) para el entorno MARL-BattleGrounds, un benchmark en JAX donde dos equipos de cinco agentes con clases especializadas (Mage, Warrior, Hunter, Rogue y Priest) compiten en partidas de Team Deathmatch. El repositorio, publicado por MARL-BattleGrounds, contiene las 10 semillas entrenadas con el método TarMAC, cada una con su guardado de la temporada 1 y sus pesos.

El modelo emplea comunicación explícita entre compañeros de equipo: cada agente emite mensajes que sus compañeros reciben en el tick siguiente, combinados con un mecanismo de atención sobre esos mensajes. El entrenamiento usa MAPPO recurrente con un módulo de mensajes inspirado en TarMAC, adaptado de Mava y validado frente a XuanCe. Los equipos obtienen resultados competitivos: la temporada 1 de esta variante alcanza el puesto 1 de 9 en la tabla de la temporada 1.

Es relevante para investigadores en MARL porque ofrece pesos entrenados reproducibles, un pipeline de evaluación y entrenamiento sobre JAX y una comparativa pública de métodos (TarMAC frente a otros baselines) en un entorno con comunicación descentralizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de actor-crítico recurrente (MAPPO) con módulo de mensajes y atención TarMAC; ejecución descentralizada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la memoria recurrente y de los mensajes por tick) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo actúa sobre el entorno MARL-BattleGrounds, no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | Carpetas de guardado `seed-<seed>/step-<step>/` con pesos y descripción; librería `marl-battlegrounds` (JAX) |
| Pipeline | reinforcement-learning |
| Tamaño del repositorio | 1.3 GB |
| Número de semillas | 10 (20261201 a 20261210) |
| Número de guardados | 423 (hasta el paso 250.675.200) |

## Arquitectura y entrenamiento

Se trata de un sistema de aprendizaje por refuerzo multiagente con políticas de actor-crítico recurrente (MAPPO) entrenadas en JAX. El módulo de mensajes sigue el diseño TarMAC: cada agente produce un mensaje que los compañeros reciben en el tick siguiente, y un mecanismo de atención pondera la información recibida. La ejecución es descentralizada: el modelo decide por cada agente de forma separada, sin un controlador central.

El entrenamiento se realizó en el entorno MARL-BattleGrounds, con dos equipos de cinco agentes especializados. Se usaron 10 semillas de entrenamiento (20261201 a 20261210), una ejecución por semilla, con aproximadamente 250 millones de pasos de entorno por ejecución y guardados cada ~5 millones de pasos (423 guardados en total). El entrenamiento se hace contra el propio equipo y guardados pasados, con oponentes de validación definidos en los ficheros de lanzamiento (36 guardados de los seis modelos de la temporada 0 y tres equipos scriptados anteriores). No se documenta el uso de RLHF/DPO; el ajuste se realiza mediante el objetivo de política de MAPPO.

## Capacidades

- Control de agentes en un entorno de combate por equipos (Team Deathmatch) con cinco clases de agente: Mage, Warrior, Hunter, Rogue y Priest.
- Comunicación entre compañeros de equipo mediante mensajes con atención, entregados con un tick de retraso.
- Toma de decisiones descentralizada por agente, con memoria recurrente de estado.
- Evaluación en el entorno `tdm-alpha-v2` con el métrico de episodios y con tablas de Elo de competición.
- Capacidad de usarse como oponente de entrenamiento, pareja o participante en torneos.
- Reentrenamiento desde un guardado concreto inicializando únicamente los pesos del actor.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-step fuera del entorno de juego.

## Casos de uso

- Investigación en MARL con comunicación: evaluar el efecto de mensajes y atención sobre el rendimiento de equipos comparando contra baselines sin mensajes en MARL-BattleGrounds.
- Reentrenamiento desde un guardado: usar uno de los guardados de temporada 1 como inicialización del actor y entrenar una política nueva con `training.tuned_config(..., initial_actor=...)` para estudiar la transferencia entre configuraciones.
- Evaluación reproducible de políticas: ejecutar `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)` para obtener métricas de margen de puntos, kills y muertes frente a un oponente fijo.
- Generación de oponentes de entrenamiento: usar los guardados como adversarios o compañeros en torneos y en entrenamientos de otros métodos, aprovechando el sistema de guardados por nombre y ruta.
- Estudio de robustez entre semillas: comparar las 10 semillas (Elo entre 1.342 y 1.665; margen de puntos entre 4,33 y 9,07) para analizar varianza entre ejecuciones y estabilidad del algoritmo.
- Replicación de experimentos: ejecutar `python -m marl_battlegrounds.experiments.train method=tarmac seed=1` para reproducir una ejecución completa de 250 millones de pasos con los ficheros de lanzamiento de los baselines del artículo.
- Comparación de métodos baselines: usar estos pesos como referencia frente a otros métodos MARL del benchmark en el mismo entorno y con los mismos oponentes de validación.

## Benchmarks y rendimiento

Los datos disponibles corresponden al rendimiento en la competición de temporada 1 y a métricas de validación por semilla; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) al tratarse de un modelo de control.

| Semilla | Guardado temporada 1 (paso) | Margen de puntos | Kills | Muertes | Elo |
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

Posición en la competición de temporada 1: puesto 1 de 9 en la tabla de temporada 1.

## Requisitos de hardware

- No se especifica VRAM exacta; el tamaño del repositorio es de 1,3 GB con 423 guardados (cada guardado pesa del orden de una fracción de megabyte a varios MB, según el listado).
- Para entrenar: se recomienda GPU NVIDIA; el README indica instalar `marl-battlegrounds[training,cuda13]>=1.1.0` y usar GPU para la ejecución completa de 250 millones de pasos.
- Para inferencia/evaluación: el entorno está implementado en JAX y puede ejecutarse en CPU o GPU; no se detallan requisitos mínimos de VRAM.
- Opciones de despliegue: carga directa con la librería `marl-battlegrounds` y `training.load_system(f"{folder}/{save}")`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicable a este tipo de modelo).
- No se proporcionan datos de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Método | Parámetros | Contexto | Rendimiento (temporada 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-season-1-tarmac | TarMAC con mensajes y atención, MAPPO recurrente, ejecución descentralizada | no disponible | no disponible | Puesto 1 de 9; Elo de 1.342 a 1.665 entre semillas | apache-2.0 | Hugging Face, 1.3 GB, 423 guardados, 10 semillas |
| Otros métodos de temporada 1 del benchmark MARL-BattleGrounds | No disponible | no disponible | no disponible | Tabla de la temporada 1 disponible en el dataset de resultados | no disponible | Hugging Face: `MARL-BattleGrounds/tdm-season-1-results` |
| Modelos de temporada 0 (seis modelos) | No disponible | no disponible | no disponible | Oponentes de validación y entrenamiento | no disponible | `docs/released_models.md` |

## Limitaciones y advertencias

- Modelo específico de dominio: solo actúa sobre el entorno MARL-BattleGrounds; no es un modelo de lenguaje ni tiene capacidades generalistas de generación de texto, visión o tool calling.
- Las métricas de rendimiento proceden de un único benchmark y de la competición de temporada 1; no hay evaluación independiente ni en otros entornos.
- Varianza entre semillas notable: el Elo varía entre 1.342 y 1.665 y el margen de puntos entre 4,33 y 9,07, por lo que la calidad depende de la semilla seleccionada.
- El estado de entrenamiento (crítico, mezclador, optimizador) no se publica, por lo que no es posible continuar una ejecución original; solo se puede inicializar una nueva desde los pesos del actor.
- Descarga: el repositorio contiene miles de ficheros pequeños y la descarga por `snapshot_download` debe hacerse guardado a guardado o filtrando patrones para evitar los límites de peticiones de Hugging Face.
- Carga condicionada a una carpeta local: los equipos no se pueden cargar por nombre desde este repositorio, sino mediante ruta de guardado.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas en la ficha.
- No se documentan sesgos ni riesgos de alucinación (no aplica a un modelo de control), pero tampoco existen garantías de generalización fuera del entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-tarmac
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Tabla de resultados de temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Ficheros de lanzamiento de los baselines: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Página del benchmark y reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Artículo TarMAC: https://arxiv.org/abs/1810.11187
- Artículo asociado al benchmark (arXiv:2610.14883): https://arxiv.org/abs/2610.14883
- Mava: https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- XuanCe: https://github.com/agi-brain/xuance
