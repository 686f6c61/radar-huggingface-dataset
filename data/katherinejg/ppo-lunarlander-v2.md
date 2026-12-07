# KatherineJG/ppo-LunarLander-v2

## Resumen

`KatherineJG/ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la libreria Stable-Baselines3 para resolver el entorno LunarLander-v2 de Gymnasium. No es un modelo de lenguaje: es una politica neuronal de tipo MLP que controla la nave del simulador LunarLander, un entorno clasico de control continuo donde el agente debe aterrizar una nave entre dos plataformas aplicando empuje lateral y vertical.

El modelo fue desarrollado por el usuario KatherineJG como parte de la Unidad 1 del curso de Deep Reinforcement Learning de Hugging Face, lo que lo situa en el ambito educativo y de demostracion de pipelines de entrenamiento y publicacion en el Hub. El repositorio es muy pequeno (0.0 GB) y contiene unicamente los pesos de la politica en formato ZIP de Stable-Baselines3, junto con un video de replay.

Su relevancia es limitada fuera del contexto docente: sirve como referencia de como entrenar, evaluar y publicar un agente PPO con `huggingface_sb3`, y como ejemplo reproducible de un resultado de recompensa media en torno a 237-252 puntos en LunarLander-v2, umbral habitualmente considerado como "resuelto" para este entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica MLP (MlpPolicy) entrenada con PPO sobre Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`ppo-LunarLander-v2.zip`) |

## Arquitectura y entrenamiento

El agente emplea PPO con una politica `MlpPolicy`, es decir, una red neuronal totalmente conectada que recibe la observacion de 8 dimensiones del entorno LunarLander-v2 (posicion, velocidad, angulo, velocidad angular y contacto con las patas) y produce una distribucion sobre las 4 acciones discretas (no hacer nada, encender motor principal, motor lateral izquierdo, motor lateral derecho). El entrenamiento se realizo durante 1.015.808 pasos temporales con 16 entornos en paralelo y semilla 1.

Los hiperparametros principales fueron `n_steps=1024`, `batch_size=64`, `n_epochs=4`, `gamma=0.999`, `gae_lambda=0.98` y `ent_coef=0.01`. El entorno de ejecucion fue Python 3.12.10, gymnasium 0.29.1, stable-baselines3 2.3.2, huggingface_sb3 3.0, torch 2.15.0 y numpy 1.26.4. No se documenta uso de RLHF, DPO ni tecnicas de optimizacion adicionales; es un entrenamiento PPO estandar sin innovaciones arquitectonicas destacables.

## Capacidades

- Control de politica para el entorno LunarLander-v2: aterrizaje de una nave en dos plataformas con empuje discreto.
- Toma de decisiones en tiempo real a partir de observaciones de 8 dimensiones.
- Evaluacion determinista reproducible mediante `evaluate_policy` de Stable-Baselines3.
- Integracion con el ecosistema `huggingface_sb3` para carga directa desde el Hub.
- No soporta tool calling, function calling, agentes multi-paso, generacion de texto, codigo, matematicas ni vision.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo completo de entrenamiento PPO, evaluacion y publicacion en el Hub para estudiantes del curso de Deep RL de Hugging Face.
- Reproduccion de resultados: permite verificar el pipeline de `package_to_hub` y comparar la evaluacion local con la del Hub (252.59 frente a 237.24 de recompensa media).
- Baseline para LunarLander-v2: util como referencia de rendimiento para comparar nuevas variantes de PPO, otros algoritmos (A2C, DQN) o cambios de hiperparametros.
- Pruebas de infraestructura de RL: sirve para validar entornos de ejecucion con gymnasium 0.29.1, stable-baselines3 2.3.2 y torch 2.15.0 antes de escalar a entornos mas complejos.
- Demostracion de carga desde el Hub: ejemplo minimo de `load_from_hub` y `PPO.load` para integrar agentes en notebooks o scripts.
- Generacion de replays y visualizaciones: el repositorio incluye un `replay.mp4` que puede usarse en materiales divulgativos o presentaciones sobre RL.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| Recompensa media (evaluacion `package_to_hub`, 10 episodios, determinista) | 237.24 +/- 23.31 |
| Desviacion estandar de recompensa | 23.31 |
| Media menos desviacion | 213.93 |
| Recompensa media (evaluacion local, 10 episodios, determinista) | 252.59 |
| Desviacion estandar (evaluacion local) | 22.44 |
| Media menos desviacion (evaluacion local) | 230.16 |

El propio autor advierte que 10 episodios constituyen una muestra pequena y que la diferencia entre ambas ejecuciones se debe unicamente al muestreo de episodios. No se han publicado comparaciones con otros agentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, inferior a 100 MB; la politica MLP es de muy pocos parametros y las observaciones son de 8 dimensiones.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalizacion perceptible. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer y en entornos sin GPU (Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: `stable-baselines3` con `PPO.load`, `huggingface_sb3` para descarga desde el Hub, o exportacion a ONNX si se necesita servir la politica fuera de Python.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del entorno (pasos discretos de simulacion) el cuello de botella es el simulador, no la red.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KatherineJG/ppo-LunarLander-v2 | PPO (MlpPolicy) | LunarLander-v2 | 237.24 +/- 23.31 | no disponible | Hugging Face Hub |
| Agentes PPO del curso Deep RL de Hugging Face | PPO (MlpPolicy) | LunarLander-v2 | no disponible | variable por autor | Hugging Face Hub |
| Implementaciones de referencia de Stable-Baselines3 | PPO | LunarLander-v2 | no disponible | MIT (libreria) | GitHub |

No se dispone de datos publicados de benchmarks comparativos con otros agentes en la informacion proporcionada; la comparativa se limita a la categoria (agentes PPO para LunarLander-v2) y a la disponibilidad.

## Limitaciones y advertencias

- Modelo especifico para LunarLander-v2: no es reutilizable en otros entornos sin reentrenamiento.
- Evaluacion con solo 10 episodios: alta varianza en la estimacion de la recompensa media; el propio autor lo senala.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin datos de sesgos, alucinacion o robustez mas alla del entorno simulado; no aplica el concepto de alucinacion en RL, pero si el de sobreajuste al entorno de entrenamiento.
- Dependencia de versiones concretas (gymnasium 0.29.1, stable-baselines3 2.3.2, torch 2.15.0); cambios de version pueden alterar la reproducibilidad.
- No apto para produccion fuera del contexto educativo o de investigacion en RL.
- El repositorio no incluye informacion sobre semillas multiples ni intervalos de confianza mas alla de la desviacion estandar de 10 episodios.

## Enlaces

- Hugging Face: https://huggingface.co/KatherineJG/ppo-LunarLander-v2
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Curso Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Documentacion de `huggingface_sb3`: https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Paper de PPO: https://arxiv.org/abs/1707.06347
