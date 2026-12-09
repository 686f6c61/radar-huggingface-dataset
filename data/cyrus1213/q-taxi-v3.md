# cyrus1213/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno Taxi-v3 de Gymnasium (antiguo OpenAI Gym). Lo publica el usuario cyrus1213 en Hugging Face y sigue la plantilla de agentes generada por la librería `rl-zoo`, que serializa la tabla Q entrenada en un fichero `q-learning.pkl` junto con los metadatos del entorno. No es una red neuronal ni un modelo de lenguaje: es una política discreta que mapea estados del entorno a acciones.

El problema que resuelve es el clásico problema del taxi: un agente debe recoger a un pasajero en una de cuatro localizaciones y dejarlo en otra dentro de una cuadrícula de 5x5, gestionando recogida, bajada y movimiento. El espacio de estados es discreto (500 estados) y el de acciones es de 6 (mover en cuatro direcciones, recoger y dejar). Por su naturaleza tabular, el modelo es extremadamente ligero (el repositorio ocupa 0,0 GB) y no requiere GPU.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo mínimo reproducible de un agente Q-Learning entrenado con la plantilla estándar de Hugging Face para `reinforcement-learning`. El autor declara una recompensa media de 7,56 ± 2,71 sobre Taxi-v3, aunque el resultado no está verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q de estados-acciones discretos) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones; el repo ocupa 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno discreto de 500 estados) |
| Tipos de cuantizacion | no disponible (no procede; pesos serializados en pickle) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clásico, un algoritmo de diferencias temporales off-policy que aprende una función de valor-acción Q(s, a) mediante actualizaciones de la forma Q(s, a) ← Q(s, a) + α[r + γ max_a' Q(s', a') − Q(s, a)]. Al tratarse de un entorno con espacio de estados y acciones finito y pequeño (500 estados, 6 acciones), la tabla Q se representa de forma explícita y no emplea aproximación funcional, red neuronal ni atención.

El entrenamiento se realiza sobre el entorno Taxi-v3 de Gymnasium, que incluye la variante estocástica por defecto (`is_slippery=True`), en la que las acciones de movimiento pueden desviarse con cierta probabilidad. La model card no detalla hiperparámetros como la tasa de aprendizaje, el factor de descuento, la política de exploración (epsilon-greedy) ni el número de episodios, por lo que estos datos deben considerarse no disponibles. La recompensa media declarada de 7,56 ± 2,71 es coherente con un agente que resuelve el entorno de forma razonable pero no óptima (el máximo teórico por episodio es 20, con penalizaciones por pasos y recogidas/bajadas ilegales).

## Capacidades

- Resolución del entorno Taxi-v3: selecciona acciones discretas (movimiento en cuatro direcciones, recoger pasajero, dejar pasajero) a partir del estado discreto observado.
- Política greedy derivada de la tabla Q aprendida, con exploración configurable en el momento de la inferencia.
- Serialización completa del agente en un único fichero pickle cargable mediante `load_from_hub`.
- Integración con Gymnasium mediante el identificador de entorno almacenado en el modelo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de los modelos de lenguaje; su "razonamiento" es la consulta directa a la tabla Q.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo mínimo y reproducible para explicar Q-Learning tabular, diferencias temporales y exploración epsilon-greedy en un curso introductorio.
- Baseline de comparación: al ser un agente estándar sobre Taxi-v3, permite contrastar el rendimiento de algoritmos más complejos (DQN, PPO, A2C) sobre el mismo entorno.
- Pruebas de infraestructura de RL: útil para validar pipelines de entrenamiento, evaluación y serialización con `rl-zoo` antes de escalar a entornos más costosos.
- Demostraciones interactivas: se puede cargar en un cuaderno y renderizar episodios del taxi para ilustrar visualmente cómo aprende un agente.
- Verificación de entornos Gymnasium: sirve para comprobar que una instalación de Gymnasium y sus dependencias funcionan correctamente con un agente preentrenado.
- Punto de partida para experimentación: el fichero pickle puede inspeccionarse para estudiar la estructura de la tabla Q y modificarse para probar variantes del algoritmo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 ± 2,71 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el agente es una tabla Q en memoria y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU sin problema.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; el cuello de botella es el intérprete de Python, no el hardware.
- Opciones de despliegue: carga directa con `load_from_hub` de `huggingface_hub` y `gym.make` de Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; en la práctica, cada paso del entorno se resuelve en microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cyrus1213/q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | tabla Q (500x6) | no aplica | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v3 | Deep Q-Network | Taxi-v3 | red pequeña (MLP) | no aplica | variable | repositorios de RL |
| Agentes PPO sobre Taxi-v3 | Policy gradient | Taxi-v3 | red pequeña (MLP) | no aplica | variable | repositorios de RL |

La comparación con agentes neuronales sobre el mismo entorno es la más directa: un DQN o PPO con una MLP pequeña puede superar la recompensa media de un Q-Learning tabular en Taxi-v3, a costa de mayor complejidad y tiempo de entrenamiento. No se dispone de cifras concretas de esos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El agente está especializado exclusivamente en Taxi-v3; no generaliza a otros entornos ni tareas.
- La recompensa media declarada (7,56 ± 2,71) no está verificada y presenta una desviación típica alta, lo que indica variabilidad entre episodios.
- No se especifican hiperparámetros de entrenamiento ni número de episodios, lo que dificulta la reproducibilidad.
- La licencia no está indicada, por lo que el uso comercial queda en un limbo legal hasta que el autor la defina.
- El formato pickle puede introducir riesgos de seguridad al deserializar ficheros de origen no confiable; conviene cargarlo solo desde fuentes verificadas.
- No procesa lenguaje natural, imágenes ni audio; cualquier expectativa de modelo generativo es incorrecta.
- No hay información sobre sesgos, alucinación ni limitaciones idiomáticas porque el modelo no opera sobre esos dominios.

## Enlaces

- Hugging Face: https://huggingface.co/cyrus1213/q-Taxi-v3
- Entorno Taxi-v3 en Gymnasium: https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de `rl-zoo` (plantilla de agentes): https://github.com/huggingface/deep-rl-class
- Documentación de `load_from_hub`: https://huggingface.co/docs/huggingface_hub
