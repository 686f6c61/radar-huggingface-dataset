# farazjanan/bioe70077-lab9-escape

## Resumen

"The Escape" es una pequena red de politica (policy network) entrenada con PPO en PyTorch para resolver un entorno gridworld propio llamado EscapeEnv, en el que un agente debe encontrar una llave, abrir una puerta y llegar a la Queen's Tower. El modelo no recibe el mapa como entrada: solo observa la celda en la que se encuentra y si porta la llave, lo que lo convierte en un ejemplo de aprendizaje por refuerzo con observaciones parciales.

El proyecto forma parte de la practica BIOE70077 Lab 9 del Imperial College London, con autoría de Faraz Janan. Su relevancia es fundamentalmente docente y metodologica: documenta de forma trazable un pipeline completo de RL (entorno, entrenamiento, checkpoints, rollouts y evaluacion) con registro de hiperparametros, tiempos y hardware empleados.

El modelo es muy ligero (actor y critico de 2 x 128 unidades tanh, ficheros de pesos de 1,32 MB cada uno) y se entreno en CPU en apenas 52,4 segundos de bucle de entrenamiento, lo que lo hace adecuado como referencia reproducible para experimentos de RL, no como modelo de lenguaje ni como sistema de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica actor-critica (MLP de 2 capas x 128 unidades tanh) para RL con PPO |
| Parametros totales | no disponible (ficheros de pesos de 1,32 MB cada uno) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observacion por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Codigo: MIT; pesos del modelo: CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`escape_ppo_final.pt`, `escape_ppo_update0.pt`, `escape_ppo_update25.pt`) |

## Arquitectura y entrenamiento

Se trata de un agente de aprendizaje por refuerzo con arquitectura actor-critica implementada como perceptron multicapa de 2 capas de 128 unidades con activacion tanh. El algoritmo de entrenamiento es PPO escrito desde cero en PyTorch, con objetivo recortado (clipped objective) y GAE (Generalized Advantage Estimation). No se utilizo ninguna libreria de RL: el codigo de entrenamiento es propio. Durante el entrenamiento se anadio una recompensa guia de tipo potential-based (basada en potencial) para orientar el progreso hacia la llave y despues hacia la torre; esta recompensa guia solo se usa en entrenamiento y las puntuaciones reportadas corresponden a la recompensa real del entorno.

El entorno, EscapeEnv, es un gridworld de 24 x 24 con llave, puerta y torre, definido en `env.py`. La configuracion de entrenamiento fue: 16 entornos paralelos, 128 pasos de rollout, 150 actualizaciones, 4 epocas por actualizacion, minibatch de 256, gamma 0,99, GAE lambda 0,95, clip 0,2, coeficiente de entropia 0,02, coeficiente de valor 0,5, tasa de aprendizaje de 5e-4 con decaimiento lineal hasta 1e-4 y recorte de gradiente de 0,5, con semilla 0. Se ejecutaron 307.200 pasos en total, en una unica ejecucion. El entrenamiento se realizo el 4 de diciembre de 2026 en CPU (4 nucleos solicitados en un nodo AMD EPYC Rome de 128 nucleos, sin GPU), con 2 minutos y 2 segundos de walltime PBS y 52,4 segundos de bucle de entrenamiento. Software: Python 3.11.18, PyTorch 2.7.1+cu126 y NumPy 1.24.4.

## Capacidades

