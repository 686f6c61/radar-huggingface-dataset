# Alisson990/poker

## Resumen

Poker AI es un agente de No-Limit Texas Hold'em entrenado desde cero mediante self-play con PPO (Proximal Policy Optimization) por el autor independiente Alisson990. Su particularidad arquitectonica es que una unica red Transformer atiende mesas de 2 a 23 jugadores sin cambios en los pesos: cada asiento se representa como un token, de modo que el numero de jugadores es simplemente una longitud de secuencia distinta. El modelo incorpora como entradas auxiliares la equidad Monte Carlo frente a una mano aleatoria y frente a todos los oponentes vivos, ademas de la categoria de la mano hecha.

El entrenamiento completo consistio en 261 iteraciones PPO que generaron 75,5 millones de manos de self-play (aproximadamente 600 millones de decisiones) en 4,1 horas sobre una NVIDIA B200 en Modal, con un coste declarado de unos 30 USD de GPU. El motor de juego (`poker_core.py`) esta vectorizado en PyTorch e implementa reglas completas de NLHE: blinds, antes, min-raise, all-in incompleto que no reabre la accion, side pots multiples y split pots. El repositorio (1,0 GB) incluye pesos, checkpoints horarios, estado completo de entrenamiento, metricas y una interfaz web local para jugar o asistir a partidas IA contra IA.

