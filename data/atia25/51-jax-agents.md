# Atia25/51-jax-agents

## Resumen

51 JAX agents es una coleccion de agentes de aprendizaje por refuerzo entrenados con PPO para jugar al 51 (Elli Bir), un juego de cartas turco de la familia del rummy. El desarrollo corre a cargo de Atia25 (atialtunbayrak) y el entrenamiento se realiza con el framework propio 51_JAX, escrito integramente en JAX. El modelo no es un modelo de lenguaje: es un conjunto de redes neuronales de politica y valor que reciben una observacion vectorizada del estado de la mesa (2489 floats con 3 jugadores, 2821 con 4) y emiten una distribucion de acciones sobre las acciones legales.

El repositorio contiene tres checkpoints: dos para mesas de 3 jugadores (niveles `extreme` y `hard`, 9,7 M de parametros cada uno) y uno para mesas de 4 jugadores (nivel `hard`, 15,1 M de parametros). Cada agente solo funciona en el tamano de mesa para el que fue entrenado, porque la dimensionalidad de la observacion depende del numero de jugadores.

Es relevante como referencia practica de RL aplicado a juegos de cartas con informacion imperfecta: emplea una politica que solo ve informacion publica y una red de valor que durante el entrenamiento accede a las cartas ocultas, con entrenamiento sobre partidas completas de 11 manos contra si mismo, snapshots anteriores y bots heurísticos. La licencia MIT y el formato de pesos abierto facilitan su reutilizacion como oponente o linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales separadas de politica y valor (MLP), entrenadas con PPO en JAX |
| Parametros totales | 9,7 M (3p extreme y 3p hard); 15,1 M (4p hard) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de 2489 floats a 3 jugadores y 2821 a 4) |
| Tipos de cuantizacion | no disponible (pesos en numpy arrays, sin versiones cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | pickle de Python (`.pkl`) con un dict de `step`, `params`, `opt_state` y `config` |

Detalle de las redes:

| Checkpoint | Mesa | Politica | Valor |
|---|---|---|---|
| `3p/extreme_latest.pkl` | 3 jugadores | 6 capas x 1024 | 4 capas x 768 |
| `3p/hard_latest.pkl` | 3 jugadores | 6 capas x 1024 | 4 capas x 768 |
| `4p/hard_latest.pkl` | 4 jugadores | 6 capas x 1280 | 4 capas x 960 |

## Arquitectura y entrenamiento

La arquitectura consiste en dos perceptrones multicapa independientes: una red de politica que produce logits sobre las acciones y una red de valor que estima el retorno. La politica recibe unicamente informacion publica del estado (incluida la mascara de acciones legales), mientras que la red de valor ve tambien las cartas ocultas durante el entrenamiento, lo que reduce la varianza del critico sin filtrar informacion privilegiada al comportamiento final. El algoritmo de optimizacion es PPO implementado en JAX, con entrenamiento sobre partidas completas de 11 manos.

El entrenamiento combina juego contra si mismo, contra snapshots de versiones anteriores del agente y contra bots heurísticos escritos a mano (greedy-normal, greedy-double, opportunistic-double, elden-normal y elden-double). Los dos agentes de 3 jugadores se entrenaron antes de dos cambios de reglas de noviembre de 2026 (el lay-off en el turno de salida pasa a ser final normal en lugar de elden, y el repartidor se queda el joker cuando el gösterge es un joker), aunque los resultados publicados se midieron ya con las reglas nuevas. El repositorio ocupa 0,1 GB e incluye los pesos pero no el estado del optimizador (`opt_state` es `None`).

## Capacidades

- Juego del 51 (Elli Bir) a 3 jugadores con los checkpoints `3p/extreme` y `3p/hard`.
- Juego del 51 a 4 jugadores con el checkpoint `4p/hard`.
- Seleccion de accion sobre la mascara de acciones legales, con muestreo estocastico o argmax segun se configure.
- Evaluacion de estados mediante la red de valor, util para analisis de posiciones.
- Uso como oponente en entrenamientos de otros agentes dentro del pipeline de 51_JAX.
- Integracion con la GUI web del proyecto (`python -m engine.web.app`) para partidas interactivas.
- No soporta tool calling, agentes multi-paso, vision, audio ni procesamiento de lenguaje natural: su dominio esta limitado al juego para el que fue entrenado.

## Casos de uso

- Evaluacion de agentes de RL en juegos de cartas con informacion imperfecta: sirve como linea base fuerte contra la que medir nuevos algoritmos o arquitecturas en el mismo entorno.
- Generacion de oponentes sinteticos: los checkpoints pueden incorporarse como rivales en partidas de entrenamiento de otros agentes, aportando diversidad de estilos (niveles `hard` y `extreme`).
- Investigacion sobre asimetria politica-valor: el diseno con politica de informacion publica y critico con acceso a cartas ocultas es un caso de estudio reproducible para analizar el impacto en la varianza del gradiente.
- Desarrollo de bots para aplicaciones de ocio: integracion en la GUI web del proyecto para partidas humanas contra la maquina en mesas de 3 o 4 jugadores.
- Docencia y divulgacion de PPO: el codigo y los pesos permiten reproducir el pipeline completo en JAX, incluido el bucle de evaluacion sobre partidas de 11 manos.
- Analisis de robustez frente a heuristicas: los resultados publicados contra cinco bots (greedy y elden, en variantes normal y double) permiten estudiar que estrategias explotan mejor al agente.
- Experimentos de auto-juego y curricula: reutilizar los pesos como punto de partida para fine-tuning con reglas modificadas o con nuevos tamanos de mesa.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre partidas completas de 11 manos con las reglas vigentes. Un jugador de fuerza equivalente ganaria el 33 % de las partidas a 3 jugadores y el 25 % a 4.

Mesa de 3 jugadores, liga mixta de seis agentes con emparejamiento aleatorio:

| Agente | Partidas ganadas en la liga | Partidas ganadas con dos bots heuristicos en mesa |
|---|---|---|
| `3p/extreme` | 68 % | 84 % |
| `3p/hard` | 58 % | 78 % |

Mesa de 4 jugadores, `4p/hard` contra tres copias de cada bot heuristico:

| greedy-normal | greedy-double | opportunistic-double | elden-normal | elden-double |
|---|---|---|---|---|
| 80 % | 48 % | 49 % | 95 % | 95 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es un modelo de lenguaje y no aplica esa bateria de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 9,7 M y 15,1 M de parametros en precision completa (float32), los pesos ocupan aproximadamente 39 MB y 60 MB respectivamente; la observacion de entrada es de unos pocos miles de floats.
- GPU recomendadas: cualquier GPU con soporte CUDA o ROCm compatible con JAX; una RTX 3060 o superior es mas que suficiente. Tambien es viable en CPU para inferencia puntual, aunque el `jax.jit` del entorno y de la red se beneficia de GPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o superiores, y en portatiles sin GPU dedicada usando el backend de CPU de JAX.
- Opciones de despliegue: JAX con `jax.jit` sobre el entorno `EllibirEnv` y las funciones `network.forward` y `network.sample`; la GUI web del repositorio (`python -m engine.web.app`) para partidas interactivas. No hay integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de MLPs pequenos con `jax.jit`, se espera latencia de milisegundos por accion en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de RL publicados para el 51 ni resultados comparables en el mismo entorno. Como referencia cualitativa, los bots heuristicos del propio proyecto (greedy y elden, en variantes normal y double) actuan como linea base interna, y el agente `4p/hard` los supera en las cinco confrontaciones publicadas, con porcentajes entre el 48 % y el 95 %.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `3p/extreme` (mismo proyecto) | 9,7 M | no aplica | 68 % en liga a 3p | MIT | Hugging Face |
| `3p/hard` (mismo proyecto) | 9,7 M | no aplica | 58 % en liga a 3p | MIT | Hugging Face |
| `4p/hard` (mismo proyecto) | 15,1 M | no aplica | 48-95 % frente a bots a 4p | MIT | Hugging Face |
| Otros agentes de RL para el 51 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada checkpoint esta ligado a un tamano de mesa concreto: un agente de 3 jugadores no puede jugar a 4 y viceversa, porque la observacion cambia de dimension (2489 frente a 2821 floats).
- Los agentes de 3 jugadores se entrenaron antes de los cambios de reglas de noviembre de 2026; los resultados publicados ya usan las reglas nuevas, pero el comportamiento puede no ser optimo bajo el reglamento actualizado.
- Los pesos son pickles de Python y pueden ejecutar codigo al cargarse; solo deben cargarse los ficheros de este repositorio y con numpy 2.
- No se incluye el estado del optimizador (`opt_state` es `None`), por lo que reanudar un entrenamiento exactamente donde se dejo no es posible sin reconstruirlo.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion, ya que no es un modelo generativo de texto.
- El rendimiento se ha medido contra bots heuristicos y contra otros agentes del proyecto, no contra jugadores humanos expertos; el porcentaje de victorias frente a personas es desconocido.
- La licencia MIT permite uso comercial y modificacion, pero el proyecto no ofrece garantias ni soporte; la calidad del codigo de carga y de la GUI depende del repositorio de GitHub.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de los resultados por parte de la comunidad.
- No se declaran idiomas soportados ni capacidades multilingues; el modelo no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atia25/51-jax-agents
- Repositorio de codigo 51_JAX: https://github.com/atialtunbayrak/51_JAX
- Documentacion de entrenamiento: https://github.com/atialtunbayrak/51_JAX/blob/main/docs/training.md
- Seccion de oponentes heuristicos: https://github.com/atialtunbayrak/51_JAX/blob/main/docs/training.md#opponents
- Instrucciones para ejecutar los agentes: https://github.com/atialtunbayrak/51_JAX#running-the-agents
