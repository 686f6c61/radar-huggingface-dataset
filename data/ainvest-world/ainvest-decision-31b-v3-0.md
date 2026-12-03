# Ainvest-World/Ainvest-Decision-31b-v3.0

## Resumen

Ainvest-Decision-31b-v3.0 es un modelo de decisión tipado derivado de google/gemma-4-31B-it, desarrollado por Ainvest-World. A diferencia de un modelo generativo convencional, no produce tokens de respuesta: puntúa las opciones suministradas mediante la lectura nativa de tokens de etiqueta (label-token readout) tras el prefijo `Answer:`, aplicando el soft-cap de logits original del checkpoint. El resultado es una distribución de probabilidad sobre las opciones originales, lo que lo hace adecuado para sistemas de enrutamiento, clasificación y toma de decisiones estructurada.

El modelo tiene aproximadamente 31.273 millones de parámetros, se distribuye en bfloat16 (16 shards, unos 62,55 GB) y soporta una longitud de entrada renderizada de hasta 262.144 tokens por pregunta. Incorpora un modo "read twice" (lectura doble) para entradas completas de como máximo 3.000 tokens, que repite el estado, instrucciones, pregunta y opciones antes de la lectura final, siguiendo el esquema de KnowLine.

Su relevancia actual radica en que ofrece una interfaz tipada (preguntas de tipo `choice` con 2 a 255 opciones y `noul` para probabilidad de verdadero) sobre un backbone de 31B, con licencia Apache 2.0 y soporte de despliegue vía paquete de inferencia propio compatible con el kit Decision Index. El alcance de entrenamiento declarado es exclusivamente texto: no se reclama entrenamiento ni evaluación de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal nativo (`Gemma4ForConditionalGeneration`) con atención global bidireccional y atención causal de ventana deslizante; uso en modo solo texto con lectura de tokens de etiqueta |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens de entrada renderizada por pregunta (incluyendo repeticiones, estado, pregunta, opciones y plantilla) |
| Tipos de cuantizacion | no disponible; publicación únicamente en bfloat16, sin cuantización ni conversión de pesos |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards, bf16, ~62,55 GB) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B IT y conserva la arquitectura nativa `Gemma4ForConditionalGeneration`, con atención global bidireccional y atención causal de ventana deslizante. El entrenamiento consistió en un ajuste fino de todos los parámetros del backbone de lenguaje, manteniendo congelados los embeddings de tokens y la cabeza de salida. No se realizó conversión de pesos ni cuantización para la publicación; el checkpoint se almacena y carga en bfloat16.

La innovación principal es el mecanismo de decisión: en lugar de generar una respuesta, el modelo lee los logits de los tokens de etiqueta tras `Answer:` y aplica un softmax en FP64 sobre esa lectura nativa, conservando el soft-cap de logits original del checkpoint. El modo "read twice" repite el estado, las instrucciones, la pregunta y todas las opciones cuando el prompt de lectura única es de 3.000 tokens o menos, con la segunda copia precedida de la frase `Read the same input again before answering:`. Los turnos de sistema no se repiten. El empaquetado nativo aísla las preguntas, reinicia sus posiciones y lee únicamente etiquetas de opción válidas. No se emplea caché KV, fusión de pesos en tiempo de servicio ni repetición de capas intermedias. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Decisión tipada sobre opciones: preguntas de tipo `choice` con entre 2 y 255 opciones, devolviendo la clave de la opción seleccionada y la probabilidad de cada opción.
- Preguntas de tipo `noul` para obtener la probabilidad de verdadero sobre una afirmación.
- Evaluación independiente de múltiples preguntas en una misma petición, devueltas juntas bajo sus claves originales.
- Lectura doble (read twice) para mejorar la decisión en entradas de hasta 3.000 tokens.
- Procesamiento de entradas largas de hasta 262.144 tokens renderizados por pregunta.
- Empaquetado nativo con aislamiento de preguntas y reinicio de posiciones.
- Renderizado de chat estilo KnowLine con el modo de pensamiento desactivado.
- Interfaz de inferencia programática (Python) y CLI (`ainvest-decision`).
- Adaptador para el kit Decision Index.
- Sin capacidades de generación de texto libre, tool calling, agentes ni visión evaluada en esta versión.

## Casos de uso

