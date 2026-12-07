# alessiodicomo/ppo-Pyramids

## Resumen

`alessiodicomo/ppo-Pyramids` es un modelo de aprendizaje por refuerzo (reinforcement learning) entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramids, uno de los escenarios de ejemplo de la librería Unity ML-Agents. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política neuronal que controla un agente dentro de una simulación 3D de Unity. Lo desarrolla el usuario de Hugging Face `alessiodicomo` y se publica como artefacto de entrenamiento reproducible dentro del ecosistema ML-Agents.

El modelo resuelve la tarea de navegación y recogida de recompensas en el escenario Pyramids: un agente debe desplazarse por un área con pirámides de bloques y tocar las recompensas doradas evitando las de penalización. Es relevante como ejemplo didáctico y como punto de partida para experimentos de RL con observaciones visuales, ya que el entorno Pyramids emplea observaciones por raycast y vectoriales.

La información disponible es muy escasa: el repositorio ocupa 0.0 GB, no declara licencia, idiomas ni parámetros, y no incluye resultados de benchmarks ni detalles del entrenamiento (número de pasos, hiperparámetros, arquitectura de la red). Los pesos se distribuyen en formato ONNX, propio del flujo de exportación de ML-Agents.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para PPO (ML-Agents); capas y tamaños no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX sin cuantización declarada) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo `.onnx`; también referenciado `.nn` en el flujo de ML-Agents) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la que ML-Agents genera por defecto para PPO: una red de política (actor) y una red de valor (crítico), típicamente con capas fully-connected y, en entornos con observaciones visuales, un extractor convolucional. En Pyramids las observaciones son vectoriales y por raycast, por lo que el extractor suele ser una MLP. No se dispone de la configuración exacta de capas, unidades ni funciones de activación empleadas.

El entrenamiento se realizó con el algoritmo PPO de ML-Agents, que combina optimización de política con clipping, ventaja generalizada (GAE) y regularización por entropía. No se documentan el número de pasos de entrenamiento, el tamaño del buffer, la tasa de aprendizaje, ni si se aplicaron técnicas adicionales como curriculum learning o self-play. Tampoco hay información sobre el dataset, ya que el agente aprende por interacción con la simulación y no a partir de datos etiquetados.

## Capacidades

- Control de un agente en el entorno Pyramids de Unity ML-Agents: navegación y recogida de recompensas.
- Política entrenada para decisiones continuas o discretas según la configuración del entorno (no especificada).
- Exportación a ONNX para inferencia dentro de Unity o en otros runtimes compatibles.
- Reproducibilidad del entrenamiento mediante `mlagents-learn --resume` con el fichero de configuración adecuado.
- Visualización del agente en el navegador a través del visor de Hugging Face para entornos ML-Agents.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Docencia de reinforcement learning: sirve como ejemplo funcional de un agente PPO entrenado para que estudiantes comparen curvas de aprendizaje y ajusten hiperparámetros.
- Reproducción de experimentos: permite reanudar el entrenamiento con `mlagents-learn` y evaluar el efecto de cambiar la recompensa o el número de pasos.
- Prueba de pipelines de exportación ONNX: útil para validar el flujo de ML-Agents a ONNX y la inferencia en Unity sin reentrenar.
- Benchmark interno de entornos ML-Agents: punto de referencia para medir si un nuevo agente supera la política publicada en Pyramids.
- Demostración interactiva en web: el visor de Hugging Face permite mostrar el agente jugando en el navegador, útil en materiales divulgativos.
- Base para experimentos de transferencia: la política puede servir de inicialización en variantes del escenario Pyramids con distinta disposición de recompensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima (del orden de decenas de MB), al tratarse de una red MLP pequeña para un entorno de Unity; no se dispone de cifra exacta.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (GTX 1050 o superior) y en CPU.
- Opciones de despliegue: Unity con el paquete ML-Agents, runtime ONNX (onnxruntime), visor web de Hugging Face para entornos ML-Agents.
- Latencia y throughput: no disponibles; dependen del motor Unity y del hardware.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alessiodicomo/ppo-Pyramids | Pyramids (ML-Agents) | PPO | no disponible | no aplica | no disponible | Hugging Face |
| unity/ML-Agents Pyramids (ejemplos oficiales) | Pyramids | PPO | no disponible | no aplica | licencia de Unity ML-Agents | Repositorio oficial de Unity |
| Políticas PPO de Hugging Face Deep RL Course | Varios entornos ML-Agents | PPO | no disponible | no aplica | variable por autor | Hugging Face |

No se dispone de datos de rendimiento comparables entre estas alternativas.

## Limitaciones y advertencias

- Sesgos: al entrenarse en un único entorno sintético, la política puede sobreajustarse a la disposición concreta de Pyramids y generalizar mal a variantes.
- Alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede ejecutar acciones erráticas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje; su alcance se limita al entorno Pyramids.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: no hay información sobre número de pasos, hiperparámetros ni métricas de convergencia; validar el comportamiento antes de cualquier uso serio.
- El repositorio es de 0.0 GB y no incluye documentación adicional más allá de la model card estándar de ML-Agents.

## Enlaces

- Hugging Face: https://huggingface.co/alessiodicomo/ppo-Pyramids
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto del Deep RL Course: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo del Deep RL Course: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes ML-Agents en Hugging Face: https://huggingface.co/unity
