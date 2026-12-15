# liming100/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-learning para resolver el entorno Taxi-v4 de Gymnasium (antes OpenAI Gym). Lo publica el usuario liming100 en Hugging Face como un artefacto de tipo `reinforcement-learning`, con un fichero `q-learning.pkl` que contiene la tabla Q y los metadatos del entorno asociado. No es un modelo de lenguaje ni una red neuronal profunda: es una implementacion tabular clasica de Q-learning, con una politica derivada de una tabla de valores accion-estado.

El modelo resuelve el problema de navegacion y recogida de pasajeros del entorno Taxi: un taxi debe moverse por una cuadricula de 5x5, recoger a un pasajero en una de cuatro localizaciones y dejarlo en otra, con 500 estados discretos y 6 acciones posibles. Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo minimo de un agente RL entrenado y empaquetado en el Hub, con un `mean_reward` declarado de 7,50 +/- 2,64 en el propio entorno Taxi-v4.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no incluye informacion sobre licencia, idiomas ni detalles del proceso de entrenamiento. Es, por tanto, una ficha de un agente RL tabular de proposito didactico o de reproduccion, no un modelo apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q estado-accion, sin red neuronal) |
| Parametros totales | No disponible (tabla Q de 500 estados x 6 acciones en Taxi-v4, segun el entorno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de decision secuencial, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Fichero `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

El agente usa Q-learning tabular, un algoritmo de diferencias temporales off-policy que actualiza una tabla Q(s, a) con la regla de Bellman. En Taxi-v4 el espacio de estados es discreto (500 estados) y el de acciones tambien (6 acciones: norte, sur, este, oeste, recoger y dejar), por lo que una tabla Q es suficiente y no requiere aproximacion funcional. La model card no detalla hiperparametros (tasa de aprendizaje, factor de descuento, epsilon de exploracion, numero de episodios) ni la composicion del entrenamiento.

El artefacto se carga con `load_from_hub(repo_id="liming100/Taxi-v4", filename="q-learning.pkl")` y el diccionario resultante incluye el `env_id` para reconstruir el entorno con `gym.make`. La model card advierte de que pueden ser necesarios atributos adicionales del entorno, como `is_slippery=False`, para reproducir el comportamiento esperado. No se documenta si el entrenamiento uso RLHF, DPO ni ninguna tecnica moderna; es Q-learning clasico.

## Capacidades

- Resolucion del entorno Taxi-v4 de Gymnasium: navegacion por cuadricula 5x5, recogida y entrega de pasajeros.
- Politica greedy derivada de la tabla Q entrenada.
- Carga y ejecucion mediante `load_from_hub` y `gym.make` con el `env_id` almacenado.
- No soporta generacion de texto, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni razonamiento multi-paso fuera del bucle episodico del entorno.
- No tiene capacidades multilingues ni modo de razonamiento explicito.
- Compatible con el ecosistema Gymnasium/Stable-Baselines3 para evaluacion y reproduccion.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible de Q-learning tabular, cargando el `.pkl` y evaluando la politica en Taxi-v4 para ilustrar la diferencia entre politica aleatoria y politica entrenada.
- Reproduccion de experimentos: comparar el `mean_reward` declarado (7,50 +/- 2,64) con una nueva evaluacion para validar el pipeline de carga y el `env_id` almacenado.
- Benchmark de referencia para entornos discretos: servir como linea base tabular frente a agentes con redes neuronales (DQN, PPO) en Taxi-v4, donde una tabla Q deberia igualar o superar a metodos aproximados en un entorno tan pequeno.
- Pruebas de integracion de `load_from_hub`: validar el flujo de descarga y deserializacion de artefactos RL en el Hub en pipelines de CI, comprobando que el diccionario contiene `env_id` y la tabla Q.
- Material de comparacion de algoritmos: contrastar Q-learning tabular con SARSA o Monte Carlo en el mismo entorno para discutir sesgo de politica y exploracion.
- Prototipado de entornos personalizados: reutilizar el formato de empaquetado (pickle con `env_id`) como plantilla para publicar otros agentes RL en el Hub.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset/entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,50 +/- 2,64 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el agente es una tabla Q tabular y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo, incluido un portatil sin GPU, porque el artefacto ocupa 0,0 GB y la inferencia consiste en consultar una tabla y el entorno Gymnasium.
- Opciones de despliegue: ejecucion directa en Python con `gym`/`gymnasium` y `load_from_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; en Taxi-v4 la evaluacion es de milisegundos por episodio en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|---|
| liming100/Taxi-v4 | Q-learning tabular | Taxi-v4 | Tabla Q 500x6 (segun entorno) | No aplica | mean_reward 7,50 +/- 2,64 | No disponible |
| Agente Q-learning tabular generico en Taxi-v4 | Q-learning tabular | Taxi-v4 | Tabla Q 500x6 | No aplica | No disponible | Variable |
| DQN en Taxi-v4 | Red neuronal aproximada | Taxi-v4 | No disponible | No aplica | No disponible | Variable |

No se dispone de datos verificados de los modelos alternativos en la informacion proporcionada; la comparativa solo es cualitativa respecto al tipo de algoritmo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts; cualquier uso fuera de Taxi-v4 carece de sentido.
- El `mean_reward` de 7,50 +/- 2,64 esta marcado como `verified: false`; no hay evaluacion independiente que lo confirme.
- No se documentan hiperparametros, numero de episodios ni semilla de entrenamiento, lo que dificulta la reproduccion exacta.
- La carga requiere comprobar atributos del entorno como `is_slippery=False`; una configuracion distinta puede degradar el rendimiento.
- El fichero es un pickle de Python: existe riesgo de seguridad al deserializar artefactos de origen no confiable.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Sesgos conocidos y riesgo de alucinacion: no aplican en el sentido de modelos generativos, pero la politica tabular puede ser suboptima si el entorno cambia de configuracion.
- El repositorio no tiene descargas ni likes y ocupa 0,0 GB, lo que sugiere un artefacto minimo sin documentacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/liming100/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentacion de `load_from_hub` (Stable-Baselines3): https://stable-baselines3.readthedocs.io/en/master/guide/save_format.html
