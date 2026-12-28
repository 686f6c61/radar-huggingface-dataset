# Ishtiaqdev/Jet-Fighter-Pilot

## Resumen

Jet-Fighter-Pilot es una política de aprendizaje por refuerzo (PPO) entrenada por Ishtiaq Ahmed (usuario Ishtiaqdev) que controla un caza F-16 simulado en JSBSim y combate en un juego de dogfight contra seis oponentes programados con reglas. El modelo recibe 49 variables numéricas del estado del combate (posición, velocidad, ángulos, salud, tarea activa) y emite tres comandos continuos: alabeo (roll), cabeceo (pull) y acelerador (throttle).

No es un modelo de lenguaje: se trata de un agente de control entrenado con stable-baselines3 sobre una red MLP de dos capas de 256 neuronas y 29 millones de pasos de entrenamiento. Su relevancia radica en que demuestra un pipeline completo de RL con currículo (navegación a waypoints, seguimiento de objetivo y combate) sobre un simulador de vuelo open source, con métricas reproducibles y buena tasa de éxito en las tareas evaluadas.

El repositorio incluye dos políticas (`final.zip` y `tail_specialist.zip`), pero el sistema completo descrito en la model card (que alcanza 0.876 de puntuación) incorpora reglas externas y una capa de seguridad que no están publicadas, por lo que los archivos por sí solos rinden peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (red totalmente conectada) con dos capas de 256 neuronas, política PPO de stable-baselines3 |
| Parametros totales | No disponible (red pequeña; la model card no indica el recuento exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación vectorial de 49 variables por paso) |
| Tipos de cuantizacion | No aplica; pesos en formato nativo de stable-baselines3 (archivo `.zip` con ajustes serializados con pickle) |
| Idiomas soportados | No disponible (la model card declara `en`, pero no hay interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.zip` de stable-baselines3 (contiene ajustes de Python serializados con pickle) |

## Arquitectura y entrenamiento

La política es una red neuronal MLP con dos capas ocultas de 256 neuronas, entrenada mediante Proximal Policy Optimization (PPO) de la librería stable-baselines3 sobre un entorno Gymnasium construido alrededor del simulador de vuelo JSBSim a 120 Hz. La observación tiene 49 dimensiones escaladas a aproximadamente [-1, 1] y recortadas en ±5: 18 valores del propio caza, 17 del oponente, 7 del punto de persecución de la tarea de evasión, 4 de identificación de tarea y 3 de la última acción. La acción son tres valores continuos en [-1, 1] correspondientes a roll, pull y throttle.

No se utilizó ningún dataset: todo el aprendizaje proviene de la interacción con el simulador. El entrenamiento siguió un currículo en tres fases (navegación a waypoints, seguimiento de un objetivo y, finalmente, dogfights contra seis pilotos programados) durante 29 millones de pasos. La model card recoge una observación relevante: el autoaprendizaje adicional (self-play) empeoró el rendimiento, con la puntuación cayendo de 0.770 a 0.68, por lo que el autor publicó la red anterior. El entrenamiento se realizó en un único PC con una RTX 5070 Ti.

## Capacidades

- Generación de acciones de control continuo en un simulador de vuelo: roll, pull y throttle a partir de 49 variables del estado de la simulación.
- Combate aéreo 1 contra 1 contra seis oponentes programados con reglas, con una puntuación media de 0.876 [0.865, 0.886] sobre 1.800 combates en semillas de test nuevas.
- Seguimiento de objetivos que maniobran en zigzag: 91.7 % de victorias [88.0, 94.3] en 300 combates.
- Aterrizaje autónomo en aire en calma: 99.7 % de éxito [98.1, 99.9] en 300 aterrizajes (sistema completo).
- Evitación del suelo: 0.0 % de choques contra el terreno [0.0, 0.2] en 1.800 combates con el sistema completo.
- Política especialista (`tail_specialist.zip`) que toma el control cuando un oponente está detrás del caza.
- No dispone de tool calling, capacidad de agente con razonamiento multi-paso, ni capacidades multilingües; es un controlador de simulación, no un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo aplicado a control continuo: el modelo sirve como referencia reproducible de un pipeline PPO con currículo sobre un simulador físico de uso libre (JSBSim).
- Benchmark de algoritmos de RL en entornos de combate aéreo simulado: las métricas de puntuación y los intervalos de confianza permiten comparar nuevas políticas bajo el mismo entorno de evaluación.
- Estudio de violencia de escala y autoaprendizaje: la observación de que self-play degrada el rendimiento (de 0.770 a 0.68) es útil como caso documentado en experimentos de curriculum frente a autoentrenamiento.
- Prototipos de IA para videojuegos de simulación aérea: el agente puede integrarse en juegos o demos con lógica de combate 1v1, controlando un caza simulado a alta frecuencia (120 Hz).
- Docencia en RL con entornos físicos: el ejemplo `examples/dogfight_obs.json` y el código mínimo de inferencia permiten a estudiantes cargar la política, ejecutar predicciones y analizar las 49 entradas definidas.
- Evaluación de robustez frente a ruido de sensores: la model card reporta el impacto de ruido de 0.1 (puntuación 0.595, dos de seis oponentes batidos), útil como caso de estudio de degradación con entradas ruidosas.
- Simulación de tácticas y evasión: la tarea de seguimiento de objetivo y el especialista de cola (`tail_specialist.zip`) sirven como punto de partida para estudiar maniobras de evasión.

## Benchmarks y rendimiento

| Evaluación | Qué voló | Resultado |
|---|---|---|
| Seis oponentes programados, 1.800 combates | Sistema completo | Puntuación 0.876 [0.865, 0.886]; los seis batidos |
| Choques contra el suelo, 1.800 combates | Sistema completo | 0.0 % [0.0, 0.2] |
| Seguimiento de objetivo en zigzag, 300 combates | Sistema completo | 91.7 % de victorias [88.0, 94.3] |
| Aterrizaje autónomo en aire en calma, 300 aterrizajes | Sistema completo | 99.7 % [98.1, 99.9] |
| Seis oponentes programados | `final.zip` con capa de seguridad | Puntuación 0.770 |
| Autoaprendizaje añadido (self-play) | — | Empeoró de 0.770 a 0.68 |
| Dos copias del piloto enfrentadas, 200 combates | — | 199 sin ganador (empates) |
| Ruido de sensores 0.1 | Sistema completo | Puntuación 0.595 [0.586, 0.605], dos de seis oponentes batidos |

La puntuación cuenta victoria como 1, empate como 0.5 y derrota como 0. El sistema completo incluye `final.zip`, reglas simples, el especialista de cola y una capa de seguridad que mantiene el caza separado del suelo; esos componentes no están incluidos en el repositorio, por lo que los archivos publicados rinden por debajo de 0.876.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; se trata de una MLP de dos capas de 256 neuronas que puede ejecutarse en CPU. No se dispone de cifra exacta de memoria del modelo.
- GPU recomendada: no disponible; la model card solo indica que el entrenamiento se realizó en una PC con una RTX 5070 Ti.
- Cabe en GPU de consumo: sí, cualquier GPU (o CPU) puede ejecutar la inferencia del archivo `final.zip`, dado el pequeño tamaño de la red.
- Opciones de despliegue: carga directa con `stable-baselines3` (comando `PPO.load("final.zip", device="cpu")`); no hay formatos GGUF, TensorRT ni integraciones de servidores de inferencia (vLLM, TGI) para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de aprendizaje por refuerzo para combate aéreo simulado con las mismas especificaciones (observación de 49 variables, tres acciones continuas, PPO sobre JSBSim) que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es un juego, no una aeronave: la regla de "disparo" es la puntuación pública de los AlphaDogfight Trials y no modela ningún arma real; no debe usarse para aplicaciones reales.
- Desempeño inferior al anunciado si se usan solo los archivos publicados: las reglas, el especialista de cola y la capa de seguridad que elevan la puntuación a 0.876 no están incluidos en el repositorio.
- Empates en autoenfrentamiento: dos copias del piloto empataron en 199 de 200 combates, lo que limita su utilidad en escenarios de enfrentamiento simétrico.
- Sensibilidad al ruido: con ruido de sensores de 0.1 el sistema completo cae a 0.595 y solo bate a dos de los seis oponentes.
- Riesgo de seguridad al cargar los pesos: los archivos `.zip` de stable-baselines3 contienen ajustes de Python serializados con pickle; solo deben cargarse desde fuentes de confianza.
- Restricción de licencia: licencia MIT, permisiva para uso comercial con atribución y sin garantía.
- Limitaciones de idioma y contexto: al ser un controlador de simulación no tiene interfaz de lenguaje ni ventana de contexto; las variables "en" de la model card no implican capacidades lingüísticas.
- Sesgos conocidos y riesgo de alucinación: no aplican en el sentido habitual, pero la política puede degradarse fuera de la distribución de observaciones con la que fue entrenada (por ejemplo, escenarios con ruido o adversarios distintos).

## Enlaces

- Hugging Face: https://huggingface.co/Ishtiaqdev/Jet-Fighter-Pilot
- Caso de estudio y película de entrenamiento: https://ishtiaqahmed-portfolio.vercel.app/work/jet-fighter-ai
- Modelos del autor: https://huggingface.co/Ishtiaqdev/models
- Simulador JSBSim: https://github.com/JSBSim-Team/jsbsim
- Portafolio del autor: https://ishtiaqahmed-portfolio.vercel.app
- GitHub del autor: https://github.com/ishtiaq-ahmed-dev
- LinkedIn del autor: https://www.linkedin.com/in/ishtiaq-ahmed-90a70b35a
- X (Twitter) del autor: https://x.com/ishtiaqahmeddev
