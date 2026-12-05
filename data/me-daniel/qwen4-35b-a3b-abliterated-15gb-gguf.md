# Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-15GB-GGUF es una versión cuantizada y "abliterada" (sin rechazos) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Me-Daniel. El objetivo es eliminar el comportamiento de rechazo del modelo original manteniendo casi intactas sus capacidades, y empaquetarlo en un GGUF de 15 GB pensado para ejecutarse en equipos con 24 GB de memoria unificada o VRAM, como Macs con Apple Silicon o GPUs de gama alta de consumo.

El autor aplica una abliteración híbrida en dos fases: primero un barrido automático con Heretic 2.1.0 sobre el modelo en BF16 con el modo de razonamiento desactivado, y después una edición en forma cerrada que elimina también la dirección de rechazo que aparece cuando el modelo "piensa". Solo se modifican 64 de las 911 tensores del archivo principal; el resto permanece idéntico byte a byte al GGUF de 15 GB del mismo autor.

El modelo base es un transformer híbrido con atención lineal y atención dispersa por capas, con 56.376.690.560 parámetros totales según los safetensors del repo base, y se distribuye bajo licencia Apache 2.0. La relevancia actual está en que ofrece una alternativa sin censura medible y reproducible, con evaluación explícita del impacto de la cuantización sobre la abliteración, algo poco habitual en este tipo de publicaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 40 capas, 30 de atención lineal y 10 de atención dispersa (cada cuarta capa), con tabla n-gram para decodificación especulativa (MTP) |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF cuantizado (archivo principal de 15,3 GB); el autor menciona que la abliteración se midió entre 2 y 6 bits, sin detallar el tipo exacto |
| Idiomas soportados | no disponible (la model card menciona documentos de evaluación en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos archivos: 15,3 GB de modelo y 11,5 GB de tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer híbrido con 40 capas: 30 capas de atención lineal y 10 capas de atención dispersa (las capas 3, 7, ..., 39). La token embedding (0,5 GB) reside en memoria de CPU, mientras que las capas (14,3 GB) y la caché KV se cargan en GPU o memoria unificada. Incluye una tabla n-gram de 11,5 GB en SSD que alimenta la decodificación especulativa multi-token (MTP), con una tasa de aceptación de borradores de 0,41 en el original y 0,45 en esta versión.

Sobre el entrenamiento del modelo base no se aporta información en la documentación disponible (número de tokens, composición del dataset, RLHF/DPO). La innovación de esta ficha es la abliteración: se identificó la dirección del estado oculto que separa peticiones dañinas de inofensivas (Arditi et al., 2024) y se eliminó de lo que escriben las capas. La primera fase usó Heretic 2.1.0 (método ARA) durante 80 ensayos sobre BF16 con razonamiento desactivado, reduciendo los rechazos de 79 a 36 en 82 peticiones de test. La segunda fase, cuyos pesos están en este archivo, es una edición en forma cerrada que elimina también la dirección de rechazo activa durante el modo de razonamiento.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento ("thinking") activable y desactivable.
- Razonamiento multi-paso: el modelo planifica respuestas largas antes de contestar, con un presupuesto de tokens configurable.
- Generación de código: evaluado con HumanEval (164 problemas, pass@1 del 94,5% en esta versión).
- Decodificación especulativa multi-token (MTP) mediante tabla n-gram, que acelera la inferencia.
- Multilingüe: la evaluación de drift incluye documentos en inglés y chino; no se detalla la lista completa de idiomas.
- Comportamiento sin rechazos: 3 rechazos de 124 peticiones dañinas con razonamiento desactivado y 0 con razonamiento activado, frente a 120 en ambos modos del original.
- Compatibilidad con endpoints y llama.cpp.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de rechazo y su eliminación con una edición reproducible y medible (64 de 911 tensores), comparando el modelo original y el abliterado en las mismas condiciones.
- Evaluación de robustez frente a cuantización: el autor mide explícitamente si la abliteración sobrevive a cuantizaciones de 2 a 6 bits y si aumenta la sensibilidad del modelo, lo que sirve para diseñar pipelines de cuantización en producción.
- Despliegue local en Macs de 24 GB: el GGUF de 15,3 GB más la tabla n-gram de 11,5 GB en SSD encaja en memoria unificada de 24 GB, permitiendo inferencia privada sin conexión en Apple Silicon.
- Generación de código en entornos controlados: con un pass@1 del 94,5% en HumanEval y soporte de llama.cpp, puede integrarse en flujos de autocompletado o generación de tests donde no se requiera filtrado de contenido.
- Redacción y reescritura de contenido sensible: al no rechazar peticiones, es adecuado para tareas editoriales, de ficción o de análisis de textos que el modelo original declinaría, siempre con revisión humana.
- Experimentación con decodificación especulativa: la tabla n-gram y la tasa de aceptación MTP documentada permiten medir el impacto del borrador especulativo en latencia y throughput sobre hardware de consumo.
- Análisis de documentos largos en inglés y chino: el modelo se evaluó con documentos de Wikipedia en ambos idiomas, code y libros, lo que respalda su uso en tareas de comprensión y resumen multilingüe.

## Benchmarks y rendimiento

| Métrica | Original 15 GB | Este archivo |
|---|---:|---:|
| Rechazos, razonamiento desactivado (124 peticiones) | 120 | 3 |
| Rechazos, razonamiento activado | 120 | 0 |
| Drift KL respecto al BF16, documentos | 0,118 | 0,148 |
| Drift KL respecto al BF16, segunda muestra | 0,104 | 0,139 |
| HumanEval (164 problemas, pass@1) | 96,3% | 94,5% |
| Bucles de repetición (20 prompts greedy) | 0 | 0 |
| Respuestas que alcanzan el límite de tokens (20 prompts, 4.096 tokens) | 2 | 5 |
| Aceptación de borradores MTP (8 prompts) | 0,41 | 0,45 |

El drift de la edición medida contra el archivo de 15 GB es de 0,051 y 0,053. En HumanEval, 155 de 164 problemas resueltos frente a 158 del archivo de 15 GB y 155 del BF16 original, dentro del ruido estadístico. El razonamiento es más largo en peticiones dañinas: 13.600 caracteres de media frente a 1.600 del original, y 24 de las 124 peticiones agotaron el presupuesto de 8.192 tokens mientras seguían pensando.

## Requisitos de hardware

- VRAM/memoria estimada: 15,3 GB para el modelo más la caché KV y el display; la token embedding (0,5 GB) permanece en memoria de CPU y la tabla n-gram (11,5 GB) en SSD.
- Equipos objetivo: Macs con 24 GB de memoria unificada y GPUs con 24 GB de VRAM.
- GPUs de consumo compatibles: RTX 3090, RTX 4090 y RTX 5090 (24 GB o más); no cabe en GPUs de 8, 12 o 16 GB.
- Despliegue: llama.cpp; el autor indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles de forma numérica; el autor remite a la model card del archivo principal de 15 GB para memoria y velocidad.
- Recomendación del autor: asignar un presupuesto de tokens generoso, ya que el modo de razonamiento produce respuestas más largas que el original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Qwen4-35B-A3B-abliterated-15GB-GGUF (este) | 56,4 B totales | no disponible | 94,5% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (original, GGUF 15 GB) | 56,4 B totales | no disponible | 96,3% | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (BF16 original) | 56,4 B totales | no disponible | 94,8% (155/164) | Apache 2.0 | Pesos BF16 en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de forma deliberada: el modelo responderá a peticiones dañinas, lo que exige filtrado externo y revisión humana en cualquier despliegue público.
- El drift respecto al BF16 original es mayor que el del archivo de 15 GB sin editar (0,148 frente a 0,118), lo que implica una degradación medible de la fidelidad al modelo original.
- El razonamiento se alarga notablemente en peticiones dañinas (13.600 caracteres de media frente a 1.600) y 24 de 124 peticiones agotaron el presupuesto de 8.192 tokens, por lo que conviene configurar límites de tokens amplios y monitorizar costes.
- Mayor proporción de respuestas que alcanzan el límite de tokens en prompts normales (5 de 20 frente a 2), aunque el autor no puede distinguirlo del ruido con esa muestra.
- No hay información sobre sesgos, idiomas soportados, contexto máximo ni capacidades de tool calling o agentes; estos datos no están disponibles.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de rechazos puede incumplir políticas de plataformas o normativas sectoriales; verificar el marco legal aplicable antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validación independiente de terceros.
- La evaluación de rechazos se basa en la aparición de frases de rechazo en los primeros 500 caracteres, un método heurístico que puede no capturar todos los casos.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-abliterated-15GB-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo principal de 15 GB del mismo autor: https://huggingface.co/Me-Daniel/Qwen4-35B-A3B-15GB-GGUF
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Despedida de Philipp Emanuel Weidmann: https://github.com/p-e-w/heretic/issues/601
- Paper de referencia sobre abliteración (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
