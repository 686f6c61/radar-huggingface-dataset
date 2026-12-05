# farazjanan/bioe70077-lab9-race

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de cinco agentes de aprendizaje por refuerzo entrenados con stable-baselines3 sobre el entorno HalfCheetah-v4 de MuJoCo. Lo desarrolla el Dr. Faraz Janan (Imperial College London) como parte del laboratorio BIOE70077 Lab 9, y su propósito es didáctico: ilustrar una carrera de 15 segundos entre cinco algoritmos (SAC, TD3, DDPG, PPO y A2C) entrenados cada uno durante 300.000 pasos.

El interés practico esta en la reproducibilidad: se publican los pesos del seed mediano de cada algoritmo, los logs de entrenamiento, el codigo de entrenamiento y un script de carga y ejecucion. No hay arquitectura de lenguaje, ni tokenizador, ni contexto textual; el artefacto es una politica neuronal que mapea observaciones del entorno HalfCheetah a acciones continuas.

Es relevante como material de referencia para quien quiera comparar el comportamiento de algoritmos de RL con un presupuesto fijo de pasos (300.000) y tres semillas, y como ejemplo de empaquetado limpio de resultados experimentales. La model card advierte que los pesos y el codigo se suben en un segundo paso de publicacion, por lo que la reproducibilidad completa depende de que ese segundo upload se haya completado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (stable-baselines3); no es un transformer ni un LLM |
| Parametros totales | No disponible (los pesos varian por algoritmo; tamano de fichero entre 120 KB y 6,28 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el entorno HalfCheetah-v4 no es textual) |
| Tipos de cuantizacion | No disponible (pesos en formato .zip de stable-baselines3) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Codigo: MIT; pesos en model/: CC BY 4.0 |
| Formato de pesos | .zip de stable-baselines3 (a2c_seed2.zip, ddpg_seed2.zip, ppo_seed2.zip, sac_seed1.zip, td3_seed3.zip) |

## Arquitectura y entrenamiento

Cada agente es una politica de RL entrenada con un algoritmo distinto de stable-baselines3 2.3.2 sobre HalfCheetah-v4 (gymnasium 0.29.1, mujoco 3.1.2, torch 2.7.1+cu126, python 3.11.18). Se usaron los valores por defecto de stable-baselines3 salvo PPO (n_steps 2048, batch 64), A2C (n_steps 8) y TD3/DDPG (ruido gaussiano de accion 0.1). Se entrenaron 15 ejecuciones en total: 5 algoritmos x 3 semillas (1, 2, 3), con 300.000 pasos por ejecucion.

El hardware fue heterogeneo: PPO y A2C se entrenaron solo en CPU (4 nucleos de un AMD EPYC Rome, 16 GB), mientras que SAC, TD3 y DDPG usaron una NVIDIA Quadro RTX 6000 de 24 GB. Los tiempos de las ejecuciones mostradas fueron SAC 41,6 min, TD3 23,3 min, DDPG 24,1 min, PPO 5,6 min y A2C 4,4 min. Se publica el seed mediano por puntuacion final de test de cada algoritmo (SAC seed 1, TD3 seed 3, DDPG seed 2, PPO seed 2, A2C seed 2). La evaluacion se hace en una carrera de 15 s desde el seed de reset 2000 con linea de meta en 50 m.

## Capacidades

