# clementkao1/deep-rl-course-medkits-sample-factory

## Resumen

`clementkao1/deep-rl-course-medkits-sample-factory` es un checkpoint de aprendizaje por refuerzo entrenado con PPO mediante la librería Sample Factory para el escenario `doom_health_gathering_supreme` (recogida de botiquines en ViZDoom). Lo publica el usuario `clementkao1` como resultado de un ejercicio guiado del curso de deep RL de Hugging Face (unidad 8, hands-on de Sample Factory). No es un modelo de lenguaje ni un modelo fundacional: es una política entrenada desde inicialización aleatoria para una tarea concreta de control en un entorno de juego.

El entrenamiento se realizó con un presupuesto declarado de 4.000.000 de pasos de entorno, partiendo de cero, y la evaluación oficial headless se hizo sobre diez episodios, obteniendo una recompensa media de 10,351 con desviación estándar de 4,765. El autor indica que se empleó asistencia de código para adaptar la configuración de entrenamiento y evaluación no atendida del cuaderno del curso.

Su relevancia es práctica y educativa: sirve como referencia reproducible de un pipeline completo de RL (entrenamiento PPO desatendido, artefacto publicado en el Hub y evaluación headless verificable). No debe interpretarse como una política de propósito general ni como un modelo de inferencia de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor entrenada con PPO sobre Sample Factory (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; el entorno ViZDoom procesa observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: tarea de control, sin entrada/salida textual) |
| Licencia | no disponible |
| Formato de pesos | pesos de Sample Factory (libreria: sample-factory); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una política entrenada con el algoritmo PPO (Proximal Policy Optimization) en el marco Sample Factory, un framework de RL asíncrono de alto rendimiento orientado a entrenamiento paralelizado de agentes. La tarea es `doom_health_gathering_supreme`, un escenario estándar de ViZDoom en el que el agente debe moverse por el mapa para recoger botiquines de salud, con observaciones visuales y acciones discretas de movimiento y giro. El autor declara que el entrenamiento se hizo desde inicialización, sin pesos preentrenados, con un presupuesto de 4.000.000 de pasos de entorno.

La evaluación declarada es la evaluación headless oficial del ejercicio, ejecutada durante diez episodios, con recompensa media de 10,351 y desviación estándar de 4,765 (métrica `mean_reward`). No se detallan en la información disponible la composición exacta del dataset, el número de entornos paralelos, la tasa de aprendizaje, la arquitectura por capas de la red ni si se aplicaron técnicas adicionales como normalización de recompensas o curriculum learning. Tampoco se indica el uso de RLHF o DPO, que no son relevantes para este tipo de tarea.

## Capacidades

- Control de agente en el entorno `doom_health_gathering_supreme` de ViZDoom mediante política PPO entrenada.
- Política de exploración y recogida de objetos (botiquines) en un mapa 2D/3D visto por sensores del i simulador.
- Evaluación headless reproducible con la librería Sample Factory.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión generalista, tool calling, agentes multi-paso, capacidades multilingües, modo de razonamiento explícito, audio ni ninguna otra capacidad de modelo fundacional.
- No soporta cuantización estándar ni inferencia con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este artefacto.

## Casos de uso

- Reproducción del ejercicio del curso de deep RL de Hugging Face: permite validar que el pipeline de entrenamiento PPO con Sample Factory y 4M de pasos alcanza la recompensa publicada (10,351 ± 4,765) en diez episodios de evaluación headless.
- Referencia de comparación para experimentos de RL: sirve como línea base de PPO en `doom_health_gathering_supreme` frente a variantes propias (distinto presupuesto de pasos, hiperparámetros o arquitectura de red), manteniendo el mismo entorno y protocolo de evaluación.
- Docencia y formación en entrenamiento asíncrono: útil para enseñar la configuración de entrenamiento no atendido y evaluación headless en Sample Factory, con un artefacto ya publicado y verificable.
- Auditoría de reproducibilidad: el repo de 0,1 GB y la declaración de 4M de pasos permiten inspeccionar cómo se empaqueta un checkpoint de Sample Factory en el Hub.
- Pruebas de infraestructura de RL: como carga de trabajo pequeña para validar entornos de ejecución, scripts de evaluación y gestión de artefactos en un clúster o en una máquina con GPU para ViZDoom/Sample Factory.
- Punto de partida para transferencia en la misma familia de entornos ViZDoom: la política puede servir como inicialización o comparación en otros escenarios de recogida de objetos, siempre que se reentrene o ajuste con el protocolo adecuado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo / configuracion | Tarea | Dataset / entorno | Metrica | Valor |
|---|---|---|---|---|
| Sample Factory PPO Medkit Collection | Reinforcement Learning | doom_health_gathering_supreme | Mean Reward | 10,35100000 ± 4,76500462 (10 episodios) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,1 GB y la política es una red pequeña de Sample Factory, pero no se especifica la arquitectura.
- GPU recomendadas: no disponible. La evaluación declarada es headless y no se detalla el hardware utilizado.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; los escenarios ViZDoom suelen ser ligeros, pero el dato no está documentado.
- Opciones de despliegue: Sample Factory (librería `sample-factory`) para cargar y evaluar la política. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables en el mismo entorno ni resultados de terceros para `doom_health_gathering_supreme`.

## Limitaciones y advertencias

- Licencia no disponible: no está declarada en el Hub ni en la model card; no puede asumirse uso comercial libre sin consultar al autor.
- Política específica de un único entorno: no generaliza a otras tareas ni a otros escenarios de ViZDoom sin reentrenamiento o ajuste.
- Resultados declarados por el autor y marcados como no verificados (`verified: false`): la recompensa de 10,351 ± 4,765 proviene de diez episodios, una muestra pequeña con variabilidad alta (la desviación estándar es casi la mitad de la media).
- Dependencia de la versión de Sample Factory y ViZDoom: los pesos pueden no cargar o comportarse distinto en versiones distintas de las librerías; no se documenta la versión usada.
- El entrenamiento se adaptó con asistencia de código para el modo no atendido; no se detallan los cambios respecto al cuaderno oficial, lo que limita la reproducibilidad exacta.
- No es un modelo de lenguaje: no debe usarse para generación de texto, clasificación, visión generalista ni tareas de NLP.
- No se documentan sesgos, alucinaciones ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/clementkao1/deep-rl-course-medkits-sample-factory
- Ejercicio oficial del curso (unidad 8, hands-on de Sample Factory): https://huggingface.co/learn/deep-rl-course/en/unit8/hands-on-sf
- Repositorio de Sample Factory: no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
