# Daniele-04/ppo-SnowballTarget

## Resumen

ppo-SnowballTarget es una política de refuerzo entrenada con PPO (Proximal Policy Optimization) en Unity ML-Agents para el entorno SnowballTarget, correspondiente a la unidad 5 del curso de Deep Reinforcement Learning de Hugging Face. El autor, Daniele-04, entrenó el agente desde cero y publica el resultado como un archivo ONNX exportado junto con los registros de entrenamiento y evaluación. No es un modelo de lenguaje: es un agente de control que mapea observaciones del simulador a acciones discretas.

El entorno SnowballTarget es una tarea de disparo de bolas de nieve contra objetivos. Las observaciones combinan sensores de rayos y vectores de tamaño [27, 99, 99, 3, 132], y la política actúa sobre salidas discretas (discrete_actions) muestreadas directamente del modelo aprendido. La evaluación del autor reporta una recompensa media de 30,1037 ± 1,5399 en 704 episodios de prueba distribuidos en cuatro semillas de lanzamiento, frente al objetivo sugerido de 15 en el cuaderno del curso.

Su relevancia es acotada y de carácter didáctico: sirve como ejemplo reproducible de entrenamiento PPO en ML-Agents, con artefactos de validación, y como política lista para integrar en un runtime ONNX en CPU. El repositorio tiene 0 descargas y 0 likes, y no declara licencia ni idiomas, por lo que debe tratarse como material de curso más que como componente de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP) entrenada con PPO en Unity ML-Agents; no disponible el detalle de capas |
| Parametros totales | no disponible (384 unidades ocultas por fase de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de refuerzo; observaciones de tamaños [27, 99, 99, 3, 132]) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (SnowballTarget.onnx) |

## Arquitectura y entrenamiento

La política se entrenó con PPO, el algoritmo de optimización de política proximal implementado en Unity ML-Agents. Las observaciones del entorno son vectores y sensores de rayos con tamaños [27, 99, 99, 3, 132], y la salida es una distribución sobre acciones discretas de la que se muestrea directamente, sin correcciones programadas. El entrenamiento se organizó en cuatro fases encadenadas (snow04, snow05, snow06 y snow07), cada una con 384 unidades ocultas, tasas de aprendizaje iniciales entre 0,00016 y 0,00035, y descuento extrínseco entre 0,95 y 0,975. La línea de entrenamiento acumula 3.900.616 pasos (1.000.208 pasos por fase, salvo snow07 con 899.992).

La selección del punto de control final se hizo sobre validación con 396 episodios por candidato, maximizando la media menos la desviación estándar poblacional, con cuatro lanzamientos de prueba reservados. Se compararon variantes de temperatura de muestreo (0,4; 0,55; 0,75 y 1) y distintos pasos de entrenamiento; el mejor resultado de validación fue snow07 en el paso 899.992 con temperatura 0,4 (media 30,1490, SD 1,4514). La exportación ONNX aplica una temperatura global de 0,4 dividiendo pesos y sesgos de cada cabeza discreta, lo que preserva la acción de logit máximo y modifica las probabilidades de muestreo.

## Capacidades

- Control de un agente en el entorno Unity ML-Agents SnowballTarget mediante acciones discretas.
- Procesamiento de observaciones híbridas: sensores de rayos y vectores numéricos de tamaños [27, 99, 99, 3, 132].
- Inferencia mediante ONNX Runtime en CPU, ejecutada en la evaluación del autor.
- Muestreo estocástico de acciones controlado por temperatura y selección de la acción argmax.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, capacidades de agente basadas en lenguaje ni soporte multilingüe.

## Casos de uso

- Reproducción del curso de Deep RL de Hugging Face: la unidad 5 propone entrenar SnowballTarget; esta política y sus registros (training.json, results.json, validation.json) permiten comparar recompensas medias frente al objetivo sugerido de 15.
- Integración en un proyecto de Unity ML-Agents: el archivo ONNX puede cargarse en el runtime de Unity para sustituir al brain de entrenamiento por una política ya entrenada y validar el comportamiento en el editor.
- Evaluación offline en CPU: ONNX Runtime permite ejecutar el agente sin GPU, lo que facilita pruebas reproducibles en entornos de CI o máquinas sin acelerador.
- Análisis de sensibilidad a la temperatura: el archivo temperature.py y la exportación original permiten reconstruir la política y estudiar cómo la temperatura 0,4 altera las probabilidades de muestreo respecto al checkpoint original.
- Docencia de PPO y aprendizaje por refuerzo profundo: las cuatro fases con hiperparámetros documentados y la tabla de selección de checkpoints sirven como material de estudio sobre ajuste fino y selección de modelos.
- Desarrollo de entornos de referencia similares en Unity ML-Agents: la metodología de validación con semillas reservadas y hashes de observaciones iniciales puede reutilizarse para construir pipelines de evaluación de otros agentes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card:

