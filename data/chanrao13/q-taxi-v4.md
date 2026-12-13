# ChanRao13/q-Taxi-v4

## Resumen

q-Taxi-v4 es un agente de aprendizaje por refuerzo entrenado con el algoritmo Q-Learning tabular para resolver el entorno Taxi-v3 de Gymnasium. Lo publica el usuario ChanRao13 en Hugging Face y no es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto serializado (un fichero `q-learning.pkl`) que contiene la tabla Q aprendida por el agente, junto con metadatos del entorno en el que fue entrenado.

El problema que resuelve es el clasico entorno Taxi-v3, un MDP discreto en el que un taxi debe recoger y dejar pasajeros en cuatro ubicaciones de una cuadricula de 5x5, con un total de 500 estados posibles y 6 acciones. Es un caso de referencia habitual para validar implementaciones de Q-Learning, no un modelo de proposito general.

Su relevancia es limitada y muy acotada: sirve como ejemplo reproducible de un agente Q-Learning entrenado, util para docentes, estudiantes o desarrolladores que quieran comparar implementaciones propias o verificar pipelines de `stable-baselines3`/`rl-zoo`. No dispone de arquitectura transformer, parametros en el sentido habitual ni ventana de contexto; el repositorio ocupa 0.0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla Q de 500 estados x 6 acciones) |
| Parametros totales | no disponible (no es un modelo neuronal; tabla Q discreta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno Taxi-v3 de 500 estados discretos) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `.pkl` (pickle serializado, fichero `q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente emplea Q-Learning tabular, un metodo de aprendizaje por refuerzo off-policy y sin modelo que actualiza una tabla Q(state, action) mediante la regla de Bellman con tasa de aprendizaje y factor de descuento. El espacio de estados de Taxi-v3 es discreto y finito (500 estados), por lo que la representacion tabular es exacta y no requiere aproximacion funcional ni red neuronal.

No se dispone de informacion sobre hiperparametros (alpha, gamma, epsilon, numero de episodios, politica de exploracion), composicion del dataset ni proceso de entrenamiento. La model card solo indica que es un agente Q-Learning entrenado sobre Taxi-v3 y muestra el codigo de carga mediante `load_from_hub`, advirtiendo que pueden ser necesarios atributos adicionales del entorno como `is_slippery=False`. No hay innovaciones tecnicas destacables: es una implementacion estandar de Q-Learning.

## Capacidades

- Resolucion del entorno Taxi-v3: el agente selecciona acciones (moverse norte, sur, este, oeste, recoger pasajero, dejar pasajero) a partir del estado discreto del entorno.
- Politica greedy derivada de la tabla Q aprendida.
- Carga mediante `load_from_hub` con el fichero `q-learning.pkl`, compatible con el ecosistema de Hugging Face para reinforcement learning.
- No soporta tool calling ni function calling.
- No soporta agentes multi-step reasoning en el sentido de LLM; su "razonamiento" se limita a la consulta de la tabla Q.
- No tiene capacidades multilingues ni procesa texto.
- No dispone de thinking mode, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo reproducible de Q-Learning tabular para explicar la actualizacion de Bellman y la exploracion epsilon-greedy en clase.
- Validacion de pipelines de RL: cargar el modelo con `load_from_hub` para comprobar que el flujo de entrenamiento y evaluacion de `rl-zoo` funciona correctamente en un entorno conocido.
- Baseline de comparacion: emplear la recompensa media declarada (7.52) como referencia frente a implementaciones propias de Q-Learning sobre Taxi-v3.
- Pruebas de integracion de Gymnasium: verificar la compatibilidad de versiones del entorno Taxi-v3 y de los atributos del entorno (`is_slippery`, etc.) en un proyecto.
- Reproduccion de experimentos: partir de este artefacto para estudiar el efecto de cambiar hiperparametros o la politica de exploracion en el rendimiento final.
- Demostraciones educativas de agentes discretos: mostrar en un notebook como un agente tabular resuelve una tarea de planificacion sin redes neuronales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v3 | mean_reward | 7.52 +/- 2.74 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se comparan con modelos similares porque no se aportan datos de alternativas.

## Requisitos de hardware

- VRAM estimada: no aplica; el agente es una tabla Q serializada en un `.pkl` de tamano despreciable (repositorio de 0.0 GB).
- GPU recomendadas: ninguna; la inferencia es una consulta a un diccionario en CPU.
- Cabe en cualquier consumer GPU y en cualquier CPU; no requiere aceleracion.
- Opciones de despliegue: carga via `load_from_hub` de Hugging Face y ejecucion con Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al ser una consulta tabular, la latencia es practicamente instantanea por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| q-Taxi-v4 (ChanRao13) | Q-Learning tabular | Taxi-v3 | tabla Q discreta | no aplica | no disponible | Hugging Face |
| Agentes Q-Learning de rl-zoo (sb3) | Q-Learning tabular | Taxi-v3 | tabla Q discreta | no aplica | MIT (sb3) | Hugging Face / GitHub |
| DQN sobre Taxi-v3 | Red neuronal profunda | Taxi-v3 | red pequena | no aplica | variable | Implementaciones varias |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El agente solo es valido para el entorno Taxi-v3; no generaliza a otros entornos ni tareas.
- La recompensa media declarada (7.52 +/- 2.74) no esta verificada (`verified: false`) y presenta una varianza alta, lo que sugiere una politica no del todo estable.
- No se especifica la licencia, por lo que el uso comercial queda sin garantias legales.
- No hay informacion sobre hiperparametros ni semillas, lo que dificulta la reproducibilidad exacta.
- El fichero `.pkl` se carga con pickle, lo que implica riesgos de seguridad si el origen no es de confianza.
- No apto para tareas de lenguaje natural, vision, codigo ni agentes conversacionales.
- Sin descargas ni likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ChanRao13/q-Taxi-v4
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Stable-Baselines3 (referencia de Q-Learning y carga de modelos): https://github.com/DLR-RM/stable-baselines3
- rl-zoo3 (agentes de referencia): https://github.com/DLR-RM/rl-baselines3-zoo
