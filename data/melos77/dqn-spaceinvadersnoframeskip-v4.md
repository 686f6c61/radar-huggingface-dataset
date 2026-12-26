# melos77/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

`melos77/dqn-SpaceInvadersNoFrameskip-v4` es un agente de aprendizaje por refuerzo profundo (DQN, Deep Q-Network) entrenado con la libreria Stable-Baselines3 sobre el entorno Atari `SpaceInvadersNoFrameskip-v4` de ALE/Gymnasium. Lo publica el usuario `melos77` como artefacto del curso de RL profundo de Hugging Face (Unidad 3), no como un modelo de lenguaje: su entrada son cuatro fotogramas consecutivos en escala de grises de 84 x 84 pixeles y su salida es una accion discreta del juego.

El modelo resuelve una tarea de control a partir de pixeles (vision por refuerzo) y esta entrenado durante 7.750.000 pasos de interaccion con el entorno, con un buffer de repeticion de 100.000 transiciones y una fase de exploracion epsilon-greedy que decae en el primer 10 % del entrenamiento. Su interes practico es acotado: sirve como referencia reproducible de un agente DQN funcional en Atari, como base para comparar algoritmos (PPO, A2C, Rainbow) en el mismo entorno y como ejemplo didactico de carga y evaluacion con `stable-baselines3`.

El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face y no declara licencia, idiomas ni tarjeta de arquitectura de red mas alla del nombre del algoritmo. Los resultados declarados por el autor son un `mean_reward` de 792,70 +/- 325,09 sobre 50 partidas completas con una probabilidad de accion aleatoria de 1/100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN (Deep Q-Network) sobre red convolucional, implementado en Stable-Baselines3; entrada de 4 fotogramas apilados de 84 x 84 en escala de grises |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; el agente observa una ventana de 4 fotogramas consecutivos (`VecFrameStack`, n_stack=4) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen como checkpoint `.zip` de Stable-Baselines3, no como safetensors/GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`dqn-SpaceInvadersNoFrameskip-v4.zip`) |

## Arquitectura y entrenamiento

El agente es un DQN estandar de Stable-Baselines3: una red Q convolucional (la CNN tipo Nature DQN que usa la libreria por defecto para entornos Atari) que recibe la pila de 4 fotogramas de 84 x 84 y estima el valor Q de cada accion disponible en `SpaceInvadersNoFrameskip-v4`. El entrenamiento se realizo con los hiperparametros declarados en la model card: `learning_rate` 0,0001, `buffer_size` 100.000, `batch_size` 32, `learning_starts` 100.000, `exploration_fraction` 0,1 y `exploration_final_eps` 0,01. El checkpoint publicado corresponde al paso 7.750.000.

No se documenta en la informacion disponible el numero de capas de la red, el uso de Double DQN o Dueling DQN, el intervalo de actualizacion de la red objetivo, el tipo de recompensa (por ejemplo, clipping de recompensa o recompensa epi-sodica) ni el numero de entornos vectorizados empleados. Tampoco se indica si hubo preprocesado adicional mas alla del apilado de fotogramas y el redimensionado a 84 x 84 en grises. No hay datos de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de politica a partir de pixeles: selecciona acciones discretas en `SpaceInvadersNoFrameskip-v4` usando unicamente la observacion visual de los ultimos 4 fotogramas.
- Inferencia determinista: `model.predict(obs)` devuelve la accion de mayor valor Q, apta para despliegue en bucle de evaluacion.
- Integracion con el ecosistema Gymnasium/ALE: se carga con `hf_hub_download` y `DQN.load`, y se ejecuta con `make_atari_env` y `VecFrameStack`.
- Evaluacion reproducible: el autor reporta la media y la desviacion tipica sobre 50 partidas completas con 1 movimiento aleatorio de cada 100.
- No soporta tool calling, function calling, agentes multi-paso, generacion de texto, codigo, matematicas, vision general fuera del entorno Atari, ni capacidades multilingues.

## Casos de uso

