# Isics/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente entrenado mediante aprendizaje por refuerzo profundo (deep reinforcement learning) que juega al entorno SoccerTwos de Unity ML-Agents. El modelo ha sido publicado por el usuario Isics en Hugging Face y emplea el algoritmo POCA (Policy Optimization with Clipped Advantages), una variante de policy gradient implementada en la librería ML-Agents de Unity. El repositorio contiene los artefactos de entrenamiento (pesos en formato ONNX y ficheros de TensorBoard) generados durante el proceso de aprendizaje del agente en el escenario de fútbol 2 contra 2.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal entrenada para controlar agentes en un entorno de simulación física. Su relevancia es acotada al ecosistema ML-Agents y a la investigación en RL aplicado a videojuegos y robótica simulada. El tamaño del repositorio es de aproximadamente 0,1 GB, coherente con una política de red neuronal pequeña y sus registros de entrenamiento.

La información pública disponible es muy limitada: no se especifican la arquitectura exacta de la red, el número de parámetros, la licencia ni los idiomas (no aplica en este caso). La model card se limita a describir el uso del agente con ML-Agents y a enlazar los tutoriales oficiales de Unity.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada con POCA (ML-Agents); arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (y presumiblemente .nn de ML-Agents) |

## Arquitectura y entrenamiento

El agente se ha entrenado con la librería Unity ML-Agents empleando el algoritmo POCA, un método de optimización de política con ventajas recortadas (clipped advantages) que forma parte de la familia de algoritmos de policy gradient disponibles en el toolkit. La política recibe observaciones del entorno SoccerTwos (estado del campo, posiciones de jugadores y balón) y produce acciones de movimiento y control del balón para dos agentes cooperativos frente a dos oponentes.

No se dispone de información sobre el número de pasos de entrenamiento, la composición del dataset (generado por interacción con el simulador), la arquitectura exacta de la red (capas, unidades, funciones de activación) ni sobre el uso de técnicas adicionales como curriculum learning, self-play o recompensas moldeadas. El repositorio incluye ficheros de TensorBoard que presumiblemente contienen las curvas de entrenamiento, pero no se han publicado métricas en la model card.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (fútbol 2 contra 2).
- Toma de decisiones en tiempo real a partir de observaciones del simulador.
- Coordinación implícita entre dos agentes del mismo equipo (si el entrenamiento se realizó en modo cooperativo).
- Despliegue en el visor web de Hugging Face para ML-Agents (Watch the agent play).
- Reanudación del entrenamiento mediante `mlagents-learn --resume`.
- Exportación a ONNX para inferencia en Unity o en otros runtimes compatibles.
- No soporta tool calling, generación de texto, visión, audio ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Investigación en RL multiagente: el agente sirve como línea base para comparar algoritmos (PPO, SAC, POCA) en entornos cooperativos de ML-Agents.
- Docencia y tutoriales: útil para demostrar el flujo completo de entrenamiento, exportación a ONNX y despliegue en el visor de Hugging Face, siguiendo los tutoriales oficiales de Unity.
- Evaluación de robustez: permite medir el comportamiento de una política POCA frente a oponentes con distintas estrategias en SoccerTwos.
- Prototipado de agentes para videojuegos: el pipeline ML-Agents → ONNX → Unity es directamente reutilizable para integrar el agente en un proyecto de juego.
- Reproducción de experimentos: los ficheros de TensorBoard y los pesos permiten reanudar o auditar el entrenamiento con `--resume`.
- Benchmarking de infraestructura de RL: al ser un entorno ligero, sirve para validar pipelines de entrenamiento distribuido o de inferencia en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja (política de red pequeña; cabe holgadamente en cualquier GPU consumer, incluso en CPU).
- GPU recomendadas: no se requiere GPU dedicada para inferencia; para reentrenamiento se recomienda al menos una GPU con 4-8 GB de VRAM (no especificado por el autor).
- Cabe en GPU consumer: sí, en cualquier GPU moderna (GTX 1050 o superior) e incluso en CPU.
- Opciones de despliegue: Unity ML-Agents (runtime nativo), ONNX Runtime, visor web de Hugging Face para ML-Agents.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del bucle de simulación de Unity.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Isics/poca-SoccerTwos | SoccerTwos | POCA | ONNX | no disponible | Hugging Face |
| Agentes oficiales de Unity ML-Agents | SoccerTwos | PPO (por defecto) | .nn / ONNX | MIT (toolkit) | GitHub Unity |
| Otros agentes de la comunidad en Hugging Face (p. ej. variantes PPO de SoccerTwos) | SoccerTwos | PPO | ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (tasa de victoria, recompensa media) para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Información muy escasa: no se especifican licencia, arquitectura, hiperparámetros ni métricas de rendimiento, lo que dificulta su uso en producción o su comparación rigurosa.
- Especialización total: el agente solo funciona en el entorno SoccerTwos; no es transferible a otras tareas sin reentrenamiento.
- Sin datos de rendimiento: no se puede afirmar que supere a las políticas de referencia de Unity ni a otros agentes de la comunidad.
- Licencia no disponible: no se puede garantizar el uso comercial; conviene contactar con el autor antes de reutilizarlo.
- Dependencia del ecosistema Unity ML-Agents: requiere versiones compatibles del toolkit y del entorno para su correcta ejecución.
- Riesgo de sobreajuste a oponentes concretos: al no documentarse el régimen de entrenamiento (self-play, oponentes fijos), el comportamiento frente a políticas distintas es incierto.
- Sin soporte multilingüe ni de lenguaje natural: no aplica como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Isics/poca-SoccerTwos
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes ML-Agents en Hugging Face: https://huggingface.co/unity
