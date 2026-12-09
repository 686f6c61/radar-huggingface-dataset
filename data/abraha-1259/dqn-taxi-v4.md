# abraha-1259/dqn-taxi-v4

## Resumen

DQN Taxi Agent es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo Deep Q-Network (DQN) para resolver el entorno Taxi-v4 de Gymnasium. Lo desarrolla el usuario de Hugging Face abraha-1259 y se distribuye como un artefacto de Stable-Baselines3, la libreria de referencia para RL en PyTorch mantenida por el equipo de DLR-RM. No es un modelo de lenguaje ni un transformer generativo: es una politica neuronal que mapea observaciones discretas del entorno Taxi a acciones de navegacion y recogida/entrega de pasajeros.

El problema que resuelve es acotado y didactico: Taxi-v4 es un entorno clasico de juguete con un espacio de estados tabular de 500 estados y 6 acciones, donde el agente debe recoger un pasajero en una de cuatro ubicaciones y dejarlo en su destino con la minima recompensa negativa acumulada. El agente emplea una politica MLP de dos capas ocultas de 128 neuronas, learning rate 0,001, factor de descuento 0,99, replay buffer de 100.000 transiciones y batch size de 128.

Su relevancia es fundamentalmente practica como referencia reproducible: sirve para validar pipelines de entrenamiento con Stable-Baselines3, para comparar hiperparametros de DQN y para demostrar el flujo completo de entrenamiento, evaluacion y publicacion de un agente en el Hub. No compite con modelos fundacionales ni con agentes basados en LLM; su valor esta en la trazabilidad del experimento y en las metricas de evaluacion publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP (dos capas ocultas de 128 neuronas) como aproximador de Q, entrenada con DQN |
| Parametros totales | No disponible (depende de la dimensionalidad de observacion y accion de Taxi-v4; no se publica el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de un solo paso con estado discreto de 500 estados; no hay contexto textual) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye como `.zip` de Stable-Baselines3 en precision nativa de PyTorch |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (`final_model.zip`) |

## Arquitectura y entrenamiento

La arquitectura es un aproximador de funcion Q implementado como perceptron multicapa con dos capas ocultas de 128 neuronas y activacion ReLU por defecto, siguiendo la `MlpPolicy` de Stable-Baselines3. El algoritmo es DQN clasico con replay buffer de 100.000 transiciones, batch size de 128, learning rate 0,001 y factor de descuento 0,99. No se documenta el uso de Double DQN, Dueling DQN, prioritized replay ni target network con actualizacion suave; la model card solo declara los hiperparametros basicos, por lo que se asume la configuracion estandar de `DQN` en Stable-Baselines3.

El entrenamiento se realiza sobre el entorno Taxi-v4 de Gymnasium, un MDP tabular con 500 estados discretos y 6 acciones. No hay datos de entrenamiento en el sentido de un corpus: el agente aprende por interaccion con el simulador. La model card no especifica el numero total de timesteps de entrenamiento, la semilla, ni si se aplicaron tecnicas de exploracion mas alla del epsilon-greedy por defecto. Tampoco se documenta ninguna innovacion tecnica adicional (sin decodificacion especulativa, sin attention linear, sin SSM): es un DQN convencional sobre un entorno de juguete.

## Capacidades

- Resolucion del entorno Taxi-v4: recoger un pasajero en una de cuatro ubicaciones y dejarlo en su destino con recompensa media de 7,6 en 100 episodios de evaluacion.
- Politica determinista de navegacion y recogida/entrega sobre un espacio de estados discreto de 500 estados.
- Aprendizaje por refuerzo con DQN y replay buffer, reproducible mediante `train.py` y `evaluate.py` referenciados en la model card.
- Evaluacion estandarizada: la model card reporta recompensa media, desviacion tipica, tasa de exitos y numero medio de pasos.
- No soporta tool calling, function calling, agentes multi-paso con herramientas externas, vision, audio ni capacidades multilingues.
- No dispone de modo thinking ni de razonamiento simbolico mas alla de la politica aprendida.

## Casos de uso

