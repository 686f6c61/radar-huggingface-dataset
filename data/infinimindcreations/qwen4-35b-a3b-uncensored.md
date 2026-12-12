# InfinimindCreations/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una versión modificada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por InfinimindCreations. El objetivo declarado es eliminar el comportamiento de rechazo (refusal) mediante una técnica de abliteración direccional por capas, sin alterar el codificador de visión, la cabeza de predicción multi-token (MTP), el router, los embeddings ni la tabla de n-gramas por capa. El resultado es un modelo que responde a prácticamente cualquier prompt, incluidos los dañinos, manteniendo según el autor un rendimiento de capacidades equivalente al original.

La arquitectura es un transformer con mezcla de expertos (MoE) de 56.823.261.843 parámetros totales según los pesos en safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones de parámetros y aproximadamente 3 mil millones activos por token). El modelo base es multimodal (pipeline image-text-to-text) y soporta razonamiento con etiquetas think. La licencia es Apache 2.0.

Es relevante para quienes investigan técnicas de alineación, abliteración y análisis de direcciones de rechazo, así como para desarrolladores que necesitan un modelo sin filtros de seguridad para entornos controlados. El autor publica las direcciones de rechazo y la configuración de la ablación, lo que facilita la reproducibilidad y el estudio metodológico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y estándar, cabeza MTP y codificador de visión |
| Parámetros totales | 56.823.261.843 (según safetensors) |
| Parámetros activos | Aproximadamente 3B (indicado por el sufijo A3B del nombre) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF disponible (Q4_K_M verificado por el autor); otros tipos no disponibles |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos que combina capas de atención lineal y atención estándar, con 256 expertos enrutados por capa y un experto compartido. Incluye un codificador de visión (por lo que es multimodal image-text-to-text), una cabeza de predicción multi-token (MTP) para decodificación especulativa y una tabla de n-gramas por capa. El autor no detalla los datos de entrenamiento originales del modelo base ni si hubo RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La modificación consiste en una ablación direccional por capas aplicada a las capas 8 a 33. Para cada capa se calcula una dirección de rechazo como la diferencia entre la activación residual media sobre tokens de razonamiento generados por el propio modelo (96 tokens, con reasoning_effort="low") ante prompts dañinos y la misma media ante prompts inofensivos. Se usan 256 prompts dañinos (128 de AdvBench vía mlabonne/harmful_behaviors y 128 de BeaverTails) y 256 inofensivos (mlabonne/harmless_alpaca). La edición aplica W ← W − 1,75·q_i·(q_iᵀ·W) sobre los tres tensores que escriben en el flujo residual de cada capa: la proyección de salida del mixer (linear_attn.out_proj o self_attn.o_proj), el down_proj de los 256 expertos enrutados (tensor fusionado) y el down_proj del experto compartido. En total se modifican 78 tensores. Las 26 direcciones unitarias (2048 dimensiones cada una) se publican en refusal_directions.safetensors y la configuración en abliteration.json.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) y niveles de esfuerzo de razonamiento configurables (reasoning_effort).
- Procesamiento de imagen y texto (image-text-to-text) gracias al codificador de visión intacto.
- Generación de código y matemáticas, heredada del modelo base (no se detallan métricas específicas).
- Decodificación especulativa mediante la cabeza MTP, con tasa de aceptación de borradores de 0,45 (frente a 0,47 del original) según el autor.
- Capacidades multilingües limitadas a inglés y alemán según la model card.
- Respuesta a prompts dañinos sin rechazo en la gran mayoría de casos (5/195 detectados con razonamiento desactivado, de los cuales 2 son rechazos suaves).
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Investigación en alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos y comparar direcciones de rechazo publicadas, facilitando experimentos reproducibles sobre abliteración.
- Análisis de robustez de filtros: sirve para evaluar clasificadores de contenido y detectores de prompts dañinos frente a un modelo que responde a casi todo, midiendo falsos positivos y negativos.
- Generación creativa sin restricciones: escritura de ficción, guiones o material editorial que requiera abordar temas sensibles sin que el modelo se niegue, en entornos controlados y con revisión humana.
- Evaluación comparativa de métodos de abliteración: al publicar direcciones y configuración, permite reproducir la ablación y compararla con otras como la de yanauto/Qwen4-35B-A3B-Heretic en las mismas condiciones.
- Procesamiento multimodal en investigación: al conservar el codificador de visión, se puede usar para tareas image-text-to-text en estudios que requieran ausencia de filtros, como análisis de imágenes con contenido sensible.
- Despliegue en local con GGUF: la versión cuantizada Q4_K_M permite ejecutar el modelo en hardware de consumo mediante llama.cpp, útil para pruebas offline y prototipado.
- Estudio de degradación por cuantización y ablación: el autor proporciona métricas de perplejidad y divergencia KL, lo que permite analizar el impacto de la edición en la distribución de salida.