- Navegacion en un gridworld de 24 x 24 con observaciones parciales: el agente solo ve la celda en la que esta y si lleva la llave.
- Resolucion secuencial de una tarea de tres fases: encontrar la llave, abrir la puerta y alcanzar la Queen's Tower.
- Politica determinista al seleccionar la accion mas probable en cada paso (segun el script `load_and_run.py`).
- Evaluacion reproducible mediante checkpoints intermedios (`update0`, `update25`, `final`) y rollouts guardados en `data/film_rollouts.json`.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni soporte multilingue: no es un modelo de lenguaje.
- No dispone de modo de pensamiento ni de capacidades de agente mas alla del bucle de control del entorno.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio permite a estudiantes reproducir un entrenamiento PPO completo desde cero en CPU en menos de un minuto de computo, con hiperparametros y semilla documentados.
- Experimentos de comparacion de algoritmos: el entorno EscapeEnv y el pipeline de entrenamiento sirven como banco de pruebas para sustituir PPO por otros algoritmos (DQN, A2C, SAC) y medir diferencias de convergencia.
- Estudio de recompensas guia: al usar una recompensa potential-based solo en entrenamiento, el modelo es un caso practico para analizar shaping de recompensas y su efecto en la politica final.
- Analisis de generalizacion y sobreajuste: con una unica semilla y un unico mapa fijo, el modelo sirve como ejemplo de evaluacion honesta de limites (no se ha probado en otros mapas ni con otras semillas).
- Reproduccion de experimentos y trazabilidad: los registros de entrenamiento (`data/train_log.csv`, `experiment_cards.json`) permiten auditar tiempos, hardware y resultados, util en asignaturas de metodologia cientifica.
- Integracion en entornos de simulacion propios: el codigo de `env.py` y `train.py` puede adaptarse a gridworlds con tareas similares (recoger objeto, abrir puerta, alcanzar objetivo) para prototipar agentes de control discreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos resultados reportados son del propio entorno: la politica final escapa en 63 pasos, con 0 colisiones y una puntuacion de 10,87; la politica de la actualizacion 25 escapa en 173 pasos; las politicas de las actualizaciones 0 y 25 no escapan al seleccionar siempre la accion mas probable (los episodios mostrados en la pelicula para esas politicas fueron muestreados y estan guardados en `data/film_rollouts.json`).

## Requisitos de hardware

- Inferencia en CPU: el modelo se carga y ejecuta sin GPU; el autor indica que el entrenamiento se hizo en CPU con 4 nucleos y 8 GB de memoria solicitados.
- VRAM estimada para inferencia: no aplica en la practica; los pesos ocupan 1,32 MB por checkpoint y la red es un MLP de 2 x 128 unidades.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 4090) es innecesaria para este tamano de red.
- Cabe en cualquier GPU consumer y en CPU de gama baja.
- Opciones de despliegue: ejecucion directa con PyTorch mediante `python load_and_run.py final` tras instalar `requirements.txt` (Python 3.11). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma sistematica; el entrenamiento completo (307.200 pasos) tardo 52,4 segundos de bucle en CPU, lo que da una referencia aproximada del coste computacional del entorno y la politica.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (agentes PPO para gridworlds docentes) con los que establecer una comparativa de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Una unica ejecucion con una unica semilla (seed 0) sobre un unico mapa fijo: no existe comparacion entre semillas ni evaluacion en otros mapas.
- La politica se entreno con una recompensa guia potential-based que no esta presente en la evaluacion; las puntuaciones reportadas son las reales del entorno, pero el comportamiento puede depender de ese shaping durante el entrenamiento.
- Las politicas intermedias (`update0`, `update25`) no escapan cuando se selecciona siempre la accion mas probable; solo la politica final lo hace en la comprobacion documentada.
- Riesgo de sobreajuste al mapa concreto de EscapeEnv: el autor declara explicitamente que la politica no se ha probado en ningun otro mapa.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal, y no tiene capacidades de generacion de texto, codigo, vision ni multilingues.
- Datos no verificables: el modelo exacto de CPU del nodo no se leyo de los registros.
- Licencia: el codigo es MIT y los pesos son CC BY 4.0; el uso comercial de los pesos esta permitido con atribucion a Faraz Janan, Imperial College London, pero conviene revisar las condiciones de CC BY 4.0 para obras derivadas.
- El repositorio tiene un tamano de 0,8 GB, muy superior al de los ficheros de pesos (1,32 MB cada uno), por lo que parte del contenido del repositorio no esta detallado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-escape
- Repositorio del curso con `experiment_cards.json`: no disponible (mencionado en la model card sin URL)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
