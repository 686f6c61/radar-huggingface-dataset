# MARL-BattleGrounds/tdm-baselines-qmix

## Resumen

tdm-baselines-qmix es un conjunto de diez equipos entrenados con el algoritmo QMIX para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno de aprendizaje por refuerzo multiagente implementado en JAX donde dos equipos de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo publica el grupo MARL-BattleGrounds (Universidad de Edimburgo y colaboradores) como parte de una comparativa de ocho metodos, cada uno con diez semillas de entrenamiento y su propio repositorio.

El modelo no es un modelo de lenguaje, sino una politica multiagente de ejecucion descentralizada: cada agente decide por separado y no existe intercambio de mensajes entre companeros de equipo. Cada ejecucion se entreno durante 250.675.200 pasos de entorno (transiciones de un tick de partida), con semillas 20261201 a 20261210, y el repositorio contiene 524 checkpoints (el elegido por validacion, el ultimo y uno aproximadamente cada 5 millones de pasos).

Su relevancia radica en que sirve como linea base reproducible y verificable para metodos MARL cooperativos en un entorno de combate heterogeneo, con pesos publicados, ficheros de metadatos (`saves.csv`, `runs.csv`) y resultados de validacion detallados por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QMIX (value decomposition multiagente con red mezcladora monotona sobre politicas por agente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | checkpoints JAX por paso (`seed-<seed>/step-<step>/`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

QMIX es un metodo de aprendizaje por refuerzo multiagente con descomposicion de valores: cada agente dispone de una politica individual que produce un valor Q local, y una red mezcladora monotona combina esos valores en un Q conjunto para guiar el entrenamiento. En inferencia la ejecucion es descentralizada: cada agente actua con su propia politica sin comunicacion con el resto del equipo. El codigo del aprendiz se adapto de Mava (InstaDeep), con los commits, licencias y modificaciones documentados en el repositorio del benchmark.

Cada una de las diez ejecuciones se entreno durante 250.675.200 pasos de entorno (un paso equivale a una transicion: un tick de partida). Tras el entrenamiento, los dos mejores checkpoints de cada ejecucion y el ultimo jugaron 480 partidas adicionales en los mapas de validacion 42 a 46; el checkpoint elegido es el de mayor margen de puntos en esa validacion. El repositorio no incluye el optimizador ni el critico, solo los pesos de los equipos y una descripcion por checkpoint.

## Capacidades

- Control cooperativo de un equipo de cinco agentes heterogeneos (Mage, Warrior, Hunter, Rogue, Priest) en Team Deathmatch.
- Ejecucion descentralizada: cada agente decide de forma independiente a partir de su observacion local.
- Coordinacion implicita aprendida mediante descomposicion de valores (QMIX), sin mensajes entre companeros.
- Evaluacion integrada frente a equipos scripted del benchmark (por ejemplo, TDM-Alpha) y frente a los seis modelos de Season 0.
- Compatible con el pipeline `reinforcement-learning` de Hugging Face y con la libreria `marl-battlegrounds`.
- No soporta generacion de texto, codigo, vision, tool calling ni capacidades de agente en el sentido de LLM.

## Casos de uso

- Linea base de investigacion en MARL: comparar nuevos algoritmos cooperativos contra QMIX en el mismo entorno, mapas y presupuesto de pasos (250.675.200 por ejecucion), usando los diez seeds publicados para medir varianza.
- Evaluacion reproducible de politicas: cargar un checkpoint concreto (`seed-20261201/step-250_675_200`) y ejecutar `marl_bgs.evaluate(system, "tdm-alpha", num_episodes=20)` para obtener victorias y margen de puntos de forma estandarizada.
- Estudio de estabilidad entre semillas: los resultados de validacion varian entre 0,91 y 4,59 puntos de margen, lo que permite analizar sensibilidad al seed y seleccion de checkpoint.
- Analisis de coordinacion sin comunicacion: el ajuste "Teammate Messages: None" lo convierte en referencia para medir cuanto aporta la comunicacion explicita entre agentes.
- Entrenamiento de equipos rivales: servir como oponente fijo en curricula de entrenamiento de otros metodos del benchmark.
- Docencia y prototipado en JAX: ejemplo funcional de QMIX con codigo de aprendiz, checkpoints y metricas de validacion disponibles publicamente.
- Reproduccion de resultados del paper: los ficheros `runs.csv` y `saves.csv` permiten reconstruir las tablas de resultados del articulo arXiv:2610.14883.

## Benchmarks y rendimiento

Resultados de los checkpoints elegidos en 480 partidas de validacion (mapas 42 a 46), promediados por mapa y oponente, frente a los seis modelos de Season 0. Un kill vale 1 punto, o 2 si el enemigo cae en la Red Zone junto a su spawn:

| Seed | Paso elegido | Margen de puntos | Kills | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 250.675.200 | 3,75 | 17,0 | 14,9 |
| 20261202 | 250.675.200 | 1,79 | 16,6 | 15,8 |
| 20261203 | 113.811.456 | 2,46 | 15,3 | 13,7 |
| 20261204 | 219.095.040 | 0,91 | 16,5 | 16,3 |
| 20261205 | 250.675.200 | 1,94 | 14,6 | 14,5 |
| 20261206 | 250.675.200 | 2,05 | 16,5 | 15,2 |
| 20261207 | 250.675.200 | 4,59 | 17,8 | 14,2 |
| 20261208 | 219.095.040 | 1,71 | 16,7 | 16,1 |
| 20261209 | 208.576.512 | 1,61 | 15,3 | 15,0 |
| 20261210 | 250.675.200 | 2,85 | 16,9 | 15,1 |

No se han publicado en la informacion disponible resultados de benchmarks de LLM (MMLU, HumanEval, GSM8K); no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,6 GB, pero incluye 524 checkpoints; un checkpoint individual es mucho menor.
- GPU recomendadas: no se especifican. El benchmark es JAX-native y ofrece extra `cuda13` para GPU NVIDIA (`pip install "marl-battlegrounds[training,cuda13]"`).
- Cabe en GPU consumer: no disponible como dato explicito; al ser politicas de pequeno tamano para cinco agentes, es previsible que si, pero no se confirma en la informacion.
- Opciones de despliegue: libreria `marl-battlegrounds` (`training.load_system`), descarga selectiva con `huggingface_hub.snapshot_download` usando `allow_patterns`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponibles.
- Nota operativa: descargar un equipo cada vez, porque el repositorio contiene miles de ficheros pequenos y Hugging Face limita el numero de peticiones en cinco minutos.

## Comparativa con modelos similares

No se dispone de cifras de los otros siete metodos del benchmark en la informacion proporcionada. Comparativa cualitativa con alternativas del mismo benchmark:

| Modelo | Metodo | Ejecucion | Mensajes entre companeros | Seeds | Licencia |
|---|---|---|---|---|---|
| tdm-baselines-qmix | QMIX | Descentralizada | No | 10 | Apache-2.0 |
| Otros metodos de MARL-BGs (7 repositorios) | no disponible | no disponible | no disponible | 10 cada uno | no disponible |
| Season 0 models (6 modelos) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; cualquier uso fuera de MARL-BattleGrounds carece de sentido.
- Ejecucion descentralizada y sin mensajes: la coordinacion depende solo de la politica individual y de la mezcla aprendida durante el entrenamiento; no hay comunicacion explicita entre agentes.
- Varianza entre semillas notable: el margen de puntos en validacion va de 0,91 a 4,59, y el checkpoint elegido no siempre es el ultimo paso (tres de diez ejecuciones eligen pasos anteriores).
- Los pesos publicados no incluyen optimizador ni critico, por lo que no se puede reanudar el entrenamiento desde estos checkpoints.
- Rendimiento medido solo en los mapas de validacion 42 a 46 y frente a los oponentes indicados; no hay garantia de generalizacion a otros mapas u oponentes.
- Sesgos y riesgo de alucinacion: no aplican en el sentido habitual de LLM; el riesgo equivalente es el sobreajuste a los oponentes y mapas de validacion.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios; citar el paper arXiv:2610.14883.
- Descarga costosa en numero de ficheros: el repositorio tiene miles de ficheros pequenos y puede chocar con los limites de peticiones de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-baselines-qmix
- Repositorio del benchmark: https://github.com/arm-2-lab/MARL-BattleGrounds
- Paper: https://arxiv.org/abs/2610.14883
- Fuentes de metodos (commits y licencias): https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Modelos publicados (Season 0): https://github.com/arm-2-lab/MARL-BattleGrounds/blob/main/docs/released_models.md
- Leaderboard y reglas de ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (codigo de aprendiz adaptado): https://github.com/instadeepai/Mava
- Contacto: t.hawili@sms.ed.ac.uk
