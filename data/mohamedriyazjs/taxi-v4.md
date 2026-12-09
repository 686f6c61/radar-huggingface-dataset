# MohamedRiyazJS/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular sobre el entorno Taxi-v4 de Gymnasium, publicado en Hugging Face por el usuario MohamedRiyazJS. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada en formato pickle que mapea pares estado-accion a valores de recompensa esperada, fruto de un entrenamiento sobre un MDP discreto de 500 estados y 6 acciones.

El entorno Taxi-v4 plantea un problema clasico de planificacion: un taxi debe recoger a un pasajero en una de cuatro ubicaciones y dejarlo en otra, con una rejilla de 5x5 y paredes que restringen el movimiento. El agente aprende una politica determinista tras multiples episodios de interaccion, sin necesidad de GPU ni de grandes volumenes de datos.

Su relevancia es fundamentalmente didactica y de referencia: sirve como ejemplo minimo reproducible de un pipeline de RL (entorno, agente, evaluacion y publicacion en el Hub) y como baseline para comparar algoritmos mas avanzados como DQN o PPO sobre el mismo entorno. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye informacion sobre licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion) |
| Parametros totales | no disponible (tabla de 500 estados x 6 acciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-Learning clasico, un algoritmo de diferencias temporales off-policy que actualiza la tabla Q mediante la regla de Bellman con una tasa de aprendizaje y un factor de descuento. El espacio de estados de Taxi-v4 es discreto y finito (500 estados), y el espacio de acciones consta de 6 acciones discretas (mover en cuatro direcciones, recoger y dejar pasajero), por lo que una representacion tabular es suficiente y no requiere aproximacion funcional.

No se dispone de informacion detallada sobre hiperparametros (tasa de aprendizaje, epsilon de exploracion, factor de descuento), numero de episodios de entrenamiento ni politica de decaimiento de exploracion. La model card unicamente indica el algoritmo y el entorno, y proporciona un ejemplo de carga mediante `load_from_hub`. El tag `custom-implementation` sugiere que el agente no se genero con la integracion estandar de Stable-Baselines3 en el Hub, sino con una implementacion propia.

## Capacidades

- Resolucion del entorno Taxi-v4: el agente aprende a recoger y dejar pasajeros en la rejilla de 5x5 con paredes.
- Politica determinista derivada de la tabla Q (accion de mayor valor por estado).
- Aprendizaje off-policy mediante Q-Learning tabular.
- Carga y ejecucion mediante `load_from_hub` y `gym.make`.
- No soporta tool calling ni function calling.
- No soporta agentes multi-step fuera del propio bucle del entorno.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el agente sirve como ejemplo minimo y reproducible para explicar Q-Learning tabular, con un entorno de 500 estados que cabe en una tabla y se visualiza facilmente.
- Baseline de comparacion: permite contrastar el rendimiento de algoritmos mas complejos (DQN, PPO, A2C) sobre Taxi-v4 con una referencia tabular conocida.
- Pruebas de infraestructura de RL: util para validar pipelines de evaluacion, logging de recompensas y publicacion de artefactos en el Hub sin coste computacional.
- Verificacion de entornos Gymnasium: sirve para comprobar la integracion de `gym.make("Taxi-v4")` y la carga de politicas serializadas en entornos de CI.
- Experimentos de exploracion: al ser una tabla Q, se puede inspeccionar y modificar manualmente para estudiar el efecto de distintos valores iniciales o politicas epsilon-greedy.
- Demostraciones interactivas: se puede integrar en notebooks o visualizadores para mostrar la politica aprendida paso a paso en la rejilla.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7.44 +/- 2.65 | No |

El valor declarado por el autor es una recompensa media de 7.44 con desviacion tipica de 2.65. No se especifica el numero de episodios de evaluacion ni la semilla utilizada, y la metrica no esta verificada por el Hub.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es una consulta a una tabla en memoria.
- CPU: cualquier procesador moderno es suficiente; el cuello de botella es el bucle del entorno, no el agente.
- GPU recomendadas: ninguna.
- Cabe en cualquier equipo consumer, incluidos Raspberry Pi y entornos sin aceleracion.
- Despliegue: Python con `gymnasium`, `numpy` y `huggingface_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del paso del entorno y no del modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MohamedRiyazJS/Taxi-v4 | Q-Learning tabular | Taxi-v4 | Tabla 500x6 | no aplica | no disponible | Hugging Face |
| Agentes DQN sobre Taxi-v4 | Deep Q-Network | Taxi-v4 | Red pequena (aprox. miles de parametros) | no aplica | variable | Comunidad |
| Agentes PPO sobre Taxi-v4 | PPO | Taxi-v4 | Red pequena | no aplica | variable | Comunidad |

No se dispone de datos publicados de benchmarks comparativos entre estos agentes en la informacion proporcionada.

## Limitaciones y advertencias

- El agente esta especializado exclusivamente en Taxi-v4; no generaliza a otros entornos ni tareas.
- La tabla Q solo es valida para la configuracion por defecto del entorno; cambios en `is_slippery` u otros parametros invalidan la politica.
- No hay informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido.
- La metrica declarada (7.44 +/- 2.65) no esta verificada y no se detalla el protocolo de evaluacion.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por terceros.
- Al ser una tabla tabular, no hay riesgo de alucinacion en el sentido de modelos generativos, pero si de sobreajuste a la dinamica exacta del entorno.
- No se documentan sesgos, ya que el entorno es sintetico y no contiene datos humanos.

## Enlaces

- Hugging Face: https://huggingface.co/MohamedRiyazJS/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de Hugging Face Hub para RL: https://huggingface.co/docs/hub/en/models
