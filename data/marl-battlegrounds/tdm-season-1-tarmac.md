# MARL-BattleGrounds/tdm-season-1-tarmac

## Resumen

`MARL-BattleGrounds/tdm-season-1-tarmac` es un repositorio de politicas entrenadas para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno multiagente en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en modo Team Deathmatch. El metodo es TarMAC (Targeted Multi-Agent Communication), una variante de MAPPO recurrente con un modulo de comunicacion por atencion entre companeros de equipo. El mantener el codigo se apoya en Mava y en el codigo oficial de MAPPO, con el modulo de mensajes reimplementado a partir del paper de TarMAC y verificado contra XuanCe.

El repositorio no contiene un modelo de lenguaje, sino diez ejecuciones de entrenamiento (semillas 20261201 a 20261210) con 423 checkpoints en total, desde el paso 0 hasta 250.675.200 transiciones de entorno, guardados aproximadamente cada 5 millones de pasos. Cada checkpoint es un equipo desplegable que decide de forma descentralizada para cada agente, con mensajes entre companeros entregados con un tick de retraso.

Es relevante porque publica de forma reproducible los pesos, la configuracion y las tablas de validacion de una linea base de comunicacion multiagente en un entorno de combate por equipos, lo que permite usar estos equipos como oponentes, como companeros o como inicializacion para nuevos entrenamientos. Los resultados de la temporada 1 se anuncian para el 1 de enero de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de aprendizaje por refuerzo multiagente (MAPPO recurrente con modulo de comunicacion TarMAC basado en atencion); no es un transformer de lenguaje |
| Parametros totales | No disponible (el repositorio ocupa 1,3 GB en cientos de ficheros pequenos; el numero de parametros por checkpoint no se indica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible; el estado es la observacion del entorno con memoria recurrente y un tick de retraso en los mensajes entre companeros |
| Tipos de cuantizacion | No disponible (pesos de JAX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de control para un entorno de simulacion, no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpeta de checkpoint JAX (`seed-<seed>/step-<step>/`) con pesos y descripcion, cargada via `marl_battlegrounds.training.load_system`; no se publica estado del optimizador |
| Libreria | `marl-battlegrounds` (instalacion con extras `training`, `cuda13` y `hydra`) |
| Tamano del repositorio | 1,3 GB, 423 checkpoints, 10 ejecuciones |

## Arquitectura y entrenamiento

El metodo es TarMAC aplicado sobre una linea base MAPPO recurrente. Cada agente actua de forma descentralizada y envia mensajes a sus companeros que se reciben en el tick siguiente (nunca en el mismo tick), lo que evita fugas de informacion entre agentes. El codigo del learner parte de Mava, incorpora ValueNorm del codigo oficial de MAPPO y anade el modulo de mensajes de TarMAC, con la atencion contrastada frente a la implementacion de XuanCe. El entorno y el entrenamiento estan escritos en JAX.

Cada una de las diez ejecuciones se entrena durante 250 millones de pasos de entorno, donde un paso equivale a un tick de juego de una partida. Se publican 423 checkpoints, uno aproximadamente cada 5 millones de pasos; las semillas 20261201 y 20261202 solo conservan su checkpoint de temporada 1. El entrenamiento auto-juego contra si mismo y contra checkpoints propios anteriores, con 36 checkpoints de los seis modelos de temporada 0 y tres equipos scripted como oponentes en los ficheros de lanzamiento. No se publica el estado del optimizador, el critico ni el mixer, por lo que no es posible continuar una ejecucion original: solo reiniciar desde los pesos del actor.

## Capacidades

- Control multiagente descentralizado en un entorno de combate 5 contra 5 con cinco clases de agente (Mage, Warrior, Hunter, Rogue y Priest).
- Comunicacion aprendida entre companeros de equipo mediante atencion dirigida (TarMAC), con entrega de mensajes diferida un tick.
- Memoria recurrente del estado a lo largo de la partida.
- Ejecucion independiente de cada agente dentro del equipo, sin coordinador central en inferencia.
- Uso como oponente, como companero o como inicializacion de nuevos entrenamientos (`initial_actor`).
- Evaluacion estandarizada con `marl_bgs.evaluate` sobre el entorno `tdm-alpha-v2` y numero configurable de episodios.
- No soporta generacion de texto, codigo, vision, audio ni tool calling: no es un modelo de lenguaje.

## Casos de uso

- Linea base de investigacion en comunicacion multiagente: comparar TarMAC frente a otros metodos del mismo benchmark usando `marl_bgs.evaluate` sobre `tdm-alpha-v2` con un numero fijo de episodios (por ejemplo, 20), lo que permite medir el efecto del modulo de atencion de forma aislada.
- Oponente de entrenamiento: cargar cualquiera de los 423 checkpoints como oponente en un entrenamiento propio, dado que la ruta de la carpeta funciona directamente como oponente en el pipeline de `marl_battlegrounds.training`.
- Inicializacion de nuevos experimentos: partir de un checkpoint de temporada 1 con `training.tuned_config("tarmac", seed=..., initial_actor=...)` para reducir el coste frente a los 250 millones de pasos de un entrenamiento completo.
- Estudio de robustez entre semillas: las diez ejecuciones presentan margenes de puntos entre 4,33 y 9,07 por partida, lo que permite analizar la varianza de convergencia con el mismo metodo e hiperparametros.
- Evaluacion en torneos: los checkpoints se pueden inscribir en torneos del benchmark, donde se mide el rendimiento frente a equipos de temporadas y metodos distintos.
- Analisis de politicas de combate: inspeccionar kills y muertes por partida (por ejemplo 18,5 y 11,1 en la semilla 20261202 frente a 17,2 y 12,6 en la 20261206) para caracterizar estilos agresivos o conservadores aprendidos.
- Reproduccion de resultados: relanzar una ejecucion con `marl_battlegrounds.experiments.train method=tarmac seed=1` para verificar las tablas publicadas.

## Benchmarks y rendimiento

Los datos de validacion publicados corresponden a juegos sobre los mapas 42 a 46 contra los seis modelos de temporada 0, con margen de puntos, kills y muertes por partida.

| Semilla | Checkpoint temporada 1 (paso) | Margen de puntos | Kills | Muertes |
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

Cada ejecucion evalua sus dos mejores checkpoints y el ultimo con 480 partidas adicionales en los mapas de validacion 42 a 46; el numero exacto de partidas por checkpoint figura en `runs.csv`. Los resultados de la temporada 1 se publican el 1 de enero de 2027 y no estan disponibles en la informacion proporcionada. No hay datos de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K), porque el modelo no es de ese tipo.

## Requisitos de hardware

- Inferencia: se recomienda GPU NVIDIA; la instalacion con soporte CUDA se hace con `pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`. No se indica VRAM minima o recomendada para cargar un checkpoint.
- Consumo de disco: el repositorio completo ocupa 1,3 GB repartidos en cientos de ficheros pequenos; conviene descargar un checkpoint cada vez y usar `allow_patterns` para evitar limites de peticiones de Hugging Face.
- GPU recomendadas: no disponible en la informacion proporcionada; el entrenamiento completo de 250 millones de pasos requiere GPU segun la model card, sin detallar modelo.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos de memoria que permitan confirmarlo.
- Opciones de despliegue: paquete `marl-battlegrounds` con carga mediante `training.load_system`, evaluacion con `marl_bgs.evaluate` y lanzamiento de entrenamientos con `python -m marl_battlegrounds.experiments.train`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Metodo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-season-1-tarmac | TarMAC (MAPPO recurrente con atencion) | No disponible | No aplica (entorno por ticks) | Margen 4,33-9,07; 17,2-18,5 kills por partida | Apache 2.0 | Publico en Hugging Face, 423 checkpoints |
| Modelos de temporada 0 de MARL-BattleGrounds (6 modelos) | No disponible | No disponible | No aplica | Usados como oponentes de validacion; resultados no incluidos en la informacion | No disponible | Enlazados desde la documentacion del benchmark |
| Equipos scripted (3 equipos anteriores) | Reglas | No aplica | No aplica | Usados como oponentes de entrenamiento; resultados no incluidos | No disponible | Enlazados desde los scripts del benchmark |
| Otros metodos del benchmark (no listados) | No disponible | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no procesa lenguaje natural ni soporta cuantizacion o despliegue con servidores de inferencia LLM.
- El rendimiento depende del entorno concreto (`tdm-alpha-v2`) y de los mapas de validacion (42 a 46); no hay garantias de generalizacion a otros entornos o configuraciones.
- Alta varianza entre semillas: el margen de puntos varia entre 4,33 y 9,07 con el mismo metodo e hiperparametros.
- Solo se publican los pesos del actor; no hay estado del optimizador, critico ni mixer, por lo que no se puede reanudar una ejecucion existente.
- El uso descentralizado con mensajes retrasados un tick limita la coordinacion frente a politicas centralizadas; es una decision de diseno que condiciona los resultados.
- El repositorio esta fragmentado en cientos de ficheros pequenos, lo que complica la descarga completa por los limites de peticiones de Hugging Face.
- Hay dos ejecuciones (semillas 20261201 y 20261202) con un unico checkpoint conservado.
- Los resultados de temporada 1 no estan disponibles hasta el 1 de enero de 2027.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan terminos especificos sobre los modelos de temporada 0 utilizados como oponentes.
- No se documentan sesgos ni riesgos de alucinacion en el sentido habitual, al no existir salida textual; el riesgo se limita al comportamiento de la politica en el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-tarmac
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Reglas del leaderboard y definiciones de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Paper de TarMAC: https://arxiv.org/abs/1810.11187
- Paper del benchmark (referencia `arxiv:2610.14883`): https://arxiv.org/abs/2610.14883
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de lanzamiento de experimentos: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- XuanCe: https://github.com/agi-brain/xuance