- Referencia base para comparativas de algoritmos en Atari: cargar el checkpoint y ejecutar 50 partidas para obtener un `mean_reward` comparable frente a PPO, A2C o Rainbow entrenados en el mismo entorno.
- Docencia de RL profundo: ejemplo ejecutable de la Unidad 3 del curso de Hugging Face, util para ilustrar el ciclo entrenamiento-guardado-publicacion-carga de un agente DQN.
- Validacion de pipelines de evaluacion: comprobar que una infraestructura de evaluacion (Gymnasium + ALE + VecFrameStack) produce resultados coherentes con el `mean_reward` declarado de 792,70.
- Pruebas de integracion de `stable-baselines3` y `huggingface_hub`: verificar descargas, versionado de checkpoints y carga de modelos desde el Hub en entornos de CI.
- Punto de partida para ajuste fino: reanudar el entrenamiento del DQN con `DQN.load(..., buffer_size=1)` y continuar la exploracion sobre el mismo entorno para estudiar la curva de aprendizaje mas alla de los 7,75 M de pasos.
- Estudio de variabilidad de politica: la desviacion tipica de 325,09 sobre una media de 792,70 permite analizar la varianza entre episodios y el efecto de la epsilon residual de 0,01 en la evaluacion.
- Banco de pruebas de inferencia ligera: el agente no requiere GPU para ejecutar partidas, por lo que sirve para medir latencia de bucle entorno-agente en CPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por Hugging Face):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| DQN | SpaceInvadersNoFrameskip-v4 | mean_reward | 792,70 +/- 325,09 | no |

Condiciones de evaluacion declaradas: 50 partidas completas, con 1 movimiento aleatorio de cada 100. No se han publicado en la informacion disponible resultados adicionales (por ejemplo, recompensa minima, mediana, numero de fotogramas por episodio) ni comparaciones con otros agentes.

## Requisitos de hardware

- VRAM para inferencia: no se especifica el numero de parametros de la red; por el tipo de modelo (CNN de Q-learning para Atari en Stable-Baselines3) la inferencia es viable en CPU y en cualquier GPU consumer con pocos cientos de MB de memoria.
- GPU recomendadas: no disponible en la documentacion; no se requiere GPU para ejecutar partidas.
- Compatibilidad con GPU consumer: si, el agente puede ejecutarse en CPU o en GPU consumer (por ejemplo, series RTX 20/30/40) sin restricciones documentadas.
- Opciones de despliegue: `stable-baselines3` con `DQN.load` sobre un entorno `VecFrameStack` de Gymnasium + `ale_py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del bucle `env.step` de Atari, no del modelo, y el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observacion | Metricas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| melos77/dqn-SpaceInvadersNoFrameskip-v4 | DQN (Stable-Baselines3) | SpaceInvadersNoFrameskip-v4 | 4 fotogramas de 84 x 84 en grises | mean_reward 792,70 +/- 325,09 (50 partidas, 1 % aleatorio) | no disponible | Hugging Face |
| Agentes DQN de referencia del curso Deep RL de Hugging Face (misma familia de checkpoints) | DQN (Stable-Baselines3) | Atari / otros entornos Gym | 4 fotogramas apilados | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Implementaciones de PPO o A2C de Stable-Baselines3 en el mismo entorno | PPO / A2C | SpaceInvadersNoFrameskip-v4 | 4 fotogramas apilados | no disponible en la informacion proporcionada | no disponible | Hugging Face / repositorios de Stable-Baselines3 |

No se dispone de datos comparativos verificados en la informacion proporcionada; la comparativa se limita a la categoria y a las condiciones de evaluacion.

## Limitaciones y advertencias

- Especificidad total al entorno: el agente solo es valido para `SpaceInvadersNoFrameskip-v4` con el mismo preprocesado (4 fotogramas de 84 x 84 en grises); no generaliza a otras tareas ni a otras resoluciones o configuraciones.
- Resultados no verificados: el `mean_reward` de 792,70 +/- 325,09 esta marcado como `verified: false` en el `model-index` y procede del propio autor.
- Varianza elevada: la desviacion tipica (325,09) es superior al 40 % de la media, lo que indica un rendimiento inestable entre episodios.
- Sin licencia declarada: no se especifican terminos de uso, por lo que no puede asumirse permiso para uso comercial o redistribucion.
- Sin informacion de reproducibilidad completa: faltan detalles de arquitectura, semillas, numero de entornos vectorizados y preprocesado, lo que dificulta reproducir el resultado exacto.
- Riesgo de sobreajuste al protocolo de evaluacion: la metrica se obtuvo con una epsilon de evaluacion de 0,01 (1 movimiento aleatorio de cada 100); una evaluacion totalmente determinista daria valores distintos.
- Sin soporte documentado de cuantizacion ni de formatos alternativos de pesos; el unico artefacto es el `.zip` de Stable-Baselines3.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validacion por parte de la comunidad.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, razonamiento simbolico ni tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/melos77/dqn-SpaceInvadersNoFrameskip-v4
- Stable-Baselines3 (repositorio): https://github.com/DLR-RM/stable-baselines3
- Curso Deep RL de Hugging Face (Unidad 3, contexto de entrenamiento): https://huggingface.co/deep-rl-course/unit3/introduction
