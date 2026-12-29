# MARL-BattleGrounds/tdm-baselines-feedforward-mappo

## Resumen

`tdm-baselines-feedforward-mappo` es el repositorio de pesos de los diez equipos de referencia entrenados con Feedforward MAPPO (FF-MAPPO) para la modalidad Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente implementado en JAX en el que compiten dos equipos de cinco agentes con roles Mage, Warrior, Hunter, Rogue y Priest. Lo publica la organización MARL-BattleGrounds y corresponde a las diez ejecuciones de entrenamiento (semillas 20261201 a 20261210) de la temporada 1.

El repositorio contiene 528 checkpoints, desde el paso 0 hasta el paso 250.675.200, guardados aproximadamente cada 5 millones de pasos, además de `saves.csv`, `runs.csv` y `config.json`. El propósito es servir de línea base reproducible: cada checkpoint puede cargarse como oponente, como compañero de equipo, como inicialización de nuevos entrenamientos o para evaluarse en el entorno `tdm-alpha-v2`.

Es relevante porque fija la referencia de MAPPO clásico (sin comunicación entre compañeros y con ejecución descentralizada) frente a la que medir métodos con mensajes entre agentes u otras arquitecturas de política en el benchmark. El tamaño del repositorio es de 1,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas feedforward entrenadas con MAPPO (actor-crítico multiagente descentralizado), implementadas en JAX |
| Parametros totales | No disponible de forma explícita; el repositorio ocupa 1,4 GB e incluye pesos de diez ejecuciones (528 checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre observaciones del entorno de juego) |
| Tipos de cuantizacion | No disponible (no se publican versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas por checkpoint (`seed-<seed>/step-<step>/`) con pesos y descripción cargables mediante `marl_battlegrounds.training.load_system`; no se especifica el formato interno (probablemente arrays de JAX/Orbax) |
| Metodo | Feedforward MAPPO (`ff_mappo`) |
| Ejecucion | Descentralizada: cada agente decide por separado |
| Mensajes entre companeros | Ninguno |
| Semillas de entrenamiento | 20261201 a 20261210 (una ejecucion por semilla) |
| Saves | 528, de paso 0 a 250.675.200, aproximadamente cada 5 millones de pasos |
| Codigo de aprendizaje | Adaptado de Mava, con ValueNorm del codigo oficial de MAPPO |
| Libreria | `marl-battlegrounds` (>=1.1.0 con extra `training`) |

## Arquitectura y entrenamiento

Se trata de un método de aprendizaje por refuerzo multiagente con MAPPO (Multi-Agent PPO) sobre políticas feedforward. El algoritmo sigue el esquema actor-crítico: el código del learner está adaptado de Mava (InstaDeep) e incorpora ValueNorm, tomado del repositorio oficial de MAPPO (`marlbenchmark/on-policy`). El entorno es un Team Deathmatch 5v5 con cinco clases de agente (Mage, Warrior, Hunter, Rogue, Priest), ejecutado en JAX.

Cada una de las diez ejecuciones entrenó 250 millones de pasos del entorno (un paso equivale a un tick de juego). Según la model card, el entrenamiento es auto-juego contra sí mismo y contra sus propios guardados anteriores, sin selección de mejor checkpoint durante el entrenamiento salvo que se defina `validation_opponents` en `tuned_config`. Los ficheros de lanzamiento del artículo añaden la validación y los oponentes de las diez ejecuciones: 36 guardados de los seis modelos de la temporada 0, cargados por nombre, y los tres equipos scriptados anteriores. Tras entrenar, los dos mejores guardados de cada ejecución y el último jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de temporada 0; se eligió como guardado de temporada 1 el de mayor margen de puntos. La model card muestra los resultados del método con BOM/termómetro.

## Capacidades

- Jugar Team Deathmatch 5v5 en MARL-BattleGrounds con control descentralizado de los cinco roles.
- Actuar como oponente en evaluación y torneos, y como compañero de equipo en entrenamiento.
- Servir como inicialización de pesos para nuevos entrenamientos con `training.tuned_config("ff_mappo", seed=..., initial_actor=...)`.
- Reproducir la línea base de temporada 1 con las semillas 20261201 a 20261210.
- Evaluación directa con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- No emplea mensajes entre compañeros, por lo que no cubre escenarios que requieran coordinación explícita por comunicación.
- No es un modelo de lenguaje: no genera texto ni código ni soporta tool calling.

## Casos de uso

- Línea base de comparación: evaluar políticas con mensajes entre agentes u otras arquitecturas contra estos diez equipos FF-MAPPO en el entorno `tdm-alpha-v2`, para medir si la comunicación aporta ventaja frente a una política feedforward descentralizada sin mensajes.
- Oponente fijo en validación: usar los guardados de temporada 1 (por ejemplo `seed-20261210/step-240_156_672`) como rivales recurrentes en los mapas 42 a 46 para comparar ejecuciones de entrenamiento con la misma referencia.
- Inicialización de nuevos entrenamientos: partir de un guardado publicado (`initial_actor`) y reiniciar el crítico, el mezclador y el estado del optimizador, para acelerar experimentos de investigación con un punto de partida conocido.
- Investigación en auto-juego y currículum: cargar los 528 checkpoints (0 a 250.675.200 pasos) para analizar la evolución de políticas y construir currículos de oponentes a lo largo del entrenamiento.
- Reproducibilidad de resultados: repetir las diez ejecuciones con `training.tuned_config("ff_mappo", seed=1)` y los ficheros de lanzamiento de `scripts/paper_experiments/tdm_baselines` para comprobar la variabilidad entre semillas.
- Integración en torneos: cargar los equipos por ruta de carpeta como participantes en torneos del benchmark, con evaluación automatizada sobre los entornos publicados.
- Docencia y prototipado en MARL: disponer de un sistema 5v5 en JAX con guardados intermedios listos para estudiar dinámicas de coordinación, asignación de roles y equilibrio de clases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la temporada 1 en la información disponible: la model card indica que se publicarán el 1 de enero de 2027. Los únicos datos numéricos son los de validación por ejecución (480 partidas en los mapas 42 a 46 contra los seis modelos de temporada 0), expresados por partida:

| Semilla | Guardado temporada 1 (paso) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 3,09 | 17,1 | 14,5 |
| 20261202 | 250.675.200 | 3,98 | 17,7 | 14,3 |
| 20261203 | 240.156.672 | 3,17 | 17,0 | 14,4 |
| 20261204 | 229.621.760 | 3,71 | 16,9 | 14,1 |
| 20261205 | 229.621.760 | 2,89 | 16,8 | 14,2 |
| 20261206 | 250.675.200 | 3,49 | 16,5 | 13,1 |
| 20261207 | 113.819.648 | 3,30 | 16,2 | 13,4 |
| 20261208 | 240.156.672 | 3,79 | 16,7 | 13,2 |
| 20261209 | 240.156.672 | 3,58 | 17,1 | 13,7 |
| 20261210 | 240.156.672 | 4,16 | 16,5 | 13,3 |

No hay, por tanto, cifras publicadas de MMLU, HumanEval, GSM8K ni equivalentes, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio completo ocupa 1,4 GB, pero la memoria necesaria depende del checkpoint y del entorno, y no se documenta.
- GPU recomendadas: NVIDIA con CUDA 13 mediante el extra `marl-battlegrounds[training,cuda13]`; también funciona sin esa dependencia en CPU/otros aceleradores JAX, aunque no se dan cifras.
- Cabe en GPU de consumo: no se especifica; el requisito práctico es el del entrenamiento, donde la model card indica explícitamente "use a GPU" para una ejecución completa de 250 millones de pasos.
- Opciones de despliegue: biblioteca `marl-battlegrounds` (>=1.1.0) con extra `training`; CLI `python -m marl_battlegrounds.experiments.train` con Hydra (`training,hydra`); descarga con `huggingface_hub.snapshot_download`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de texto.
- Latencia y throughput: no disponible.
- Nota operativa: descargar un guardado cada vez con `allow_patterns`; el repositorio tiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Comparativa |
|---|---|---|---|---|---|
| MARL-BattleGrounds/tdm-baselines-feedforward-mappo | No disponible | No aplica | Apache 2.0 | Hugging Face, 1,4 GB, 528 checkpoints | Línea base FF-MAPPO, sin mensajes, descentralizada |
| Modelos de temporada 0 de MARL-BattleGrounds (seis) | No disponible | No aplica | No disponible | Repositorio del proyecto | Oponentes de validación y torneos; citados en la model card |
| Equipos scriptados anteriores (tres) | No disponible | No aplica | No disponible | Repositorio del proyecto | Oponentes clásicos del benchmark |
| Otros modelos del benchmark con comunicación entre compañeros | No disponible | No aplica | No disponible | No disponible | No hay datos publicados en la información disponible |

No se dispone de cifras comparativas de parámetros ni de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite entrada de texto, generación, tool calling ni capacidades multilingües, pese a la estructura general de la ficha.
- No incluye mensajes entre compañeros; cualquier tarea que requiera coordinación explícita por comunicación queda fuera del alcance de esta línea base.
- No se publica el estado de entrenamiento (crítico, mezclador, optimizador): no es posible reanudar una ejecución original, solo iniciar una nueva desde un checkpoint.
- Los guardados se cargan por ruta de carpeta, no por nombre; no usar el nombre del repositorio como identificador directo.
- La model card advierte de que el repositorio contiene miles de ficheros pequeños y de los límites de peticiones de Hugging Face; conviene descargar un guardado por vez.
- Los resultados de temporada 1 no estarán publicados hasta el 1 de enero de 2027; las cifras disponibles son de validación y pueden no reflejar el rendimiento en torneo.
- El repositorio muestra 0 descargas y 0 likes y se creó el 22 de diciembre de 2026: es un artefacto muy reciente y poco contrastado.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero el código adaptado de Mava debe revisarse en `method_sources.md` para cumplir sus licencias y atribuciones.
- No inventar datos: campos como parámetros totales, cuantización, idiomas o rendimiento detallado no están documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-feedforward-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Docs de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts del artículo (tdm_baselines): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- MAPPO original: https://github.com/marlbenchmark/on-policy
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Publicación arXiv: 2610.14883
