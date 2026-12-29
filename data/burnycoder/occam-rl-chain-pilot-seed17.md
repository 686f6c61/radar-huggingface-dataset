# BurnyCoder/occam-rl-chain-pilot-seed17

## Resumen
`BurnyCoder/occam-rl-chain-pilot-seed17` es un adaptador LoRA (PEFT) entrenado mediante aprendizaje por refuerzo sobre el modelo base `Qwen/Qwen3.5-0.8B`. Lo publica el usuario BurnyCoder como parte de un proyecto de investigación abierto sobre razonamiento encadenado con un juez LLM ("occams-razor-reinforcement-learning-llm-as-a-judge"). El adaptador se ha entrenado sobre una tarea concreta de "chain sum": cadenas de sumas y restas enteras en las que el modelo debe mostrar el cálculo paso a paso y emitir el resultado final dentro de etiquetas `answer`.

Se trata de un experimento piloto de muy pequeño alcance: 8 actualizaciones de entrenamiento en 10,6 minutos, con 29 de 32 respuestas correctas y una tasa de jueces inválidos de 1 sobre 8. Su relevancia es metodológica más que práctica, ya que documenta con detalle un protocolo de RL con juez LLM, sus métricas de recompensa y sus limitaciones. La licencia Apache 2.0 y el formato PEFT estándar permiten reproducir el ajuste sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3.5-0.8B); no disponible el detalle interno del modelo base |
| Parametros totales | No disponible el número de parámetros del adaptador; modelo base de 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA entrenado con la librería PEFT sobre `Qwen/Qwen3.5-0.8B`. El entrenamiento emplea aprendizaje por refuerzo con un juez LLM que evalúa las respuestas de la tarea "chain sum", donde el modelo debe resolver expresiones como `24 + 29 - 66 + 98` mostrando cada paso en notación matemática y terminando con la respuesta encerrada en etiquetas `answer`.

El piloto realizó 8 actualizaciones de entrenamiento en 10,6 minutos y modificó 192 tensores. Se registraron 32 respuestas, de las cuales 31 tuvieron un envío válido y 30/32 terminaron con el entero correcto según el diagnóstico laxo; 29/32 fueron correctas y 24/32 recibieron bonus. El juez produjo 1 llamada inválida de 8, lo que afectó a 4 de 28 muestras candidatas elegibles tras reutilizar juicios idénticos. En los grupos con respuestas correctas, la puntuación pagada no varió en 0/8 grupos, y el juez de entrenamiento no alcanzó la calificación requerida según el propio informe. La memoria GPU libre mínima muestreada fue de 3848 MiB y ninguna respuesta agotó el contexto.

## Capacidades
- Razonamiento aritmético encadenado: resuelve cadenas de sumas y restas enteras mostrando pasos intermedios.
- Formato estructurado de salida: produce notación matemática intermedia y encierra el resultado en etiquetas `answer`.
- Ajuste ligero sobre el modelo base Qwen3.5-0.8B, por lo que hereda (en la medida que conserve el ajuste LoRA) sus capacidades generales de generación y conversación.
- Capacidad de instrucción limitada al dominio de la tarea de entrenamiento; no se documentan capacidades de código, visión, audio ni tool calling en la información disponible.
- Soporte multilingüe: no disponible.

## Casos de uso
- Evaluación de protocolos de RL con juez LLM: el adaptador sirve como artefacto reproducible para auditar cómo varían las recompensas y los juicios en un entrenamiento experimental.
- Investigación sobre razonamiento paso a paso en modelos pequeños: permite comparar el efecto del ajuste LoRA frente al modelo base en tareas aritméticas encadenadas.
- Docencia y experimentación educativa: ofrece un ejemplo real y bien documentado de PEFT + RL sobre un modelo de 0,8B en una GPU consumer.
- Pruebas de infraestructura de entrenamiento: los registros de memoria (mínimo 3848 MiB libres) y de actualizaciones (8 en 10,6 minutos) permiten dimensionar experimentos similares.
- Anexo metodológico en publicaciones: los informes enlazados sobre el protocolo y las revisiones independientes sirven como material citable en trabajos de evaluación de jueces LLM.
- Auditoría de recompensa: analizar los grupos donde el bonus varía entre respuestas correctas, útil para diseñar funciones de recompensa más robustas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas del entrenamiento (no comparables con benchmarks estándar):

| Métrica | Valor |
|---|---|
| Respuestas correctas | 29/32 |
| Bonus pagado | 24/32 |
| Recompensa variable | 3/8 grupos |
| Bonus varía | 3/8 grupos |
| Entre respuestas correctas | 1/8 grupos |
| Gradiente > 0 | 8/8 |
| Tensores modificados | 192 |
| Respuestas con envío válido | 31/32 |
| Entero final correcto (diagnóstico laxo) | 30/32 |
| Llamadas al juez inválidas | 1/8 |
| Memoria GPU libre mínima | 3848 MiB |
| Respuestas que agotaron contexto | 0 |
| Tiempo de entrenamiento | 10,6 minutos (8 actualizaciones) |

## Requisitos de hardware
- VRAM estimada: el entrenamiento muestreó un mínimo de 3848 MiB de GPU libre; la inferencia con el adaptador sobre Qwen3.5-0.8B cabe en GPUs consumer de 8 GB o incluso en configuraciones más modestas con cuantización.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para inferencia; para entrenamiento comparable, ni una RTX 3060 ni una RTX 4060 tienen problema con 4 GB libres.
- ¿Cabe en consumer GPU?: sí, con margen holgado dado el tamaño de 0,8B y el adaptador de ~0,1 GB.
- Opciones de despliegue: PEFT con transformers para cargar el adaptador sobre el modelo base; no se documentan formatos GGUF ni despliegue en vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-pilot-seed17 (este) | 0,8B base + LoRA | No disponible | apache-2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de RL con juez LLM | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA de RL con juez sobre modelos de ~0,8B), por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias
- Es un experimento piloto de 8 actualizaciones; el ajuste puede ser frágil y no generaliza fuera de la tarea "chain sum".
- El juez de entrenamiento no calificó según el informe del autor, y se produjo 1 llamada inválida de 8 que afectó a 4 de 28 muestras elegibles.
- La recompensa no discriminó entre respuestas correctas (0/8 grupos con puntuación pagada distinta), lo que limita la señal de aprendizaje.
- Se identificó al menos un grupo con un entero etiquetado incorrecto junto a uno correcto.
- Riesgo de alucinación inherente a modelos de 0,8B y a la evaluación mediante juez LLM.
- Idiomas soportados e impacto de cuantización no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el autor no garantiza la calidad del adaptador en producción.
- El repo ocupa ~0,1 GB y tiene 34 descargas; el soporte comunitario es mínimo.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-pilot-seed17
- Protocolo del experimento: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/pilot
- Revisiones y limitaciones: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
