# MARL-BattleGrounds/tdm-baselines-recurrent-ippo

## Resumen

`tdm-baselines-recurrent-ippo` es un conjunto de 10 equipos de agentes entrenados con Recurrent IPPO (Independent Proximal Policy Optimization) para el modo Team Deathmatch del entorno MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente implementado en JAX. Cada equipo está formado por cinco agentes especializados (Mage, Warrior, Hunter, Rogue y Priest) que se enfrentan a otro equipo de cinco agentes.

El repositorio funciona como baseline oficial de la Temporada 1 del benchmark: contiene 527 checkpoints por semilla (10 semillas, pasos 0 a 250.675.200, aproximadamente uno cada 5 millones de pasos) y tablas con los resultados de validación y Elo. Los modelos sirven como referencia para comparar métodos de MARL, como oponente o compañero de entrenamiento y como punto de partida para nuevas ejecuciones.

Su relevancia radica en que el benchmark prioriza velocidad de simulación en JAX y en que la ejecución es descentralizada: cada agente decide de forma independiente y sin mensajes entre compañeros, lo que lo convierte en una referencia limpia para evaluar métodos de MARL cooperativos y competitivos ejecutados de forma descentralizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer de lenguaje: política neuronal recurrente para agentes (RL multiagente) en JAX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los tags del repo no listan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Carpetas `seed-<seed>/step-<step>/` con pesos y descripción; tamaño total del repositorio: 1,6 GB |
| Metodo de entrenamiento | Recurrent IPPO (decentralizado, sin mensajes entre compañeros) |
| Seeds de entrenamiento | 10 (20261201 a 20261210) |
| Saves publicados | 527 (paso 0 a 250.675.200) |
| Biblioteca | `marl-battlegrounds` (librería de integración), JAX |
| Pipeline | `reinforcement-learning` |
| Entorno de evaluación | `tdm-alpha-v2` |

## Arquitectura y entrenamiento

El método es Recurrent IPPO: cada agente ejecuta su propia política recurrente y decide de forma descentralizada, sin intercambio de mensajes con sus compañeros de equipo. El código del learner está adaptado de Mava (InstaDeep), con ValueNorm tomado del código oficial de MAPPO; la documentación de fuentes del proyecto enumera los commits, licencias y cambios exactos de ese código.

Cada uno de los 10 equipos corresponde a una semilla de entrenamiento distinta y completa 250 millones de pasos de entorno (un paso son 250,675,200 transiciones de entorno, un tick de juego). Durante el entrenamiento el equipo se enfrenta a sí mismo y a sus propios checkpoints anteriores, de manera que no se selecciona automáticamente el mejor save: la comparación entre checkpoints se hace mediante `validation_opponents`. Los scripts de lanzamiento del artículo comparan todos los checkpoints contra 36 saves de los seis modelos de la Temporada 0 y contra tres equipos scripted anteriores; tras el entrenamiento, los dos mejores checkpoints de cada ejecución y el último juegan 480 partidas adicionales en los mapas de validación 42 a 46. El estado del optimizador y el resto del estado de entrenamiento no se publican, por lo que las ejecuciones originales no se pueden reanudar: solo se puede arrancar una ejecución nueva desde un checkpoint.

## Capacidades

