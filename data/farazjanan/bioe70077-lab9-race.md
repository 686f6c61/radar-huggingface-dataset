# farazjanan/bioe70077-lab9-race

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de cinco agentes de aprendizaje por refuerzo entrenados con Stable-Baselines3 sobre el entorno HalfCheetah-v4 de MuJoCo. Lo publica el Dr. Faraz Janan (Imperial College London) como parte de la sesión final del laboratorio BIOE70077, y su objetivo es didáctico: comparar el rendimiento de cinco algoritmos (SAC, TD3, DDPG, PPO y A2C) bajo un mismo presupuesto de entrenamiento de 300.000 pasos y tres semillas por algoritmo.

El artefacto principal es una "carrera de guepardos" de 15 segundos con línea de meta en 50 metros, en la que cada algoritmo controla una instancia del mismo entorno. El repositorio incluye los pesos del modelo de la semilla mediana de cada algoritmo (la que aparece en el vídeo), los registros de entrenamiento y un script de carga y ejecución. No hay arquitectura transformer, ni parámetros lingüísticos, ni ventana de contexto: las magnitudes relevantes son el número de pasos de entrenamiento, las recompensas/distancia recorrida y los tiempos de entrenamiento.

Es relevante ahora como material de referencia reproducible para docentes e investigadores que quieran ilustrar diferencias prácticas entre algoritmos off-policy (SAC, TD3, DDPG) y on-policy (PPO, A2C) con un presupuesto corto, además de servir como ejemplo de empaquetado limpio de artefactos de RL (pesos, logs, licencias separadas para código y modelos).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de política y valor de Stable-Baselines3 (MLP, detalles de capas no disponibles); cinco algoritmos: SAC, TD3, DDPG, PPO y A2C |
| Parámetros totales | No disponible (los ficheros de pesos ocupan entre 120 KB y 6,28 MB según algoritmo) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); episodio de 15 s en HalfCheetah-v4 |
| Tipos de cuantización | No disponible (no se documentan cuantizaciones; pesos en formato .zip de Stable-Baselines3) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Código: MIT; pesos en `model/`: CC BY 4.0 |
| Formato de pesos | `.zip` de Stable-Baselines3 (`sac_seed1.zip`, `td3_seed3.zip`, `ddpg_seed2.zip`, `ppo_seed2.zip`, `a2c_seed2.zip`) |

## Arquitectura y entrenamiento

Cada agente se entrena con un algoritmo distinto de Stable-Baselines3 2.3.2 sobre el entorno HalfCheetah-v4 (gymnasium 0.29.1, MuJoCo 3.1.2). Se usan los valores por defecto de la librería salvo tres excepciones documentadas: PPO con `n_steps` 2048 y batch 64, A2C con `n_steps` 8, y TD3/DDPG con ruido gaussiano de acción 0,1. Cada ejecución consta de 300.000 pasos y se repite con las semillas 1, 2 y 3 (15 ejecuciones en total). El modelo publicado de cada algoritmo es el de la semilla mediana según la puntuación final de test: SAC semilla 1, TD3 semilla 3, DDPG semilla 2, PPO semilla 2 y A2C semilla 2 (DDPG semillas 2 y 3 empatan).

El entrenamiento se realizó el 4 de diciembre de 2026. PPO y A2C se entrenaron solo en CPU (4 núcleos de un AMD EPYC Rome, 16 GB), mientras que SAC, TD3 y DDPG usaron una NVIDIA Quadro RTX 6000 de 24 GB cada uno. Los tiempos de las ejecuciones mostradas fueron: SAC 41,6 min, TD3 23,3 min, DDPG 24,1 min, PPO 5,6 min y A2C 4,4 min; las 15 ejecuciones terminaron en unos 70 minutos de reloj. El stack de software es Python 3.11.18, torch 2.7.1+cu126, numpy 1.24.4. No se documenta ninguna innovación técnica más allá del uso estándar de los algoritmos; el valor del repositorio está en la reproducibilidad y en la comparación controlada.

## Capacidades

- Control continuo de un agente HalfCheetah-v4 (locomoción) mediante políticas entrenadas con cinco algoritmos distintos.
- Reproducción de una carrera de 15 s desde la semilla de reset 2000 con meta en 50 m.
- Carga y ejecución de un episodio con un solo comando: `python load_and_run.py sac` (también `td3`, `ddpg`, `ppo`, `a2c`).
- Comparación entre algoritmos off-policy y on-policy bajo el mismo presupuesto de pasos.
- Registro de resultados y logs de entrenamiento por semilla en `data/` (`film_race_results.json`, `train_log_*.json`).
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar los cinco pesos y `load_and_run.py` para que el alumnado ejecute y compare SAC, TD3, DDPG, PPO y A2C sin reentrenar, con resultados esperados ya documentados.
- Reproducción de experimentos: los logs en `data/` y `experiment_cards.json` (en el repositorio del curso) permiten auditar cada cifra y su fuente, útil para prácticas de trazabilidad experimental.
- Estudio de presupuestos de entrenamiento: el contraste entre algoritmos con solo 300.000 pasos ilustra por qué PPO y A2C rinden peor en este régimen y por qué el ranking no es generalizable.
- Benchmark de infraestructura: los tiempos de entrenamiento (4,4 a 41,6 min) y el reparto CPU/GPU sirven para dimensionar experimentos de RL a pequeña escala.
- Base para transferencia o ajuste fino: los pesos publicados pueden servir de inicialización para variantes del entorno o para comparaciones con nuevos algoritmos.
- Material de divulgación: la "carrera de guepardos" es un ejemplo visual y verificable de comportamiento aprendido, adecuado para demostraciones y charlas.

