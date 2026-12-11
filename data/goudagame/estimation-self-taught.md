# GoudaGame/estimation-self-taught

## Resumen

Self-taught es un agente de aprendizaje por refuerzo desarrollado por GoudaGame para el juego de cartas Estimation. Consiste en una red neuronal que toma todas las decisiones del juego, tanto las pujas como la seleccion de cartas, aprendiendo exclusivamente mediante autoaprendizaje (self-play) sin datos humanos ni supervisión. El modelo se distribuye como un fichero NumPy `.npz` con los pesos de la red, y su entrenamiento fue evolucionando por fases: primero partidas completas, despues partidas de cinco rondas (las que usa la clasificacion), y finalmente una mezcla de partidas de cinco, diez y longitud completa con informacion del numero de rondas restantes, de forma que una sola red juega a cualquier duracion.

La relevancia del modelo reside en su enfoque de entrenamiento por refuerzo puro aplicado a un juego de cartas con informacion imperfecta y componente de apuestas, un dominio menos explorado que los juegos de mesa perfectos o los videojuegos. Ademas, el fichero incluye una segunda red auxiliar, mas pequena, que estima la posicion final probable de cada asiento a partir de la puntuacion acumulada; los bots con look-ahead la usan para evaluar una ronda por su impacto en la partida global.

No se dispone de informacion sobre arquitectura concreta (numero de capas, dimensiones), numero de parametros, contexto ni idiomas, ya que la model card no los detalla y el repositorio tiene un tamano de 0.0 GB. El modelo esta pensado para integrarse en el motor de reglas del proyecto Estimation Arena, que actualmente es privado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal (detalles no disponibles); pesos en fichero NumPy `.npz` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | NumPy `.npz` |

## Arquitectura y entrenamiento

La model card describe una red neuronal unica que toma todas las decisiones del juego de Estimation, tanto las pujas como la eleccion de cartas. El entrenamiento se realizo mediante aprendizaje por refuerzo con self-play: el agente aprendio "desde cero" jugando contra si mismo, con recompensa basada en la posicion final en la mesa. El proceso fue por fases: primero partidas completas, despues partidas de cinco rondas (las de la clasificacion), y finalmente una mezcla de partidas de cinco, diez y longitud completa, con la red informada del numero de rondas restantes para que un unico modelo sirva para cualquier duracion.

El fichero incluye ademas una segunda red, mas pequena, entrenada con las mismas partidas, que estima donde es probable que termine cada asiento dada la puntuacion acumulada. Los bots con look-ahead emplean esta red para juzgar una ronda por su efecto sobre la partida completa. No se detallan en la informacion disponible el numero de capas, dimensiones, funcion de activacion, algoritmo de RL (por ejemplo PPO o Q-learning) ni el volumen de partidas de entrenamiento.

## Capacidades

- Toma de decisiones en el juego de cartas Estimation: pujas (bids) y seleccion de cartas.
- Juego a distintas duraciones de partida (cinco rondas, diez rondas y partidas completas) con una sola red, gracias a la informacion del numero de rondas restantes.
- Estimacion de la posicion final probable de cada asiento a partir de la puntuacion acumulada (red auxiliar).
- Evaluacion con look-ahead: los bots derivados usan la red auxiliar para valorar el impacto de una ronda en el resultado global.
- Variantes publicadas: Self-taught, Self-taught + look-ahead y Self-taught + guesses.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues; es un agente especifico de un juego.

## Casos de uso

- Benchmark de agentes de RL en juegos de cartas: sirve como referencia para comparar algoritmos de self-play en dominios con informacion imperfecta y apuestas, ya que la clasificacion de Estimation Arena publica su rendimiento.
- Investigacion en aprendizaje por refuerzo multi-fase: el diseno de entrenamiento (partidas completas, luego cinco rondas, luego mezcla) es un caso de estudio sobre curriculum learning y generalizacion a distintas duraciones.
- Desarrollo de bots con look-ahead: la red auxiliar de estimacion de posicion final permite construir agentes que razonan sobre el valor esperado de una ronda en la partida global, util para estudiar planificacion con modelos aprendidos.
- Evaluacion de modelos de estimacion de estado: la segunda red puede usarse como modulo independiente para predecir resultados finales a partir de puntuaciones parciales en experimentos de RL.
- Entorno de prueba para motores de reglas: el agente se integra con el motor de Estimation Arena, por lo que sirve para validar la implementacion de reglas y la interfaz de decision del motor.
- Comparacion de estrategias de puja: al separar decisiones de puja y de carta en una misma red, permite analizar como el modelo equilibra riesgo y recompensa en la fase de apuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card indica que el modelo esta clasificado en la Estimation Arena leaderboard, pero no incluye puntuaciones, tasas de victoria ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el fichero `.npz` ocupa 0.0 GB en el repositorio, lo que sugiere un modelo pequeno que probablemente cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no disponible; por el tamano del artefacto, no se requieren GPU de datacenter (A100, H100) para inferencia.
- Cabe en GPU consumer: muy probablemente si, dado el tamano del fichero, aunque no se confirma en la informacion.
- Opciones de despliegue: carga directa de los pesos NumPy en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles. Ademas, la ejecucion requiere el motor de reglas, que es privado, lo que limita el despliegue independiente.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros agentes de RL para Estimation ni datos comparativos con modelos de la misma categoria.

## Limitaciones y advertencias

- Dependencia de un motor de reglas privado: la model card indica que ejecutar el modelo requiere el rules engine, que no es publico, por lo que no puede desplegarse de forma autonoma con la informacion disponible.
- Sin datos de arquitectura ni de parametros: dificulta la reproducibilidad y la evaluacion tecnica del modelo.
- Dominio muy especifico: solo juega a Estimation; no es un modelo de lenguaje ni sirve para tareas generales.
- Riesgo de sobreajuste a la variante del juego y a la implementacion concreta del motor de reglas del autor.
- Sin informacion sobre sesgos, alucinacion o comportamiento fuera de distribucion; al ser un agente de juego, el riesgo relevante es de estrategia suboptima en situaciones no vistas durante el entrenamiento.
- Licencia MIT: permite uso comercial y modificacion, pero conviene verificar las condiciones del motor de reglas privado necesario para ejecutarlo.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GoudaGame/estimation-self-taught
- Clasificacion Estimation Arena: https://essamgouda97.github.io/estimation-arena/
- Codigo y ejecucion (repositorio estimation-arena): https://github.com/essamgouda97/estimation-arena