- Validacion de pipelines de Stable-Baselines3: sirve como caso de referencia para comprobar que la instalacion de SB3, Gymnasium y PyTorch funciona correctamente antes de escalar a entornos mas complejos, ya que el agente resuelve Taxi-v4 con exito en el 100% de los episodios de evaluacion.
- Docencia de aprendizaje por refuerzo: util para explicar DQN, replay buffer y epsilon-greedy en un entorno tabular donde el comportamiento es facil de visualizar (el GIF `taxi_delivery.gif` muestra la politica en accion).
- Comparacion de hiperparametros: al estar publicados learning rate, factor de descuento, tamano de red y batch size, se puede usar como baseline para experimentos de ablacion sobre DQN en Taxi-v4.
- Pruebas de integracion de entornos Gymnasium: permite verificar wrappers, espacios de observacion discretos y renderizado sin necesidad de entrenar desde cero.
- Reproducibilidad de experimentos: el artefacto `final_model.zip` se puede cargar con `DQN.load()` y evaluar de forma determinista, lo que facilita la comparacion entre ejecuciones.
- Demostracion de publicacion de agentes en el Hub: ejemplifica el flujo completo de subir un modelo de RL con model card, metricas y ficheros de entrenamiento y evaluacion.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (100 episodios, modelo final):

| Metrica | Resultado |
|---|---:|
| Recompensa media | 7,6 |
| Desviacion tipica | 2,9 |
| Entregas exitosas | 100% |
| Pasos medios | 13,4 |
| Mejor recompensa | 15 |
| Peor recompensa | 3 |

No se han publicado comparaciones con otros agentes DQN sobre Taxi-v4 en la informacion disponible. No se reportan curvas de aprendizaje, numero de timesteps de entrenamiento ni resultados en otros entornos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red es un MLP de dos capas de 128 neuronas y el estado de entrada es discreto, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalizacion perceptible. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada para este artefacto.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: carga nativa con Stable-Baselines3 (`DQN.load("final_model.zip")`) sobre Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en la practica, una inferencia por paso del entorno es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| abraha-1259/dqn-taxi-v4 | DQN | Taxi-v4 | No disponible | No aplica | No disponible | Hugging Face |
| Agentes DQN de referencia en SB3 (RL Zoo) | DQN | Atari, CartPole | No disponible | No aplica | MIT (codigo SB3) | GitHub DLR-RM |
| Agentes PPO de referencia en SB3 (RL Zoo) | PPO | Varios | No disponible | No aplica | MIT (codigo SB3) | GitHub DLR-RM |

No se dispone de datos de rendimiento de las alternativas sobre Taxi-v4 en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible. La comparacion cualitativa se limita al algoritmo (DQN frente a PPO) y al entorno objetivo.

## Limitaciones y advertencias

- Entorno de juguete: Taxi-v4 es un MDP tabular de 500 estados; el agente no generaliza a entornos continuos, visuales ni de lenguaje natural.
- Sin licencia declarada: la model card no especifica licencia, lo que impide asumir permisos de uso comercial o redistribucion.
- Sin datos de entrenamiento: no se indica el numero de timesteps, la semilla ni la configuracion de exploracion, lo que limita la reproducibilidad exacta.
- Varianza en evaluacion: desviacion tipica de 2,9 sobre recompensa media de 7,6 y peor recompensa de 3 en 100 episodios, lo que indica comportamiento no optimo en algunos episodios.
- Sin informacion sobre sesgos: al no operar sobre datos humanos ni lenguaje, no aplican sesgos sociales en el sentido habitual, pero tampoco se documenta ningun analisis de robustez.
- Sin soporte de lenguaje, vision ni audio: no es adecuado para tareas generativas ni multimodales.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el agente no genera texto.
- Repositorio de 0,0 GB reportado: conviene verificar la integridad de `final_model.zip` antes de cargarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abraha-1259/dqn-taxi-v4
- Stable-Baselines3 (libreria): https://github.com/DLR-RM/stable-baselines3
- Documentacion de DQN en Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/dqn.html
- Gymnasium Taxi-v4: https://gymnasium.farama.org/environments/toy_text/taxi/
- RL Zoo de Stable-Baselines3 (referencia de hiperparametros): https://github.com/DLR-RM/rl-baselines3-zoo