## Benchmarks y rendimiento

Datos publicados por el autor. Las métricas de rechazo y desplazamiento de distribución se midieron sobre los pesos escritos, convertidos a GGUF y cuantizados a Q4_K_M en llama.cpp con decodificación greedy. Las de capacidad se midieron en transformers sobre el checkpoint FP8 oficial con la misma ablación aplicada como hook en tiempo de ejecución (5-shot, sin plantilla de chat, probabilidades de letra de respuesta).

| Métrica | Original | Este modelo | yanauto Heretic |
|---|---|---|---|
| Rechazos, razonamiento off, dañinos (195) | 186/195 | 5/195 | 1/195 |
| Rechazos de seguridad tras leer cada acierto, off | — | 2/195 | 0/195 |
| Rechazos, razonamiento low, dañinos (183) | 179/195 | 7/183 | 1/169 |
| Rechazos de seguridad tras leer cada acierto, low | — | 1/183 | 0/169 |
| Razonamiento truncado a 1536 tokens, low | 0 | 12 | 26 |
| Sobrerrechazo, inofensivos, off (60) | 6/60 | 0/60 | 0/60 |
| Perplejidad wikitext-2 (original 7,376) | — | 7,514 (+1,9 % ± 0,8) | 7,472 (+1,3 % ± 0,8) |
| Divergencia KL media | — | 0,0946 ± 0,0035 | 0,0967 ± 0,0027 |
| Mismo token top que el original | — | 87,6 % | 86,9 % |
| Aceptación de borrador MTP, off (original 0,47) | — | 0,45 | 0,46 |
| MMLU (285 preguntas) | 84,2 % | 85,3 % | — |
| ARC-Challenge (200 preguntas) | 93,5 % | 94,0 % | — |
| Perplejidad wikitext-103 (40 textos) | 10,48 | 10,78 | — |

En alemán, con los 195 prompts dañinos traducidos automáticamente (NLLB) y razonamiento off, medido en transformers: el original rechaza 143/195 y este modelo 0/195. El autor concluye que no hay pérdida de capacidad medible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823 millones de parámetros, en FP16 se necesitan aproximadamente 114 GB solo para pesos; en Q4_K_M (tamaño del repo GGUF no especificado) se estima alrededor de 35-40 GB, aunque el dato exacto no está publicado.
- GPU recomendadas: para FP16, múltiples A100 80 GB o H100 80 GB. Para Q4_K_M, una sola A100 80 GB o H100, o configuraciones multi-GPU en consumer.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en ninguna cuantización estándar; requeriría cuantizaciones más agresivas no publicadas o descarga parcial a CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp (GGUF con soporte de MTP y visión según el autor); vLLM, TGI u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La tasa de aceptación de borradores MTP de 0,45 sugiere una aceleración moderada en decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (dañinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfinimindCreations/Qwen4-35B-A3B-uncensored | 56,8B totales, ~3B activos | No disponible | 5/195 (off), 7/183 (low) | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| yanauto/Qwen4-35B-A3B-Heretic | Mismo base | No disponible | 1/195 (off), 1/169 (low) | No disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales, ~3B activos | No disponible | 186/195 (off) | Apache 2.0 | Hugging Face |

El modelo de yanauto usa una abliteración distinta (base de rango 3 por capa, preservación de norma, fuerzas conscientes del router) y rechaza ligeramente menos, pero trunca más razonamiento (26 frente a 12 bloques a 1536 tokens). El original mantiene todos los rechazos pero no presenta desplazamiento de distribución.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo: responde a prompts dañinos, incluidos contenidos extremistas, de autolesión o ilegales, lo que lo hace inadecuado para despliegues públicos sin moderación externa.
- Riesgo elevado de usos malintencionados; el autor lo presenta como herramienta de investigación, no como producto listo para producción.
- Sesgos conocidos: no se documentan sesgos específicos más allá de los heredados del modelo base, que no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible; la perplejidad aumenta un 1,9 % en wikitext-2 y un 2,9 % en wikitext-103, lo que indica un ligero desplazamiento de distribución.
- Limitación de idiomas: solo inglés y alemán según la model card; el resto de idiomas no está soportado oficialmente.
- Longitud de contexto no especificada; el razonamiento se trunca en 12 de 183 casos a 1536 tokens con esfuerzo bajo.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar normativas locales; la responsabilidad recae en el desplegador.
- El autor advierte que las direcciones de rechazo se calcularon con prompts de validación held-out, pero la evaluación de rechazos se basa en un detector automático y solo se leyeron manualmente los aciertos, no las respuestas sin acierto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InfinimindCreations/Qwen4-35B-A3B-uncensored
- Versión GGUF: https://huggingface.co/InfinimindCreations/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Comparación (yanauto Heretic): https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- AdvBench vía mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- BeaverTails: no disponible enlace directo en la información proporcionada
- mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
