# Leena0101/ppo-LunarLander-v2

## Resumen

`Leena0101/ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo Proximal Policy Optimization (PPO) sobre el entorno LunarLander-v2 de Gymnasium. Lo publica Leena Patil (usuario Leena0101) como parte del curso de Deep Reinforcement Learning de Hugging Face, y su proposito es resolver la tarea de control de un modulo lunar simulado: encender los propulsores adecuados para aterrizar de forma estable entre dos banderas minimizando el consumo de combustible y los impactos.

El modelo no es un modelo de lenguaje, sino una politica neuronal (MlpPolicy, perceptron multicapa) que mapea el vector de observacion de 8 dimensiones del entorno a una de las 4 acciones discretas disponibles (no hacer nada, propulsor izquierdo, propulsor principal, propulsor derecho). Se entrena en dos fases: primero sobre LunarLander-v3 durante 1.000.000 de pasos y despues se transfieren los pesos y se ajusta finamente sobre LunarLander-v2 durante 100.000 pasos adicionales.

Su relevancia es principalmente docente y de referencia: sirve como ejemplo reproducible de un flujo completo de RL (entrenamiento, checkpoints, transferencia de pesos entre versiones del entorno, evaluacion y publicacion en el Hub) y como politica lista para usar en el entorno LunarLander-v2 con Gymnasium 0.29.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MlpPolicy (perceptron multicapa) gestionada por Stable-Baselines3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observacion de 8 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | archivo `.zip` de Stable-Baselines3 (`ppo-LunarLander-v2.zip`) |

Otros hiperparametros declarados en la model card:

| Hiperparametro | Valor |
|---|---|
| Algoritmo | PPO |
| Entorno | LunarLander-v2 (Gymnasium 0.29.1, limite de 1.000 pasos por episodio) |
| Entrenamiento inicial | LunarLander-v3, objetivo 1.000.000 de timesteps |
| Ajuste fino | LunarLander-v2, objetivo 100.000 timesteps |
| Learning rate | 0.00003 |
| Batch size | 64 |
| Gamma | 0.999 |
| GAE lambda | 0.98 |
| Coeficiente de entropia | 0.01 |
| Epocas por actualizacion | 4 |

## Arquitectura y entrenamiento

La politica es un perceptron multicapa (MlpPolicy) definido por Stable-Baselines3, que recibe el vector de observacion de LunarLander (posicion, velocidad, angulo, velocidad angular y estado de las dos patas de apoyo) y produce una distribucion de probabilidad sobre las 4 acciones discretas. No hay codificador de texto ni atencion: es una red densa pequena cuyo tamano exacto (numero de capas y neuronas por capa) no se detalla en la informacion disponible.

El entrenamiento sigue PPO con los hiperparametros de la tabla anterior. La metodologia declarada es: entrenar primero un agente PPO sobre LunarLander-v3 hasta 1.000.000 de timesteps con checkpoints automaticos; despues transferir los pesos neuronales a un agente LunarLander-v2 y ajustarlo finamente durante 100.000 timesteps; finalmente evaluar en 10 episodios independientes y publicar el modelo en Hugging Face Hub. La model card indica que el ajuste fino se hizo con Gymnasium 0.29.1 y un limite de 1.000 pasos por episodio, y advierte de que las versiones mas recientes de Gymnasium usan LunarLander-v3 con cotas de observacion distintas.

## Capacidades

- Control discreto en el entorno LunarLander-v2: selecciona una de las 4 acciones disponibles en cada paso.
- Politica entrenada especificamente para el aterrizaje lunar simulado, con recompensa media superior al umbral de 200 considerado resuelto en este entorno.
- Transferencia de pesos entre versiones del entorno (v3 a v2), lo que permite reutilizar el entrenamiento inicial.
- Evaluacion reproducible en 10 episodios independientes.
- Carga e inferencia en CPU mediante `stable_baselines3.PPO.load`.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.

## Casos de uso

- Practica docente de RL: usar el modelo cargado en CPU como politica de referencia para comparar con implementaciones propias de PPO sobre LunarLander-v2.
- Evaluacion de algoritmos de RL: emplear la recompensa media publicada (257,95 +/- 21,29) como linea base frente a nuevas variantes de PPO o de otros algoritmos en el mismo entorno.
- Generacion de videos de simulacion: la model card menciona ImageIO entre las herramientas; el agente puede ejecutarse episodio a episodio y grabar el aterrizaje para documentacion o demostraciones.
- Transferencia de aprendizaje entre versiones de entorno: el flujo v3 a v2 documentado sirve como plantilla para reentrenar agentes cuando cambia la implementacion del entorno.
- Integracion en pipelines de investigacion: al cargarse con `hf_hub_download` y `PPO.load`, se puede incluir en scripts de evaluacion automatizada o en cuadernos de Colab.
- Publicacion y versionado de modelos: el repositorio sirve como ejemplo de empaquetado de un agente RL en el Hub con model-index y metricas declaradas.
- Prototipado de entornos de control: la misma politica puede servir de punto de partida para experimentos de ajuste fino con recompensas modificadas en LunarLander-v2.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | 257.95 +/- 21.29 | no |

Evaluacion local declarada en la model card:

| Metrica | Resultado |
|---|---|
| Recompensa media | 259.79 |
| Desviacion estandar | 21.31 |
| Puntuacion calculada | 238.48 |
| Objetivo del curso | 200 |
| Margen sobre el objetivo | 38.48 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es una red MLP pequena y la model card muestra la carga con `device="cpu"`, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente, y la ejecucion en CPU es la opcion documentada.
- Cabe en GPU consumer: si, con margen amplio, aunque no se indica una GPU concreta.
- Opciones de despliegue: Stable-Baselines3 (carga directa del `.zip`), Gymnasium 0.29.1 con Box2D para ejecutar el entorno, y `huggingface_hub` para descargar los pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparaciones con otros agentes PPO entrenados en LunarLander-v2. Como referencia generica de la misma categoria (agentes RL para LunarLander), no hay datos de parametros, contexto ni licencia de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de reutilizarlo en produccion.
- Compatibilidad de entorno: el modelo se ajusto con Gymnasium 0.29.1 y LunarLander-v2; las versiones recientes de Gymnasium usan LunarLander-v3 con cotas de observacion distintas, lo que puede degradar el rendimiento o romper la politica.
- Metrica no verificada: el valor de `mean_reward` del model-index esta marcado como `verified: false`; la evaluacion se hizo sobre 10 episodios, una muestra pequena con desviacion estandar de ~21 puntos.
- Sin informacion sobre sesgos: al ser un agente de simulacion no hay sesgos sociales documentados, pero tampoco se ha evaluado su robustez fuera de la distribucion de entrenamiento.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; cualquier uso fuera de LunarLander-v2 requiere reentrenamiento.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia externa de validacion por parte de la comunidad.
- No se detalla el tamano exacto de la red ni el numero total de parametros, lo que dificulta estimar costes de entrenamiento o inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Leena0101/ppo-LunarLander-v2
- Documentacion de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Entorno LunarLander de Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Curso de Deep Reinforcement Learning de Hugging Face (mencionado en la model card): https://huggingface.co/deep-rl-course/unit0/introduction
- Repositorio de Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
