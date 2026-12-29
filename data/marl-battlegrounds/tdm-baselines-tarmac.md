# MARL-BattleGrounds/tdm-baselines-tarmac

## Resumen

TarMAC (Team Deathmatch, Season 1) es un conjunto de diez equipos entrenados con el metodo TarMAC para el entorno competitivo de MARL-BattleGrounds, un banco de pruebas de aprendizaje por refuerzo multiagente escrito en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de tipo Team Deathmatch. El repositorio no contiene un modelo de lenguaje, sino los pesos y descripciones de 423 checkpoints repartidos en diez ejecuciones de entrenamiento independientes (semillas 20261201 a 20261210), cada una de las cuales ejecuta un aprendizaje por refuerzo con MAPPO recurrente extendido con el modulo de mensajes de TarMAC.

El modelo resuelve el problema de coordinacion descentralizada entre agentes: cada agente decide de forma individual a partir de sus observaciones y de los mensajes que sus companeros enviaron en el tick anterior, nunca en el mismo tick. TarMAC contribuye un mecanismo de atencion que permite a cada agente ponderar selectivamente los mensajes de sus companeros en lugar de agregarlos uniformemente, lo que mejora la comunicacion en equipos con acciones heterogeneas.

Es relevante ahora porque acompaña al articulo arXiv 2610.14883 y publica los resultados de la Temporada 1 el 1 de enero de 2027, sirviendo como punto de partida reproducible tanto para evaluar como para continuar el entrenamiento desde cualquiera de los checkpoints publicados. El entrenamiento completo abarca 250 millones de transiciones de entorno, con checkpoints aproximadamente cada 5 millones de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de actor-critico recurrente con modulo de mensajes TarMAC (atencion sobre mensajes de companeros) |
| Parametros totales | No disponible (el repositorio no declara el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; la politica es recurrente y usa memoria propia de la arquitectura RNN, no una ventana de contexto de texto |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario del paquete `marl-battlegrounds` (carpetas `seed-<seed>/step-<step>/`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue un esquema descentralizado de actor-critico multiagente: cada agente cuenta con su propia politica, y la comunicacion se articula mediante el modulo de mensajes de TarMAC, que aplica atencion sobre los mensajes emitidos por los companeros. Los mensajes se reciben con un retardo de un tick (cada agente escucha lo que sus companeros enviaron en el tick anterior, nunca en el actual). El algoritmo de aprendizaje es MAPPO recurrente, adaptado de Mava e incorporando ValueNorm procedente del codigo oficial de MAPPO. El codigo del modulo de mensajes de TarMAC se implemento a partir del articulo 1810.11187 y su atencion se verifico contra la implementacion de XuanCe.

No se detalla la composicion del dataset ni el numero de tokens, ya que no se trata de entrenamiento supervisado sobre texto sino de aprendizaje por refuerzo sobre el entorno MARL-BattleGrounds. El entrenamiento consistio en diez ejecuciones con semillas 20261201 a 20261210, cada una de hasta 250.675.200 pasos (una transicion de entorno por paso, equivalente a un tick de juego), con checkpoints publicados aproximadamente cada 5 millones de pasos. Se publican 423 checkpoints en total; en las semillas 20261201 y 20261202 solo se conserva el checkpoint de la Temporada 1. No se indica uso de RLHF ni DPO, ni se detalla innovacion especulativa adicional aparte del propio mecanismo de mensajes por atencion.

## Capacidades

- Coordinacion multiagente en equipos de cinco roles (Mage, Warrior, Hunter, Rogue y Priest) en el modo Team Deathmatch.
- Comunicacion inter-agente mediante mensajes ponderados por atencion con retardo de un tick.
- Juego descentralizado: cada agente decide por separado, sin acceso a las acciones en curso de los companeros.
- Entrenamiento y evaluacion mediante las utilidades del paquete `marl-battlegrounds` (carga de sistema, evaluacion con `marl_bgs.evaluate`, entrenamiento con `training.train`).
- Reutilizacion como oponente o companero de entrenamiento en torneos (cargando la ruta de la carpeta).
- No soporta tool calling, function calling ni generacion de texto natural, por tratarse de una politica de refuerzo, no de un modelo de lenguaje.
- No soporta vision, audio ni multilingue.

## Casos de uso

- Investigacion reproducible en MARL: usar los checkpoints como linea base para comparar metodos de comunicacion (por ejemplo frente a politicas sin mensajes) en el entorno Team Deathmatch, aprovechando las diez semillas publicadas para medir varianza.
- Continuar el entrenamiento desde un checkpoint: cargar `seed-<seed>/step-<step>` con `initial_actor` en `training.tuned_config("tarmac", seed=1, initial_actor=...)` para explorar curriculos, politicas o hiperparametros alternativos sin partir de cero.
- Evaluacion de agentes frente a una referencia fuerte: enfrentar un nuevo metodo contra estos equipos mediante `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)` para comparar margen de puntos, kills y muertes.
- Torneos y ligas: usar los checkpoints de la Temporada 1 como participantes fijos en torneos de MARL-BattleGrounds y para definir umbrales de dificultad en pruebas de generalizacion.
- Desarrollo de agentes cooperativos: entrenar una politica que actue como companera del equipo TarMAC en equipos mixtos, estudiando la robustez de la coordinacion entre politicas distintas.
- Estudio del efecto del retardo de comunicacion: repetir los experimentos con el modulo de mensajes desactivado o con otros retardos para cuantificar la contribucion del mecanismo de atencion de TarMAC.
- Docencia y demostraciones de RL multiagente: mostrar la carga, evaluacion y continuacion del entrenamiento en un entorno con API practica, sin necesidad de infraestructura de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en formato de tabla comparativa estandar (MMLU, HumanEval, etc.), por no ser aplicables a un modelo de refuerzo. Se muestran los resultados de validacion propios publicados en la card, con margen de puntos, kills y muertes por partida en los checkpoints de la Temporada 1:

| Semilla | Checkpoint Temporada 1 | Margen de puntos | Kills | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 5,89 | 17,3 | 11,6 |
| 20261202 | 145.391.616 | 8,19 | 18,5 | 11,1 |
| 20261203 | 250.675.200 | 8,15 | 18,1 | 10,8 |
| 20261204 | 250.675.200 | 5,42 | 17,2 | 11,8 |
| 20261205 | 240.156.672 | 7,29 | 18,0 | 11,2 |
| 20261206 | 155.926.528 | 4,33 | 17,2 | 12,6 |
| 20261207 | 250.675.200 | 7,43 | 18,3 | 12,0 |
| 20261208 | 229.621.760 | 6,55 | 17,7 | 11,6 |
| 20261209 | 155.926.528 | 7,78 | 18,1 | 11,6 |
| 20261210 | 240.156.672 | 9,07 | 18,1 | 10,3 |

Estos valores proceden de la validacion descrita en la card, en la que los dos mejores checkpoints y el ultimo de cada ejecucion jugaron 480 partidas adicionales en los mapas 42 a 46 frente a los seis modelos de la Temporada 0.

## Requisitos de hardware

- Para evaluacion: no se publican requisitos de VRAM; el paquete soporta ejecucion con `marl-battlegrounds[training]` y existe una extra `cuda13` para GPU NVIDIA, por lo que la inferencia puede correr en CPU o en GPU modestas. No se da cifra concreta de VRAM.
- GPU recomendadas: no disponible. La card no especifica modelos de GPU ni memoria minima para entrenamiento.
- Entrenamiento completo: la card indica explicitamente que se use una GPU, dado que una ejecucion implica 250 millones de pasos de entorno.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje. El despliegue se realiza via `pip install "marl-battlegrounds[training]>=1.1.0"` y carga con `training.load_system(ruta)`.
- Latencia y throughput: no disponible.
- Nota operativa: el repositorio pesa unos 1,3-1,4 GB repartidos en miles de ficheros pequenos; se recomienda descargar un unico checkpoint a la vez para evitar el limite de peticiones por ventana de Hugging Face.

## Comparativa con modelos similares

No disponible. La informacion facilitada no incluye standings de la Temporada 1 (pendientes de publicacion el 1 de enero de 2027) ni datos de otros metodos del mismo entorno, por lo que no es posible comparar rendimiento frente a alternativas como politicas sin mensajes u otros algoritmos del banco MARL-BattleGrounds.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo de texto: las etiquetas tipo MMLU, HumanEval o generacion multilingue no aplican.
- No se publica el estado de entrenamiento (critico, mixer, optimizador), por lo que no se puede reanudar una ejecucion original; solo es posible iniciar una ejecucion nueva desde un checkpoint.
- La carga se hace por ruta de carpeta, no por nombre de modelo, lo que exige descargar los ficheros antes de usarlos.
- Los resultados de la Temporada 1 se publican el 1 de enero de 2027; hasta esa fecha no hay comparativa oficial frente al resto de metodos.
- Al tratarse de un entrenamiento por refuerzo auto-jugado sin seleccion de mejor checkpoint integrada por defecto, la calidad puede variar notablemente entre semillas (margen de puntos entre 4,33 y 9,07).
- El repositorio fragmentado en miles de ficheros pequenos puede provocar errores por limites de peticiones durante la descarga masiva.
- Licencia Apache-2.0: permisiva para uso comercial con atribucion y sin garantia; no se indican restricciones adicionales en la card.
- No se dispone de informacion sobre sesgos, alucinacion ni comportamiento fuera de los mapas y modos evaluados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-tarmac
- Proyecto MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Sitio y reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodos y commits: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Scripts de experimentos TDM: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Articulo de TarMAC (arXiv 1810.11187): https://arxiv.org/abs/1810.11187
- Articulo de referencia del banco (arXiv 2610.14883): https://arxiv.org/abs/2610.14883
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- MAPPO oficial: https://github.com/marlbenchmark/on-policy
- XuanCe: https://github.com/agi-brain/xuance
