# miangher/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

`miangher/dqn-SpaceInvadersNoFrameskip-v4` es un agente de aprendizaje por refuerzo profundo (Deep Q-Network, DQN) entrenado para jugar al videojuego Atari 2600 *Space Invaders* en su variante `SpaceInvadersNoFrameskip-v4` del entorno Gymnasium/ALE. Lo desarrolla Miguel Angel Hernandez Martinez (usuario `miangher`) como practica de la unidad 3 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluacion automatizados localmente usando asistencia de OpenAI Codex.

El modelo no es un modelo de lenguaje ni una red neuronal de proposito general: es una politica entrenada desde cero con Stable-Baselines3 2.4.1 sobre una `CnnPolicy`, que procesa observaciones visuales del juego (fotogramas apilados) y produce acciones discretas del entorno Atari. Tras 600.000 pasos de entrenamiento, el agente alcanza una recompensa media de 372,3333 puntos en 30 episodios de evaluacion, por encima del umbral de 200 puntos fijado como criterio de aprobado de la practica.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL (entorno, vectorizacion, entrenamiento, evaluacion determinista y publicacion en Hugging Face) y como punto de partida para comparar algoritmos DQN frente a variantes como PPO o A2C en el mismo simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep Q-Network (DQN) con politica convolucional (`CnnPolicy`) de Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones de 4 fotogramas apilados) |
| Tipos de cuantizacion | no disponible (pesos de red neuronal de RL, no cuantizacion de LLM) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de Stable-Baselines3 (repositorio de 0,0 GB; no se especifica el formato exacto en la informacion disponible) |

## Arquitectura y entrenamiento

El agente es un DQN clasico implementado con Stable-Baselines3 2.4.1 sobre Gymnasium 0.29.1 y ALE 0.10.2. La politica es una `CnnPolicy`, es decir, una red convolucional que toma como entrada las observaciones visuales del entorno y estima los valores Q para las acciones disponibles. El preprocesado del entorno se realiza con `make_atari_env` sin recorte de recompensa ni terminacion al perder una vida, seguido de `VecFrameStack` con 4 fotogramas, `VecTransposeImage` y evaluacion con inferencia determinista. La metrica reportada es el retorno completo del episodio.

El entrenamiento se hizo desde cero durante 600.000 pasos. No se detalla en la informacion disponible el numero de tokens (no aplica), la composicion del dataset (no aplica, es un entorno de simulacion) ni si se aplicaron tecnicas adicionales como doble DQN, dueling o prioritized experience replay; Stable-Baselines3 las soporta, pero la model card no especifica cuales se activaron. Tampoco se detalla la arquitectura exacta de las capas convolucionales ni el numero de parametros. La evaluacion se realizo sobre 30 episodios, con una recompensa media de 372,3333 y una desviacion estandar poblacional de 108,2569, lo que da un margen inferior de 264,0764 puntos sobre el umbral de 200. El archivo `eval.json` del repositorio contiene los retornos individuales y la suma SHA-256 de los pesos.

## Capacidades

- Control de politica en el entorno Atari `SpaceInvadersNoFrameskip-v4`: selecciona acciones discretas a partir de observaciones visuales.
- Procesamiento de observaciones visuales mediante politica convolucional sobre 4 fotogramas apilados.
- Inferencia determinista para evaluacion reproducible.
- Entrenamiento y evaluacion reproducibles con Stable-Baselines3 2.4.1, Gymnasium 0.29.1 y ALE 0.10.2.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo de razonamiento extendido, vision general fuera del entorno Atari, audio ni otras modalidades.

## Casos de uso

- Practica educativa de RL: el modelo sirve como solucion de referencia para la unidad 3 del curso de deep RL de Hugging Face, permitiendo a estudiantes comparar su propio DQN con un agente ya entrenado y evaluado con la misma configuracion.
- Reproduccion de experimentos: el repositorio incluye `eval.json` con retornos individuales y hash de pesos, lo que permite verificar la reproducibilidad de la evaluacion y auditar el resultado reportado.
- Comparativa de algoritmos: puede usarse como linea base DQN frente a PPO, A2C o variantes con doble DQN en el mismo entorno `SpaceInvadersNoFrameskip-v4`, manteniendo el mismo preprocesado (4 fotogramas, sin recorte de recompensa).
- Demostracion de pipelines de RL end-to-end: ilustra el flujo completo desde `make_atari_env` hasta la publicacion en Hugging Face con `model-index` y metricas verificables, util como plantilla para otros entornos Atari.
- Evaluacion de tecnicas de preprocesado: al fijar `VecFrameStack` de 4 fotogramas, `VecTransposeImage` e inferencia determinista, permite medir el impacto de cambios en el preprocesado sobre la recompensa media.
- Docencia y talleres: el agente puede cargarse con Stable-Baselines3 para sesiones practicas donde se explique el funcionamiento de DQN, la politica convolucional y la evaluacion por episodios en entornos visuales.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Entorno | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | SpaceInvadersNoFrameskip-v4 | Mean reward | 372,3333 +/- 108,2569 |

La evaluacion se realizo sobre 30 episodios tras 600.000 pasos de entrenamiento. El margen inferior respecto al umbral de 200 puntos es de 264,0764 puntos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una `CnnPolicy` sobre observaciones de 4 fotogramas de Atari, el requisito es bajo y cabe en cualquier GPU consumer, aunque no se especifica una cifra concreta.
- GPU recomendadas: no se indica una GPU concreta; el entrenamiento de 600.000 pasos con DQN sobre Atari es viable en GPU consumer (por ejemplo, RTX 3060 o superior) y tambien en CPU, aunque mas lento.
- Cabe en GPU consumer: si, por el tipo de politica convolucional y el tamano del entorno; no se detalla el modelo exacto.
- Opciones de despliegue: carga mediante la libreria `stable-baselines3` 2.4.1 con Gymnasium 0.29.1 y ALE 0.10.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia conceptual, en el ecosistema de Stable-Baselines3 existen agentes DQN, PPO y A2C entrenados sobre entornos Atari, pero no se aportan datos concretos de ninguno de ellos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/dqn-SpaceInvadersNoFrameskip-v4 | no disponible | no aplica | 372,3333 +/- 108,2569 (mean reward, 30 episodios) | no disponible | Hugging Face (39 descargas, 0 likes) |
| Alternativas DQN/PPO/A2C en Atari | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al ser un agente de RL sobre un simulador, su comportamiento esta limitado al entorno de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es la sobreestimacion de valores Q propia de DQN, no analizada en la model card.
- Limitaciones de contexto o idioma: no aplica; el agente no procesa texto ni lenguaje natural.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para produccion: es un modelo educativo para este simulador concreto; no se incluyen los recursos del entorno; los resultados corresponden a una ejecucion concreta y pueden variar con otras semillas; la recompensa media tiene una desviacion estandar de 108,2569, lo que indica alta varianza entre episodios; el numero de descargas (39) y likes (0) sugiere un uso muy limitado y sin validacion comunitaria.
- El repositorio ocupa 0,0 GB segun la informacion disponible, lo que puede indicar que los pesos no estan incluidos o que el tamano es muy reducido; conviene verificar el contenido antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/dqn-SpaceInvadersNoFrameskip-v4
- Perfil del autor en Hugging Face: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
