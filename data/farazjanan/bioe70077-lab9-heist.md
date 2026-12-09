# farazjanan/bioe70077-lab9-heist

## Resumen

The Heist es un agente de aprendizaje por refuerzo entrenado con PPO (Proximal Policy Optimization) mediante la librería stable-baselines3. Lo desarrolla el Dr. Faraz Janan en el Imperial College London como parte de la práctica final del laboratorio 9 de la asignatura BIOE70077. El agente resuelve una tarea concreta de control secuencial: un ladrón debe recoger una llave, robar un diamante y volver a la casilla de salida en una cuadrícula de 19 x 19 sin ser detectado por guardias que patrullan.

No es un modelo de lenguaje ni un transformer: es una política neuronal pequeña (MLP de 2 x 128 unidades ocultas) entrenada durante 3 millones de pasos de entorno en CPU, sin GPU. Su interés es fundamentalmente docente y de investigación en RL: demuestra un ciclo completo de diseño de entorno, shaping de recompensa, entrenamiento paralelo y evaluación reproducible. El repositorio incluye el entorno (`heist_env.py`), el script de entrenamiento, los registros de entrenamiento y un script de carga y ejecución.

El modelo reporta una tasa de éxito del 95 % en una comprobación de 40 intentos con la política final, y del 88 % como tasa reciente durante el entrenamiento. Estas cifras corresponden al mejor de cinco entrenamientos y deben interpretarse con cautela, tal como el propio autor advierte en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (MlpPolicy de stable-baselines3), 2 capas de 128 unidades ocultas, entrenada con PPO |
| Parametros totales | no disponible (pesos en `model/heist_ppo.zip`, 495 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; el entorno es una cuadricula de 19 x 19 con maximo de 120 pasos por intento |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (agente de RL, no procesa lenguaje) |
| Licencia | Codigo: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | `.zip` de stable-baselines3 (`model/heist_ppo.zip`) |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo perceptrón multicapa con dos capas ocultas de 128 unidades, gestionada por la implementación MlpPolicy de stable-baselines3 2.3.2 sobre PyTorch 2.7.1. El algoritmo es PPO con los siguientes hiperparámetros: 16 entornos en paralelo, 256 pasos por entorno, batch de 512, 6 épocas, tasa de aprendizaje 3e-4, gamma 0.99, GAE lambda 0.95 y coeficiente de entropía 0.02. El entrenamiento se realizó en CPU (2 núcleos sobre un nodo AMD EPYC Rome de 128 núcleos, 8 GB de memoria solicitada) con Python 3.11.18 y Gymnasium 0.29.1.

El entorno `HeistEnv` es propio: una cuadrícula de 19 x 19 con guardias, llave, diamante y salida. La recompensa está moldeada (shaping) con una escala de 0.5 y valores por evento: llave 2.0, diamante 10.0, salida 10.0, captura -5.0 y -0.02 por cada movimiento. El 30 % de los intentos de entrenamiento comienzan en una celda y fase aleatorias para favorecer la generalización. Se ejecutaron 3.000.000 de pasos (3.002.368 registrados) en 56.332 intentos, con 42.150 éxitos y 9.592 capturas. El entrenamiento final duró 22 minutos y 45 segundos de walltime en el run mostrado; los otros cuatro runs del lote final tardaron entre 12 y 13 minutos. Antes del lote final hubo unos 35 runs de desarrollo más cortos mientras se corregía el entorno.

## Capacidades

- Navegación en cuadrícula: el agente aprende a moverse por un espacio de 19 x 19 evitando guardias con patrones de patrulla.
- Control secuencial multiobjetivo: debe completar tres subtareas en orden (llave, diamante, salida).
- Planificación temporal: aprende el timing de las patrullas para cruzar zonas vigiladas.
- Generalización parcial: al entrenar con un 30 % de intentos iniciados en celdas y fases aleatorias, la política no depende exclusivamente de la posición inicial.
- Ejecución determinista de política: carga reproducible mediante `load_and_run.py`.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, capacidades multilingües ni modos de razonamiento tipo thinking. Es un agente de RL puro sobre un entorno específico.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de un ciclo de RL (entorno, shaping, PPO, evaluación) para asignaturas universitarias, con logs y configuración incluidos.
- Investigación en reward shaping: la configuración expone la escala de shaping (0.5) y los pesos por evento, lo que permite estudiar el efecto del shaping en la tasa de éxito y en la estabilidad del entrenamiento.
- Estudio de generalización con inicio aleatorio: la fracción de exploración (0.3) y la inicialización en fase aleatoria permiten analizar cómo varía el rendimiento al cambiar la distribución de estados iniciales.
- Benchmark de PPO en entornos de cuadrícula: sirve como referencia para comparar hiperparámetros (n_envs, batch, epochs, entropía) en tareas de navegación con obstáculos dinámicos.
- Reproducción de experimentos: los archivos `experiment_cards.json`, `train_log.csv` y `summary.json` permiten replicar y auditar el entrenamiento en un clúster PBS.
- Base para extensiones: el entorno `heist_env.py` es un punto de partida para añadir guardias con IA, mapas variables u objetivos adicionales en proyectos de RL.
- Demostración de despliegue ligero: el modelo pesa 495 KB y se ejecuta en CPU, lo que facilita integrarlo en demos o notebooks sin infraestructura GPU.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito (politica final) | 95 % (38 de 40 intentos) | Comprobacion de 40 intentos al construir el repositorio |
| Tasa de exito reciente (entrenamiento) | 88 % | Cifra indicada en la pelicula del entrenamiento |
| Exitos / intentos totales | 42.150 / 56.332 | Registro de entrenamiento (3.002.368 pasos) |
| Capturas totales | 9.592 | Registro de entrenamiento |
| Ruta final | 46 movimientos | Pelicula del mejor run |
| Duracion del run mostrado | 22 min 45 s | Walltime PBS en CPU |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo (495 KB) se ejecuta en CPU.
- GPU recomendadas: no aplica; el entrenamiento y la inferencia se hicieron en CPU.
- Cabe en cualquier equipo consumer: cualquier CPU con Python 3.11 y las dependencias de stable-baselines3 es suficiente.
- Opciones de despliegue: carga directa con stable-baselines3 (`PPO.load`) mediante `load_and_run.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma agregada; el run de ejemplo completa un intento en 48 movimientos y la comprobación de 40 intentos se ejecuta con el script incluido.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Heist (farazjanan/bioe70077-lab9-heist) | Agente RL (MLP) | Cuadricula 19 x 19 propia | PPO | Codigo MIT / pesos CC BY 4.0 | Hugging Face |
| stable-baselines3 PPO (referencia) | Implementacion de algoritmo | Cualquiera compatible con Gymnasium | PPO | MIT | GitHub / PyPI |
| CleanRL PPO | Implementacion de algoritmo | Cualquiera compatible con Gymnasium | PPO | MIT | GitHub |

No se dispone de comparativas publicadas frente a otros agentes entrenados especificamente para este entorno, ya que `HeistEnv` es un entorno propio del curso. La comparacion relevante es con implementaciones de referencia de PPO, no con otros modelos entrenados.

## Limitaciones y advertencias

- El run mostrado es el mejor de cinco segun la tasa de éxito final, por lo que sus cifras son optimistas frente a un run tipico.
- La cifra del 95 % proviene de solo 40 intentos, por lo que es una estimacion aproximada con alta incertidumbre estadistica.
- Hubo unos 35 runs de desarrollo mas cortos mientras se corregia el entorno; ninguno se muestra, lo que puede ocultar problemas de estabilidad del entrenamiento.
- El entrenamiento incluyo una recompensa guia (shaping 0.5) y un 30 % de intentos iniciados en celda y fase aleatorias, lo que condiciona el comportamiento aprendido y su comparabilidad.
- El modelo solo funciona en el entorno `HeistEnv` para el que fue entrenado; no generaliza a otros mapas, tamanos de cuadricula ni reglas distintas sin reentrenamiento.
- No procesa lenguaje, no tiene capacidades multilingues ni de razonamiento simbolico general.
- No se ha verificado el modelo exacto de CPU del nodo de entrenamiento.
- Licencia: el codigo es MIT y los pesos CC BY 4.0; el uso comercial de los pesos requiere atribucion a Dr. Faraz Janan, Imperial College London.
- Al ser un artefacto docente, no hay garantias de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-heist
- Repositorio del curso (referenciado en la model card como origen de `experiment_cards.json`): no disponible como URL directa en la informacion proporcionada
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- PyTorch: https://pytorch.org