- Control continuo de un agente HalfCheetah en MuJoCo: genera acciones articulares a partir de observaciones del entorno.
- Ejecucion reproducible mediante `python load_and_run.py sac` (o td3, ddpg, ppo, a2c), que carga el modelo y juega un episodio.
- Registro de resultados de carrera en `data/film_race_results.json` y logs de entrenamiento por ejecucion.
- Codigo de entrenamiento reproducible en `code/train.py`.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Docencia en aprendizaje por refuerzo: usar los cinco agentes como ejemplo comparativo de SAC, TD3, DDPG, PPO y A2C con un presupuesto fijo de 300.000 pasos, reproduciendo la carrera de 15 s.
- Reproduccion de experimentos: cargar cada .zip con stable-baselines3 y verificar las distancias publicadas (SAC 84,0 m, TD3 59,9 m, DDPG 51,6 m, PPO 17,1 m, A2C 11,3 m) para validar el pipeline.
- Estudio de sensibilidad a semillas: los logs de entrenamiento permiten analizar la varianza entre seeds 1, 2 y 3, y por que se eligio el seed mediano.
- Baseline para nuevos algoritmos: comparar un metodo propio contra estos cinco agentes en HalfCheetah-v4 bajo el mismo presupuesto de pasos.
- Analisis de coste computacional: usar los tiempos de entrenamiento publicados (de 4,4 a 41,6 min) para dimensionar experimentos en CPU frente a GPU.
- Material audiovisual didactico: el repositorio esta disenado en torno a una pelicula de la carrera, util para clases y divulgacion.

## Benchmarks y rendimiento

Los unicos resultados publicados son las distancias recorridas en 15 s desde el seed de reset 2000, con meta en 50 m:

| Algoritmo | Seed mostrado | Distancia en 15 s | Tiempo hasta meta (50 m) |
|---|---|---|---|
| SAC | 1 | 84,0 m | 9,5 s |
| TD3 | 3 | 59,9 m | 12,8 s |
| DDPG | 2 | 51,6 m | 14,5 s |
| PPO | 2 | 17,1 m | No alcanza la meta |
| A2C | 2 | 11,3 m | No alcanza la meta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan entre 120 KB y 6,28 MB, por lo que caben en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU para inferencia; el entrenamiento mostrado uso una NVIDIA Quadro RTX 6000 de 24 GB para SAC, TD3 y DDPG, y solo CPU para PPO y A2C.
- Cabe en cualquier GPU consumer (GTX, RTX) y en CPU con 4 nucleos y 16 GB de RAM.
- Opciones de despliegue: stable-baselines3 con gymnasium y mujoco; no aplica vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; los tiempos publicados son de entrenamiento, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Presupuesto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| farazjanan/bioe70077-lab9-race | 5 agentes RL (SAC, TD3, DDPG, PPO, A2C) | HalfCheetah-v4 | 300.000 pasos x 3 seeds | MIT (codigo) / CC BY 4.0 (pesos) | Hugging Face |
| Agentes de referencia de stable-baselines3 RL Zoo | Agentes RL preentrenados | Varios entornos MuJoCo | Variable | MIT | GitHub / Hugging Face |
| Implementaciones de referencia de CleanRL | Agentes RL de un solo fichero | Varios entornos | Variable | MIT | GitHub |

No se dispone de datos comparativos de rendimiento entre estos repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy limitado: 300.000 pasos y tres semillas; el propio autor advierte que el ranking solo vale para este presupuesto y no es una clasificacion general de los metodos.
- PPO y A2C suelen necesitar mas pasos, por lo que su bajo rendimiento aqui no refleja su potencial.
- Hardware heterogeneo: SAC, TD3 y DDPG se entrenaron en GPU y PPO y A2C en CPU, lo que introduce una variable no controlada.
- Solo se publica el seed mediano por algoritmo; los demas seeds estan en `data/film_race_results.json` pero no como pesos.
- La model card indica que los pesos, el codigo y los ficheros de datos grandes se anaden en un segundo upload; hasta que aparezcan, los tres pasos de carga no se pueden ejecutar.
- El modelo exacto de CPU no se pudo verificar.
- Restricciones de licencia: el codigo es MIT, pero los pesos son CC BY 4.0 y requieren atribucion a Dr. Faraz Janan, Imperial College London.
- No es un modelo de lenguaje: no debe evaluarse con metricas de NLP ni usarse para generacion de texto, codigo o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-race
- Repositorio del curso BIOE70077 (referenciado en la model card como origen de `experiment_cards.json`): no disponible como URL directa en la informacion proporcionada
- Documentacion de stable-baselines3: https://stable-baselines3.readthedocs.io/
- Entorno HalfCheetah-v4 (Gymnasium): https://gymnasium.farama.org/environments/mujoco/half_cheetah/
- MuJoCo: https://mujoco.org/
