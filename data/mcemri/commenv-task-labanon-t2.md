# mcemri/commenv-task-labanon-t2

## Resumen

`mcemri/commenv-task-labanon-t2` es un checkpoint de investigación publicado por el usuario independiente mcemri, resultado de afinar por refuerzo (GRPO) el modelo base Qwen/Qwen3-4B para que actúe como un equipo de tres agentes que colaboran en una tarea de experimentación. En cada ronda, los agentes reciben 27 combinaciones de tres ajustes con resultados reales procedentes de tablas de barrido de FCNet, disponen de seis turnos para comunicarse en un tablero compartido y deben nombrar la mejor combinación. La particularidad de este run (`task_labanon_t2`) es que los nombres de los ajustes y sus valores están ocultos y se sortean de nuevo en cada ronda, de modo que no se puede memorizar la posición de los buenos ajustes en una tabla.

El modelo no es un producto: la propia model card lo describe como un checkpoint de investigación. Parte de `mcemri/commenv-e1-t2-combined` (paso 40) y entrena 30 pasos adicionales. El interés radica en que evalúa si un equipo de agentes aprende a elegir sus experimentos a partir de los resultados observados, y el resultado reportado es negativo: con nombres ocultos, los agentes aciertan la mejor combinación el 27% de las veces en rondas FCNet y el 34% en NAS-Bench-201, frente al 17% y 15% del modelo de partida.

