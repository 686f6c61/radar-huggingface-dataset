# Dung2008/Taxi-v4

## Resumen

Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con Q-learning sobre el entorno Taxi-v4 de Gymnasium, publicado por el usuario Dung2008 en Hugging Face. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una implementacion personalizada de Q-learning tabular que resuelve la tarea de recoger y dejar pasajeros en una cuadricula de 5x5 con 4 posibles destinos.

El modelo se distribuye como un fichero `q-learning.pkl` que contiene la politica aprendida y el identificador del entorno. Su relevancia es fundamentalmente educativa o de referencia: sirve como ejemplo minimo de un agente RL serializado en el Hub y como punto de partida para experimentos de Q-learning en entornos discretos.

El autor declara un `mean_reward` de 7.56 +/- 2.71 en el entorno Taxi-v4, un resultado modesto que sugiere una politica funcional pero lejos de la solucion optima (el maximo teorico del entorno es 20 por episodio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (no neuronal) |
| Parametros totales | no disponible (tabla Q de dimensiones fijas por el entorno) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Pickle (`.pkl`) |

## Arquitectura y entrenamiento

El agente implementa Q-learning clasico, un algoritmo de control off-policy sin modelo que actualiza una tabla Q(state, action) mediante la regla de Bellman con tasa de aprendizaje y factor de descuento. El entorno Taxi-v4 tiene 500 estados discretos (25 posiciones x 5 ubicaciones de pasajero x 4 destinos) y 6 acciones, por lo que la tabla Q es de tamano 500x6.

No se especifican en la informacion disponible la tasa de aprendizaje, el factor de descuento, la politica de exploracion (epsilon-greedy u otra), el numero de episodios de entrenamiento ni si se empleo decaimiento de epsilon. El autor indica que es una "custom-implementation", es decir, una implementacion propia del algoritmo, no basada en librerias como Stable-Baselines3.

## Capacidades

- Resolucion del entorno Taxi-v4 de Gymnasium: recoger un pasajero en una de las 4 paradas y dejarlo en su destino.
- Politica discreta determinista o casi determinista sobre 500 estados y 6 acciones.
- Serializacion en un unico fichero `q-learning.pkl` cargable con `load_from_hub`.
- No soporta generacion de texto, codigo, vision, audio ni tool calling.
- No soporta agentes multi-paso fuera del propio bucle del entorno.
- No tiene capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo minimo y reproducible para explicar Q-learning tabular, carga de politicas desde el Hub y evaluacion con `gym.make`.
- Comparativa de algoritmos en entornos discretos: servir de baseline frente a implementaciones de SARSA, Double Q-learning o DQN sobre el mismo entorno Taxi-v4.
- Pruebas de integracion de pipelines RL: validar el flujo `load_from_hub` -> `gym.make` -> bucle de evaluacion en un entorno con espacios de observacion y accion discretos.
- Experimentos de analisis de politica: inspeccionar la tabla Q para estudiar valores de estado y visualizar la politica resultante sobre el mapa 5x5.
- Benchmarking de hiperparametros: reentrenar el agente con distintas configuraciones y comparar el `mean_reward` obtenido con el valor declarado de 7.56.
- Prototipado de entornos personalizados: reutilizar el codigo de carga y evaluacion como plantilla para otros entornos tabulares de Gymnasium.

## Benchmarks y rendimiento

| Entorno | Metrica | Valor | Verificado |
|---|---|---|---|
| Taxi-v4 | mean_reward | 7.56 +/- 2.71 | No |

El dato procede del `model-index` declarado por el autor en la model card. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB. El agente es una tabla Q tabular de 500x6 entradas; no requiere GPU.
- CPU: cualquier CPU moderna es suficiente; el cuello de botella es el bucle del entorno Gymnasium, no el modelo.
- GPU recomendadas: ninguna. No aplica.
- Cabe en cualquier equipo, incluidos Raspberry Pi y entornos sin acelerador.
- Opciones de despliegue: carga directa con `huggingface_hub.load_from_hub` y ejecucion con `gymnasium`. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen exclusivamente del entorno Taxi-v4 y del hardware de ejecucion.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dung2008/Taxi-v4 | Q-learning tabular | Taxi-v4 | Tabla 500x6 | no aplica | no disponible | Hugging Face |
| Agentes RL de Stable-Baselines3 (referencia) | DQN, PPO, A2C | Taxi-v4 y otros | Red neuronal pequena | no aplica | MIT | Libreria open source |
| Agentes RL de CleanRL (referencia) | Q-learning, DQN, PPO | Taxi-v4 y otros | Variable | no aplica | MIT | Repositorio open source |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El `mean_reward` declarado (7.56 +/- 2.71) es bajo para Taxi-v4; el maximo teorico del entorno es 20 por episodio, lo que sugiere una politica suboptima o un entrenamiento insuficiente.
- La metrica no esta verificada (`verified: false`), por lo que debe tomarse como una declaracion del autor.
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido.
- El formato de pesos es Pickle (`.pkl`), lo que implica riesgos de seguridad al deserializar ficheros de origen no confiable.
- El agente esta acoplado al entorno Taxi-v4; no generaliza a otros entornos sin reentrenamiento.
- No se documentan hiperparametros ni semilla de entrenamiento, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que el fichero de pesos puede no estar presente o ser muy pequeno; conviene verificar su contenido antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Dung2008/Taxi-v4