- Políticas de control de agentes en partidas 5v5 por equipos, con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest).
- Ejecución descentralizada: cada agente decide por separado, sin mensajes entre compañeros.
- Entrenamiento y evaluación continuados: los checkpoints pueden cargarse como oponente, como compañero de equipo y como inicialización de un nuevo entrenamiento (`initial_actor`).
- Evaluación mediante la API del benchmark: `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Inferencia en JAX, con soporte declarado para GPU NVIDIA mediante el extra `cuda13`.
- No ofrece generación de texto, código, visión, audio, tool calling ni capacidades multilingües: está especializado en RL multiagente.

## Casos de uso

- Baseline de comparación metodológica: cargar los 10 equipos de la Temporada 1 como referencia fija para medir el Elo de un método nuevo frente a un baseline reproducible.
- Generación de oponentes de entrenamiento: usar checkpoints concretos (por ejemplo `seed-20261204/step-250_675_200`) como `validation_opponents` o como rivales en entrenamientos propios.
- Curriculum de dificultad: encadenar checkpoints de distintos pasos de una misma semilla para entrenar políticas más fuertes contra rivales progresivamente más difíciles.
- Punto de partida desde pesos entrenados: arrancar una ejecución nueva con `training.tuned_config("ippo", seed=1, initial_actor=...)` para ahorrar tiempo de aprendizaje temprano.
- Investigación en cooperación descentralizada: evaluar cómo un agregado de políticas IPPO sin comunicación entre compañeros se coordina y sobrevive hasta el rango 3-9 de 9 en la tabla de la Temporada 1.
- Benchmark de escalabilidad del simulador: medir latencias y throughput del entorno JAX reproduciendo una ejecución completa de 250 millones de pasos.
- Estudio de variabilidad entre semillas: comparar las 10 semillas (Elo de 1.006 a 1.348) para analizar la varianza del método.
- Participación en torneos del benchmark: inscribir un checkpoint concreto como equipo en torneos del proyecto.

## Benchmarks y rendimiento

Resultados de validación de la Temporada 1 por semilla (margen de puntos, kills y deaths por partida sobre mapas de validación 42 a 46; Elo de la Temporada 1):

| Semilla | Save Temporada 1 | Margen de puntos | Kills | Deaths | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,96 | 17,2 | 14,0 | 1.148 |
| 20261202 | 240.156.672 | 4,11 | 16,8 | 13,8 | 1.006 |
| 20261203 | 208.568.320 | 4,10 | 17,0 | 13,3 | 1.193 |
| 20261204 | 250.675.200 | 4,95 | 18,0 | 13,4 | 1.348 |
| 20261205 | 208.568.320 | 3,64 | 16,7 | 13,5 | 1.097 |
| 20261206 | 250.675.200 | 2,54 | 16,9 | 14,4 | 1.152 |
| 20261207 | 240.156.672 | 3,90 | 17,4 | 13,4 | 1.272 |
| 20261208 | 198.033.408 | 3,47 | 16,5 | 12,9 | 1.055 |
| 20261209 | 219.103.232 | 3,92 | 17,1 | 14,0 | 1.127 |
| 20261210 | 219.103.232 | 3,89 | 17,3 | 13,5 | 1.232 |

En el ranking de la Temporada 1, estos equipos ocupan las posiciones 3 a 9 de 9. No se han publicado en la información disponible resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, porque el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en JAX: el repositorio no indica VRAM concreta por checkpoint; el tamaño total de todos los saves es de 1,6 GB, por lo que un único checkpoint es de tamaño reducido y debería caber en GPU de consumo (se debe descargar una sola carpeta de save cada vez).
- GPU recomendadas: NVIDIA compatible con el extra `cuda13` de `marl-battlegrounds[training,cuda13]>=1.1.0`; el autor no especifica modelos concretos (A100, H100 o RTX 4090 no figuren en la información disponible).
- Entrenamiento completo: 250 millones de pasos, por lo que el autor indica explícitamente usar GPU.
- Despliegue: la única vía documentada es Python con `marl-battlegrounds` y `marl_battlegrounds.training.load_system`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a políticas de RL).
- Latencia y throughput: no disponibles en la información proporcionada; con el nombre de inferencia `tdm-alpha-v2` y la evaluación con `num_episodes=20` se puede caracterizar a través del entorno JAX.
- Almacenamiento y descarga: usar `snapshot_download` con `allow_patterns=["config.json", f"{save}/*"]`, porque el repositorio contiene miles de ficheros pequeños y Hugging Face limita el número de peticiones en cinco minutos.

## Comparativa con modelos similares

| Modelo | Metodo | Agentes | Comunicacion | Licencia | Disponibilidad | Resultado Temporada 1 |
|---|---|---|---|---|---|---|
| Recurrent IPPO (este repo) | IPPO recurrente | 5 por equipo | Sin mensajes | Apache-2.0 | 10 semillas, 527 saves | Puestos 3 a 9 de 9 (Elo 1.006-1.348) |
| Modelos de la Temporada 0 del mismo benchmark | Varios (no detallado aquí) | 5 por equipo | No disponible | No disponible | 6 modelos | Usados como rivales de validación; no disponible su puesto en la Temporada 1 |
| CABALLERO DE LA BANDA TDM (equipos scripted previos) | Scripted | 5 por equipo | No disponible | No disponible | 3 equipos | Usados como oponentes de entrenamiento y validación |
| Algoritmo de党员的 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos de Elo de los equipos de la Temporada 0 ni de otros métodos de MARL que compitan en el benchmark, salvo lo indicado: este baseline queda por detrás del resto de participantes de la Temporada 1 y ocupa las posiciones 3 a 9 de 9.

## Limitaciones y advertencias

- Rendimiento por debajo del resto de participantes: los equipos quedan en los puestos 3 a 9 de 9 en la Temporada 1, por lo que no son un baseline competitivo como política de juego.
- Sin comunicación entre compañeros: se ejecuta de forma descentralizada y sin mensajes, lo que limita la coordinación estratégica frente a métodos que sí permiten comunicación.
- Varianza notable entre semillas: el Elo oscila entre 1.006 y 1.348 según la semilla, de modo que elegir semilla cambia significativamente el resultado.
- Estado de entrenamiento no publicado: no se pueden reanudar las ejecuciones originales; solo se puede reentrenar desde los pesos de un checkpoint.
- Errores de muestreo en la validación: los resultados por semilla provienen de un número limitado de partidas (480 partidas adicionales en mapas 42 a 46), por lo que las diferencias de Elo pueden estar sujetas a ruido.
- Restricción de descarga: el repositorio tiene miles de ficheros pequeños y Hugging Face limita las peticiones; hay que descargar un solo save por vez.
- Sin documentación de idiomas, sesgos o alucinación: no aplican en el sentido habitual, pero no hay información sobre comportamiento fuera del entorno `tdm-alpha-v2`.
- Dependencias de versión: requiere `marl-battlegrounds>=1.1.0` con el extra `training`; versiones anteriores no cargan los saves.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del aviso de licencia; el código de aprendizaje está adaptado de Mava y MAPPO, cuyas licencias deben revisarse en el documento de fuentes del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-recurrent-ippo
- Repositorio GitHub del benchmark: https://github.com/Ulixes-8/MARL-BattleGrounds
- Documentación de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Documentación de fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos del artículo: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Dataset de resultados de la Temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Reglas de la clasificación (ejecución y mensajes entre compañeros): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- arXiv: 2610.14883 (tag del repositorio; no se ha podido verificar el enlace directo en la información disponible)
