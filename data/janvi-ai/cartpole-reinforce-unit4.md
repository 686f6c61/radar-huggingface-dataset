# janvi-ai/CartPole-REINFORCE-Unit4

## Resumen

CartPole-REINFORCE-Unit4 es una implementación didáctica del algoritmo de policy gradient REINFORCE aplicado al entorno CartPole-v1 de Gymnasium. Lo publica el usuario janvi-ai en Hugging Face como parte de la Unit 4 del curso Deep RL Class, con el objetivo de demostrar una implementación correcta del algoritmo en un entorno de control clásico de baja dimensionalidad. No es un modelo de lenguaje ni un sistema de propósito general: es un agente de reinforcement learning con una política neuronal muy pequeña entrenada para equilibrar un poste sobre un carro.

El agente resuelve un problema concreto: aprender una política estocástica que maximice la recompensa acumulada en CartPole-v1 (mantener el poste en vertical el mayor tiempo posible). La red es un perceptrón multicapa de 4 entradas, una capa oculta de 16 neuronas con activación ReLU y 2 salidas que parametrizan una distribución categórica sobre las acciones (mover el carro a izquierda o derecha).

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo mínimo reproducible de REINFORCE con corrección explícita del aplanado de tensores en la pérdida de política, un error frecuente en implementaciones noveles. El checkpoint entrenado alcanza una recompensa media de 481,50 en 10 episodios de evaluación, por encima del umbral de 350 que se considera resuelto en CartPole-v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) con política categórica; algoritmo REINFORCE (policy gradient) |
| Parametros totales | 4×16 + 16 + 16×2 + 2 = 114 (estimado a partir de las capas declaradas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de RL con observación de 4 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint PyTorch (`.pth`): `cartpole_corrected_200.pth` |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal totalmente conectada de tres capas: entrada de 4 neuronas (posición del carro, velocidad, ángulo del poste y velocidad angular), capa oculta de 16 neuronas con ReLU y capa de salida de 2 neuronas que alimentan una distribución categórica para la selección de acción. El agente sigue el algoritmo REINFORCE clásico: muestrea trayectorias completas con la política actual, calcula los retornos descontados y actualiza los parámetros mediante ascenso de gradiente sobre la log-verosimilitud ponderada por el retorno.

El entrenamiento se realizó durante 200 episodios con optimizador Adam, tasa de aprendizaje 0,01 y factor de descuento gamma igual a 1,0 (sin descuento, coherente con un entorno episódico de horizonte corto). La model card destaca una innovación técnica menor pero relevante para la corrección del algoritmo: la pérdida de política aplana correctamente los tensores de log-probabilidad para garantizar la multiplicación elemento a elemento con los retornos y evitar un broadcasting no deseado, un fallo habitual en implementaciones de REINFORCE. No se documenta el uso de baseline, ventaja ni normalización de retornos.

## Capacidades

- Control de política en el entorno CartPole-v1: selecciona acciones discretas (izquierda/derecha) a partir de observaciones de 4 dimensiones.
- Aprendizaje por policy gradient mediante REINFORCE con política estocástica categórica.
- Generalización dentro del mismo entorno: la política entrenada mantiene el poste durante episodios de hasta 500 pasos.
- Reproducibilidad didáctica: el código y el checkpoint sirven como referencia de implementación correcta de REINFORCE.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Docencia de reinforcement learning: usar el checkpoint y la implementación como ejemplo mínimo de REINFORCE en un curso introductorio, comparando la política aprendida con una política aleatoria.
- Verificación de implementaciones propias: servir de referencia para comprobar que el aplanado de log-probabilidades y la multiplicación por retornos están bien implementados antes de escalar a entornos mayores.
- Baseline en experimentos de CartPole-v1: comparar variantes (con baseline, con normalización de retornos, con GAE) contra esta política de referencia con recompensa media de 481,50.
- Pruebas de infraestructura de RL: validar pipelines de entrenamiento y evaluación en Gymnasium con un agente de bajo coste computacional.
- Demostraciones interactivas: integrar la política en una visualización del entorno CartPole para mostrar el comportamiento de un agente entrenado en tiempo real.
- Estudio de estabilidad de policy gradient: analizar la varianza de recompensa entre episodios (desviación típica de 37,64) y su relación con la ausencia de baseline y de descuento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Tarea | Reinforcement Learning |
| Dataset / entorno | CartPole-v1 |
| Recompensa media (10 episodios) | 481,50 |
| Desviación típica | 37,64 |
| Media menos desviación | 443,86 |
| Objetivo | 350 |
| Objetivo alcanzado | Sí |

Recompensas por episodio en la evaluación: 392, 500, 500, 500, 500, 500, 423, 500, 500, 500. El máximo de recompensa en CartPole-v1 es 500 por episodio, por lo que 8 de los 10 episodios alcanzan el techo del entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable (menos de 10 MB para el checkpoint de 114 parámetros).
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalización perceptible.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una GPU integrada.
- Opciones de despliegue: PyTorch en Python, con Gymnasium para la evaluación; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia es del orden de microsegundos por paso en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parámetros | Recompensa media | Licencia |
|---|---|---|---|---|---|
| CartPole-REINFORCE-Unit4 | REINFORCE | CartPole-v1 | ~114 | 481,50 | No disponible |
| Política aleatoria (baseline trivial) | Ninguno | CartPole-v1 | 0 | ~20-25 (típico) | No aplica |
| DQN estándar sobre CartPole-v1 | Deep Q-Learning | CartPole-v1 | Mayor (MLP típico) | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas concretas en la información proporcionada; la comparación con una política aleatoria y con DQN se ofrece solo como referencia conceptual de categoría.

## Limitaciones y advertencias

- El modelo es específico del entorno CartPole-v1 y no generaliza a otras tareas ni entornos.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto conversacional ni capacidades generativas.
- La licencia no está declarada, por lo que el uso comercial queda sin garantías legales hasta que el autor la especifique.
- Los resultados de benchmark no están verificados (`verified: false`) y proceden únicamente del autor.
- La evaluación se limita a 10 episodios, una muestra pequeña que produce estimaciones con alta varianza (desviación típica de 37,64).
- La política usa gamma igual a 1,0 y no emplea baseline; esto implica alta varianza en el gradiente y menor estabilidad que variantes como REINFORCE con baseline o actor-critic.
- El repositorio tiene un tamaño de 0,0 GB y cero descargas, lo que sugiere un uso meramente didáctico y sin mantenimiento.
- No se documentan sesgos ni riesgos de alucinación porque el modelo no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/janvi-ai/CartPole-REINFORCE-Unit4
- Entorno CartPole-v1 en Gymnasium: https://gymnasium.farama.org/environments/classic_control/cart_pole/
- Curso Deep RL Class: https://github.com/huggingface/deep-rl-class
- Artículo original de REINFORCE (Williams, 1992): https://link.springer.com/article/10.1007/BF00992696
