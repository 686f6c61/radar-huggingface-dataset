# Daniele-04/ppo-Pyramids

## Resumen

ppo-Pyramids es una politica de aprendizaje por refuerzo (reinforcement learning) entrenada desde cero en Unity ML-Agents para el entorno Pyramids, correspondiente a la Unidad 5 del curso de Deep Reinforcement Learning de Hugging Face. El modelo ha sido desarrollado por el usuario Daniele-04 y resuelve la tarea de pulsar un interruptor, alcanzar una piramide y recoger el bloque dorado que corona la estructura, con recompensa derivada del simulador y sin correcciones scriptadas en las acciones.

Se trata de una politica neuronal de pequeña escala (capas ocultas de 384 unidades) que consume observaciones vectoriales y raycasts del entorno y emite acciones discretas muestreadas de la distribucion aprendida. El entrenamiento combina PPO con Random Network Distillation (RND) como bonus de exploracion, aplicado unicamente durante la fase de entrenamiento, y alcanza una recompensa media de 1,7793 (+/- 0,2076) en 1.024 episodios de test, con exito en 1.020 de ellos (99,61 %).

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente PPO+RND para un entorno estandar de ML-Agents, con politica exportada en ONNX para inferencia en CPU, datos de evaluacion publicados y una metodologia de validacion documentada (semillas reservadas, protocolo registrado antes del test).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal MLP para PPO (observaciones vectoriales y raycasts, acciones discretas); bonus RND solo en entrenamiento |
| Parametros totales | No disponible (capas ocultas de 384 unidades; numero exacto de parametros no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (politica de decision por paso, sin contexto textual) |
| Tipos de cuantizacion | No disponible (politica exportada en ONNX; cuantizacion no declarada) |
| Idiomas soportados | No aplica (agente de control, no modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`), libreria `ml-agents` |

Otros datos tecnicos relevantes: tamaños de observacion en el build suministrado de [56, 56, 56, 4]; accion muestreada directamente de la politica (`discrete_actions` en salida nativa de ONNX Runtime); inferencia ejecutada en CPU; espacio de acciones discreto.

## Arquitectura y entrenamiento

La politica es una red neuronal fully-connected entrenada con PPO dentro de Unity ML-Agents. Consume las observaciones del entorno: tres sensores de rayos de tamaño 56 cada uno mas una observacion vectorial de tamaño 4, lo que da el vector [56, 56, 56, 4]. Las acciones se muestrean de forma estocastica de la politica aprendida, sin reglas ni correcciones scriptadas. El algoritmo de entrenamiento es PPO con un bonus de exploracion RND (Random Network Distillation), que solo se usa durante el entrenamiento y se excluye de todas las recompensas reportadas.

El linaje de entrenamiento del checkpoint seleccionado acumula 3.500.343 pasos repartidos en cuatro fases: pyramid02 (semilla 512, 1.000.225 pasos, 384 unidades ocultas, lr inicial 0,00035, descuento extrinseco 0,997), pyramid04 (semilla 532, 1.000.042 pasos, lr 0,00022, descuento 0,997), pyramid07 (semilla 562, 1.000.115 pasos, lr 0,00026, descuento 0,995) y pyramid08 (semilla 572, 499.961 pasos, lr 0,00015, descuento 0,995). En fases intermedias se probaron señales de entrenamiento adicionales: en pyramid05 una señal basada en potencial γΦ(next) − Φ(current) sobre el estado del interruptor y los impactos de rayo, y en pyramid07 un bonus de progreso de como maximo un punto por episodio. El checkpoint final se entrenó sin la señal de potencial, pero el bonus de progreso forma parte del linaje seleccionado. La seleccion final comparo candidatos sobre 576 episodios de validacion maximizando media menos desviacion estandar poblacional (mejor candidato: pyramid08 paso 499.961, temperatura 1,6, media 1,7766, SD 0,2337, media−SD 1,5429).

## Capacidades

- Control de un agente en el entorno Unity ML-Agents Pyramids: pulsar el interruptor, localizar la piramide objetivo y derribarla para recoger el bloque dorado.
- Toma de decisiones secuenciales por episodio con acciones discretas muestreadas de la politica.
- Procesamiento de observaciones sensoriales: tres sensores de raycast (56 valores cada uno) y un vector de estado de 4 valores.
- Politica exportada a ONNX, ejecutable con ONNX Runtime en CPU sin dependencias de GPU.
- Capacidades de lenguajenatural, vision general, tool calling, razonamiento simbolico o agentes textuales: no disponibles (no es un modelo de lenguaje).
- Multilingue: no aplica.

## Casos de uso

- Evaluacion reproducible de PPO+RND: usar el checkpoint como referencia de rendimiento en el entorno Pyramids para comparar implementaciones propias de PPO, RND o variantes de recompensa, gracias a los datos de test publicados (1.024 episodios, media 1,7793).
- Inferencia ligera en CPU con ONNX Runtime: integrar `Pyramids.onnx` en pipelines de simulacion o en el navegador mediante el demo de Unity, al no requerir GPU ni framework de deep learning completo en produccion.
- Investigacion en recompensas auxiliares (reward shaping): el repositorio documenta los scripts `train_potential.py` y `train_progress.py`, utiles para estudiar el efecto de señales de entrenamiento adicionales sobre la politica final.
- Docencia y formacion en RL: ejemplo completo de la Unidad 5 del curso de Deep RL de Hugging Face, con historial de entrenamiento (`training.json`), validacion (`validation.json`) y datos de test (`results.json`) para ilustrar el ciclo entrenamiento-validacion-test.
- Generacion de datos sinteticos de trayectorias: la politica puede rodar el simulador para recolectar trayectorias de exito (99,61 % de episodios) y usarlas como datos de imitacion o como lineas base para otros agentes.
- Validacion de entornos de simulacion: servir de agente de referencia para comprobar que cambios en el build de Unity o en la fisica del simulador no degradan el comportamiento del entorno (regresion funcional).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por Hugging Face):

| Metrica | Valor |
|---|---|
| Tarea | reinforcement-learning |
| Dataset / entorno | ML-Agents-Pyramids |
| mean_reward (model-index) | 1,7793 +/- 0,2076 |
| Episodios de test | 1.024 (4 lanzamientos x 256) |
| Episodios con exito (bloque dorado recogido) | 1.020 de 1.024 (99,61 %) |
| Episodios con timeout | 4 |
| Recompensa minima / maxima | -1,000 / 1,991 |
| Mediana de decisiones hasta la recompensa terminal (episodios exitosos) | 190 |

Desglose por semilla de lanzamiento:

| Semilla | Episodios | Recompensa media | SD poblacional | Minimo | Maximo |
|---|---:|---:|---:|---:|---:|
| 56197 | 256 | 1,7793 | 0,2040 | -1,000 | 1,984 |
| 63443 | 256 | 1,7822 | 0,2054 | -1,000 | 1,991 |
| 78607 | 256 | 1,7714 | 0,2128 | -1,000 | 1,942 |
| 91771 | 256 | 1,7843 | 0,2077 | -1,000 | 1,981 |
| Agregado | 1.024 | 1,7793 | 0,2076 | -1,000 | 1,991 |

El notebook del curso sugiere una recompensa media objetivo de 1,75; el valor self-reported de media menos desviacion estandar es 1,5717. No hay datos de benchmarks comparativos con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: el autor ejecuto ONNX Runtime en CPU para evaluar las acciones discretas; no se requiere GPU.
- VRAM estimada: no disponible; por el tamaño de la politica (capas ocultas de 384 unidades) el requisito es de pocos megas de memoria, pero el dato exacto no esta declarado.
- GPU recomendadas: no aplica; el entrenamiento completo (3,5 millones de pasos) se realizo en el simulador de Unity, requisito dominante frente al computo de la red.
- Compatibilidad con GPU de consumo: si, la inferencia cabe sobradamente en cualquier GPU de consumo e incluso en CPU; no hay metricas publicadas.
- Opciones de despliegue: ONNX Runtime (via `Pyramids.onnx`), el paquete `ml-agents` del que depende la libreria declarada, y el demo de Unity en Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Recompensa media | Formato | Licencia |
|---|---|---|---|---|---|
| ppo-Pyramids (Daniele-04) | ML-Agents Pyramids | PPO + RND | 1,7793 en 1.024 episodios | ONNX | No disponible |
| Otros agentes de la Unidad 5 del curso de Deep RL | ML-Agents Pyramids | PPO / PPO + RND | No disponible | No disponible | No disponible |
| Politica de referencia del tutorial oficial | ML-Agents Pyramids | PPO | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros agentes comparables en la informacion proporcionada; la unica referencia de rendimiento es el objetivo orientativo del notebook del curso (recompensa media 1,75).

## Limitaciones y advertencias

- Licencia no declarada: no se indica licencia, por lo que el uso comercial o la redistribucion no estan autorizados implicitamente.
- Alcance muy limitado: la politica solo funciona en el entorno ML-Agents Pyramids con el build de observaciones [56, 56, 56, 4]; no es un modelo general ni transferible sin reentrenar.
- Recompensa minima de -1,000: el agente aun falla en algunos episodios (4 timeouts de 1.024), y el metodo penaliza el tiempo hasta el exito.
- Dependencia del simulador: los resultados proceden de Unity local; ejecuciones nuevas pueden producir trayectorias y retornos distintos incluso con las mismas semillas nominales, y el demo en navegador tiene su propio flujo aleatorio.
- Convencion de evaluacion: 789 observaciones de reset llevaban recompensa distinta de cero antes de cualquier accion y se registraron por separado segun la convencion del trainer de ML-Agents; quien replique la evaluacion debe aplicar la misma convencion para comparar.
- Señales de entrenamiento: el linaje seleccionado incluye un bonus de progreso solo de entrenamiento que puede cambiar la estrategia aprendida; la recompensa de entorno reportada no incluye dichos bonus.
- Datos no verificados: el model-index marca los resultados como `verified: false`; la evaluacion la realiza el autor.
- Riesgo de sobreajuste al entorno: no hay evidencia publicada de generalizacion a variantes del entorno, cambios de fisica u otras tareas.
- Sin capacidades de lenguaje: no debe usarse para tareas de texto, codigo o dialogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniele-04/ppo-Pyramids
- Repeticion de la politica (demo): https://huggingface.co/Daniele-04/ppo-Pyramids/resolve/main/replay.mp4
- Politica exportada: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/Pyramids.onnx
- Datos de test: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/results.json
- Validacion: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/validation.json
- Historial de entrenamiento: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/training.json
- Script de señal de potencial: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/train_potential.py
- Script de bonus de progreso: https://huggingface.co/Daniele-04/ppo-Pyramids/blob/main/train_progress.py
- Demo Unity del entorno: https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- Curso de Deep RL, Unidad 5: https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
- Comprobador de progreso del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
