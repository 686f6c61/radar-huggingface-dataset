# eorikun/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente entrenado con aprendizaje por refuerzo profundo (deep reinforcement learning) para el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario eorikun en Hugging Face y sigue el algoritmo POCA (Policy Optimization with Clipped Actions), una variante de PPO orientada a entornos cooperativos y multiagente. El modelo resuelve una tarea acotada: controlar un agente de fútbol 2 contra 2 dentro de una simulación física de Unity, sin aplicación fuera de ese entorno.

El artefacto no es un modelo de lenguaje ni un transformer generativo: es una política neuronal exportada en formato ONNX (y potencialmente .nn) que consume observaciones vectoriales del entorno y emite acciones continuas o discretas según la configuración de entrenamiento. El repositorio ocupa 0,2 GB, lo que incluye los pesos y los artefactos de TensorBoard generados durante el entrenamiento.

Su relevancia es fundamentalmente didáctica y de investigación en RL multiagente: sirve como referencia reproducible de un entrenamiento POCA en SoccerTwos y puede reanudarse o evaluarse con la librería ml-agents. No dispone de model card detallada, licencia declarada ni métricas de rendimiento publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP) entrenada con POCA sobre ML-Agents; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observaciones por paso, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (y .nn de ML-Agents, según el flujo de publicación) |

## Arquitectura y entrenamiento

El agente se entrena con POCA, un algoritmo de la familia de policy gradient con recorte de acciones que ML-Agents implementa para escenarios cooperativos y competitivos. La política es una red MLP que procesa las observaciones del entorno SoccerTwos (posiciones, velocidades y estado de balón y jugadores) y produce acciones de movimiento y disparo. No hay datos publicados sobre número de pasos de entrenamiento, hiperparámetros, composición de recompensas ni uso de curricula o self-play.

El repositorio incluye artefactos de TensorBoard, lo que sugiere que el autor registró curvas de entrenamiento, pero no se han publicado métricas agregadas ni configuración YAML en la información disponible. El entrenamiento puede reanudarse con `mlagents-learn <config>.yaml --run-id=<id> --resume`, según indica la model card.

## Capacidades

- Control de agente en el entorno SoccerTwos de Unity ML-Agents (fútbol 2 contra 2).
- Toma de decisiones por paso a partir de observaciones vectoriales del simulador.
- Política cooperativa entrenada con POCA, adecuada para escenarios multiagente.
- Exportación a ONNX para inferencia fuera de Unity o integración en otros runtimes.
- Reanudación del entrenamiento con la CLI de ML-Agents.
- Visualización del agente en el navegador mediante el visor de Hugging Face (https://huggingface.co/unity).
- No soporta tool calling, generación de texto, visión, audio ni razonamiento multi-step en el sentido de los LLM.

## Casos de uso

- Evaluación de algoritmos de RL multiagente: cargar el agente en SoccerTwos y comparar su política frente a agentes propios o baseline para estudiar convergencia y comportamiento cooperativo.
- Reproducción de experimentos: reanudar el entrenamiento con `mlagents-learn --resume` para verificar curvas de TensorBoard y ajustar hiperparámetros de POCA.
- Docencia en cursos de deep RL: usar el agente como ejemplo funcional de un entrenamiento POCA publicado en el Hub, siguiendo los tutoriales de Hugging Face Deep RL Course.
- Inferencia en producción dentro de Unity: integrar el archivo ONNX en un build de Unity para demostraciones interactivas o prototipos de juego.
- Benchmark de entornos ML-Agents: servir como referencia de política entrenada para medir la dificultad del entorno SoccerTwos frente a otros algoritmos (PPO, SAC, self-play).
- Investigación en simulación deportiva: analizar las trayectorias y decisiones del agente para estudiar estrategias emergentes en fútbol 2v2.
- Integración en pipelines de ML-Agents: usar el modelo como checkpoint intermedio en un ciclo de entrenamiento por curricula o self-play.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (política MLP de tamaño reducido; el repositorio completo ocupa 0,2 GB). Cabe en cualquier GPU consumer, incluida una GTX 1650 o iGPU moderna.
- GPU recomendadas: no se requiere GPU para inferencia; una RTX 3060 o superior acelera el entrenamiento y la simulación.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: Unity ML-Agents (runtime nativo), ONNX Runtime, y el visor web de Hugging Face para ML-Agents.
- Latencia y throughput estimados: no disponibles; dependen del entorno Unity y del hardware. La inferencia de una MLP de este tamaño es del orden de microsegundos en GPU y pocos milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| eorikun/poca-SoccerTwos | SoccerTwos | POCA | no disponible | no aplica | no disponible | Hugging Face |
| Agentes oficiales de Unity ML-Agents (p. ej. los publicados en huggingface.co/unity) | SoccerTwos y otros entornos | PPO/POCA | no disponible | no aplica | según repositorio oficial | Hugging Face |
| Checkpoints de referencia del Deep RL Course (Huggy, Pyramids, etc.) | Varios entornos ML-Agents | PPO | no disponible | no aplica | según repositorio del curso | Hugging Face |

La comparación cuantitativa no es posible porque no se han publicado métricas de recompensa, win rate ni parámetros del modelo. Los agentes oficiales de Unity y los del curso de Hugging Face son las alternativas naturales de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en SoccerTwos; no generaliza a otros entornos ni tareas.
- No hay licencia declarada: el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- No se documentan parámetros, hiperparámetros ni métricas de rendimiento, lo que impide evaluar su calidad objetivamente.
- Riesgo de sobreajuste al escenario de entrenamiento y a la configuración concreta de recompensas.
- Sin información sobre sesgos del entorno ni sobre diversidad de episodios de entrenamiento.
- La fecha de creación indicada (2026-12-11) es futura respecto a la información habitual del Hub; conviene verificar la integridad del repositorio antes de usarlo en producción.
- No apto para tareas de lenguaje natural, visión, audio ni tool calling.
- El visor web de Hugging Face solo funciona si el entorno SoccerTwos está soportado por el visor oficial de Unity.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eorikun/poca-SoccerTwos
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto del Deep RL Course (Huggy): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes ML-Agents en Hugging Face: https://huggingface.co/unity
