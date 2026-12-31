# dilab-cau-llm/KRong-Decision-v1

## Resumen

KRong Decision v1 es un modelo de decisión multimodal (texto e imagen) desarrollado por el equipo dilab-cau-llm, orientado a tareas de clasificación y elección entre opciones en coreano e inglés. Se construye sobre Qwen/Qwen3.5-4B-Base (4.659.865.088 parámetros) y añade una cabeza de puntero que selecciona opciones en una sola pasada de cálculo, en lugar de generar texto libre. Está diseñado para tareas donde la respuesta es una opción predefinida: clasificación de consultas de clientes, validación de documentos contra condiciones o selección de la siguiente acción entre candidatos.

Su relevancia radica en el enfoque específico para coreano, una lengua aglutinante donde partículas y terminaciones cambian el significado de una frase, y en su rendimiento frente a modelos de decisión comparables. El modelo se entrenó primero para replicar las probabilidades que KRongLLM 11B (con Interleave Attention) asigna a las opciones, y después se ajustó en tareas de decisión y preguntas con imagen. Publica resultados en benchmarks coreanos (KMMLU, KoBEST, HAE-RAE), ingleses (MMLU, ARC, HellaSwag) y en el índice propio Decision Index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza de puntero sobre Qwen/Qwen3.5-4B-Base; Interleave Attention en el modelo de destilación KRongLLM 11B |
| Parametros totales | 4.659.865.088 (≈4,66B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | krong-research-only-no-claude (research only, restricción adicional sobre Claude) |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y le añade una cabeza de puntero que, en una única pasada de cálculo, asigna probabilidades a todas las opciones candidatas en lugar de generar texto. El entrenamiento se realizó en dos fases: primero se ajustó para seguir las probabilidades que KRongLLM 11B (un modelo preentrenado con Interleave Attention, según el paper referenciado) asigna a cada opción; después se entrenó en tareas de decisión y en preguntas con imagen (image-text-to-text). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable es el enfoque de decisión por puntero, que evita la generación autoregresiva y reduce la latencia al obtener directamente la distribución sobre opciones. El trabajo se apoya en la línea previa del equipo en modelos coreanos (KRongBERT y KRongLLM) y en el tratamiento de las particularidades morfológicas del coreano.

## Capacidades

- Decisión y clasificación zero-shot entre opciones predefinidas (pipeline: zero-shot-classification).
- Procesamiento conjunto de texto e imagen (image-text-to-text) para preguntas de opción múltiple con soporte visual.
- Comprensión de coreano con atención a morfología (partículas, negación, terminaciones) y contexto pragmático.
- Razonamiento y conocimiento en inglés y coreano evaluado en MMLU, ARC, HellaSwag, KMMLU, KoBEST y HAE-RAE.
- Salida de probabilidades por opción en una sola pasada, sin generación de texto.
- No se documenta soporte de tool calling, function calling ni modo agente multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Clasificación de consultas de clientes: el modelo asigna probabilidades a categorías predefinidas (reclamación, devolución, información) en una sola pasada, adecuado para enrutamiento automático de tickets en coreano e inglés.
- Validación de documentos contra condiciones: dado un documento y un conjunto de criterios, el modelo selecciona la opción que indica si cumple o no, útil en revisión documental automatizada.
- Selección de siguiente acción en flujos de atención: entre varias acciones candidatas (escalar, responder, cerrar), el modelo elige la más probable según el contexto de la conversación.
- Análisis de sentimiento y actitud del hablante en coreano: aprovecha el tratamiento de partículas y negación para distinguir matices que cambian la intención (por ejemplo, quejas frente a comentarios neutros).
- Preguntas de opción múltiple con imagen: clasificación de imágenes acompañadas de pregunta y opciones, aplicable a control de calidad visual o verificación de productos.
- Evaluación de contenido sensible: distinguir si un texto cita una expresión ofensiva para denunciarla o para respaldarla, tarea para la que el equipo destaca la comprensión del contexto discursivo.
- Filtrado y moderación en plataformas: clasificación rápida de publicaciones en categorías de riesgo mediante probabilidades por opción.

## Benchmarks y rendimiento

Evaluación en coreano (7 tareas, 40.682 preguntas):

| Modelo | Parámetros | Media 7 tareas | KMMLU | KoBEST 5 media | HAE-RAE Bench |
|---|---:|---:|---:|---:|---:|
| KRong Decision v1 | 4,66B | 83,60 | 59,19 | 92,88 | 61,59 |
| Perplexity Decider Flash v1.3 | 4,54B | 80,26 | 58,09 | 87,25 | 67,46 |
| kanana-2-v-decide | 3,67B | 75,37 | 43,55 | 81,98 | 74,15 |

Evaluación en inglés (11 tareas, 38.582 preguntas):

| Modelo | Parámetros | Media 11 tareas | MMLU | ARC-Challenge | HellaSwag | CommonsenseQA |
|---|---:|---:|---:|---:|---:|---:|
| KRong Decision v1 | 4,66B | 89,46 | 76,34 | 94,37 | 92,22 | 86,32 |
| Perplexity Decider Flash v1.3 | 4,54B | 91,13 | 80,28 | 96,16 | 91,24 | 86,90 |
| kanana-2-v-decide | 3,67B | 80,28 | 59,23 | 81,40 | 76,94 | 75,76 |

Benchmark propio KoDecide (evaluación interna no pública, porcentajes):

| Modelo | Semantic | Morphology | Pragmatics |
|---|---:|---:|---:|
| KRong Decision v1 | 84,03 | 59,72 | 67,92 |
| Perplexity Decider v1.3 (27B) | 77,96 | 70,83 | 94,17 |
| Kanana 2 V Decide 3B | 77,28 | 59,72 | 56,25 |
| Perplexity Decider Flash v1.3 | 73,54 | 41,67 | 77,08 |
| Qwen3.8-27B-FP8 | 72,65 | 13,89 | 63,75 |
| Qwen3.5-9B | 71,70 | 8,33 | 32,50 |
| Kanana 1.5-8B | 69,46 | 4,17 | 38,75 |

Decision Index (37 benchmarks): 61,50 según la model card. La media de las tres áreas de KoDecide es 70,56 para KRong Decision v1, frente a 64,42 de Kanana 2 V Decide 3B y 64,10 de Perplexity Decider Flash v1.3. No se publican resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,66B parámetros, en fp16 serían del orden de 9,3 GB de pesos (tamaño del repo), y en cuantizaciones de 8 o 4 bits se reduciría aproximadamente a la mitad o a un cuarto, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles.
- Cabe en consumer GPU: no confirmado por el autor; por tamaño de pesos, sería viable en GPUs con 12-16 GB en cuantización, pero es una estimación no verificada.
- Opciones de despliegue: transformers (librería declarada), con custom_code; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media coreano (7) | Media inglés (11) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| KRong Decision v1 | 4,66B | No disponible | 83,60 | 89,46 | krong-research-only-no-claude | Hugging Face |
| Perplexity Decider Flash v1.3 | 4,54B | No disponible | 80,26 | 91,13 | No disponible | Hugging Face |
| kanana-2-v-decide | 3,67B | No disponible | 75,37 | 80,28 | No disponible | Hugging Face |

KRong Decision v1 supera a ambos en la media coreana y a kanana-2-v-decide en la media inglesa, mientras que Perplexity Decider Flash v1.3 obtiene mejor media en inglés. En KoDecide, KRong lidera en Semantic pero queda por detrás de Perplexity Decider v1.3 (27B) en Morphology y Pragmatics.

## Limitaciones y advertencias

- Licencia restrictiva: krong-research-only-no-claude, orientada a investigación y con una restricción explícita de uso con Claude; no es apta para uso comercial sin autorización.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, ya que el modelo elige entre opciones; sin embargo, puede asignar alta probabilidad a una opción incorrecta en tareas fuera de su distribución.
- Limitaciones de idioma: solo coreano e inglés; no se documenta soporte de otras lenguas.
- Limitaciones de contexto: la longitud de contexto no está publicada, lo que dificulta planificar entradas largas.
- Evaluación KoDecide: es una evaluación interna no pública con datos sintéticos en Morphology y Pragmatics, y los métodos de puntuación difieren entre áreas; los resultados deben interpretarse con cautela.
- Requiere custom_code en transformers, lo que puede complicar la integración con otros entornos de despliegue.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no es adecuado para flujos agénticos.

## Enlaces

- Hugging Face: https://huggingface.co/dilab-cau-llm/KRong-Decision-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper Interleave Attention: https://doi.org/10.1145/3799682.3841165
- Perplexity Decider Flash v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- kanana-2-v-decide: https://huggingface.co/kakaocorp/kanana-2-v-decide-3b-2611
- Resultados detallados: RESULTS.md (en el repositorio del modelo)
- Puntuaciones por tarea: results.csv (en el repositorio del modelo)
