# farazjanan/bioe70077-lab9-race

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de cinco agentes de aprendizaje por refuerzo profundo entrenados sobre el entorno HalfCheetah-v4 de MuJoCo con la librería Stable-Baselines3. Lo publica Faraz Janan (Imperial College London) como material del laboratorio 9 del curso BIOE70077, y su finalidad es didáctica: comparar el comportamiento de cinco algoritmos de RL (SAC, TD3, DDPG, PPO y A2C) bajo un mismo presupuesto de entrenamiento de 300.000 pasos y tres semillas por algoritmo.

El artefacto principal es un conjunto de políticas entrenadas (ficheros `.zip` de Stable-Baselines3) que se cargan con `load_and_run.py` para reproducir una carrera de 15 segundos sobre una pista de 50 metros. Cada algoritmo incluye la semilla mediana según la puntuación final de test, de modo que los resultados mostrados son representativos y no los mejores casos.

Es relevante como ejemplo reproducible de experimentación en RL: documenta hiperparámetros, hardware, tiempos de entrenamiento y resultados por semilla, y explicita sus propias limitaciones. No es un modelo fundacional ni un modelo de propósito general; su valor está en la comparación controlada de algoritmos y en la trazabilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de aprendizaje por refuerzo profundo (redes neuronales MLP) entrenadas con SAC, TD3, DDPG, PPO y A2C sobre Stable-Baselines3 |
| Parametros totales | No disponible (el tamaño de los ficheros de pesos va de 120 KB a 6,28 MB según el algoritmo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; el entorno HalfCheetah-v4 usa observaciones de estado por paso, no contexto textual |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en formato `.zip` nativo de Stable-Baselines3 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Código: MIT; ficheros de modelos: CC BY 4.0 |
| Formato de pesos | `.zip` (formato de guardado de Stable-Baselines3, serialización de PyTorch) |

## Arquitectura y entrenamiento

Cada agente es una política neuronal entrenada con un algoritmo distinto de Stable-Baselines3 2.3.2 sobre el entorno HalfCheetah-v4 de MuJoCo (gymnasium 0.29.1, mujoco 3.1.2). Se usaron los valores por defecto de la librería salvo tres ajustes: PPO con `n_steps` 2048 y batch 64, A2C con `n_steps` 8, y TD3 y DDPG con ruido gaussiano de acción de 0,1. El presupuesto fue de 300.000 pasos por ejecución, con 15 ejecuciones en total (5 algoritmos × 3 semillas).

El entrenamiento se realizó el 4 de diciembre de 2026. SAC, TD3 y DDPG se entrenaron en una NVIDIA Quadro RTX 6000 (24 GB) con 4 núcleos y 16 GB de RAM; PPO y A2C, solo en CPU (4 núcleos de un AMD EPYC Rome) con 16 GB. Los tiempos de las ejecuciones mostradas fueron: SAC 41,6 min, TD3 23,3 min, DDPG 24,1 min, PPO 5,6 min y A2C 4,4 min, con unas 70 minutos de reloj en total. El entorno de software fue Python 3.11.18, PyTorch 2.7.1+cu126 y NumPy 1.24.4.

La innovación metodológica no está en la arquitectura (son políticas estándar), sino en la selección de la semilla mediana por puntuación final de test para cada algoritmo, lo que evita el sesgo de reportar el mejor caso. La carrera se ejecuta desde la semilla de reset 2000 con una meta a 50 m.

## Capacidades

- Control motor continuo en el entorno HalfCheetah-v4: locomoción bípeda simulada con acciones continuas.
- Políticas entrenadas específicamente para la tarea; no generalizan a otros entornos sin reentrenamiento.
- Reproducción determinista de la carrera mediante `load_and_run.py` con el argumento del algoritmo (`sac`, `td3`, `ddpg`, `ppo` o `a2c`).
- Comparación de cinco familias de algoritmos bajo un mismo presupuesto de pasos.
- Registro de resultados por semilla en `data/film_race_results.json`.
- Sin soporte de tool calling, agentes multi-paso, multilingüismo, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el repositorio sirve como ejemplo completo y reproducible de entrenamiento y evaluación de cinco algoritmos con Stable-Baselines3, incluyendo registros de entrenamiento y resultados por semilla.
- Comparación controlada de algoritmos: permite analizar cómo rinden SAC, TD3, DDPG, PPO y A2C con el mismo presupuesto (300.000 pasos) y las mismas condiciones de evaluación, útil para discutir el coste muestral de cada método.
- Reproducción de experimentos: `load_and_run.py` carga una política y ejecuta un episodio, lo que facilita verificar los resultados publicados (por ejemplo, 84,0 m para SAC en 15 s).
- Base para prácticas de ajuste de hiperparámetros: los scripts y registros permiten modificar `n_steps`, batch o ruido y observar el efecto en la distancia recorrida.
- Demostración de selección por semilla mediana: ejemplifica una práctica metodológica rigurosa al reportar la semilla mediana en lugar del mejor resultado.
- Punto de partida para transferencia o comparación con otros entornos MuJoCo: las políticas y el pipeline de entrenamiento pueden reutilizarse como referencia en experimentos con otros entornos de control continuo.

## Benchmarks y rendimiento

Resultados de la carrera de 15 s desde la semilla de reset 2000, con meta a 50 m (datos de la model card):

| Algoritmo | Semilla mostrada | Distancia en 15 s | Tiempo hasta 50 m |
|---|---|---|---|
| SAC | 1 | 84,0 m | 9,5 s |
| TD3 | 3 | 59,9 m | 12,8 s |
| DDPG | 2 | 51,6 m | 14,5 s |
| PPO | 2 | 17,1 m | No alcanza |
| A2C | 2 | 11,3 m | No alcanza |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan entre 120 KB y 6,28 MB, por lo que cualquier GPU con unos pocos cientos de MB libres es suficiente.
- GPU recomendadas: no requiere GPU para inferencia; puede ejecutarse en CPU. Para entrenamiento, la model card usó una NVIDIA Quadro RTX 6000 (24 GB) para SAC, TD3 y DDPG.
- Cabe en cualquier GPU de consumo (por ejemplo, GTX 1060 o superior) e incluso en CPU.
- Opciones de despliegue: carga directa con Stable-Baselines3 en Python 3.11; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; los tiempos de entrenamiento reportados van de 4,4 min (A2C) a 41,6 min (SAC) para 300.000 pasos.

## Comparativa con modelos similares

| Modelo | Algoritmos | Entorno | Presupuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| farazjanan/bioe70077-lab9-race | SAC, TD3, DDPG, PPO, A2C | HalfCheetah-v4 | 300.000 pasos × 3 semillas | MIT (código), CC BY 4.0 (modelos) | Hugging Face |
| Stable-Baselines3 RL Zoo | Múltiples (incluye SAC, TD3, PPO, A2C) | Varios entornos MuJoCo | Configuraciones variables, típicamente 1M de pasos | MIT | GitHub |
| CleanRL | Múltiples | Varios entornos | Configuraciones variables | MIT | GitHub |

La comparativa con otros repositorios de referencia es cualitativa: no se dispone de resultados numéricos comparables en la información proporcionada para establecer una tabla de rendimiento cruzada.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido: 300.000 pasos y tres semillas; PPO y A2C suelen necesitar más pasos, por lo que la clasificación solo es válida para este presupuesto y no constituye un ranking general de los métodos.
- Las políticas están especializadas en HalfCheetah-v4 y no generalizan a otros entornos sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Condiciones de entrenamiento heterogéneas: SAC, TD3 y DDPG se entrenaron en GPU y PPO y A2C en CPU, lo que puede influir en los tiempos pero no en la calidad de las políticas.
- El modelo exacto de CPU no pudo verificarse según la propia model card.
- Riesgo de sobreinterpretación de los resultados: la carrera de 15 s es una demostración cualitativa, no una evaluación exhaustiva.
- Licencia: el código es MIT y los pesos CC BY 4.0, lo que permite uso comercial con atribución a Faraz Janan, Imperial College London; conviene revisar los términos de MuJoCo y gymnasium para uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-race
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Documentación de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Entorno HalfCheetah-v4 (Gymnasium): https://gymnasium.farama.org/environments/mujoco/half_cheetah/
- MuJoCo: https://mujoco.org/
- Faraz Janan, Imperial College London: https://www.imperial.ac.uk/people/f.janan
