# mcemri/commenv-task-oolong-t2

## Resumen

`mcemri/commenv-task-oolong-t2` es un checkpoint de investigación derivado de Qwen3-4B, ajustado mediante aprendizaje por refuerzo (GRPO) para operar como un equipo de tres agentes que colaboran en tareas de lectura y agregación sobre listas largas de texto. El modelo parte de `mcemri/commenv-e1-t2-combined` (paso 40, entrenado con puzles lógicos divididos) y se entrena durante 30 pasos adicionales sobre una tarea construida a partir del benchmark Oolong (Bertsch et al. 2025, arXiv:2511.02817). No es un producto: el autor lo describe explícitamente como checkpoints de investigación.

La tarea consiste en responder preguntas de recuento de etiquetas sobre una lista de textos cortos, cada uno con fecha e identificador de usuario, donde ninguna línea lleva su etiqueta. La lista se corta en orden en tres partes, una por agente, y los agentes se comunican mediante un tablero compartido durante un máximo de seis turnos antes de emitir cada uno su respuesta, evaluada con la regla propia del benchmark.

El resultado principal es modesto: el modelo mejora como lector individual de estas listas, pero el equipo no mejora en la tarea de combinar las tres partes. Con 4.000 millones de parámetros y licencia Apache-2.0, resulta relevante como evidencia empírica sobre los límites del entrenamiento multiagente con RL en tareas de agregación distribuida, no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parámetros totales | 4.000 millones (aproximado, según modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-4B soporta contextos largos, pero el checkpoint no lo especifica) |
| Tipos de cuantización | No disponible (pesos en safetensors en precisión original) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (Transformers); checkpoint del entrenador en 4 shards (23 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B. El ajuste se realiza con GRPO (Group Relative Policy Optimization) durante 30 pasos, partiendo del checkpoint `commenv-e1-t2-combined` en el paso 40. El entrenamiento usa 1.787 rondas sobre 605 listas de aproximadamente 1.000 a 4.000 tokens, generadas por el generador propio del benchmark Oolong y siete conjuntos de datos fuente. Las preguntas evaluadas usan otros dos conjuntos (mensajes de spam y preguntas ordenadas por tipo), lo que introduce una separación entre datos de entrenamiento y de evaluación.

La innovación metodológica no está en la arquitectura, sino en el protocolo: tres instancias del mismo modelo reciben cada una un tercio de la lista, se comunican por un tablero compartido hasta seis turnos y emiten respuestas individuales puntuadas por la regla del benchmark. El autor reporta que el entrenamiento mejora la lectura individual pero no la integración de las tres partes, lo que sugiere que el RL no logró inducir estrategias efectivas de agregación distribuida en este régimen de 30 pasos.

## Capacidades

- Generación de texto y razonamiento sobre listas largas de textos cortos con metadatos (fecha, identificador de usuario).
- Recuento de etiquetas y agregación sobre listas: qué etiqueta es más común, cuántas líneas tienen una etiqueta, recuentos por usuario o por rango de fechas.
- Comunicación multiagente mediante un tablero compartido con hasta seis turnos.
- Emisión de respuesta final por agente, evaluada con la regla del benchmark Oolong.
- Lectura individual de un tercio de la lista sin acceso al tablero (capacidad medida en la evaluación).
- No se documentan capacidades de tool calling, function calling, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre colaboración multiagente: el checkpoint sirve para reproducir y analizar el experimento de tres agentes con tablero compartido, comparando el rendimiento del equipo frente al de un agente individual con un tercio de los datos.
- Estudio de los límites del RL con GRPO en tareas de agregación: permite examinar por qué 30 pasos de entrenamiento mejoran la lectura individual pero no la integración de partes, un resultado relevante para diseñar futuros experimentos.
- Evaluación de protocolos de comunicación entre agentes: el tablero compartido con seis turnos es un banco de pruebas concreto para medir si los agentes intercambian información útil o redundante.
- Análisis de recuento de etiquetas sobre listas con metadatos: útil como línea base para tareas de agregación sobre corpus con fechas e identificadores, como registros de mensajes o clasificaciones anotadas.
- Reproducción de resultados del benchmark Oolong: el checkpoint permite verificar las cifras reportadas (46% a 49% en listas de longitudes entrenadas, 46% a 51% en validación) con la regla de puntuación original.
- Punto de partida para ajustes posteriores: al incluir el checkpoint del entrenador en `ckpt/global_step_30`, puede reanudarse el entrenamiento para explorar regímenes más largos o protocolos de comunicación distintos.

## Benchmarks y rendimiento

Resultados reportados por el autor (una sola ejecución de entrenamiento; los intervalos cubren solo la elección de preguntas):

| Evaluación | Antes | Después | Diferencia (IC 95%) |
|---|---|---|---|
| Listas retenidas de longitudes entrenadas (respuesta exacta) | 46% | 49% | +2,7 puntos (-0,2 a 5,6) |
| Preguntas de validación del benchmark | 46% | 51% | +4,9 puntos (0,6 a 9,2) |
| Un agente con solo su tercio, sin tablero | 38% | 44% | +5,7 puntos (3,9 a 7,6) |
| Preguntas de recuento exacto | 21% | 24% | +2,8 puntos (-3,0 a 8,5) |
| Listas de 8.000 y 16.000 tokens | Sin cambio | Sin cambio | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,3 GB en precisión original (tamaño de los pesos en `export/global_step_30/policy`); en cuantización de 8 bits rondaría 4-5 GB y en 4 bits unos 2,5-3 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión original; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para los 8,3 GB de pesos.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 e incluso en GPUs de 12 GB si se cuantiza, aunque no se distribuyen pesos GGUF.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer` usando el subfolder `export/global_step_30/policy`; vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.
- El checkpoint del entrenador (`ckpt/global_step_30`, 23 GB en 4 shards) solo es necesario para reanudar el entrenamiento, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcemri/commenv-task-oolong-t2` | ~4.000 M | No disponible | RL multiagente sobre Oolong | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4.000 M | Contexto largo (según model card del base) | LLM generalista | Apache-2.0 | Hugging Face |
| `mcemri/commenv-e1-t2-combined` (punto de partida) | ~4.000 M | No disponible | RL sobre puzles lógicos divididos | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos multiagente entrenados con RL para tareas de agregación) no está disponible en la información proporcionada. Frente a Qwen3-4B, este checkpoint está especializado en una tarea concreta y no se espera que iguale al base en capacidades generales.

