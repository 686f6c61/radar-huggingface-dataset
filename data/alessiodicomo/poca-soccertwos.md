# alessiodicomo/poca-SoccerTwos

## Resumen

`poca-SoccerTwos` es un modelo de aprendizaje por refuerzo profundo entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages, la variante de PPO implementada en Unity ML-Agents) para el entorno `SoccerTwos` de Unity ML-Agents. Lo publica el usuario `alessiodicomo` en Hugging Face y su propósito es controlar agentes que juegan al fútbol 2 contra 2 dentro de un escenario simulado de Unity.

No se trata de un modelo de lenguaje: es una política neuronal entrenada mediante refuerzo multiagente que mapea observaciones del entorno (posiciones, velocidades, orientación de balón y agentes) a acciones discretas de movimiento, rotación y patada. El repositorio ocupa 0,1 GB y contiene los artefactos de entrenamiento en formato ONNX y los ficheros de TensorBoard, junto con la configuración de ML-Agents necesaria para reanudar el entrenamiento o ejecutar la política.

Su relevancia es acotada y experimental: sirve como ejemplo reproducible de entrenamiento multiagente con ML-Agents, útil para investigadores que quieran inspeccionar una política POCA ya entrenada, comparar hiperparámetros o reanudar el entrenamiento desde un checkpoint. No hay información pública sobre el número de pasos de entrenamiento, la tasa de victorias ni los hiperparámetros exactos utilizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para ML-Agents (POCA, variante de PPO con ventajas recortadas); topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`.onnx`) y checkpoint de ML-Agents (`.nn`); ficheros de TensorBoard incluidos |

## Arquitectura y entrenamiento

El modelo se entrena con la librería Unity ML-Agents usando el algoritmo POCA, una implementación de policy gradient con ventajas recortadas pensada para entornos multiagente cooperativos y competitivos. La política consume las observaciones vectoriales que ML-Agents expone para cada agente de `SoccerTwos` (posición y velocidad relativas de balón, compañero y rivales, más un vector de raycast opcional según la configuración del entorno) y produce acciones discretas de movimiento, rotación y chut.

No se dispone de información sobre el número total de pasos de entrenamiento, la composición de los episodios, el uso de recompensas intrínsecas, el tamaño de la red (capas y unidades) ni si se aplicaron técnicas de currículo o self-play. El repositorio incluye los logs de TensorBoard, que permitirían reconstruir parte de estas métricas, pero no se han publicado en la model card.

## Capacidades

- Control de agentes en el entorno `SoccerTwos` de Unity ML-Agents (fútbol 2 contra 2).
- Política multiagente entrenada con POCA; puede desplegarse como comportamiento de agente en Unity o vía ONNX.
- Reanudación del entrenamiento desde el checkpoint publicado mediante `mlagents-learn --resume`.
- Inspección de curvas de entrenamiento a través de los logs de TensorBoard incluidos.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas ni visión.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni modo thinking.

## Casos de uso

- Reproducción de experimentos de RL multiagente: cargar el checkpoint en ML-Agents y reanudar el entrenamiento con distintos hiperparámetros para estudiar la sensibilidad del algoritmo POCA en `SoccerTwos`.
- Evaluación comparativa de algoritmos: usar esta política como línea base POCA frente a políticas PPO o SAC entrenadas en el mismo entorno.
- Docencia de aprendizaje por refuerzo: servir de ejemplo funcional de un agente entrenado con ML-Agents para cursos y talleres, ya que el repositorio incluye los artefactos necesarios para inspeccionarlo.
- Análisis de curvas de aprendizaje: explotar los logs de TensorBoard para estudiar la evolución de la recompensa acumulada y la entropía de la política durante el entrenamiento.
- Despliegue en Unity para demos interactivas: exportar el modelo ONNX e integrarlo en una build de Unity que use el `BehaviorParameters` del entorno `SoccerTwos`.
- Investigación en self-play y currículos: partir de esta política como oponente inicial en experimentos de entrenamiento continuado con poblaciones de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasa de victorias, recompensa media por episodio, Elo frente a otras políticas ni curvas de aprendizaje numéricas.

## Requisitos de hardware

- Inferencia: al ser una política de ML-Agents de tamaño reducido (repositorio de 0,1 GB, con pesos ONNX), la inferencia puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU para inferencia; para reanudar el entrenamiento se recomienda una GPU con al menos 8 GB de VRAM (RTX 3060/4060 o superior), aunque el requisito exacto depende de la configuración de entrenamiento, no disponible.
- Cabe en cualquier GPU de consumo e incluso en CPU para despliegue de la política.
- Opciones de despliegue: Unity ML-Agents (runtime de Inference Engine con Barracuda o Sentis), ONNX Runtime y `mlagents-learn` para entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alessiodicomo/poca-SoccerTwos` | SoccerTwos | POCA | ONNX / .nn | no disponible | Hugging Face |
| Políticas oficiales de Unity ML-Agents para SoccerTwos | SoccerTwos | PPO | .nn / ONNX | MIT (repo ML-Agents) | GitHub de Unity Technologies |
| Políticas de la comunidad para SoccerTwos en Hugging Face (org. `unity`) | SoccerTwos | PPO / POCA | .nn / ONNX | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Específico del entorno `SoccerTwos`: la política no generaliza a otras tareas ni a variantes del entorno con observaciones o acciones distintas.
- Sin licencia declarada: no se especifican términos de uso comercial ni de redistribución; conviene contactar con el autor antes de usarlo en producción.
- Sin métricas publicadas: no hay evidencia de rendimiento (tasa de victorias, recompensa media) que permita evaluar su calidad frente a otras políticas.
- Riesgo de sobreajuste a la configuración de entrenamiento concreta (número de agentes, semilla, hiperparámetros) no documentada.
- Sin información sobre sesgos: en RL multiagente pueden aparecer comportamientos degenerados o explotación de artefactos del simulador que no se han documentado.
- Repositorio con 0 descargas y 0 likes: no hay validación por parte de la comunidad.
- Fecha de creación registrada en 2026-12-07, posterior a la fecha habitual de publicación; conviene verificar la integridad de los artefactos antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiodicomo/poca-SoccerTwos
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto de ML-Agents en Hugging Face: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización de Unity en Hugging Face: https://huggingface.co/unity
