# farazjanan/bioe70077-lab9-walker

## Resumen

The Walker es un agente de aprendizaje por refuerzo entrenado para resolver la tarea Walker2d-v4 del entorno MuJoCo, en la que un robot bípedo de dos dimensiones debe mantenerse erguido y avanzar hacia delante. Lo desarrolla el Dr. Faraz Janan, del Imperial College London, como pieza final del laboratorio BIOE70077 (Lab 9), un ejercicio docente orientado a ilustrar el ciclo completo de entrenamiento con Proximal Policy Optimisation (PPO).

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal de tipo perceptrón multicapa (MlpPolicy de stable-baselines3) que mapea observaciones del entorno (posiciones y velocidades articulares, contacto con el suelo) a acciones continuas de control de los actuadores. Se entrenó durante 4 millones de pasos con PPO en CPU (8 núcleos AMD EPYC) en aproximadamente 33 minutos, y alcanza una puntuación de retorno media de 5.191 en cinco episodios de prueba, recorriendo unos 33,5 metros sin caer.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de entrenamiento RL con stable-baselines3, incluye el código de entrenamiento y evaluación, y documenta de forma transparente las condiciones del experimento (hardware, hiperparámetros, semillas y limitaciones). No está pensado para despliegue en producción ni para tareas fuera del simulador Walker2d.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política MLP (perceptrón multicapa) entrenada con PPO; entorno MuJoCo Walker2d-v4 |
| Parametros totales | no disponible (pesos en `model/walker_ppo.zip`, 171 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observación por paso del entorno) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; el artefacto es un checkpoint de stable-baselines3) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Modelo: CC BY 4.0; código: MIT |
| Formato de pesos | Checkpoint de stable-baselines3 (`.zip`) más normalizador de observaciones/recompensas (`.npz`) |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo MLP implementada por `stable-baselines3` (versión 2.3.2) con `MlpPolicy`, que consume el vector de observación del entorno Walker2d-v4 de Gymnasium (versión 0.29.1) y produce acciones continuas. El entrenamiento emplea PPO con 8 entornos paralelos, 1.024 pasos por entorno, tamaño de lote de 256, 10 épocas por actualización, tasa de aprendizaje 3e-4, gamma 0,99, GAE lambda 0,95, clip range 0,2 y coeficiente de entropía 0,0, con semilla 0. Se aplica normalización de observaciones y de recompensas (el fichero `walker_ppo_rms.npz` contiene los estadísticos del normalizador, imprescindibles para reproducir la inferencia).

El entrenamiento se ejecutó en un nodo AMD EPYC (familia Rome, modelo exacto no registrado) con 8 núcleos y 16 GB de memoria solicitados, sin GPU, durante 4 millones de pasos en un tiempo de reloj de 33 min 49 s (bucle de entrenamiento de 1.942 s). Como comparación se entrenó una política SAC durante 700.000 pasos en una Quadro RTX 6000 (1 h 41 min), que obtuvo una puntuación inferior (4.126 frente a 5.191). El autor advierte que una sola ejecución por método y semilla no permite establecer una comparación justa entre algoritmos. El conjunto de datos de entrenamiento es el propio simulador MuJoCo 3.1.2 (generación de experiencias online), no un corpus estático.

## Capacidades

- Control motor continuo en el simulador Walker2d-v4: mantener el equilibrio y avanzar hacia delante.
- Política determinista entrenada con PPO, reproducible mediante `load_and_run.py` con una semilla dada.
- Evaluación estandarizada: el script imprime pasos, retorno, distancia recorrida y si el agente cae.
- Reproducibilidad documentada: hiperparámetros, semilla, hardware y tiempos de entrenamiento registrados en `experiment_cards.json`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento explícito (thinking mode), visión, audio ni generación de texto.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el repositorio como ejemplo completo y reproducible del ciclo entrenamiento-evaluación con PPO y stable-baselines3 en un curso universitario.
- Reproducción de experimentos: ejecutar `python load_and_run.py 1000` para verificar el resultado esperado (1.000 pasos, retorno 5.194,1, 33,6 m, sin caída) y validar la instalación del entorno.
- Comparación de algoritmos: emplear la política PPO y la SAC incluidas como línea base para estudiar diferencias de rendimiento y coste computacional en Walker2d.
- Estudio de normalización de observaciones y recompensas: analizar el efecto del normalizador (`walker_ppo_rms.npz`) sobre la estabilidad del entrenamiento en RL continuo.
- Material para visualizaciones y divulgación: el repositorio incluye datos de rollouts (`film_rollouts.npz`) y resúmenes (`film_summary.json`) para generar animaciones del aprendizaje del walker.
- Punto de partida para transferencia o *fine-tuning*: reutilizar la política como inicialización en variantes del entorno o en experimentos de robustez, siempre dentro del simulador y con validación adicional.
- Referencia de eficiencia en CPU: ilustra cómo un entrenamiento RL de 4 millones de pasos puede completarse en unos 33 minutos sin GPU, útil para planificar recursos en clústeres docentes.

