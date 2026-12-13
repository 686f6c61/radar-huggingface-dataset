# farazjanan/bioe70077-lab9-walker

## Resumen

The Walker es un agente de aprendizaje por refuerzo entrenado para resolver la tarea Walker2d-v4 de MuJoCo, un entorno de control continuo en el que un robot bípedo de dos dimensiones debe mantenerse erguido y avanzar. El modelo ha sido desarrollado por Faraz Janan, del Imperial College London, como parte de la sesión final del laboratorio BIOE70077, y se distribuye públicamente en Hugging Face junto con el código de entrenamiento y evaluación.

El agente se entrenó con Proximal Policy Optimisation (PPO) mediante la librería stable-baselines3, con una política de perceptrón multicapa (MlpPolicy) y normalización de observaciones y recompensas. El entrenamiento se ejecutó durante 4 millones de pasos en un nodo de CPU AMD EPYC Rome de 128 núcleos, sin GPU, con un tiempo de cómputo de 33 minutos y 49 segundos. El resultado es un agente que alcanza una puntuación media de 5.191 en cinco episodios de prueba y recorre unos 33,5 metros en simulación.

El interés de esta publicación es fundamentalmente didáctico y reproducible: ilustra el ciclo completo de entrenamiento, evaluación y empaquetado de un agente de RL, con registros de experimentos trazables y una comparación preliminar frente a SAC. No es un modelo de lenguaje ni un sistema de propósito general; su ámbito de aplicación está estrictamente limitado al entorno simulado Walker2d.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política MLP (perceptrón multicapa) sobre observaciones continuas, entrenada con PPO (stable-baselines3) |
| Parámetros totales | no disponible (el archivo del modelo ocupa 171 KB; no se declara el recuento de parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de control continuo, no modelo de lenguaje) |
| Tipos de cuantización | no aplica |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Modelo: CC BY 4.0; código: MIT |
| Formato de pesos | `.zip` de stable-baselines3 (`model/walker_ppo.zip`) más estadísticas de normalización en `.npz` (`model/walker_ppo_rms.npz`) |

## Arquitectura y entrenamiento

El agente emplea una política de tipo MLP que mapea el vector de observación del entorno Walker2d-v4 (posiciones y velocidades de las articulaciones del bípedo) a acciones continuas de control de los actuadores. El algoritmo es PPO con los siguientes hiperparámetros: 8 entornos paralelos, 1.024 pasos por entorno, tamaño de lote de 256, 10 épocas por actualización, tasa de aprendizaje de 0,0003, factor de descuento gamma de 0,99, lambda GAE de 0,95, rango de recorte de 0,2 y coeficiente de entropía de 0,0. Se aplicó normalización de observaciones y recompensas (archivo `walker_ppo_rms.npz`).

El entrenamiento se realizó en un único proceso con semilla 0, durante 4 millones de pasos, en un nodo AMD EPYC Rome de 128 núcleos con 16 GB de memoria solicitada y sin GPU. La ejecución completa duró 33 minutos y 49 segundos de tiempo de pared en PBS (bucle de entrenamiento de 1.942 segundos). Como comparación, se entrenó un agente SAC durante 700.000 pasos en una GPU Quadro RTX 6000 con un tiempo de 1 hora y 41 minutos; PPO obtuvo una puntuación final de 5.191 frente a 4.126 de SAC, aunque el autor advierte que una sola ejecución por método no permite un ranking justo. El software utilizado fue Python 3.11.18, PyTorch 2.7.1+cu126, Gymnasium 0.29.1, MuJoCo 3.1.2 y stable-baselines3 2.3.2.

## Capacidades

- Control motor continuo en el entorno simulado Walker2d-v4: mantener el equilibrio y avanzar en línea recta.
- Política determinista entrenada para un único cuerpo y una única superficie simulada.
- Evaluación reproducible mediante el script `load_and_run.py`, que ejecuta un episodio con semilla configurable e imprime pasos, retorno, distancia y si el agente cae.
- Registro completo de artefactos de entrenamiento: `train_log.csv`, `film_summary.json`, `film_rollouts.npz` y `meta.json`.
- Comparación documentada frente a SAC en el mismo entorno.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües, por no ser un modelo de lenguaje.
- No dispone de modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo de entrenamiento PPO con stable-baselines3, desde la definición del entorno hasta la evaluación, con todos los hiperparámetros y registros disponibles para su reproducción en clase.
- Reproducción de experimentos: los archivos `train_log.csv` y `film_summary.json` permiten reconstruir la curva de aprendizaje y verificar la puntuación en cada punto de control guardado, útil para prácticas de análisis de resultados.
- Punto de partida para ajuste fino: un investigador puede cargar `walker_ppo.zip` como política inicial y continuar el entrenamiento con más pasos o distintas semillas para estudiar la varianza de PPO en Walker2d.
- Comparación de algoritmos: el par PPO/SAC documentado en la model card permite diseñar experimentos controlados que comparen ambos métodos con múltiples semillas y presupuestos de cómputo equivalentes.
- Demostraciones visuales de RL: el archivo `film_rollouts.npz` contiene trayectorias grabadas que pueden renderizarse para generar vídeos o figuras de una política que camina, útiles en presentaciones y material divulgativo.
- Pruebas de infraestructura de simulación: al ejecutarse solo en CPU (sin GPU), el modelo es adecuado para validar instalaciones de MuJoCo, Gymnasium y stable-baselines3 en entornos con recursos limitados antes de escalar a tareas mayores.
- Referencia para evaluación de robustez: dado que el autor advierte que la política solo funciona en Walker2d, puede emplearse como caso base para medir la degradación al transferir políticas a cuerpos o terrenos modificados.

