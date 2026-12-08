# Convergent-ch/Quasar-3.2-100M

## Resumen

Quasar 3.2-100M es un modelo de lenguaje conversacional en inglés de 100.685.568 parámetros (aproximadamente 101M) desarrollado por Convergent-ch. Se trata de un ajuste fino del modelo base Cobalt-1, también de Convergent, entrenado desde cero, sobre la porción conversacional de la receta de chat Quasar 3.2. El modelo resuelve el problema de disponer de un chat funcional en un tamaño extremadamente reducido, apto para entornos con recursos muy limitados.

Arquitectónicamente es un decoder estilo Llama con 14 capas, dimensión oculta de 768, 12 cabezas de atención y 4 cabezas KV (GQA), activación SwiGLU de 2048 y RoPE. Emplea embeddings de entrada y salida atados (tied) y un vocabulario de 16.384 tokens, el mismo tokenizer que Cobalt-1. La longitud de contexto es de 2.048 tokens.

Su relevancia radica en que demuestra mejoras medibles frente a su base en una batería de evaluación propia del autor: pasa 45 de 111 comprobaciones frente a las 33 de Cobalt-1, reduce los bucles repetitivos (18 de 180 respuestas frente a 24) y acierta la identidad en 6 de 6 casos frente a 3 de 6. Es un modelo pequeño pensado para experimentación, prototipado y despliegue en hardware modesto, no para producción crítica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama, 14 capas, hidden size 768, 12 cabezas / 4 cabezas KV, SwiGLU 2048, RoPE |
| Parametros totales | 100.685.568 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 incluido en el repo (107,6 MB); safetensors en bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF (Q8_0) |
| Vocabulario | 16.384 tokens (mismo tokenizer que Cobalt-1) |
| Fecha de publicacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo Llama con 14 capas, dimensión oculta 768, 12 cabezas de atención con 4 cabezas KV (atención con query grouping), FFN SwiGLU de dimensión 2048 y embeddings RoPE. Los embeddings de entrada y salida están atados, lo que reduce el recuento de parámetros. El vocabulario es de 16.384 tokens, heredado del tokenizer de Cobalt-1.

El entrenamiento parte de Cobalt-1 y ajusta todos los pesos sobre la porción conversacional de la receta Quasar 3.2 (las conversaciones, instrucciones, matemáticas paso a paso, código y ejemplos de búsqueda web usados en Quasar 3.2 Max). Los datos se decodificaron a texto y se re-tokenizaron con el tokenizer propio del modelo; los chats de identidad se reescribieron con el nombre, tamaño y capacidades de este modelo. La pérdida se calculó únicamente sobre las respuestas del modelo. El proceso constó de dos fases: un ajuste fino de chat de 301 pasos con 15,9M tokens y secuencias de 2.048 tokens (pérdida de validación de 1,984 a 1,302), y un refuerzo corto de los chats de identidad con una pequeña proporción de repetición del resto de chats, de 108 pasos y 2,9M tokens con learning rate bajo. En total, el modelo vio aproximadamente 18,9M tokens de la mezcla de chat 3.2. Para este tamaño, la mezcla se limitó a conversaciones, preguntas simples y explicaciones. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas de una media de 136 palabras.
- Conversación multi-turno con plantilla de chat propia (aplicable vía `apply_chat_template`).
- Preguntas simples y explicaciones de conceptos.
- Matemáticas básicas: resuelve problemas de palabras sencillos (5 de 24 comprobaciones en la evaluación del autor).
- Edición de texto: 12 de 15 comprobaciones superadas, la categoría con mejor rendimiento relativo.
- Instrucciones con restricciones verificables: 6 de 30 comprobaciones.
- Conocimiento general limitado: 16 de 36 comprobaciones.
- Identidad propia correcta: 6 de 6 comprobaciones (sabe responder sobre sí mismo, su nombre y tamaño).
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- Monolingüe: solo inglés.

## Casos de uso

