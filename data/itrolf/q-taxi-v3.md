# ITRolf/q-Taxi-v3

## Resumen

q-Taxi-v3 es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario ITRolf en Hugging Face y no es un modelo de lenguaje: es una tabla Q serializada (fichero `q-learning.pkl`) que asigna valores de accion a pares estado-accion del entorno discreto Taxi-v3. Su relevancia es didactica y de referencia: sirve como ejemplo reproducible de un agente Q-Learning entrenado y evaluado con las herramientas del ecosistema Hugging Face (stable-baselines3, RL Zoo).

El entorno Taxi-v3 es un problema clasico de planificacion con 500 estados discretos y 6 acciones posibles, en el que un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadricula. No hay red neuronal, ni parametros entrenables en el sentido habitual, ni contexto, ni capacidades linguisticas. El "modelo" es esencialmente una politica greedy derivada de una tabla Q.

El resultado declarado por el autor es una recompensa media de 7,56 con desviacion tipica de 2,71 sobre el entorno Taxi-v3, un valor bajo en terminos absolutos (el maximo teorico por episodio es 15 y un agente razonablemente entrenado suele superar los 7-8 de media). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano es practicamente nulo (0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q estado-accion, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno discreto de 500 estados) |
| Tipos de cuantizacion | no disponible (no aplica; pesos en pickle) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning tabular clasico: una tabla Q indexada por estado del entorno Taxi-v3 (500 estados) y las 6 acciones discretas (sur, norte, este, oeste, recoger pasajero, dejar pasajero). El entrenamiento se realiza mediante actualizaciones de Bellman con una politica epsilon-greedy durante la exploracion, sin red neuronal ni aproximacion de funcion. El resultado se serializa como un diccionario de Python en `q-learning.pkl`, que incluye la tabla Q y metadatos del entorno (`env_id`).

No se dispone de informacion sobre el numero de episodios de entrenamiento, la tasa de aprendizaje, el factor de descuento, la politica de exploracion ni la semilla utilizada. La model card no documenta hiperparametros ni el proceso de entrenamiento mas alla de indicar que se trata de un agente Q-Learning entrenado para Taxi-v3. Tampoco se indica si se uso RL Zoo o un script propio, aunque la etiqueta `custom-implementation` sugiere una implementacion propia.

## Capacidades

- Resolucion del entorno Taxi-v3 de Gymnasium: recoger y dejar pasajeros en una cuadricula con 500 estados discretos.
- Politica greedy derivada de la tabla Q: selecciona la accion de mayor valor para cada estado.
- Carga via `load_from_hub` de Hugging Face con el fichero `q-learning.pkl`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision, audio ni generacion de texto.
- No dispone de modo thinking ni etiquetas think.
- Reutilizable como referencia para comparar implementaciones de Q-Learning en entornos discretos.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo funcional de Q-Learning tabular en un curso introductorio, cargandolo con `load_from_hub` y evaluandolo en `gym.make("Taxi-v3")`.
- Baseline de comparacion: servir como referencia de rendimiento (recompensa media 7,56) frente a variantes como SARSA, Double Q-Learning o DQN en el mismo entorno.
- Pruebas de integracion del ecosistema Hugging Face: validar pipelines de carga de modelos de RL con `load_from_hub` y el formato `q-learning.pkl`.
- Reproduccion de experimentos: partir de este agente para estudiar el efecto de hiperparametros (alpha, gamma, epsilon) en la convergencia sobre Taxi-v3.
- Demostraciones de entornos discretos: ilustrar en charlas o tutoriales como un agente tabular resuelve un problema de planificacion con 500 estados.
- Verificacion de entornos Gymnasium: comprobar el comportamiento de `Taxi-v3` y su API en distintas versiones de Gymnasium usando un agente ya entrenado.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7,56 +/- 2,71 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No hay comparacion con SARSA, DQN ni otras variantes en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q de Taxi-v3 ocupa unos pocos kilobytes en memoria RAM.
- GPU recomendadas: no aplica; la inferencia es una consulta a un diccionario en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; no requiere aceleracion por hardware.
- Opciones de despliegue: carga directa con `load_from_hub` de Hugging Face y `gym.make("Taxi-v3")`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; al ser una consulta a tabla, la latencia es del orden de microsegundos por paso, dominada por el bucle del entorno.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ITRolf/q-Taxi-v3 | Q-Learning tabular | Taxi-v3 | 7,56 +/- 2,71 | no disponible | Hugging Face |
| Agentes Q-Learning de RL Zoo (sb3) | Q-Learning tabular | Taxi-v3 | no disponible en esta consulta | MIT (sb3) | GitHub / RL Zoo |
| Agentes DQN para entornos discretos (sb3) | DQN (red neuronal) | varios | no disponible en esta consulta | MIT (sb3) | GitHub / RL Zoo |

No se dispone de datos comparativos publicados en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas. La comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- La recompensa media declarada (7,56) es baja para Taxi-v3; un agente bien entrenado suele superar los 7-8 de media, por lo que el entrenamiento puede no haber convergido del todo.
- Los resultados no estan verificados (`verified: false`) y no se documentan hiperparametros ni numero de episodios, lo que dificulta la reproducibilidad.
- La licencia no esta disponible; no se puede asumir uso comercial sin consultar al autor.
- El agente es especifico del entorno Taxi-v3 y no se transfiere a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling.
- El formato pickle puede presentar riesgos de seguridad al deserializar ficheros de origen no confiable; conviene cargarlo solo desde fuentes verificadas.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No hay informacion sobre sesgos, alucinacion ni limitaciones linguisticas porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ITRolf/q-Taxi-v3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- RL Zoo (stable-baselines3): https://github.com/DLR-RM/rl-baselines3-zoo
