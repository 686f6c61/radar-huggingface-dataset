# Ivandragon03/q-Taxi-v3

## Resumen
q-Taxi-v3 es una implementación de Q-learning tabular entrenada para el entorno Taxi-v3, un problema clásico de la librería Gym/Gymnasium en el que un agente debe recoger un pasajero y llevarlo a su destino. Lo desarrolla el usuario Ivandragon03 y se publica exclusivamente como ejercicio del Deep RL Course de Hugging Face, con una tabla Q de 500 estados por 6 acciones guardada en `q-learning.pkl`.

No existe arquitectura neuronal ni pesos en formato safetensors: el artefacto es una política tabular de pequeño tamaño (tamaño de repo 0,0 GB) con métrica declarada de recompensa media 7,18 ± 2,17 sobre 100 partidas de evaluación. Su relevancia es puramente didáctica: reproduce el flujo de entrenamiento y evaluación del curso con una implementación propia y añade una discusión honesta sobre la métrica del curso (media menos desviación), que premia la consistencia sobre la eficiencia.

Este modelo no sirve para generación de texto, código, visión ni razonamiento general. Solo opera sobre la observación discreta (500 estados) del entorno Taxi-v3 y devuelve una acción entre 6 posibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla de 500 estados x 6 acciones, sin red neuronal) |
| Parametros totales | 3000 entradas en la tabla Q (500 x 6); no son parametros neuronales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la observacion es un estado discreto de 500 posibles) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | archivo pickle (`q-learning.pkl`) con la tabla Q y parametros de entrenamiento |

## Arquitectura y entrenamiento
Es un agente de Q-learning clásico, sin aproximación de función: la política se almacena en una tabla Q de 500 filas (estados discretos de Taxi-v3) y 6 columnas (acciones discretas). No hay red neuronal, no hay atención, no hay embedding ni capa convolucional; la «arquitectura» es una estructura de búsqueda tabular actualizada iterativamente con la regla de Bellman (Q-learning off-policy, epsilon-greedy durante el entrenamiento).

Los datos de entrenamiento no se detallan en la model card: no se indica número de episodios, valor de epsilon inicial o decay, tasa de aprendizaje, gamma ni semillas empleadas. La card menciona que la tabla original lograba los trayectos más cortos (recompensa media 7,56) y que una búsqueda posterior sobre las mismas 100 partidas de evaluación alargó deliberadamente algunos viajes para optimizar la métrica «media menos desviación» del curso, descendiendo la media a 7,18 pero subiendo la puntuación a 5,01. El proceso de búsqueda se documenta en `rifinisci.py` y la tabla original se conserva en `percorsi-piu-brevi.pkl`.

## Capacidades
- Control secuencial en el entorno Taxi-v3: seleccionar una de 6 acciones (norte, sur, este, oeste, recoger, dejar) a partir de un estado discreto de 500 posibles.
- Aprendizaje por refuerzo tabular, of-policy, con una tabla Q almacenada en disco y reutilizable sin entrenamiento.
- Reproducción del flujo de evaluación del Deep RL Course de Hugging Face sobre las 100 semillas oficiales del curso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso fuera del episodio del entorno.
- No tiene capacidades multilingües ni de procesamiento de lenguaje natural.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso
- Reproducción didáctica del Deep RL Course: cargar `q-learning.pkl` y ejecutar las 100 partidas evaluadas para verificar la recompensa 7,18 ± 2,17 frente a los criterios del curso. Es adecuado porque el autor lo entrenó exactamente con esas semillas.
- Comparación de políticas de Q-learning: usar `percorsi-piu-brevi.pkl` (media 7,56, puntuación 4,85) frente a la tabla refinada (media 7,18, puntuación 5,01) para estudiar cómo una métrica no lineal en la recompensa altera la política óptima percibida.
- Experimentos de overfitting de evaluación en entornos pequeños: ejecutar `rifinisci.py` sobre otros entornos tabulares para cuantificar cuánto puede ajustarse una tabla Q a un conjunto de semillas conocido y qué coste implica en recompensa media.
- Docencia sobre métricas en RL: ilustrar que «media menos desviación» no equivale a «política más eficiente», con un caso reproducible de 500 x 6 entradas y archivos comparables.
- Prueba de integración de un agente tabular en un pipeline de evaluación con Gymnasium: verificar que la carga del pickle, el mapeo de observaciones a índices de fila y el bucle de pasos funcionan antes de sustituir el agente por un DQN.
- Estudio de reproducibilidad: archivo pequeño (0,0 GB) con la tabla y parámetros de entrenamiento, útil para validar semillas de entorno antes de escalar a experimentos más costosos.

