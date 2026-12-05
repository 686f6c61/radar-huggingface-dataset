# farazjanan/bioe70077-lab9-walker

## Resumen

The Walker es un agente de aprendizaje por refuerzo entrenado para resolver la tarea Walker2d-v4 de MuJoCo, un entorno de control continuo en el que un robot bípedo de dos dimensiones debe mantenerse erguido y avanzar. El modelo ha sido desarrollado por el Dr. Faraz Janan, del Imperial College London, como parte del laboratorio BIOE70077 (Lab 9), un ejercicio docente de la asignatura. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política neuronal entrenada con Stable-Baselines3 que mapea observaciones del entorno a acciones de control articular.

La política se entrenó con Proximal Policy Optimization (PPO) durante 4 millones de pasos, con una arquitectura MLP (perceptrón multicapa) propia de Stable-Baselines3 y normalización de observaciones y recompensas. El entrenamiento se ejecutó únicamente en CPU (8 núcleos de un nodo AMD EPYC Rome) en poco menos de 34 minutos de tiempo de pared. El resultado es un agente que alcanza una recompensa de retorno de 5.191 de media en cinco episodios de prueba, con una distancia recorrida de aproximadamente 33,5 metros.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL (entorno, entrenamiento, evaluación, carga y ejecución) y como material didáctico para estudiantes. No está pensado para producción ni para aplicaciones fuera del simulador. Conviene señalar que la model card indica que los pesos y el código se suben en un segundo paso de publicación; hasta que aparezcan en la lista de ficheros, los pasos de carga y ejecución no pueden completarse.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política MLP (Stable-Baselines3 MlpPolicy) para RL, sin arquitectura de lenguaje |
| Parámetros totales | no disponible (pesos en `model/walker_ppo.zip`, 171 KB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observaciones de dimensión fija) |
| Tipos de cuantización | no disponible (no aplica a políticas RL) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 para los pesos del modelo; MIT para el código |
| Formato de pesos | ZIP de Stable-Baselines3 (`walker_ppo.zip`) más normalizador en NPZ (`walker_ppo_rms.npz`) |

## Arquitectura y entrenamiento

La política es una red neuronal MLP definida por Stable-Baselines3 (versión 2.3.2) que recibe las observaciones del entorno Walker2d-v4 de Gymnasium (MuJoCo 3.1.2) y emite acciones continuas de control articular. Se aplicó normalización de observaciones y recompensas mediante un normalizador de media y desviación típica guardado aparte (`walker_ppo_rms.npz`). El entrenamiento usó PPO con 8 entornos vectorizados, 1.024 pasos por entorno, tamaño de lote 256, 10 épocas por actualización, tasa de aprendizaje 0,0003, gamma 0,99, GAE lambda 0,95, clip range 0,2 y coeficiente de entropía 0,0, con semilla 0.

El entrenamiento se ejecutó el 4 de diciembre de 2026 en un nodo AMD EPYC Rome (8 núcleos solicitados, 16 GB de memoria, sin GPU), con un tiempo de pared de 33 minutos y 49 segundos (bucle de entrenamiento de 1.942 segundos). Se realizó una única ejecución de PPO con una sola semilla. Como comparación se entrenó también SAC durante 700.000 pasos en una Quadro RTX 6000 (1 h 41 min), obteniendo una puntuación de prueba inferior (4.126 frente a 5.191), aunque el autor advierte que una ejecución de cada método no constituye una comparación justa. El stack de software fue Python 3.11.18, PyTorch 2.7.1+cu126, NumPy 1.24.4, Gymnasium 0.29.1 y MuJoCo 3.1.2.

## Capacidades

