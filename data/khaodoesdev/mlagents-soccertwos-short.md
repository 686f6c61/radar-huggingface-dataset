# KhaoDoesDev/mlagents-soccertwos-short

## Resumen

KhaoDoesDev/mlagents-soccertwos-short es un modelo de aprendizaje por refuerzo (reinforcement learning) publicado por el usuario KhaoDoesDev en Hugging Face. Se trata de una política entrenada con Unity ML-Agents sobre el entorno SoccerTwos, un escenario cooperativo multijugador de fútbol 2 contra 2 utilizado habitualmente como banco de pruebas para algoritmos de aprendizaje multiagente. El entrenamiento emplea MA-POCA (Multi-Agent POCA) combinado con self-play.

El repositorio corresponde a una ejecución corta ("short run") de 10.000 pasos, cuyo objetivo declarado es validar el pipeline completo de entrenamiento, exportación y registro, no obtener una política competitiva. El autor indica explícitamente en la model card que la recompensa media móvil de grupo reportada por el entrenador fue de 0,00, por lo que el modelo no debe considerarse un agente funcional para jugar partidas reales.

Su relevancia es limitada desde el punto de vista de rendimiento, pero resulta útil como referencia mínima de reproducibilidad para desarrolladores que quieran verificar el flujo de trabajo de ML-Agents (exportación a ONNX, integración con TensorBoard y publicación en el Hub) antes de lanzar entrenamientos más largos. No se dispone de información sobre arquitectura interna, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal interna de la política de ML-Agents, no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (entorno de RL, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según los tags del repositorio) |

## Arquitectura y entrenamiento

La política se entrena con el algoritmo MA-POCA de Unity ML-Agents mediante self-play en el entorno SoccerTwos. MA-POCA está diseñado para escenarios multiagente cooperativos y competitivos, aprendiendo políticas individuales a partir de recompensas de grupo. Según la model card, la ejecución abarca 10.000 pasos de entrenamiento y el entrenador reportó una recompensa media móvil de grupo de 0,00, cumpliendo el mínimo de -100 exigido por el comprobador del autor.

No se documentan detalles como el tamaño de la red neuronal, la composición de datos (en RL no aplica en el mismo sentido que en LLM), hiperparámetros, técnicas auxiliares (PPO, recompensas intrínsecas, etc.) más allá de la mención a MA-POCA y self-play. El paquete incluye artefactos ONNX y ficheros de TensorBoard, lo que sugiere que el flujo de exportación e inspección de métricas se ha validado correctamente. No se incluye el ejecutable de Unity necesario para ejecutar el entorno.

## Capacidades

- Control de agentes en el entorno de simulación SoccerTwos de Unity ML-Agents (2 contra 2 cooperativo).
- Compatibilidad con el pipeline de inferencia de ML-Agents mediante el artefacto ONNX exportado.
- Aprendizaje multiagente con recompensas de grupo (MA-POCA).
- Registro de métricas de entrenamiento mediante TensorBoard.
- Generación de texto, razonamiento matemático, visión, tool calling, agentes conversacionales y capacidades multilingües: no disponibles (no es un modelo de lenguaje).
- Ejecución válida como "smoke test" del pipeline, no como política jugable.

## Casos de uso

- Validación de pipelines de entrenamiento en Unity ML-Agents: sirve como referencia mínima para comprobar que la exportación ONNX, la integración con TensorBoard y la publicación en Hugging Face funcionan correctamente antes de lanzar entrenamientos largos.
- Plantilla de reproducibilidad para investigadores que necesitan un ejemplo ejecutable del flujo MA-POCA + self-play con el que comparar sus propias configuraciones.
- Integración en frameworks de inferencia ML-Agents: permite probar el cargador de modelos ONNX y los esqueletos de inferencia con un artefacto ligero, sin necesidad de esperar a un entrenamiento completo.
- Test de humo en CI/CD: un pipeline que descargue el modelo y ejecute una pasada de inferencia sobre un entorno SoccerTwos simulado puede usarse como comprobación periódica de las dependencias de ML-Agents.
- Referencia de convenciones del Hub: su model card y sus tags (`reinforcement-learning`, `ML-Agents-SoccerTwos`, `ml-agents`, `onnx`) sirven como plantilla de publicación de modelos RL en Hugging Face.
- Depuración de visualizadores de TensorBoard: los logs incluidos permiten validar visores personalizados o scripts de análisis de recompensas.
- No es adecuado, por su recompensa media de 0,00, para desplegarse como agente jugable en entornos SoccerTwos reales ni como política compitiendo en partidas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index del modelo:

| Run | Tarea | Dataset | Métrica | Valor |
|---|---|---|---|---|
| ML-Agents SoccerTwos short run | Reinforcement Learning | ML-Agents-SoccerTwos | mean_reward | 0,00 |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros): el modelo no es un LLM y no aplica esa familia de métricas. El autor indica que el 0,00 es la recompensa media móvil de grupo reportada tras 10.000 pasos y que el run sirve para validar el pipeline, no para competir. El valor no está verificado de forma externa en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,0 GB según el listado del Hub, pero el tamaño real del artefacto ONNX no se especifica).
- GPU recomendadas: no disponible; para ejecutar la inferencia de ML-Agents en SoccerTwos no se requiere necesariamente GPU y la CPU suele ser suficiente para una política pequeña.
- Encaje en GPU de consumo: no disponible por falta de datos; por el alcance de un run de 10.000 pasos en SoccerTwos, se espera una política pequeña que encaja sin problemas en cualquier GPU de consumo o incluso en CPU, pero no está cuantificado.
- Opciones de despliegue: carga mediante la librería `ml-agents`/`mlagents-envs` de Unity y ejecución del artefacto ONNX con ONNX Runtime; no aplican cuantizaciones GGUF, vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KhaoDoesDev/mlagents-soccertwos-short | Política RL ML-Agents SoccerTwos (run corto) | no disponible | no aplica | mean_reward 0,00 | no disponible | Hugging Face |
| Políticas SoccerTwos oficiales de Unity ML-Agents | Política RL ML-Agents (entrenamientos completos) | no disponible | no aplica | no disponible en la información proporcionada | no disponible | repositorio de Unity ML-Agents |
| Otros modelos publicados con ML-Agents en el Hub | Políticas RL con ML-Agents | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos verificables de alternativas concretas para construir una comparativa cuantitativa. La única comparación honesta es de propósito: este run es explícitamente un test de humo, mientras que una política entrenada durante más pasos en SoccerTwos tendría una recompensa media positiva.

## Limitaciones y advertencias

- Rendimiento nulo: la recompensa media móvil de grupo es 0,00, lo que impide considerarla una política útil para jugar.
- Ejecución de 10.000 pasos: insuficiente en la práctica para que MA-POCA aprenda estrategias mínimamente coordinadas en SoccerTwos.
- No se incluye el ejecutable de Unity necesario para instanciar el entorno; para replicar la ejecución completa hace falta disponer de SoccerTwos por separado.
- Licencia no disponible: no es posible confirmar la legalidad del uso comercial ni la redistribución del artefacto.
- Tamaño real del artefacto no documentado (el Hub marca 0,0 GB), lo que puede indicar que los binarios no se han subido correctamente o que se almacenan con un formato/lfs no reflejado.
- Ausencia de información sobre hiperparámetros, red neuronal o conjunto de datos de entrenamiento impide auditar el diseño del entrenamiento.
- No hay datos de idiomas ni de sesgos: no aplica en un modelo de control motor/simulación, pero conviene no extrapolar conclusiones a otros dominios.
- Riesgo de malinterpretar los ficheros de TensorBoard como prueba de rendimiento: un 0,00 en `mean_reward` es un resultado de un test de humo, no un resultado competitivo.
- Se recomienda no usar este modelo como base para un despliegue en producción ni presentarlo como referencia de rendimiento en SoccerTwos.

## Enlaces

- Hugging Face: https://huggingface.co/KhaoDoesDev/mlagents-soccertwos-short
- Unity ML-Agents (repositorio oficial): https://github.com/Unity-Technologies/ml-agents
- Documentación de MA-POCA en Unity ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/ (documentación oficial del toolkit)