- Clasificación y enrutamiento de tickets: el modelo puede recibir un ticket de soporte y un conjunto de categorías como opciones `choice`, devolviendo la categoría más probable con su distribución de probabilidad, lo que permite umbrales de confianza y escalado a revisión humana.
- Moderación de contenido con criterios múltiples: cada criterio se formula como una pregunta `noul` independiente (por ejemplo, "¿el texto contiene una amenaza?") y el modelo devuelve la probabilidad de verdadero para cada uno en una sola petición.
- Extracción de decisiones en pipelines de datos: dado un documento y una lista cerrada de etiquetas, el modelo selecciona la etiqueta correcta sin generar texto, lo que simplifica el parseo y reduce errores de formato en producción.
- Evaluación de respuestas en sistemas RAG: se presenta la pregunta, el contexto recuperado y varias respuestas candidatas como opciones, y el modelo puntúa cuál es la más adecuada según la evidencia.
- Selección de herramientas o acciones en un agente: las herramientas disponibles se presentan como opciones `choice` y el modelo devuelve la herramienta más probable, actuando como cabecera de decisión dentro de un pipeline mayor.
- Verificación de afirmaciones: con entradas de hasta 262.144 tokens, se puede presentar un documento largo y una afirmación como pregunta `noul` para obtener la probabilidad de que la afirmación sea verdadera según el documento.
- Anotación asistida de datasets: para cada ejemplo se formula una pregunta con opciones cerradas y se registra la distribución completa de probabilidades, útil para muestreo por incertidumbre o etiquetado débil.

## Benchmarks y rendimiento

| Metrica | Valor | Suite |
|---|---:|---|
| Public Decision Index | 71,97 | Decision Index public 0.3; aceptado por el board 0.4 |
| Public Raw Index | 78,62 | Decision Index public 0.3 |

Los resultados provienen de la ejecución pública completa del Decision Index, publicada en el dataset de resultados del autor. La puntuación 0.4 Full la calculan los mantenedores sobre sus tests privados y no se incluye en la información disponible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en bf16 ocupa aproximadamente 62,55 GB, por lo que se necesitan al menos 64 GB de VRAM para cargarlo sin cuantización; la memoria efectiva depende de la longitud de entrada y del tamaño de lote.
- Entorno validado: Linux, NVIDIA H200, Python 3.12, PyTorch 2.14.0+cu126, Transformers 5.17.0, FlashAttention 2.8.3.post2 y Triton 3.8.0.
- Para compilar FlashAttention en una RTX PRO 6000 (SM 12.0) se requiere un toolkit CUDA 12.8 o superior y una build de PyTorch compatible.
- El archivo de bloqueo fija `accelerate==1.15.0` para la carga con `device_map`.
- No cabe en GPUs de consumo con menos de 64 GB de VRAM en bf16; no se documentan opciones de cuantización en esta versión.
- Opciones de despliegue: paquete de inferencia propio `ainvest_decision` (clase `AinvestDecisionEngine`), CLI `ainvest-decision` y adaptador para el kit Decision Index. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Parámetros de servicio del ejemplo: `batch_size=16`, `batch_tokens=16384`, `sort_window=128`. No se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Ainvest-Decision-31b-v3.0 | 31,27B | 262.144 tokens renderizados | Decisión tipada por lectura de tokens de etiqueta | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it (modelo base) | ~31B | no disponible | Generación multimodal instruida | Términos de Gemma | Hugging Face |
| PelaAI/KnowLine-31B-Gen1.5 | ~31B | no disponible | Decisión con esquema read-twice | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo devuelve decisiones sobre opciones suministradas; no es apto para tareas generativas.
- Solo soporta inglés; no se documenta cobertura multilingüe.
- El alcance de entrenamiento es exclusivamente texto: no se reclama ni se evalúa visión, pese a heredar una arquitectura multimodal.
- Si alguna pregunta de la petición no es soportada, la petición completa se rechaza mediante `Unsupported`; no se trunca ninguna entrada.
- El modo read twice solo se aplica a entradas de 3.000 tokens o menos; entradas más largas se leen una sola vez.
- La puntuación de referencia del Decision Index 0.4 Full la calculan mantenedores sobre tests privados, por lo que no es verificable de forma independiente.
- No se publican datos sobre sesgos, tasa de alucinación ni robustez ante entradas adversarias.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo deriva de Gemma 4 31B IT, cuyos términos de uso conviene revisar adicionalmente.
- El despliegue requiere un entorno muy específico (versiones fijadas de PyTorch, Transformers, FlashAttention y Triton) y hardware de gama alta; no hay soporte documentado para cuantización ni para GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ainvest-World/Ainvest-Decision-31b-v3.0
- Dataset de resultados del Decision Index: https://huggingface.co/datasets/Ainvest-World/Ainvest-Decision-31b-v3.0-decision-index-results/tree/main/runs/gemma-5650
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- KnowLine (referencia del esquema read-twice): https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5
- Kit Decision Index: https://github.com/apolinario/decision-index
