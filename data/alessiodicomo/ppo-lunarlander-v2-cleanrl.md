# alessiodicomo/ppo-LunarLander-v2-cleanrl

## Resumen

Este repositorio contiene un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) sobre el entorno LunarLander-v2 de Gymnasium. Lo desarrolla el usuario alessiodicomo como parte del curso de deep reinforcement learning de Hugging Face, empleando la implementacion de referencia de CleanRL. No se trata de un modelo de lenguaje ni de un transformer: es una politica neuronal que mapea observaciones de 8 dimensiones del estado del modulo de aterrizaje a una de 4 acciones discretas (no hacer nada, encender motor principal, encender motor izquierdo, encender motor derecho).

El interes del artefacto es fundamentalmente didactico y reproducible: la model card documenta de forma exhaustiva todos los hiperparametros del entrenamiento (500.000 timesteps, learning rate 0,00025, 4 entornos paralelos, GAE con lambda 0,95, clipping 0,2, batch de 512 con 4 minibatches, semilla fija 1 y modo determinista de PyTorch). Esto permite replicar el experimento o auditar la configuracion, algo poco habitual en repositorios de RL.

La relevancia practica es limitada: el resultado declarado por el autor es un retorno medio de -2,22 con una desviacion de 95,41, lo que indica una politica que no ha convergido a un comportamiento de aterrizaje estable y presenta una varianza enorme entre episodios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o son de tamano despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (politica y funcion de valor) entrenada con PPO; no se especifican las capas ocultas en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entorno de RL con observaciones de 8 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio ocupa 0,0 GB; la model card no especifica el formato de los artefactos) |

## Arquitectura y entrenamiento

El agente sigue la implementacion de PPO de CleanRL, una politica de gradiente de politica con clipping de la ratio de probabilidad (clip_coef 0,2), ventaja generalizada (GAE) con gamma 0,99 y lambda 0,95, normalizacion de ventajas, clipping de la perdida de valor y coeficientes de entropia 0,01 y de valor 0,5. El entrenamiento usa 4 entornos vectorizados en paralelo, 128 pasos por entorno por iteracion, 4 epochs de actualizacion y 4 minibatches de 128 muestras (batch total 512), con decaimiento lineal del learning rate desde 0,00025 y recorte de norma de gradiente a 0,5.

Se ejecutaron 500.000 timesteps totales con semilla 1 y torch_deterministic activado. La configuracion indica `cuda: False`, por lo que el entrenamiento se realizo en CPU. No se documenta la composicion del dataset (en RL no aplica: la experiencia se genera interactuando con el entorno), ni si hubo tecnicas adicionales como reward shaping o curriculum learning. No se especifica la arquitectura exacta de las redes (numero de capas ni unidades ocultas), dato que la model card omite.

## Capacidades

- Control discreto en el entorno LunarLander-v2: selecciona entre 4 acciones a partir de observaciones de 8 dimensiones (posicion, velocidad, angulo, velocidad angular, contacto con el suelo).
- Aprendizaje por refuerzo on-policy con PPO: reproducible mediante los hiperparametros documentados.
- Entrenamiento determinista y con semilla fija: facilita la replicacion del experimento.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.
- No es un agente generalista: su politica esta especializada exclusivamente en la dinamica de LunarLander-v2.

## Casos de uso

- Reproduccion de experimentos docentes: sirve como punto de partida para estudiantes del curso de deep RL de Hugging Face que quieran verificar la configuracion de CleanRL y comparar curvas de aprendizaje con su propia ejecucion.
- Estudio de sensibilidad a hiperparametros: al estar todos los valores documentados, se puede partir de esta configuracion y variar learning rate, numero de entornos o clip_coef para analizar el impacto en la varianza del retorno.
- Benchmark de infraestructura de entrenamiento: con 500.000 timesteps y ejecucion en CPU, es un caso de prueba ligero para validar pipelines de logging (TensorBoard, Weights & Biases) sin coste de GPU.
- Analisis de fallo de convergencia: el retorno medio negativo con desviacion alta lo convierte en un ejemplo util para estudiar por que una politica PPO no estabiliza el aterrizaje y que ajustes (mas timesteps, reward shaping, curriculum) podrian corregirlo.
- Material de comparacion entre implementaciones: permite contrastar la version CleanRL con otras implementaciones de PPO (Stable-Baselines3, RLlib) sobre el mismo entorno y presupuesto de interacciones.
- Docencia sobre evaluacion en RL: la discrepancia entre el resultado declarado y el umbral de exito de LunarLander-v2 (retorno medio en torno a 200) sirve para discutir la importancia de la evaluacion con multiples episodios y semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | -2,22 +/- 95,41 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la politica es una red pequena y el entrenamiento se ejecuto en CPU (`cuda: False`).
- GPU recomendadas: no necesarias; cualquier CPU moderna es suficiente para entrenar o inferir este agente.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU.
- Opciones de despliegue: ejecucion directa con PyTorch y Gymnasium; no aplican servidores de inferencia como vLLM, TGI u Ollama, ni llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; al tratarse de una red de pequeno tamano, la inferencia por paso es del orden de microsegundos a milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Retorno declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alessiodicomo/ppo-LunarLander-v2-cleanrl | LunarLander-v2 | PPO (CleanRL) | -2,22 +/- 95,41 | no disponible | Hugging Face, 0 descargas |
| Otros agentes PPO de LunarLander-v2 en Hugging Face | LunarLander-v2 | PPO | no disponible | variable | multiples repositorios del curso |
| Stable-Baselines3 PPO (referencia de la libreria) | LunarLander-v2 | PPO | no disponible en esta ficha | MIT (libreria) | pip, documentacion oficial |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la comparativa se limita a categorias y no a cifras contrastadas.

## Limitaciones y advertencias

- El retorno medio declarado (-2,22) esta muy por debajo del umbral habitual de exito en LunarLander-v2 (en torno a 200), por lo que la politica no resuelve la tarea de forma fiable.
- La desviacion de +/- 95,41 indica una varianza extrema entre episodios; el agente puede comportarse de forma muy distinta segun la semilla o el estado inicial.
- El resultado esta marcado como no verificado en el model-index; no hay evidencia externa de la evaluacion.
- El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el artefacto es incompleto.
- La licencia no esta declarada: no se puede asumir uso comercial sin consultar al autor.
- No se documenta la arquitectura de las redes (capas, unidades), lo que limita la replicacion exacta.
- Entrenado en CPU con 500.000 timesteps, un presupuesto bajo para converger en LunarLander-v2; es probable que necesite mas interacciones o ajuste de hiperparametros.
- No es un modelo de lenguaje: no debe evaluarse con criterios de MMLU, HumanEval o GSM8K, ni usarse para tareas de texto, codigo o vision.
- Alucinacion y sesgos: no aplican en el sentido habitual de los LLM, pero si existe riesgo de sobreajuste a la semilla 1 y de comportamiento no robusto ante variaciones del entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/ppo-LunarLander-v2-cleanrl
- CleanRL (implementacion de referencia): https://github.com/vwxyzjn/cleanrl
- Curso de deep reinforcement learning de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Paper de PPO: https://arxiv.org/abs/1707.06347