- Control continuo de un robot bípedo simulado en la tarea Walker2d-v4: mantener el equilibrio y avanzar hacia delante.
- Política determinista entrenada para un entorno concreto, con observaciones y acciones de dimensión fija.
- Carga y ejecución mediante el script `load_and_run.py`, que reproduce un episodio con semilla configurable (por defecto 1000).
- Evaluación reproducible: el autor documenta el resultado esperado para la semilla 1000 (1.000 pasos, retorno 5.194,1, distancia 33,6 m, sin caída).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los agentes basados en LLM.
- No incluye modo de pensamiento ni etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de un pipeline PPO con Stable-Baselines3, desde el entrenamiento hasta la evaluación, para estudiantes del curso BIOE70077.
- Reproducción de experimentos: investigadores pueden cargar `walker_ppo.zip` y ejecutar `load_and_run.py` con distintas semillas para verificar la estabilidad de la política entrenada.
- Comparación de algoritmos: el par PPO/SAC documentado permite estudiar diferencias de rendimiento y coste computacional entre ambos métodos en un mismo entorno.
- Análisis de curvas de aprendizaje: el fichero `data/train_log.csv` y `data/film_summary.json` permiten estudiar la evolución del retorno a lo largo de los checkpoints guardados.
- Visualización y divulgación: los datos de `data/film_rollouts.npz` y el resumen del vídeo permiten generar animaciones del caminante para materiales docentes o demostraciones.
- Punto de partida para experimentos de RL: la política puede servir como línea base para probar variantes (otras semillas, hiperparámetros, entornos similares) en trabajos académicos.
- Pruebas de infraestructura de RL: al entrenarse solo en CPU, es útil para validar entornos de ejecución sin GPU en clústeres docentes.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del propio autor, medidos en el entorno Walker2d-v4:

| Métrica | PPO (4M pasos, semilla 0) | SAC (700k pasos) |
|---|---|---|
| Retorno medio en prueba (5 episodios) | 5.191 | 4.126 |
| Distancia media recorrida | 33,5 m | no disponible |
| Retorno en semilla 1000 | 5.194,1 | no disponible |
| Distancia en semilla 1000 | 33,6 m | no disponible |
| Pasos en semilla 1000 | 1.000 | no disponible |
| Caída en semilla 1000 | No | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- Inferencia en CPU: suficiente para ejecutar la política; el entrenamiento se realizó con 8 núcleos de un AMD EPYC Rome y 16 GB de memoria.
- GPU: no necesaria para la inferencia; el entrenamiento de PPO se hizo sin GPU. La comparación con SAC usó una Quadro RTX 6000.
- Cabe en cualquier GPU consumer, e incluso en CPU, dado el reducido tamaño de los pesos (171 KB).
- Despliegue: carga mediante Stable-Baselines3 y el script `load_and_run.py`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del simulador MuJoCo y del hardware, no del modelo en sí.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Retorno de prueba | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Walker (este modelo) | PPO, 4M pasos | Walker2d-v4 | 5.191 | CC BY 4.0 (pesos) / MIT (código) | Hugging Face |
| Comparación SAC del autor | SAC, 700k pasos | Walker2d-v4 | 4.126 | no disponible | Referenciada en la model card |
| Políticas de referencia de Stable-Baselines3 | PPO/SAC | Walker2d-v4 | no disponible | MIT | Repositorio de SB3 |

No se dispone de comparaciones con otras políticas publicadas para Walker2d en la información proporcionada; los datos de referencia de la literatura (por ejemplo, los resultados de RL Zoo) no se han incluido aquí para no inventar cifras.

## Limitaciones y advertencias

- Una única ejecución de PPO con una sola semilla: el resultado no permite estimar la varianza entre ejecuciones ni establecer rankings fiables frente a otros métodos.
- La comparación con SAC se basa en una ejecución de cada método, por lo que el autor la califica explícitamente como no concluyente.
- La política solo funciona en la tarea simulada Walker2d-v4; no se ha probado en otros cuerpos, terrenos ni condiciones.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento, código o visión.
- Riesgo de sobreajuste al entorno y a la semilla de entrenamiento; el comportamiento fuera de la distribución de observaciones no está garantizado.
- La model card advierte que los pesos y el código se suben en un segundo paso de publicación; hasta que aparezcan en la lista de ficheros, los pasos de carga y ejecución no pueden completarse.
- Licencia: los pesos están bajo CC BY 4.0, lo que exige atribución (Dr. Faraz Janan, Imperial College London); el código está bajo MIT. Verificar ambas licencias antes de cualquier uso derivado.
- No se documentan sesgos sociales ni de otro tipo, dado que no es un modelo generativo; el principal caveat es la falta de validación estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-walker
- Repositorio del curso BIOE70077 (referenciado en la model card, sin URL directa disponible): no disponible
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium: https://gymnasium.farama.org/
- MuJoCo: https://mujoco.org/
- Documentación de Walker2d-v4: https://gymnasium.farama.org/environments/mujoco/walker2d/
- Paper de PPO: https://arxiv.org/abs/1707.06347
- Paper de SAC: https://arxiv.org/abs/1801.01290