## Benchmarks y rendimiento

| Métrica | PPO (modelo publicado) | SAC (comparación) |
|---|---|---|
| Pasos de entrenamiento | 4.000.000 | 700.000 |
| Semillas | 1 (seed 0) | 1 |
| Puntuación media en test (5 episodios) | 5.191 | 4.126 |
| Retorno en episodio con semilla 1000 | 5.194,1 | no disponible |
| Distancia recorrida (media de test) | 33,5 m | no disponible |
| Distancia en episodio semilla 1000 | 33,6 m | no disponible |
| Caída en episodio semilla 1000 | No | no disponible |
| Tiempo de entrenamiento | 33 min 49 s (CPU) | 1 h 41 min (GPU Quadro RTX 6000) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU: el agente es una MLP de 171 KB y puede ejecutarse en cualquier CPU moderna con Python 3.11 y las dependencias del repositorio.
- VRAM estimada para inferencia: no requiere GPU; el consumo de memoria es despreciable (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: ninguna imprescindible. Para reentrenamiento, el autor usó una Quadro RTX 6000 en el caso de SAC y un nodo AMD EPYC Rome de 128 núcleos para PPO.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla.
- Opciones de despliegue: ejecución directa con `python load_and_run.py 1000` tras instalar `requirements.txt`; no se contemplan servidores de inferencia como vLLM, TGI u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el bucle de entrenamiento de 4 millones de pasos se completó en 1.942 segundos en CPU, lo que da una referencia aproximada para el coste de cómputo del entrenamiento, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Pasos de entrenamiento | Puntuación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The Walker (este modelo) | PPO, MLP | Walker2d-v4 | 4.000.000 | 5.191 | CC BY 4.0 (modelo), MIT (código) | Hugging Face |
| Walker PPO de comparación (mismo autor) | SAC, MLP | Walker2d-v4 | 700.000 | 4.126 | no disponible | Referenciado en la model card, no publicado como artefacto separado |
| Políticas de referencia de stable-baselines3 RL Zoo | PPO, MLP | Walker2d-v3/v4 | variable | no disponible en la información proporcionada | MIT | Repositorio RL Zoo |
| Otros agentes de la literatura en Walker2d | PPO/SAC/TD3 | Walker2d | variable | no disponible en la información proporcionada | variable | Publicaciones académicas |

La comparación cuantitativa directa con alternativas externas no está disponible en la información proporcionada; el único contraste documentado es el interno PPO frente a SAC.

## Limitaciones y advertencias

- Una sola ejecución con una sola semilla (seed 0): el resultado no permite estimar la varianza de PPO entre ejecuciones ni establecer un ranking fiable frente a SAC.
- La comparación PPO/SAC usa presupuestos de pasos distintos (4 millones frente a 700.000), por lo que no es una comparación controlada de algoritmos.
- La política solo funciona en la tarea simulada Walker2d y no se ha probado en otros cuerpos, terrenos ni condiciones físicas.
- No es un modelo de lenguaje: no genera texto, no razona simbólicamente y no admite tool calling ni agentes multi-paso.
- No se han documentado sesgos sociales ni riesgos de alucinación, al no tratarse de un sistema generativo de texto.
- El uso comercial está permitido bajo CC BY 4.0 para los pesos del modelo y MIT para el código, con obligación de atribución a Faraz Janan, Imperial College London.
- El autor señala que no pudo verificar el modelo exacto de CPU del nodo cx3-4-17 (PBS solo indica "rome"), lo que limita la reproducibilidad exacta del entorno de cómputo.
- El repositorio tiene un uso muy bajo (38 descargas, 0 likes) y no cuenta con validación externa por parte de la comunidad.
- No debe emplearse como base para aplicaciones de robótica real sin una validación exhaustiva y un reentrenamiento específico del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-walker
- Entorno Walker2d-v4 (Gymnasium): https://gymnasium.farama.org/environments/mujoco/walker2d/
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- Documentación de PPO en stable-baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- MuJoCo: https://mujoco.org/
- Imperial College London: https://www.imperial.ac.uk/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia MIT: https://opensource.org/licenses/MIT
