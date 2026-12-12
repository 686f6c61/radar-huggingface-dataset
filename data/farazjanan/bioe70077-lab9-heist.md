# farazjanan/bioe70077-lab9-heist

## Resumen

"The Heist" es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la libreria Stable-Baselines3. Lo desarrolla Faraz Janan, de Imperial College London, como parte de la practica final del laboratorio BIOE70077. El agente resuelve una tarea de navegacion y planificacion en un entorno propio de rejilla de 19 x 19: un ladron debe recoger una llave, robar un diamante y volver a la salida sin ser detectado por guardias que patrullan.

No es un modelo de lenguaje ni un transformer generativo, sino una politica neuronal (MLP de 2 x 128 unidades) entrenada durante 3 millones de pasos en CPU. Su interes es didactico y de investigacion: documenta de forma transparente el proceso de entrenamiento, los hiperparametros, los registros de la ejecucion y las limitaciones del resultado, algo poco habitual en repositorios de aprendizaje por refuerzo.

La relevancia actual es acotada: sirve como ejemplo reproducible de un pipeline completo de RL (entorno, entrenamiento, evaluacion y carga del modelo) y como material docente, no como componente para produccion. El repositorio incluye codigo, registros y el modelo entrenado en formato de Stable-Baselines3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP (2 x 128 unidades ocultas) como politica PPO |
| Parametros totales | no disponible (el fichero de pesos ocupa 495 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de rejilla de 19 x 19 celdas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | Codigo: MIT; modelo entrenado: CC BY 4.0 |
| Formato de pesos | `.zip` de Stable-Baselines3 (`model/heist_ppo.zip`) |

## Arquitectura y entrenamiento

El agente usa PPO con una politica MlpPolicy de Stable-Baselines3, con dos capas ocultas de 128 unidades. El entorno, `HeistEnv`, es una rejilla propia de 19 x 19 con guardias, llave, diamante y salida. Se entreno con 16 entornos en paralelo, 256 pasos por entorno, tamano de lote 512, 6 epocas por actualizacion, tasa de aprendizaje 0,0003, gamma 0,99 y lambda GAE 0,95. El coeficiente de entropia fue 0,02 y se aplico una recompensa guiada (shaping) con escala 0,5. El 30 % de los intentos de entrenamiento comenzaban en una celda y etapa aleatorias. El presupuesto de recompensas por evento fue: llave +2,0, diamante +10,0, salida +10,0, ser capturado -5,0 y -0,02 por cada movimiento, con un maximo de 120 pasos por intento.

El entrenamiento se ejecuto en CPU (dos nucleos de un nodo AMD EPYC Rome, sin GPU) durante 3 millones de pasos, con 56.332 intentos registrados, 42.150 exitos y 9.592 capturas. La ejecucion mostrada tardo 22 minutos y 45 segundos de tiempo de pared PBS. Se hicieron cinco ejecuciones finales con distintas escalas de shaping y semillas, y se selecciono automaticamente la de mejor tasa de exito final. El software empleado fue Python 3.11.18, PyTorch 2.7.1, Gymnasium 0.29.1 y Stable-Baselines3 2.3.2.

## Capacidades

- Navegacion y planificacion en un entorno de rejilla 19 x 19 con obstaculos y patrullas.
- Resolucion de una tarea secuencial de multiples etapas: recoger llave, robar diamante y volver a la salida.
- Evasion de guardias con temporizacion de movimientos.
- Politica determinista cargable y ejecutable con el script `load_and_run.py`.
- No soporta tool calling, function calling, agentes multi-paso generales ni capacidades multilingues.
- No dispone de modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo completo y reproducible de entrenamiento con PPO, con registros e hiperparametros documentados para que el alumnado lo replique.
- Investigacion en recompensas guiadas: permite estudiar el efecto del shaping (escalas 0,3, 0,5 y 1,0) sobre la tasa de exito y la estabilidad del entrenamiento.
- Estudio de inicializacion aleatoria: el 30 % de intentos con celda y etapa aleatorias permite analizar la generalizacion de la politica a estados iniciales no vistos.
- Benchmark de entornos de rejilla: puede usarse como referencia para comparar algoritmos de RL (PPO frente a DQN, A2C, etc.) en un entorno controlado y de bajo coste computacional.
- Demostracion de entrenamiento en CPU: con 22 minutos y dos nucleos, es adecuado para talleres donde no hay GPU disponible.
- Prueba de pipelines de evaluacion: el script de carga y las 40 partidas de comprobacion sirven para validar infraestructura de evaluacion de politicas.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de exito (comprobacion de 40 intentos, politica final) | 95 % (38 exitos, 2 capturas) |
| Tasa de exito reciente durante el entrenamiento (segun el video) | 88 % |
| Exitos / intentos en entrenamiento | 42.150 / 56.332 |
| Capturas en entrenamiento | 9.592 |
| Ruta final optima | 46 movimientos |
| Partida sin argumento (una sola) | exito en 48 movimientos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje. Los datos anteriores son las unicas metricas disponibles en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en CPU: suficiente; el modelo es una MLP de 495 KB y no requiere GPU.
- VRAM estimada: no aplica (inferencia en CPU); en GPU seria inferior a 1 GB.
- GPU recomendadas: no necesarias; cualquier GPU consumer serviria para acelerar la inferencia, pero no aporta ventaja practica.
- Cabe en cualquier equipo consumer: si, incluidos portatiles modestos.
- Despliegue: carga mediante Stable-Baselines3 (`load_and_run.py`) con Python 3.11 y las dependencias de `requirements.txt`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma agregada; la comprobacion de 40 intentos se ejecuta en CPU en segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Heist (este modelo) | PPO + MLP | Rejilla 19 x 19 propia | 3 M pasos, CPU | MIT (codigo) / CC BY 4.0 (modelo) | Hugging Face |
| Politicas PPO de referencia de Stable-Baselines3 | PPO + MLP | CartPole, LunarLander, etc. | Variable | MIT | Documentacion oficial de SB3 |
| Agentes de RL para entornos de rejilla (p. ej. MiniGrid) | PPO / DQN | Rejillas estandar | Variable | MIT / Apache 2.0 | Repositorios de investigacion |

La comparacion directa con otros modelos no esta disponible en la informacion proporcionada. Los alternativas anteriores son referencias genericas de la misma categoria (RL con Stable-Baselines3), no modelos equivalentes con metricas comparables publicadas.

## Limitaciones y advertencias

- El resultado mostrado corresponde a la mejor de cinco ejecuciones finales, por lo que sus cifras son optimistas respecto a una ejecucion tipica.
- La cifra del 95 % procede de solo 40 intentos, por lo que es una estimacion aproximada con alta varianza.
- El 30 % de intentos de entrenamiento partian de estados aleatorios y se uso recompensa guiada; el rendimiento en un entorno sin shaping o con distribucion de estados distinta no esta caracterizado.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no tiene capacidades multilingues.
- No se han documentado sesgos, pero al ser una politica entrenada en un entorno sintetico, su comportamiento esta limitado a esa rejilla y a las reglas de `HeistEnv`.
- La licencia del codigo es MIT y la del modelo CC BY 4.0, que permite uso comercial con atribucion a Faraz Janan, Imperial College London; conviene revisar los terminos exactos en los ficheros de licencia del repositorio.
- El modelo exacto de CPU del nodo de entrenamiento no pudo verificarse.
- No hay garantias de robustez ante cambios en el entorno (tamano de rejilla, numero de guardias, reglas de recompensa).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-heist
- Repositorio del curso BIOE70077 (referenciado en la model card, sin URL directa disponible): no disponible
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Imperial College London: https://www.imperial.ac.uk
