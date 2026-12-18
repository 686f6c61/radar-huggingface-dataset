# miangher/ppo-LunarLander-v2

## Resumen

`miangher/ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v2 de Gymnasium. Lo desarrolla Miguel Angel Hernandez Martinez (miangher) como practica de la unidad 1 del curso de aprendizaje por refuerzo de Hugging Face, con entrenamiento y evaluacion automatizados localmente con asistencia de OpenAI Codex. Los pesos se entrenaron desde cero.

No es un modelo de lenguaje ni una red neuronal generativa: es una politica PPO empaquetada en el formato `.zip` de Stable-Baselines3 que mapea observaciones de 8 dimensiones del simulador a acciones discretas (4 acciones posibles: no hacer nada, encender motor principal, encender motor lateral izquierdo o derecho). Su relevancia es educativa y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluacion con multiples episodios, registro de metricas y publicacion en Hugging Face Hub) y como punto de partida para experimentar con PPO en entornos de control continuo-discreto.

El modelo alcanza una recompensa media de 227.0960 +/- 23.2606 tras 660.000 pasos de entrenamiento, por encima del umbral de 200 que marca la practica del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica PPO (MLP, red de actores y criticos) de Stable-Baselines3 2.4.1 |
| Parametros totales | no disponible (los pesos se distribuyen en `model.zip`; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observaciones de 8 dimensiones) |
| Tipos de cuantizacion | no disponible (formato `.zip` de Stable-Baselines3) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`PPO.load("model.zip", device="cpu")`) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de politica con recorte (clipped surrogate objective) y optimizacion de la funcion de valor, implementado en Stable-Baselines3 2.4.1 sobre Gymnasium 0.29.1 con Box2D. La politica se entrena desde cero sobre LunarLander-v2, un entorno de control donde un modulo lunar debe aterrizar de forma segura entre dos banderas, con recompensas parciales por posicion, velocidad, orientacion y consumo de combustible, y penalizaciones por estrellarse.

El entrenamiento se automatizo localmente con asistencia de OpenAI Codex y alcanzo 660.000 pasos. No se han publicado en la informacion disponible detalles sobre hiperparametros (learning rate, tamano de red, numero de entornos paralelos, gamma, lambda, clip range) ni sobre la composicion del dataset, porque en RL no existe un dataset fijo: los datos de entrenamiento se generan por interaccion con el simulador. Tampoco se indica si se aplico normalizacion de recompensas o de observaciones.

## Capacidades

- Control de politica en LunarLander-v2: dado un vector de observacion de 8 dimensiones, devuelve una de las 4 acciones discretas del entorno.
- Inferencia determinista mediante `predict(obs, deterministic=True)` para reproducir la politica aprendida sin muestreo estocastico.
- Evaluacion reproducible: el repositorio incluye `eval.json` con los retornos individuales de 50 episodios y la suma SHA-256 de los pesos.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling, function calling, agentes multi-paso ni modo de razonamiento.
- Compatible con la API de Stable-Baselines3 y por tanto integrable en bucles de evaluacion de Gymnasium.

## Casos de uso

- Practica educativa de RL: reproducir el entrenamiento y la evaluacion de PPO en LunarLander-v2 siguiendo el curso de Hugging Face, usando el modelo como referencia de una politica que supera el umbral de 200 puntos.
- Linea base para comparar algoritmos: usar la recompensa media de 227.0960 +/- 23.2606 como referencia al evaluar DQN, A2C u otras variantes de PPO en el mismo entorno.
- Bucle de evaluacion automatizada: cargar `model.zip` con `PPO.load("model.zip", device="cpu")` y ejecutar 50 o mas episodios para medir media y desviacion estandar de retorno.
- Integracion en pipelines de CI de RL: el archivo `eval.json` con retornos individuales y la suma SHA-256 permite verificar reproducibilidad e integridad de pesos en cada ejecucion.
- Demostracion de despliegue en Hugging Face Hub: el repositorio sirve como ejemplo de publicacion de un agente de RL con `model-index`, tags y model card estructurada.
- Punto de partida para fine-tuning o curriculum: reutilizar los pesos entrenados durante 660.000 pasos como inicializacion en variantes del entorno o en tareas de aterrizaje con perturbaciones.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Reinforcement Learning | LunarLander-v2 | Mean reward | 227.0960 +/- 23.2606 | false |

Segun la model card, la evaluacion se realizo sobre 50 episodios tras 660.000 pasos de entrenamiento. La desviacion indicada es poblacional. El autor senala que el umbral de la practica es 200 y que, restando la desviacion a la media, se obtienen 203.8354 puntos. Los resultados corresponden a esa ejecucion concreta y pueden variar con otras semillas.

## Requisitos de hardware

- Inferencia en CPU: el propio autor indica `device="cpu"` en el ejemplo de carga; el modelo es una politica MLP pequena y no requiere GPU.
- VRAM estimada: no disponible; por el tamano del repo (0.0 GB) y la naturaleza del entorno, el consumo es despreciable y cabe en cualquier equipo.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Si se desea acelerar el entrenamiento, una GPU consumer (por ejemplo RTX 3060 o superior) acelera los pasos de PPO, aunque el cuello de botella suele ser el simulador Box2D.
- Cabe en GPU consumer: si, en cualquier GPU, aunque no es necesario.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`PPO.load`), evaluacion con Gymnasium 0.29.1 y Box2D. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del simulador y del numero de episodios evaluados.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| miangher/ppo-LunarLander-v2 | LunarLander-v2 | PPO (SB3 2.4.1) | 227.0960 +/- 23.2606 (50 episodios) | no disponible | Hugging Face Hub |
| Agentes PPO de referencia del curso Deep RL de Hugging Face | LunarLander-v2 | PPO (SB3) | no disponible en esta ficha | no disponible | Hugging Face Hub |
| Agentes DQN de referencia del curso Deep RL de Hugging Face | LunarLander-v2 | DQN (SB3) | no disponible en esta ficha | no disponible | Hugging Face Hub |

No se dispone de datos comparativos verificados de otros agentes en la informacion proporcionada; la comparativa se limita a senalar alternativas de la misma categoria (agentes de RL para LunarLander-v2) sin cifras de rendimiento contrastadas.

## Limitaciones y advertencias

- Modelo educativo para el simulador LunarLander-v2: no es un modelo de proposito general ni transferible sin reentrenamiento a otros entornos.
- Los resultados dependen de la semilla y de la ejecucion; el autor advierte explicitamente de que pueden variar.
- La metrica declarada en el `model-index` figura como `verified: false`, es decir, no ha sido verificada por un tercero.
- No se incluyen los recursos del entorno; es necesario instalar Gymnasium 0.29.1 con Box2D para ejecutar la inferencia.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de reutilizar los pesos en productos.
- No se han publicado hiperparametros ni detalles de la red, lo que dificulta la reproduccion exacta del entrenamiento.
- Sesgos conocidos y riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero la politica puede fallar en estados fuera de la distribucion de entrenamiento (por ejemplo, perturbaciones del entorno no vistas durante el entrenamiento).
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre observaciones numericas de 8 dimensiones y acciones discretas.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-LunarLander-v2
- Perfil del autor en Hugging Face: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de aprendizaje por refuerzo de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
- Repositorio de Stable-Baselines3: no disponible en la informacion proporcionada
- Documentacion de Gymnasium LunarLander-v2: no disponible en la informacion proporcionada
