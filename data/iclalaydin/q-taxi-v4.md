# iclalaydin/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning para el entorno Taxi-v4 de Gymnasium, publicado por el usuario iclalaydin en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una implementacion personalizada de Q-Learning tabular que resuelve la tarea de recoger y dejar pasajeros en un mapa de cuadricula.

El artefacto publicado es un fichero `q-learning.pkl` que contiene la tabla Q y los metadatos del entorno necesarios para reconstruir el agente. El modelo declara un rendimiento medio de recompensa de 7,56 +/- 2,71 en Taxi-v4, un resultado modesto que sugiere un entrenamiento parcial o una politica no completamente convergida (el optimo en Taxi-v4 se situa habitualmente por encima de 7-8 de recompensa media con politicas bien entrenadas, aunque la varianza es alta).

Su relevancia es limitada fuera del ambito educativo y de experimentacion con algoritmos de RL clasicos. Resulta util como ejemplo minimo reproducible de un agente Q-Learning empaquetado en el formato de Hugging Face, pero no tiene aplicaciones de produccion ni compite con modelos de lenguaje o de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (sin red neuronal) |
| Parametros totales | no disponible (tabla Q sobre estados y acciones discretas de Taxi-v4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de decision secuencial, no modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | fichero pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning tabular, un algoritmo de diferencias temporales off-policy que actualiza una tabla Q(estado, accion) mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El entorno Taxi-v4 tiene 500 estados discretos y 6 acciones (norte, sur, este, oeste, recoger pasajero, dejar pasajero), por lo que la tabla Q es de dimensiones reducidas.

La model card no documenta hiperparametros de entrenamiento (tasa de aprendizaje, gamma, epsilon de exploracion, numero de episodios, politica de decaimiento) ni la composicion del dataset, ya que no hay dataset: el agente se entrena mediante interaccion con el simulador. Tampoco se indica si se uso una politica epsilon-greedy con decaimiento u otra estrategia de exploracion. El unico dato de rendimiento declarado es la recompensa media de 7,56 +/- 2,71, marcada como no verificada.

## Capacidades

- Control de politica en el entorno Taxi-v4: selecciona acciones discretas para recoger y dejar pasajeros.
- Aprendizaje por refuerzo tabular: la tabla Q puede inspeccionarse y modificarse directamente.
- Reproducibilidad del entorno: el fichero incluye el identificador del entorno (`env_id`) para recrearlo con `gym.make`.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso fuera del bucle de decision del entorno.
- No tiene capacidades multilingues ni modo de pensamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como ejemplo minimo y reproducible de Q-Learning tabular para explicar la regla de actualizacion de Bellman y la exploracion epsilon-greedy en un entorno de juguete.
- Verificacion de pipelines de Hugging Face: permite probar la carga de modelos con `load_from_hub` y la integracion con Gymnasium en un caso de bajo coste computacional.
- Experimentacion con hiperparametros de Q-Learning: al ser una tabla Q pequena, se puede reentrenar rapidamente para comparar tasas de aprendizaje, factores de descuento y politicas de exploracion.
- Baseline en investigacion de RL: sirve como referencia de partida frente a metodos mas avanzados (DQN, PPO, A2C) en Taxi-v4 antes de escalar a entornos mas complejos.
- Analisis de politicas tabulares: la tabla Q resultante puede visualizarse para estudiar que acciones aprende el agente en cada estado y detectar estados mal cubiertos.
- Pruebas de integracion de entornos Gymnasium: util para validar que la version de Gymnasium y las dependencias del entorno Taxi-v4 funcionan correctamente en un entorno de desarrollo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v4 | mean_reward | 7,56 +/- 2,71 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el agente es una tabla Q en memoria RAM de unos pocos kilobytes.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU moderna y en cualquier GPU consumer, aunque no la necesita.
- Opciones de despliegue: ejecucion directa en Python con Gymnasium y el fichero `q-learning.pkl`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del bucle de simulacion de Gymnasium, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q-Taxi-v4 (iclalaydin) | Q-Learning tabular | Taxi-v4 | mean_reward 7,56 +/- 2,71 | no disponible | Hugging Face |
| Agente Q-Learning de referencia (stable-baselines3) | Q-Learning tabular | Taxi-v4 | no disponible en la informacion proporcionada | MIT (segun el proyecto) | Repositorio SB3 |
| Agente DQN (stable-baselines3) | Deep Q-Network | Taxi-v4 | no disponible en la informacion proporcionada | MIT (segun el proyecto) | Repositorio SB3 |

No se dispone de datos comparativos verificados de otros agentes en Taxi-v4 dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: la recompensa media de 7,56 +/- 2,71 indica una politica posiblemente no convergida y con alta varianza entre episodios.
- Metrica no verificada: el autor marca el resultado como no verificado; no hay evaluacion independiente.
- Sin licencia declarada: no se especifica licencia, lo que impide determinar las condiciones de uso comercial o redistribucion.
- Sin documentacion de entrenamiento: no se publican hiperparametros, numero de episodios ni curva de aprendizaje, lo que dificulta reproducir el resultado.
- Ambito muy restringido: solo funciona en Taxi-v4; no es transferible a otros entornos sin reentrenamiento.
- Riesgo de sobreajuste al entorno: al ser una tabla Q tabular, no generaliza a variaciones del entorno (por ejemplo, cambios en el mapa o en las reglas).
- Sin soporte multilingue ni de texto: no debe confundirse con un modelo de lenguaje pese a estar alojado en Hugging Face.
- Dependencia de la version de Gymnasium: la carga requiere que el entorno Taxi-v4 este disponible y que los atributos del entorno (como `is_slippery`) coincidan con los usados en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclalaydin/q-Taxi-v4
- Documentacion de Gymnasium Taxi-v4: https://gymnasium.farama.org/environments/toy_text/taxi/
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Repositorio de Stable-Baselines3 (referencia para agentes RL): https://github.com/DLR-RM/stable-baselines3