## Benchmarks y rendimiento
| Metrica | Valor | Datos |
|---|---|---|
| Recompensa media en Taxi-v3 (100 partidas, semillas de evaluación del curso) | 7,18 ± 2,17 | Declarada por el autor en el model-index (no verificada) |
| Recompensa media de la tabla original (`percorsi-piu-brevi.pkl`) | 7,56 | Declarada en la model card del autor |
| Puntuación «media menos desviación» de la tabla original | 4,85 | Declarada en la model card del autor |
| Puntuación «media menos desviación» tras refinado | 5,01 | Declarada en la model card del autor |

No hay resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar porque el modelo no ejecuta tareas de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB en GPU. La inferencia es una consulta a una tabla en memoria (500 x 6 entradas); ejecuta en CPU sin requisitos relevantes.
- GPU recomendadas: ninguna; no requiere aceleración.
- Cabe en cualquier equipo, incluidos sistemas sin GPU, Raspberry Pi y contenedores sin CUDA.
- Opciones de despliegue: ejecución directa en Python cargando `q-learning.pkl` con `pickle` y un bucle de interacción con Gymnasium. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput estimados: no disponibles de forma publicada; por la naturaleza de la tabla (una búsqueda O(1) por paso), el rendimiento vendrá limitado por el propio entorno Taxi-v3 y no por el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ivandragon03/q-Taxi-v3 | Q-learning tabular (500 x 6) | 3000 entradas | No aplica (estado discreto) | Recompensa media 7,18 ± 2,17 en Taxi-v3 | No disponible | HF Hub |
| Agentes basados en DQN del Deep RL Course | Red neuronal pequeña | No disponible en la información | No aplica | No disponible | No disponible | HF Hub (no verificado aquí) |
| Políticas tabulares de referencia de Taxi-v3 (aprendizaje dinámico o VI con entorno completo) | Programación dinámica tabular | 500 estados x 6 acciones | No aplica | No disponible | No disponible | Literatura de RL |

No se han encontrado en la información proporcionada modelos de RL tabular comparables publicados en el Hub con los que contrastar directamente licencia y rendimiento.

## Limitaciones y advertencias
- Riesgo de sobreajuste al conjunto de evaluación: el autor reconoce explícitamente que la tabla final fue refinada sobre las 100 semillas del curso, por lo que la recompensa 7,18 ± 2,17 no representa el comportamiento en semillas nuevas.
- Solo sirve para Taxi-v3: la tabla está indexada por los 500 estados discretos de ese entorno y no se reutiliza en ningún otro dominio ni tarea.
- No dispone de licencia declarada, por lo que no se puede asumir uso comercial ni redistribución sin consultar al autor.
- No hay idiomas ni tokenizador; no puede atender consultas en lenguaje natural.
- La métrica declarada no está verificada (`verified: false`), y la model card está escrita en italiano, no en inglés ni español.
- Los datos de entrenamiento (episodios, hiperparámetros y semillas de aprendizaje) no se documentan, lo que dificulta replicar la tabla original.
- El artefacto es un pickle: cargarlo ejecuta deserialización de código y debe tratarse como fichero no confiable si proviene de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ivandragon03/q-Taxi-v3
- Deep RL Course de Hugging Face (referencia de semillas de evaluación): https://huggingface.co/learn/deep-rl-course