## Limitaciones y advertencias

- Checkpoint de investigación, no un producto: el autor lo declara explícitamente y no recomienda su uso en producción.
- Una sola ejecución de entrenamiento: los intervalos de confianza cubren solo la elección de preguntas, no la variabilidad entre semillas.
- El equipo no mejora en la integración de las tres partes: la ventaja sobre un agente individual con un tercio de los datos no creció, lo que limita el interés del enfoque multiagente.
- Sin mejora en listas de 8.000 y 16.000 tokens: la capacidad de generalización a contextos más largos no está demostrada.
- Recuento exacto con intervalo que cruza cero (-3,0 a 8,5): la mejora en preguntas de recuento exacto no es concluyente.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4.000 millones especializado, cabe esperar errores en recuentos y agregaciones fuera de distribución.
- Idiomas soportados no disponibles: no se documenta el comportamiento multilingüe del checkpoint.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-4B también es Apache-2.0, sin restricciones adicionales conocidas.
- Pesos solo en safetensors: no hay versiones GGUF ni cuantizadas publicadas, lo que complica el despliegue en hardware limitado.
- El checkpoint del entrenador no incluye `trainer_state.pt`, lo que puede dificultar la reanudación exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcemri/commenv-task-oolong-t2
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint de partida: https://huggingface.co/mcemri/commenv-e1-t2-combined
- Paper de Oolong (Bertsch et al. 2025): https://arxiv.org/abs/2511.02817