## Benchmarks y rendimiento

Los únicos datos publicados son las distancias recorridas en 15 s y los tiempos hasta la meta de 50 m, medidos con la semilla de reset 2000.

| Algoritmo | Semilla publicada | Distancia en 15 s | Tiempo hasta 50 m |
|---|---|---|---|
| SAC | 1 | 84,0 m | 9,5 s |
| TD3 | 3 | 59,9 m | 12,8 s |
| DDPG | 2 | 51,6 m | 14,5 s |
| PPO | 2 | 17,1 m | No alcanza la meta |
| A2C | 2 | 11,3 m | No alcanza la meta |

No se han publicado resultados de benchmarks estándar (por ejemplo, recompensa media acumulada normalizada) en la información disponible. El autor advierte que el ranking corresponde únicamente a este presupuesto de 300.000 pasos y tres semillas, y no constituye una clasificación general de los métodos.

## Requisitos de hardware

- Inferencia: requisitos mínimos; los pesos van de 120 KB (A2C) a 6,28 MB (TD3). Cabe en CPU sin problemas.
- GPU: no necesaria para ejecutar un episodio; el entrenamiento usó una NVIDIA Quadro RTX 6000 de 24 GB para SAC, TD3 y DDPG, y CPU de 4 núcleos para PPO y A2C.
- GPU de consumo: cualquier GPU consumer moderna (o incluso CPU) es suficiente para cargar y ejecutar los modelos publicados.
- Despliegue: entorno Python 3.11 con `stable-baselines3` 2.3.2, `gymnasium` 0.29.1, `mujoco` 3.1.2 y torch 2.7.1; instalación mediante `pip install -r requirements.txt`.
- Latencia y throughput: no disponibles; el único dato temporal es la duración de un episodio de 15 s simulado y los tiempos de entrenamiento indicados arriba.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| farazjanan/bioe70077-lab9-race | Agentes RL (5 algoritmos) sobre HalfCheetah-v4 | No disponible | No aplica | Distancias de 11,3 a 84,0 m en 15 s | MIT (código) / CC BY 4.0 (pesos) | Hugging Face |
| Stable-Baselines3 RL Zoo (modelos HalfCheetah) | Agentes RL preentrenados | No disponible | No aplica | No disponible en la información proporcionada | MIT | GitHub / Hugging Face |
| Implementaciones de referencia de SAC/TD3/DDPG/PPO/A2C (papers originales) | Algoritmos, sin pesos publicados | No disponible | No aplica | Resultados en MuJoCo con presupuestos mayores | Varía | Papers y repositorios |

No se dispone de datos comparativos homogéneos (mismo presupuesto y semillas) con otras publicaciones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en ese sentido es inadecuado.
- Presupuesto muy corto (300.000 pasos) y solo tres semillas: el ranking entre algoritmos no es extrapolable a otros regímenes de entrenamiento.
- Los modelos publicados son las semillas medianas; el resto de semillas está en `data/film_race_results.json` y puede mostrar variabilidad notable.
- Entrenamiento heterogéneo en hardware (GPU para SAC/TD3/DDPG, CPU para PPO/A2C), lo que puede influir en la comparación de tiempos.
- El modelo exacto de CPU no pudo verificarse, según admite el propio autor.
- Licencia dual: el código es MIT, pero los pesos son CC BY 4.0, lo que exige atribución a Dr. Faraz Janan, Imperial College London.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas: no aplican a este tipo de artefacto, pero tampoco hay evaluación de robustez fuera del entorno HalfCheetah-v4.
- Uso comercial: permitido por CC BY 4.0 con atribución, aunque el valor práctico fuera del ámbito docente es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/farazjanan/bioe70077-lab9-race
- Repositorio del curso con `experiment_cards.json` (referenciado en la model card): no disponible como URL directa en la información proporcionada
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- MuJoCo: https://github.com/google-deepmind/mujoco
- HalfCheetah-v4 (documentación de Gymnasium): https://gymnasium.farama.org/environments/mujoco/half_cheetah/
- Imperial College London: https://www.imperial.ac.uk/