La relevancia es metodológica: sirve para estudiar el comportamiento emergente de equipos de agentes entrenados con RL en entornos de comunicación, y para comparar variantes con y sin nombres visibles. El repositorio ocupa 33 GB porque incluye tanto los pesos exportados (8,3 GB) como el estado del entrenador (23 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `export/global_step_30/policy`); checkpoint del entrenador en 4 shards (23 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decoder-only de 4 mil millones de parámetros. Sobre esa base se aplica un ajuste fino con aprendizaje por refuerzo mediante GRPO (Group Relative Policy Optimization) durante 30 pasos, partiendo del checkpoint `mcemri/commenv-e1-t2-combined` en el paso 40. El entorno de entrenamiento es una tarea multiagente: tres agentes comparten un tablero de comunicación durante un máximo de seis turnos, cada uno arranca con 3 resultados y puede entrenar hasta 3 combinaciones más (una por turno), y al final cada agente debe nombrar la mejor combinación entre 27 posibles.

La innovación del run es el ocultamiento de nombres: cada ronda presenta combinaciones como "setting A option 2, setting B option 1, setting C option 3", sin nombrar el conjunto de datos, los ajustes ni sus valores, y las etiquetas se sortean de nuevo en cada ronda. Esto impide que el modelo explote la memorización de posiciones favorables en la tabla. Los resultados proceden de tablas reales de barrido de FCNet y de NAS-Bench-201. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset más allá de estas rondas.

## Capacidades

- Generación de texto y razonamiento multi-turno en el contexto de una tarea de experimentación colaborativa.
- Comunicación entre agentes a través de un tablero compartido durante hasta seis turnos.
- Selección de experimentos a partir de resultados observados (elegir qué combinaciones entrenar).
- Agregación de resultados y consenso para nombrar la mejor combinación vista.
- Entrenamiento y evaluación sobre dos dominios de datos: FCNet y NAS-Bench-201.
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: el checkpoint sirve como punto de partida o referencia para estudiar cómo emerge (o no) la coordinación en equipos de tres agentes con comunicación limitada a seis turnos.
- Estudio de selección de experimentos automatizada: permite analizar si un equipo de agentes elige sus ejecuciones a partir de los resultados observados en lugar de memorizar posiciones, comparando el run con nombres ocultos frente a la variante con nombres visibles.
- Reproducción de experimentos académicos: al publicarse el estado del entrenador en `ckpt/global_step_30`, se puede continuar el entrenamiento y replicar las condiciones del run.
- Evaluación de estrategias de consenso: útil para medir cómo los agentes acuerdan la mejor combinación y qué cobertura logran (4,9 combinaciones distintas de 9 posibles en los resultados reportados).
- Benchmark de entornos de comunicación: sirve como referencia para comparar entornos `commenv` con distintas tareas (logic puzzles, experiments) y distintos regímenes de información.
- Análisis de brecha entre agente individual y equipo: el modelo permite contrastar el rendimiento de un solo agente (47% y 51%) frente al equipo (27% y 34%) en las mismas rondas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 400 rondas reservadas con nombres ocultos. La métrica principal es el porcentaje de rondas en que los agentes nombran la mejor combinación.

| Metrica | FCNet | NAS-Bench-201 |
|---|---|---|
| Acierto del equipo (este run) | 27% | 34% |
| Acierto del modelo de partida | 17% | 15% |
| Acierto del run con nombres visibles | 31% | 33% |
| Acierto de un agente solo (este run) | 47% | 51% |
| Acierto de un agente solo (modelo de partida) | 50% | 51% |
| Acierto de un agente solo (nombres visibles) | 31% | 45% |
| Combinaciones entrenadas por ronda | 8,0 de 9 (antes 5,4) | no disponible |
| Mejor combinación entrenada | 30% (elección ciega: 27%) | 36% (elección ciega: 29%) |
| Cobertura de combinaciones distintas | 4,9 de 9 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Pesos exportados: 8,3 GB en safetensors, lo que corresponde a 4 mil millones de parámetros en precisión de 16 bits.
- VRAM estimada para inferencia: en torno a 9-10 GB en FP16/BF16; aproximadamente 5-6 GB en cuantización de 8 bits y 3-4 GB en 4 bits (estimación a partir del tamaño de parámetros, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en lote; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en FP16 y en tarjetas con 8 GB en cuantización de 4 bits.
- Opciones de despliegue: Transformers (carga indicada en la model card con `AutoModelForCausalLM` y subcarpeta `export/global_step_30/policy`); vLLM, llama.cpp u Ollama requerirían conversión de formato, no documentada.
- Latencia y throughput: no disponibles.
- Para continuar el entrenamiento se necesita además el checkpoint del entrenador (23 GB en 4 shards), lo que eleva el requisito de almacenamiento a 33 GB en total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-labanon-t2 | 4B | no disponible | 27% FCNet / 34% NAS | Apache-2.0 | Hugging Face |
| mcemri/commenv-task-lab-t2 | 4B | no disponible | 31% FCNet / 33% NAS | Apache-2.0 | Hugging Face |
| mcemri/commenv-e1-t2-combined | 4B | no disponible | 17% FCNet / 15% NAS | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4B | no disponible | no evaluado en esta tarea | Apache-2.0 | Hugging Face |

La comparación relevante es interna a la familia `commenv`, ya que no existen modelos públicos equivalentes entrenados específicamente para esta tarea de experimentación multiagente.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: la model card lo declara explícitamente y no está pensado para uso en producción.
- Rendimiento negativo en la tarea objetivo: el equipo acierta menos que un agente individual (27% y 34% frente a 47% y 51%), lo que indica que el entrenamiento no logra la coordinación esperada.
- Las ejecuciones elegidas son casi tan buenas como elecciones ciegas (30% frente a 27% en FCNet; 36% frente a 29% en NAS), lo que sugiere que la selección de experimentos no mejora sustancialmente.
- Evaluación limitada: un solo run de entrenamiento y un solo run de puntuación, sin intervalos de confianza ni repeticiones.
- Sin datos sobre sesgos, alucinación o comportamiento fuera del entorno de entrenamiento.
- Idiomas soportados no documentados; el uso previsto es en inglés dentro del entorno `commenv`.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está validado para ninguna aplicación comercial.
- El repositorio incluye 23 GB de estado del entrenador que no son necesarios para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-labanon-t2
- Modelo de partida: https://huggingface.co/mcemri/commenv-e1-t2-combined
- Variante con nombres visibles: https://huggingface.co/mcemri/commenv-task-lab-t2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