Es relevante como ejemplo reproducible de entrenamiento de agentes de decision secuencial con informacion imperfecta en una sola GPU, y como caso practico de red con enmascaramiento por asiento que generaliza a cardinalidades variables. No obstante, el propio autor advierte que no hay garantia de que supere a jugadores humanos profesionales: el presupuesto computacional es tres ordenes de magnitud inferior al de sistemas como Libratus o Pluribus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (d=256, 4 capas) sobre tokens [estado global, 7 cartas, 1 token por asiento] |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de LLM; secuencia maxima de 1 + 7 + 23 = 31 tokens (hasta 23 asientos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, formato PyTorch nativo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el codigo y la documentacion estan en portugues) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`); checkpoints `model_itXXXXX.pt` y estado de entrenamiento `ckpt.pt` |

## Arquitectura y entrenamiento

La red actora es un Transformer de 4 capas y dimension 256 que procesa una secuencia compuesta por un token de estado global, siete tokens de cartas y un token por cada asiento de la mesa. Al tratar los asientos como tokens, la misma red sirve para cualquier numero de jugadores de 2 a 23, lo que evita reentrenar por formato de mesa. Ademas de las cartas y el estado, la red recibe la equidad Monte Carlo calculada contra una mano aleatoria y contra todos los oponentes vivos, junto con la categoria de la mano completada. El espacio de acciones es discreto: fold, check/call, min-raise, raises del 33%, 50%, 75%, 100%, 150% y 250% del bote, y all-in; en modo consejero acepta acciones de oponentes de cualquier tamano.

El entrenamiento sigue PPO con self-play y una liga de oponentes que mezcla versiones antiguas de la propia red con bots heuristicos (calling station, TAG, rock, maniac, aleatorio y equity-caller), con el objetivo de evitar estrategias explotativas solo contra si misma. Durante el entrenamiento se emplea un critico privilegiado que observa las cartas de todos los jugadores y el board completo para reducir la varianza, y que no se usa en inferencia. Las mesas simuladas se generan en paralelo en GPU con stacks de 3 a 300 BB, con heads-up como formato mas frecuente y presencia de mesas de 10 a 23 jugadores. La estrategia final se reparte aproximadamente en 40% fold, 40% check/call, 18% raises y 2% all-in.

## Capacidades

- Juego de No-Limit Texas Hold'em en mesas de 2 a 23 jugadores con una unica red y stacks heterogeneos por jugador.
- Soporte de antes opcionales, blinds, min-raise, all-in incompleto sin reapertura de accion, side pots multiples y split pots.
- Modo conselheiro: sugiere la accion optima en una mesa real a partir del historial de acciones, el board y las cartas propias.
- Interfaz web local (`server.py`, puerto 8765) para jugar contra la IA o ver IA contra IA con cartas abiertas y probabilidades por accion.
- API en Python (`PokerAI`, `Advisor`) para integrar el agente en scripts, evaluaciones o entornos de investigacion.
- Evaluacion automatica contra bots de referencia con metricas en bb/100 y error estandar.
- No dispone de generacion de texto, vision, audio, tool calling ni razonamiento multimodal: es un agente de decision especifico de dominio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo con informacion imperfecta: el repositorio incluye motor vectorizado, red, script de entrenamiento PPO y estado completo para reanudar, lo que permite reproducir y modificar el pipeline sin escribir el entorno desde cero.
- Benchmark de algoritmos de RL: la liga de bots heuristicos y las metricas en `metrics.jsonl` permiten comparar variantes de PPO, self-play o criticos privilegiados contra una linea base documentada.
- Asistente de estudio de poker: el modo conselheiro sugiere acciones con su probabilidad asociada, util para analizar spots concretos en sesiones de entrenamiento personal.
- Desarrollo de agentes para torneos simulados: la capacidad de operar con 2 a 23 jugadores y stacks de 3 a 300 BB permite montar simulaciones de estructura de torneo sin reentrenar.
- Docencia en teoria de juegos y equilibrio de Nash: el agente sirve para ilustrar estrategias mixtas, explotabilidad y el efecto de la liga de oponentes en la robustez.
- Prototipado de interfaces de decision asistida: la API `Advisor` y el servidor web son una base para construir herramientas de analisis post-partida o visualizaciones del "cerebro" del agente.
- Evaluacion de robustez frente a oponentes no estacionarios: la mezcla de bots con estilos opuestos (maniac, rock, calling station) permite medir la adaptacion del agente a cambios de politica.

## Benchmarks y rendimiento

Resultados declarados por el autor: bb/100 de la IA ocupando un asiento contra el resto de la mesa, stacks de 100 BB, con error estandar.

| Oponentes | Heads-up | 6 jugadores | 9 jugadores | 15 jugadores |
|---|---|---|---|---|
| TAG (tight-aggressive por equidad) | +188 ± 18 | +112 ± 18 | +126 ± 19 | +87 ± 15 |
| Rock (super tight) | +117 ± 13 | +45 ± 12 | +40 ± 12 | no disponible |
| Maniac (agresivo) | +476 ± 30 | +630 ± 81 | +859 ± 139 | +1100 ± 201 |
| Calling station | +1072 ± 32 | +4793 ± 149 | +5153 ± 243 | +6114 ± 345 |
| Aleatorio | +340 ± 27 | +772 ± 64 | +776 ± 100 | no disponible |
| Version antigua de si misma (iter. 20) | +187 ± 17 | +210 ± 28 | no disponible | no disponible |

Contexto aportado por el autor: al inicio del entrenamiento la IA perdia entre -900 y -1500 bb/100 frente al bot TAG. Un jugador profesional de cash game suele ganar entre +5 y +10 bb/100. No se han publicado resultados de benchmarks contra jugadores humanos ni frente a sistemas de referencia como Libratus o Pluribus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 1,0 GB e incluye pesos, checkpoints y estado de entrenamiento, por lo que los pesos de la politica son una fraccion de ese total y caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para el modelo y el motor vectorizado; una RTX 3060 o superior es suficiente para inferencia interactiva.
- Cabe en GPU consumer: si, con margen amplio; el entrenamiento original uso una NVIDIA B200 por velocidad, no por requisito de memoria.
- Opciones de despliegue: scripts propios en PyTorch (`play.py`, `server.py`), API Python (`PokerAI`, `Advisor`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma publicada; el entrenamiento proceso 75,5 millones de manos (unos 600 millones de decisiones) en 4,1 horas en una B200, lo que da una referencia de orden de magnitud para el motor vectorizado, no para inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Tipo | Jugadores | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poker AI (Alisson990) | Red Transformer + PPO self-play | 2 a 23 | 75,5 M manos, 4,1 h en B200, ~30 USD | MIT | Pesos y codigo en Hugging Face |
| Libratus | Sistema con busqueda en tiempo real y abstraccion | Heads-up | Cluster de calculo intensivo | No publica pesos | No disponible como modelo abierto |
| Pluribus | Self-play con busqueda limitada | 6-max | Calculo intensivo | No publica pesos | No disponible como modelo abierto |
| OpenSpiel (entornos de referencia) | Framework de entornos y algoritmos | Variable | No aplica (framework) | Apache 2.0 | Codigo abierto |

La comparacion con Libratus y Pluribus es solo cualitativa: ambos superan a profesionales humanos en sus formatos, mientras que este modelo no reclama esa cota. Frente a frameworks como OpenSpiel, la diferencia es que aqui se publican pesos entrenados y un motor NLHE completo, no solo el entorno.

## Limitaciones y advertencias

- No hay garantia de que supere a jugadores humanos profesionales; el autor lo declara explicitamente dado el bajo presupuesto de computo (~30 USD de GPU).
- Los resultados en bb/100 son contra bots heuristicos, no contra humanos ni contra agentes de referencia; el rendimiento en mesas reales es desconocido.
- Sesgos conocidos: la liga de oponentes condiciona la politica; frente a estilos no representados en la liga el comportamiento puede ser suboptimo o explotable.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si existe riesgo de acciones erroneas en spots fuera de distribucion (stacks extremos, formatos no vistos, reglas de casa particulares).
- Limitaciones de contexto: la red esta disenada para hasta 23 asientos y stacks de 3 a 300 BB; fuera de ese rango el comportamiento no esta validado.
- Idioma: la documentacion y los mensajes del codigo estan en portugues; no hay soporte multilingue declarado.
- Licencia MIT: permite uso comercial, pero el uso de bots en sitios de poker con dinero real suele violar sus terminos de servicio; el autor indica que el proposito es educacional y de investigacion.
- En produccion, conviene validar el motor de reglas (`poker_core.py`) contra casos limite propios antes de usarlo como referencia, y fijar la version de PyTorch por compatibilidad de los checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alisson990/poker
- Repositorio del autor en Hugging Face (archivos `model.pt`, `poker_core.py`, `model.py`, `train.py`, `play.py`, `server.py`, `metrics.jsonl`): https://huggingface.co/Alisson990/poker/tree/main
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos publicas fuera del propio repositorio de Hugging Face.
