# aliderakhshandeh/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente entrenado con el algoritmo POCA (una variante de MAPPO/POCA para entornos multiagente) sobre el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario aliderakhshandeh en Hugging Face como parte del curso de Deep Reinforcement Learning de Hugging Face (Unidad 7), que utiliza la librería ML-Agents para entrenar agentes en entornos Unity.

No se trata de un modelo de lenguaje, sino de una política neuronal exportada en formato ONNX que controla a los agentes de un partido de fútbol 2 contra 2 dentro de Unity. Su relevancia es formativa y experimental: sirve como ejemplo reproducible de entrenamiento con refuerzo multiagente y como punto de partida para reanudar entrenamientos o desplegar el agente en el Space de demostración de Unity.

El repositorio ocupa aproximadamente 0,1 GB y no incluye información sobre arquitectura de red, hiperparámetros de entrenamiento, licencia ni idiomas, más allá de las etiquetas declaradas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de ML-Agents (arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado por ML-Agents) |
| Libreria | ml-agents |
| Entorno | SoccerTwos (Unity ML-Agents) |
| Algoritmo | POCA |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

La model card indica que se trata de un agente POCA entrenado con la librería Unity ML-Agents sobre el entorno SoccerTwos, un escenario multiagente de fútbol 2 contra 2. El algoritmo POCA es una variante de aprendizaje por refuerzo multiagente (derivada de MAPPO) que introduce mecanismos de comunicación y atención entre agentes, pensada para entornos cooperativos y competitivos.

No se proporcionan en la información disponible detalles sobre el número de parámetros de la red, la arquitectura exacta (capas, tamaños de hidden state), el número de pasos de entrenamiento, la composición de los datos ni si se aplicaron técnicas adicionales como currículo, recompensas intrínsecas o self-play. Tampoco se especifica si el entrenamiento se completó o quedó en una fase intermedia. El único artefacto descrito es el fichero `.onnx` que se carga en el Space de demostración de Unity.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (fútbol 2 contra 2).
- Toma de decisiones en tiempo real a partir de observaciones del entorno Unity.
- Política entrenada mediante aprendizaje por refuerzo multiagente con POCA.
- Exportación a ONNX para inferencia dentro de Unity o en el Space de demostración.
- Reanudación del entrenamiento mediante `mlagents-learn --resume`.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración educativa de RL multiagente: cargar el fichero ONNX en el Space `unity/ML-Agents-SoccerTwos` para observar cómo se comporta la política entrenada en un partido 2 contra 2, útil en cursos y talleres.
- Reanudación de entrenamientos: usar el checkpoint como punto de partida con `mlagents-learn <config>.yaml --run-id=<id> --resume` para continuar el ajuste con nuevos hiperparámetros o recompensas.
- Comparación de algoritmos: servir como referencia POCA frente a otros algoritmos de ML-Agents (PPO, MA-POCA, SAC) en el mismo entorno SoccerTwos para evaluar diferencias de convergencia.
- Investigación en comunicación entre agentes: el entorno SoccerTwos es un banco de pruebas habitual para estudiar mecanismos de comunicación y coordinación en POCA/MAPPO.
- Integración en proyectos Unity: incrustar el ONNX en un proyecto Unity con ML-Agents para prototipar comportamientos de agentes en escenarios deportivos o de cooperación.
- Base para transferencia a otros entornos: reutilizar la configuración de entrenamiento y el pipeline de exportación ONNX como plantilla para entrenar agentes en entornos propios de ML-Agents.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa ~0,1 GB y el modelo es una política pequeña de ML-Agents, por lo que previsiblemente cabe en cualquier GPU consumer, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada explícitamente; por el tamaño del artefacto ONNX es esperable que funcione en GPUs modestas o incluso en CPU.
- Opciones de despliegue: Unity ML-Agents (runtime de Unity con el fichero ONNX), Space de Hugging Face `unity/ML-Agents-SoccerTwos`, y `mlagents-learn` para reanudar entrenamiento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aliderakhshandeh/poca-SoccerTwos | SoccerTwos | POCA | no disponible | no disponible | Hugging Face |
| Agentes SoccerTwos de la comunidad ML-Agents | SoccerTwos | PPO / MA-POCA | no disponible | no disponible | Hugging Face (varios repos) |
| Agentes de ejemplo oficiales de Unity ML-Agents | Varios | PPO / SAC | no disponible | Licencia de Unity ML-Agents | GitHub unity-technologies/ml-agents |

No se dispone de datos comparativos de rendimiento (recompensa media, tasa de victoria) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; solo controla agentes en SoccerTwos.
- No se especifica la licencia, por lo que el uso comercial queda sin garantías legales claras.
- No hay información sobre el número de pasos de entrenamiento ni sobre la calidad final de la política; podría estar parcialmente entrenada.
- El rendimiento está acotado al entorno SoccerTwos y a la configuración de observaciones y acciones de Unity ML-Agents; no es transferible sin reentrenamiento.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez, al no aplicar a este tipo de modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La fecha de creación indicada (2026-12-25) es posterior a la fecha habitual de publicación de este tipo de artefactos; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/aliderakhshandeh/poca-SoccerTwos
- Space de demostración: https://huggingface.co/spaces/unity/ML-Agents-SoccerTwos
- Librería ML-Agents (fork de Hugging Face): https://github.com/huggingface/ml-agents
- Repositorio oficial de Unity ML-Agents: https://github.com/unity-technologies/ml-agents