| Tarea | Conjunto de datos | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | ML-Agents-SnowballTarget | mean_reward | 30,1037 +/- 1,5399 | No |

Desglose de la evaluación del autor por semilla de lanzamiento (704 episodios):

| Semilla | Episodios | Recompensa media | SD poblacional | Minimo | Maximo |
|---|---:|---:|---:|---:|---:|
| 51837 | 176 | 30,0398 | 1,3955 | 26,000 | 33,000 |
| 66091 | 176 | 30,0625 | 1,5231 | 27,000 | 35,000 |
| 75127 | 176 | 30,2330 | 1,5438 | 25,000 | 34,000 |
| 92533 | 176 | 30,0795 | 1,6769 | 26,000 | 34,000 |
| Agregado | 704 | 30,1037 | 1,5399 | 25,000 | 35,000 |

Según el autor, 458 de los 704 episodios obtuvieron al menos 30 puntos y todos alcanzaron el límite de tiempo normal. La media menos la desviación estándar mostrada es 28,5638. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- La inferencia se ejecutó en CPU con ONNX Runtime en la evaluación del autor; no se especifican requisitos de VRAM.
- Al tratarse de una red de política con 384 unidades ocultas, el peso del ONNX es compatible con equipos de escritorio sin GPU dedicada.
- GPU recomendadas: no disponible; no se reportan pruebas en A100, H100, RTX 4090 ni modelos consumer concretos.
- Opciones de despliegue: ONNX Runtime y el runtime de Unity ML-Agents. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. La model card indica que cada episodio consta de 1.000 pasos de física y 200 decisiones de política, sin medir tiempos.

## Comparativa con modelos similares

| Modelo | Entorno | Recompensa media | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-SnowballTarget (este) | ML-Agents-SnowballTarget | 30,1037 ± 1,5399 (704 episodios) | 3.900.616 | no disponible | ONNX público en Hugging Face |
| Políticas del curso Deep RL de Hugging Face | SnowballTarget | Objetivo sugerido: 15 | no disponible | no disponible | Demos en Spaces del curso |
| Otros agentes ML-Agents en Hugging Face | Entornos ML-Agents diversos | no disponible | no disponible | no disponible | Repositorios públicos |

No se dispone de comparativas aportadas por el autor ni de resultados de terceros verificados en la información disponible.

## Limitaciones y advertencias

- Modelo de refuerzo específico para un único entorno (SnowballTarget); no generaliza a otras tareas ni a variantes del simulador sin reentrenamiento.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, código, diálogo o procesamiento multilingüe.
- Riesgo de sobreajuste al registro de evaluación: las semillas y los protocolos están documentados, pero el autor advierte que nuevas ejecuciones pueden producir trayectorias y retornos distintos incluso con las mismas semillas nominales.
- La demo en navegador tiene su propio runtime y flujo aleatorio, por lo que no reproduce necesariamente los resultados locales.
- Licencia no declarada: no hay autorización explícita para uso comercial, redistribución ni modificación.
- El repositorio no incluye metadatos de idioma ni de cuantizaciones, y la información del autor está marcada como no verificada en el model-index.
- Las recompensas iniciales distintas de cero en observaciones de reinicio se registraron por separado siguiendo la convención del entrenador de ML-Agents; cualquier integración debe replicar ese tratamiento para comparar métricas.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/ppo-SnowballTarget
- Curso Deep RL de Hugging Face, unidad 5: https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
- Demo de Unity de SnowballTarget: https://huggingface.co/spaces/ThomasSimonini/ML-Agents-SnowballTarget
- Comprobador de progreso del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Política exportada: https://huggingface.co/Daniele-04/ppo-SnowballTarget/blob/main/SnowballTarget.onnx
- Registros de prueba, validación y entrenamiento: results.json, validation.json y training.json en el mismo repositorio.
- Exportación original y script de temperatura: original-export.zip y temperature.py en el mismo repositorio.
- Archivo de selección de checkpoints: https://huggingface.co/Daniele-04/ppo-SnowballTarget/blob/main/selection.json
