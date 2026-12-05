# farazjanan/bioe70077-lab9-heist

## Resumen

"The Heist" es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la libreria Stable-Baselines3. Lo desarrolla el Dr. Faraz Janan, del Imperial College London, como parte de la practica final (Lab 9) de la asignatura BIOE70077. No es un modelo de lenguaje: es una politica neuronal que resuelve una tarea concreta de navegacion y planificacion en un entorno de rejilla.

La tarea consiste en controlar a un ladron en una rejilla de 19 x 19 celdas que debe recoger una llave, robar un diamante y volver a la casilla de salida sin ser detectado por guardias que patrullan. El agente se entrena durante 3 millones de pasos con una red MLP de dos capas de 128 unidades y una recompensa guiada (shaped reward).

Su relevancia es fundamentalmente docente: sirve como ejemplo reproducible y bien documentado de un pipeline completo de RL (entorno propio con Gymnasium, entrenamiento con PPO, evaluacion y publicacion de pesos y codigo). No compite con modelos fundacionales ni ofrece capacidades generales; su interes esta en la trazabilidad de los experimentos y en la honestidad de las limitaciones declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (MlpPolicy de Stable-Baselines3), 2 capas de 128 unidades |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entorno de 19 x 19 celdas, maximo 120 pasos por intento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Codigo: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | ZIP de Stable-Baselines3 (`model/heist_ppo.zip`, 495 KB) |

## Arquitectura y entrenamiento

El agente es una politica MLP de dos capas ocultas de 128 neuronas, entrenada con PPO (Stable-Baselines3 2.3.2) sobre un entorno propio, `HeistEnv`, implementado con Gymnasium 0.29.1. La observacion es la rejilla de 19 x 19 con guardias, llave, diamante y salida; el entrenamiento usa 16 entornos en paralelo, 256 pasos por entorno, tamano de lote 512, 6 epocas por actualizacion, learning rate 0.0003, gamma 0.99, GAE lambda 0.95 y coeficiente de entropia 0.02. El limite es de 120 pasos por intento.

La recompensa esta disenada a mano: +2.0 por la llave, +10.0 por el diamante, +10.0 por la salida, -5.0 si es capturado y -0.02 por cada movimiento. Se anade una recompensa guia (shaping) con escala 0.5, y el 30 % de los intentos de entrenamiento arrancan en una celda y fase aleatorias para fomentar la generalizacion. Se realizaron 3.000.000 de pasos (3.002.368 registrados), 56.332 intentos, 42.150 exitos y 9.592 capturas. El entrenamiento se ejecuto solo en CPU (2 nucleos de un nodo AMD EPYC Rome, sin GPU), con un tiempo de 22 min 45 s para la ejecucion mostrada y de 12 a 13 min para las otras cuatro del lote final. La semilla mostrada es la 1 de cinco ejecuciones finales (shaping 0.5 y 1.0 con semillas 1 y 2, y shaping 0.3 con semilla 1), elegida por tener la mejor tasa de exito final.

## Capacidades

- Navegacion y planificacion en una rejilla de 19 x 19 con obstaculos implicitos (guardias en movimiento).
- Ejecucion de una secuencia de subtareas: recoger llave, robar diamante y regresar a la salida.
- Evasion de guardias patrullando, aprendida por refuerzo con recompensa guiada.
- Generalizacion parcial a posiciones iniciales aleatorias (30 % de los intentos de entrenamiento).
- Politica determinista de inferencia rapida (red MLP pequena, ejecutable en CPU).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio incluye entorno, script de entrenamiento, configuracion, logs y pesos, lo que permite reproducir el pipeline completo en una practica de laboratorio.
- Demostracion de recompensas guiadas (reward shaping): el ejemplo concreto de escala 0.5 y sus cinco ejecuciones finales sirve para explicar el impacto del shaping en la convergencia.
- Evaluacion de robustez ante posiciones iniciales aleatorias: el 30 % de arranques aleatorios permite estudiar la generalizacion de politicas PPO en entornos de rejilla.
- Referencia para entornos personalizados con Gymnasium: `heist_env.py` es un ejemplo de integracion de un entorno propio con Stable-Baselines3 y PPO.
- Analisis de coste computacional en CPU: el registro de 3 millones de pasos en 22 minutos en 2 nucleos permite estimar presupuestos de entrenamiento sin GPU.
- Base para experimentos de comparacion de hiperparametros: el repositorio documenta cinco ejecuciones con distintas escalas de shaping y semillas, util como punto de partida para estudios de sensibilidad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tasa de exito final (politica final, 40 intentos) | 95 % (38 exitos, 2 capturas) |
| Tasa de exito reciente durante entrenamiento (segun el film) | 88 % |
| Ruta final | 46 movimientos (48 en el intento individual por defecto) |
| Intentos de entrenamiento | 56.332 |
| Exitos de entrenamiento | 42.150 |
| Capturas de entrenamiento | 9.592 |
| Pasos totales | 3.000.000 (3.002.368 registrados) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las cifras anteriores provienen de la model card y de los registros de entrenamiento del autor.

## Requisitos de hardware

- Inferencia en CPU: suficiente; la red MLP es de 495 KB y no requiere GPU.
- GPU: no necesaria ni utilizada en el entrenamiento (solo CPU, 2 nucleos por ejecucion, 8 GB de memoria solicitada).
- Entrenamiento: 2 nucleos de un nodo AMD EPYC Rome (128 nucleos, ~1 TB de memoria) durante 12 a 23 minutos por ejecucion.
- Cabe en cualquier equipo de consumo; no se requieren aceleradores.
- Despliegue: script `load_and_run.py` con Stable-Baselines3 (`pip install -r requirements.txt`, Python 3.11). No se documentan opciones como vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; el intento individual por defecto se resuelve en 48 movimientos.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Heist (este modelo) | Agente RL (MLP) | Rejilla 19 x 19 propia | PPO (SB3) | Codigo MIT; pesos CC BY 4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La ejecucion mostrada es la mejor de cinco segun la tasa de exito final; sus cifras son superiores a las de una ejecucion tipica.
- Antes del lote final hubo unas 35 ejecuciones de desarrollo mas cortas mientras se corregia el entorno; ninguna se muestra.
- La cifra del 95 % proviene de solo 40 intentos, por lo que es una estimacion aproximada con alta incertidumbre estadistica.
- La recompensa de entrenamiento incluye una recompensa guia (escala 0.5), lo que puede inflar el rendimiento respecto a un aprendizaje puramente por recompensa final.
- El 30 % de los intentos de entrenamiento parten de posiciones y fases aleatorias, lo que condiciona la evaluacion de la generalizacion.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni de generacion, y no admite tool calling ni razonamiento multi-paso general.
- El modelo solo funciona dentro de `HeistEnv`; no es transferible a otras tareas sin reentrenamiento.
- El estado de publicacion indica que los pesos, el codigo y los ficheros de datos se anaden en una segunda fase de subida; hasta que aparezcan en la lista de ficheros, los pasos de carga y ejecucion no pueden completarse.
- Licencia de pesos CC BY 4.0: permite uso comercial con atribucion a Dr. Faraz Janan, Imperial College London; el codigo es MIT.
- El modelo exacto de CPU no pudo verificarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-heist
- Repositorio del curso (mencionado en la model card, sin URL explicita): no disponible
- Paper o publicacion asociada: no disponible
- Demo o film: mencionado en la model card, sin URL explicita
