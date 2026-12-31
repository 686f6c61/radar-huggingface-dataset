# conditionzero/rl_course_vizdoom_health_gathering_supreme

## Resumen

`conditionzero/rl_course_vizdoom_health_gathering_supreme` es un checkpoint de agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de FPS en primera persona en el que el agente debe recoger botiquines mientras esquiva ataques. Lo publica el usuario `conditionzero` como parte de un curso de RL, utilizando Sample-Factory 2.0 como framework de entrenamiento, inferencia y publicación en Hugging Face Hub.

No se trata de un modelo de lenguaje ni de un modelo generativo multimodal: es una política neuronal (policy network) que consume observaciones del entorno ViZDoom y produce acciones discretas. El repositorio ocupa aproximadamente 0.3 GB e incluye pesos, configuración de entrenamiento y logs de TensorBoard. Su relevancia es fundamentalmente didáctica y de reproducibilidad: permite cargar el agente, ejecutarlo con el script `enjoy` y reanudar el entrenamiento con el script `train` sin reentrenar desde cero.

La información pública disponible es escasa en cuanto a arquitectura detallada, licencia e idiomas, por lo que varios campos de esta ficha se marcan como no disponibles. El único dato de rendimiento declarado por el autor es una recompensa media de 13.12 +/- 4.50 en el entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo entrenada con APPO (Asynchronous Proximal Policy Optimization) sobre Sample-Factory 2.0; topología exacta de la red no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (agente de RL sobre observaciones del entorno ViZDoom) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Pesos de Sample-Factory para PyTorch, distribuidos en un repositorio de ~0.3 GB junto con configuración y logs de TensorBoard |

## Arquitectura y entrenamiento

El agente se entrenó con APPO, el algoritmo asíncrono de optimización de política proximal implementado en Sample-Factory 2.0. APPO combina muestreo paralelo de experiencias en múltiples workers con actualizaciones de política desacopladas y clipping estilo PPO, lo que permite entrenar políticas robustas en entornos con alta varianza como ViZDoom. La política procesa observaciones del entorno `doom_health_gathering_supreme` (escenario de ViZDoom en el que el agente debe recoger objetos de salud mientras sobrevive) y emite acciones discretas.

No se dispone de información sobre el número de pasos de entrenamiento, la composición de las observaciones (píxeles RGB, resolución, apilamiento de frames), el tamaño de la red convolutional ni si se aplicaron técnicas adicionales como normalización de recompensas o curriculum. El autor indica que el entrenamiento puede reanudarse mediante `--restart_behavior=resume`, lo que sugiere que el checkpoint conserva el estado del optimizador y los contadores de pasos.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: selección de acciones discretas a partir de observaciones del entorno.
- Inferencia determinista y reproducción del comportamiento aprendido mediante el script `enjoy` de Sample-Factory.
- Reanudación del entrenamiento con el script `train` y el flag `--restart_behavior=resume`.
- Exportación y carga del modelo desde el Hugging Face Hub con `python -m sample_factory.huggingface.load_from_hub`.
- Registro de métricas de entrenamiento en TensorBoard (tag `tensorboard` en el repositorio).
- No soporta generación de texto, visión general, tool calling, agentes multi-paso fuera del entorno de RL, capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Reproducción de resultados de un curso de RL: cargar el checkpoint con `load_from_hub` y ejecutar `enjoy` para verificar que la recompensa media declarada (13.12 +/- 4.50) se reproduce en el entorno `doom_health_gathering_supreme`.
- Punto de partida para experimentos de ajuste fino: reanudar el entrenamiento con `--restart_behavior=resume` y `--train_for_env_steps` para probar cambios de hiperparámetros (learning rate, número de workers, clipping) partiendo de una política ya convergida.
- Comparación de algoritmos de RL: usar este checkpoint APPO como línea base frente a otras políticas (PPO, IMPALA) entrenadas en el mismo entorno para estudiar estabilidad y sample efficiency.
- Docencia y demostraciones en aula: mostrar el ciclo completo entrenamiento-publicación-inferencia en Sample-Factory con un entorno visual de ViZDoom, que resulta más atractivo que entornos vectoriales sintéticos.
- Análisis de logs con TensorBoard: inspeccionar las curvas de recompensa y métricas de APPO almacenadas en el repositorio para estudiar dinámicas de entrenamiento asíncrono.
- Integración en pipelines de investigación de RL: servir el agente desde un proceso Python que interactúe con instancias de ViZDoom en paralelo para generar trayectorias y analizar comportamientos emergentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por el Hub):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 13.12 +/- 4.50 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Inferencia: al tratarse de una política convolucional pequeña para ViZDoom, el modelo cabe holgadamente en GPU consumer; el repositorio de 0.3 GB incluye pesos, configuración y logs, por lo que los pesos en sí ocupan bastante menos.
- GPU recomendadas para inferencia: cualquier GPU con soporte CUDA (RTX 2060 o superior) es suficiente; también puede ejecutarse en CPU con latencia mayor.
- GPU recomendadas para entrenamiento: RTX 3090/4090 o A100 para acelerar el muestreo paralelo de múltiples instancias de ViZDoom, que suele ser el cuello de botella más que la propia red.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 4-8 GB de VRAM para inferencia; para entrenamiento con muchos workers se recomienda 12 GB o más.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde el Hub con `sample_factory.huggingface.load_from_hub`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Algoritmo / framework | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conditionzero/rl_course_vizdoom_health_gathering_supreme | APPO / Sample-Factory 2.0 | doom_health_gathering_supreme | 13.12 +/- 4.50 | No disponible | Hugging Face Hub |
| Otros checkpoints APPO de ViZDoom en Sample-Factory | APPO / Sample-Factory | Variantes de ViZDoom | No disponible | No disponible | No disponible en la información proporcionada |
| Políticas PPO o IMPALA sobre ViZDoom | PPO / IMPALA | ViZDoom | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Es un agente de RL específico para un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas ni entornos sin reentrenamiento.
- La licencia no está declarada en el repositorio, por lo que no se puede asumir uso comercial sin consultar al autor.
- La métrica de rendimiento declarada (13.12 +/- 4.50) está marcada como no verificada por el Hub y proviene únicamente del autor.
- No se documentan la arquitectura exacta de la red, el número de pasos de entrenamiento ni la configuración de hiperparámetros, lo que dificulta la reproducibilidad completa.
- Al ser un agente de RL, su comportamiento puede ser sensible a cambios en la semilla, la versión de ViZDoom o la configuración del entorno.
- El repositorio incluye logs de TensorBoard y artefactos de entrenamiento además de los pesos, lo que infla el tamaño (0.3 GB) respecto al de la política en sí.
- No apto para tareas de generación de texto, visión general, diálogo ni agentes basados en lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/conditionzero/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