- Prototipado rápido de interfaces de chat: el modelo se carga en Transformers con pocas líneas y permite validar plantillas de chat, prompts y flujos conversacionales antes de migrar a un modelo mayor.
- Despliegue en hardware muy limitado: con 100M de parámetros en bf16 ocupa unos 0,2 GB de pesos, por lo que cabe en CPU, Raspberry Pi o GPUs integradas, útil para demos offline y entornos embebidos.
- Experimentación educativa: sirve para estudiar el efecto del ajuste fino de chat sobre un modelo base pequeño, comparando las métricas de Cobalt-1 y Quasar 3.2-100M con el mismo script de evaluación.
- Generación de texto de relleno y borradores: para tareas donde la exactitud factual no es crítica (textos de ejemplo, datos sintéticos de baja fidelidad, pruebas de carga de pipelines).
- Asistente de edición de texto corto: con 12 de 15 comprobaciones de edición superadas, puede emplearse para reescribir o corregir frases sencillas en inglés en herramientas internas.
- Evaluación comparativa de infraestructura: al ser tan pequeño, es útil como modelo de referencia para medir latencia y throughput de frameworks como llama.cpp, Ollama o TGI sin consumir recursos significativos.
- Pruebas de integración de TGI y endpoints compatibles: el modelo declara compatibilidad con text-generation-inference, por lo que sirve para validar despliegues de serving antes de usar modelos mayores.

## Benchmarks y rendimiento

Evaluación propia de Convergent sobre 60 prompts escritos a mano (conversación cotidiana, empatía, conocimiento, instrucciones con restricción verificable, problemas de palabras, escritura, edición, identidad y consejo), cada uno respondido tres veces con semillas 7, 1 y 2. 37 prompts tienen comprobación automática, con 111 comprobaciones en total. Un bucle se define como una secuencia de 6 palabras que aparece al menos tres veces en una respuesta.

| Metrica | Cobalt-1 | Quasar 3.2-100M |
|---|---:|---:|
| Comprobaciones superadas (de 111) | 33 | 45 |
| Respuestas con bucles (de 180) | 24 | 18 |
| Conocimiento | 13/36 | 16/36 |
| Problemas de palabras | 3/24 | 5/24 |
| Instrucciones | 5/30 | 6/30 |
| Edición | 9/15 | 12/15 |
| Identidad | 3/6 | 6/6 |
| Media de palabras por respuesta | 112 | 136 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en bf16 (100,7M parámetros × 2 bytes); unos 0,11 GB con el GGUF Q8_0 incluido.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona en RTX 4090, A100, H100 y también en GPUs integradas o CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores, así como en placas como Raspberry Pi 4/5 en CPU.
- Opciones de despliegue: Transformers (código de ejemplo en la model card), Ollama (con Modelfile incluido), llama.cpp (formato GGUF), y text-generation-inference (el modelo declara compatibilidad con endpoints).
- Parámetros de muestreo recomendados por el autor: temperature 0.3, top_k 40, repeat_penalty 1.15, num_ctx 2048.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en tiempo real en CPU y muy por encima de tiempo real en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| Quasar 3.2-100M | 100,7M | 2.048 | Apache 2.0 | en | Ajuste fino de chat de Cobalt-1; 45/111 comprobaciones propias |
| Cobalt-1 | ~101M | no disponible | no disponible | en | Modelo base del que deriva; 33/111 comprobaciones propias |
| Quasar 3.2 Max-800M | ~800M | no disponible | no disponible | en | Modelo mayor de la misma familia, fuente de la receta de chat |

No se dispone de datos de benchmarks estándar ni de comparaciones con modelos de terceros del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Inventa hechos, especies, recetas y números; hay que verificar cualquier dato importante.
- Al pedirle tres consejos, con frecuencia da cinco o más.
- Bucles: 18 de 180 respuestas de la evaluación se repiten (secuencias de 6 palabras repetidas al menos tres veces).
- Matemáticas muy limitadas: solo resuelve problemas de palabras fáciles (5 de 24 comprobaciones).
- Solo inglés; no soporta otros idiomas.
- No debe usarse para decisiones médicas, legales, financieras o de seguridad.
- El contexto es corto (2.048 tokens), lo que limita conversaciones largas y documentos extensos.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento provienen de la mezcla Quasar 3.2, cuyas fuentes se listan en la card de Quasar 3.2 Max y cada una se usa bajo su propia licencia; conviene revisarlas antes de un uso comercial.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validación por la comunidad es prácticamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Quasar-3.2-100M
- Modelo base Cobalt-1: https://huggingface.co/Convergent-ch/Cobalt-1
- Modelo de referencia de la receta de chat, Quasar 3.2 Max-800M: https://huggingface.co/Convergent-ch/Quasar-3.2-Max-800M