## Benchmarks y rendimiento

| Metrica | PPO (modelo principal) | SAC (comparacion) |
|---|---|---|
| Pasos de entrenamiento | 4.000.000 | 700.000 |
| Semillas | 1 (seed 0) | 1 |
| Puntuacion de prueba (media de 5 episodios) | 5.191 | 4.126 |
| Distancia media | 33,5 m | no disponible |
| Resultado con seed 1000 | 1.000 pasos, retorno 5.194,1, 33,6 m, sin caída | no disponible |
| Hardware de entrenamiento | CPU AMD EPYC, 8 núcleos, sin GPU | 1 Quadro RTX 6000 |
| Tiempo de entrenamiento | 33 min 49 s (PBS walltime) | 1 h 41 min |

No se han publicado resultados de benchmarks estandarizados de RL (por ejemplo, evaluaciones multi-semilla o comparaciones con literatura) en la información disponible.

## Requisitos de hardware

- Inferencia: no requiere GPU; el checkpoint (171 KB) y el normalizador (1 KB) se ejecutan en CPU con Python 3.11, stable-baselines3 2.3.2, Gymnasium 0.29.1 y MuJoCo 3.1.2.
- VRAM estimada: no aplica; consumo de memoria despreciable (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: ninguna imprescindible; cualquier GPU compatible con PyTorch 2.7.1+cu126 puede usarse, pero no aporta ventaja significativa para una MLP pequeña.
- Cabe en cualquier equipo de consumo: portátil convencional o incluso entornos con CPU de gama baja.
- Opciones de despliegue: ejecución directa con `stable-baselines3` mediante `load_and_run.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de artefacto).
- Latencia y throughput: no disponibles de forma explícita; el bucle de entrenamiento de 4 millones de pasos en 8 núcleos EPYC sugiere una inferencia por paso del orden de microsegundos a milisegundos, aunque no se publica una medición específica.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Pasos | Puntuacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The Walker (este modelo) | PPO, MlpPolicy | Walker2d-v4 | 4.000.000 | 5.191 | CC BY 4.0 (modelo), MIT (código) | Hugging Face |
| Walker2d SAC (comparación del autor) | SAC | Walker2d-v4 | 700.000 | 4.126 | no disponible | Incluido como referencia en el repositorio |
| Políticas de referencia de Stable-Baselines3 Zoo | PPO/SAC | Walker2d-v3/v4 | variable | no disponible | MIT | GitHub (SB3 Zoo) |

No se dispone de datos publicados de otros modelos comparables en la información proporcionada; la comparación con SAC procede de una única ejecución por método y no constituye un ranking riguroso.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla y una sola ejecución: no permite estimar la varianza de PPO ni generalizar el resultado a otras ejecuciones.
- La comparación PPO frente a SAC se basa en una única ejecución por método; el propio autor advierte que no es una clasificación justa.
- La política solo funciona en el simulador Walker2d-v4; no se ha probado en otros cuerpos, terrenos o condiciones físicas.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Riesgo de sobreajuste al entorno y a la semilla de evaluación; los resultados pueden variar con cambios en MuJoCo o Gymnasium.
- El modelo exacto de CPU del nodo de entrenamiento no quedó registrado (solo "rome"), lo que limita la reproducibilidad exacta del tiempo de entrenamiento.
- Licencia del modelo CC BY 4.0 (requiere atribución a Dr. Faraz Janan, Imperial College London); el código es MIT. Verificar condiciones antes de uso comercial o derivados.
- No apto para producción fuera de contextos educativos, de investigación o de simulación controlada.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-walker
- Repositorio del curso (referenciado en la model card, `experiment_cards.json`): no disponible como URL directa en la información proporcionada
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium (Walker2d-v4): https://gymnasium.farama.org/environments/mujoco/walker2d/
- MuJoCo: https://mujoco.org/
- Stable-Baselines3 Zoo: https://github.com/DLR-RM/rl-baselines3-zoo
- Imperial College London, BIOE70077: no disponible como URL directa en la información proporcionada
