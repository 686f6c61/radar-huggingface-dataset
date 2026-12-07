# javadian/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene una política de aprendizaje por refuerzo profundo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de referencia habitual en cursos de RL. Lo publica el usuario javadian como material didáctico dentro de un curso de reinforcement learning, y se distribuye con la librería Sample-Factory 2.0. No se trata de un modelo de lenguaje: es un agente que recibe fotogramas del juego y emite acciones discretas para maximizar la recompensa del entorno.

El escenario `health_gathering_supreme` exige que el agente navegue por un mapa tridimensional en primera persona, localice botiquines y los recoja antes de que se agote la salud. La dificultad "supreme" implica mayor dispersión de objetos y penalizaciones de tiempo, lo que lo convierte en una prueba de exploración y control continuo más que de razonamiento simbólico. El agente reporta una recompensa media de 7,70 ± 3,27, un dato declarado por el autor y no verificado de forma independiente.

Su relevancia es fundamentalmente educativa: sirve como ejemplo reproducible de un pipeline completo de entrenamiento RL (entorno, algoritmo, checkpoints y evaluación) usando Sample-Factory, y como punto de partida para quienes quieran reanudar el entrenamiento o comparar variantes del algoritmo. El tamaño del repositorio es de 0,1 GB y no se especifican parámetros de red, contexto ni idiomas porque no aplican a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional + capas densas para política y valor (APPO, Sample-Factory 2.0); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada basada en observaciones del entorno, no en texto) |
| Tipos de cuantizacion | no disponible (checkpoints de Sample-Factory, no pesos en formatos de cuantización estándar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de Sample-Factory (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory 2.0. La política procesa observaciones visuales del entorno ViZDoom (fotogramas en primera persona) y produce una distribución sobre el espacio de acciones discreto del juego. APPO combina actores asíncronos que recolectan experiencia en paralelo con un learner que actualiza los pesos, lo que permite un throughput alto en CPU y GPU. No se dispone de información sobre el número exacto de capas, canales o unidades ocultas del extractor de características.

No se detalla en la información proporcionada el número total de pasos de entrenamiento, la composición del dataset (en RL no hay dataset estático, sino muestras generadas por interacción) ni si se aplicaron técnicas adicionales como reward shaping, curriculum learning o ajuste de hiperparámetros. La recompensa media reportada sugiere un entrenamiento parcial o una política que aún no domina el escenario en su dificultad máxima, dado que en `health_gathering_supreme` los agentes bien entrenados suelen alcanzar valores superiores.

## Capacidades

- Control de agente en entornos ViZDoom con observaciones visuales en primera persona.
- Toma de decisiones secuenciales con acciones discretas (movimiento y recogida de objetos).
- Exploración y navegación en mapas 3D con objetivos dispersos.
- Gestión de un recurso interno (salud) con penalización temporal.
- Reanudación de entrenamiento desde checkpoint mediante el script `train_vizdoom` con `--restart_behavior=resume`.
- Evaluación reproducible mediante el script `enjoy_vizdoom`.
- Integración con el ecosistema Sample-Factory y carga desde Hugging Face Hub.
- No soporta tool calling, function calling, agentes multi-paso simbólicos, capacidades multilingües ni modos de razonamiento tipo thinking.

## Casos de uso

- Docencia en cursos de reinforcement learning: el repositorio sirve como ejemplo canónico de un agente APPO entrenado sobre ViZDoom, permitiendo a los alumnos cargarlo, evaluarlo y comparar curvas de recompensa con sus propias implementaciones.
- Reproducción de experimentos: al estar publicado en el Hub con instrucciones de descarga y evaluación, permite replicar el resultado de 7,70 ± 3,27 sin reentrenar desde cero.
- Punto de partida para fine-tuning: el comando de reanudación de entrenamiento facilita continuar el aprendizaje con más pasos o hiperparámetros distintos, útil para estudiar la sensibilidad de APPO en entornos visuales.
- Comparación de algoritmos: sirve como baseline APPO frente a otras variantes (PPO, IMPALA) entrenadas en el mismo escenario para medir eficiencia muestral.
- Investigación en exploración: el escenario `health_gathering_supreme` es un banco de pruebas para métodos de exploración y recompensas dispersas; este checkpoint puede actuar como referencia de rendimiento.
- Integración en pipelines de evaluación automatizada: mediante los scripts de Sample-Factory se puede incorporar la política a un bucle de evaluación periódica en CI para detectar regresiones al modificar el entorno o los hiperparámetros.
- Demostraciones interactivas: cargar el agente y ejecutarlo con `enjoy_vizdoom` permite visualizar el comportamiento aprendido en charlas o tutoriales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 7,70 ± 3,27 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política convolucional pequeña para ViZDoom, es probable que quepa en GPUs de gama baja, pero no se confirma en la información.
- GPU recomendadas: no disponible; Sample-Factory soporta entrenamiento en GPU y evaluación en CPU o GPU.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el tamaño del repositorio (0,1 GB) sugiere un modelo ligero apto para hardware modesto.
- Opciones de despliegue: scripts de Sample-Factory (`enjoy_vizdoom`, `train_vizdoom`), carga desde Hugging Face Hub con `sample_factory.huggingface.load_from_hub`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| javadian/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 7,70 ± 3,27 | no disponible | Hugging Face Hub |
| Alternativas APPO en ViZDoom | APPO | doom_health_gathering_supreme | no disponible | no disponible | no disponible |
| Alternativas PPO/IMPALA en ViZDoom | PPO / IMPALA | doom_health_gathering_supreme | no disponible | no disponible | no disponible |

No se dispone de información sobre otros checkpoints comparables publicados con métricas verificables en el mismo entorno.

## Limitaciones y advertencias

- La recompensa media de 7,70 ± 3,27 tiene una desviación estándar elevada, lo que indica alta varianza entre episodios y un rendimiento inestable.
- El resultado está declarado por el autor y marcado como no verificado; no debe tratarse como cifra de referencia absoluta.
- La licencia no está especificada, por lo que no se puede garantizar su uso comercial ni su redistribución.
- El agente está especializado exclusivamente en el entorno `doom_health_gathering_supreme`; no generaliza a otros escenarios ni tareas.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión general ni multilingüismo.
- El rendimiento puede degradarse si se modifica la configuración del entorno (resolución, frame skip, recompensas) respecto a la usada en el entrenamiento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de artefacto.
- Para producción, conviene reentrenar o ajustar el agente y validar la recompensa en el entorno objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/javadian/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
- Entorno ViZDoom: no disponible en la información proporcionada.
