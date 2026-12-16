# danew87/q-learning-Taxi-v3

## Resumen

`danew87/q-learning-Taxi-v3` es un agente de aprendizaje por refuerzo tabular que resuelve el entorno clásico Taxi-v3 de Gymnasium. Lo desarrolla el usuario danew87 y se publica en Hugging Face como repositorio de modelo con pipeline `reinforcement-learning`. No es una red neuronal ni un modelo de lenguaje: es una tabla Q aprendida mediante Q-learning tabular clásico.

El entrenamiento consistió en 20.000 episodios con una tasa de aprendizaje de 0,5 y un factor de descuento de 0,97. La política resultante selecciona la acción de mayor valor en cada fila de la tabla Q. La evaluación sobre 100 episodios con semillas a partir de 10101 arroja un retorno medio de 8,310 con desviación estándar poblacional de 2,629.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como línea base reproducible para comparar algoritmos de RL tabular (Q-learning, SARSA, Dyna-Q) en un entorno discreto de 500 estados y 6 acciones, y como ejemplo mínimo de publicación de un agente en el Hub con `model-index`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q estado-accion, sin red neuronal) |
| Parametros totales | No disponible (tabla de 500 estados x 6 acciones en Taxi-v3; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entorno de decision secuencial, no modelo de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

El agente implementa Q-learning tabular, un método de diferencias temporales off-policy. El espacio de estados de Taxi-v3 es discreto (500 estados) y el de acciones también (6 acciones: norte, sur, este, oeste, recoger y dejar). La tabla Q se inicializa y se actualiza iterativamente con la regla de Q-learning usando una tasa de aprendizaje de 0,5 y un descuento de 0,97 durante 20.000 episodios.

La política de explotación es codiciosa pura: en cada estado se elige la acción con el valor Q más alto de la fila correspondiente. No se documenta en la información disponible la política de exploración empleada durante el entrenamiento (por ejemplo, epsilon-greedy con decaimiento), ni la inicialización de la tabla, ni si se usó algún esquema de decaimiento de la tasa de aprendizaje. Tampoco se indica si el entrenamiento se realizó con Gymnasium o con una implementación propia.

## Capacidades

- Resolución del entorno Taxi-v3: recoger un pasajero y dejarlo en su destino con la recompensa óptima esperada del entorno.
- Política determinista codiciosa sobre una tabla Q de 500 estados x 6 acciones.
- Aprendizaje tabular sin generalización: no extrapola a estados no vistos ni a entornos distintos de Taxi-v3.
- No soporta tool calling, function calling, agentes multi-paso fuera del bucle del entorno, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de capacidades de visión o audio.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo y reproducible de Q-learning tabular para ilustrar la actualización de Bellman y la política codiciosa en un entorno discreto.
- Línea base en experimentos comparativos: comparar el retorno medio (8,310 +/- 2,629) frente a SARSA, Dyna-Q o Double Q-learning sobre el mismo entorno y presupuesto de episodios.
- Validación de pipelines de RL: integrar el agente en un bucle de evaluación con semillas fijas (a partir de 10101) para comprobar la reproducibilidad de resultados en infraestructura de CI.
- Prototipado de entornos Gymnasium: servir de referencia para verificar que un wrapper o una versión modificada de Taxi-v3 mantiene la misma dinámica de recompensas.
- Ejemplo de publicación en Hugging Face Hub: mostrar cómo se estructura una model card con `model-index` y métricas declaradas para un agente de RL.
- Análisis de sensibilidad de hiperparámetros: reentrenar con distintas tasas de aprendizaje y descuentos para estudiar el efecto sobre el retorno medio y la varianza.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Tarea | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Taxi-v3 | reinforcement-learning | mean_reward | 8.310 +/- 2.629 | No |

La evaluación se realizó sobre 100 episodios con semillas a partir de 10101. El valor se reporta como media y desviación estándar poblacional.

## Requisitos de hardware

- VRAM estimada: no aplica; el agente es una tabla Q tabular de 500 x 6 entradas, ejecutable en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer, incluido un portátil básico o una Raspberry Pi.
- Opciones de despliegue: ejecución directa en Python con Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza tabular, la inferencia por paso es una búsqueda del máximo en una fila de 6 valores.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| danew87/q-learning-Taxi-v3 | Q-learning tabular | Taxi-v3 | Tabla 500 x 6 | No aplica | 8.310 +/- 2.629 (mean_reward) | No disponible | Hugging Face |
| SARSA tabular en Taxi-v3 | SARSA | Taxi-v3 | Tabla 500 x 6 | No aplica | No disponible | No disponible | Implementación de referencia en Gymnasium |
| Dyna-Q en Taxi-v3 | Dyna-Q | Taxi-v3 | Tabla 500 x 6 | No aplica | No disponible | No disponible | Implementación de referencia en Gymnasium |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la comparativa se limita a la categoría algorítmica y al entorno.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente tabular sobre un entorno sintético, no hay sesgos de datos de entrenamiento en el sentido habitual.
- Riesgo de alucinación: no aplica; el agente no genera texto.
- Limitaciones de contexto o idioma: no aplica; el agente solo opera sobre los 500 estados y 6 acciones de Taxi-v3 y no generaliza a otros entornos.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Caveats para producción: el retorno medio de 8,310 +/- 2,629 es inferior al óptimo típico del entorno (en torno a 8-9 por episodio en políticas bien entrenadas), lo que sugiere margen de mejora; además, los resultados no están verificados por el Hub.
- El repositorio ocupa 0.0 GB y no se especifica el formato de los pesos ni los artefactos incluidos, lo que dificulta la reproducibilidad directa.
- No se documenta la política de exploración ni la inicialización de la tabla Q, factores que afectan a la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/danew87/q-learning-Taxi-v3
- Entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de Q-learning (referencia general): https://en.wikipedia.org/wiki/Q-learning
