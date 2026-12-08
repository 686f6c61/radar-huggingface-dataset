# akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5

## Resumen

Qwen4-35B-A3B-ja-no-foreign-leak-v5 es una edición de pesos del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario akkikiki. No es un fine-tuning: se trata de una modificación en forma cerrada (closed-form) de dos tensores concretos —la capa de salida `lm_head` y la proyección de salida de atención de la capa 37— mediante una técnica de steering por edición de pesos conocida como LCMV (linearly constrained minimum variance). El objetivo es corregir un defecto concreto del modelo base: cuando responde en japonés, tiende a colar caracteres y palabras en chino, inglés, coreano y otros idiomas a mitad de frase.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de imagen y texto, y esta edición conserva intacta toda su arquitectura: solo se alteran dos matrices de pesos. Según los safetensors publicados, el checkpoint contiene 56.823.261.843 parámetros totales, aunque la nomenclatura del modelo (35B-A3B) sugiere del orden de 35.000 millones de parámetros con aproximadamente 3.000 millones activos por token; la discrepancia entre ambas cifras no se explica en la información disponible. El repositorio ocupa 113,7 GB en BF16.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de edición de pesos sin entrenamiento para control de idioma en un modelo multilingüe grande, con métricas detalladas de fuga lingüística antes y después. Por otro, advierte de un problema real de los modelos Qwen en japonés: la proximidad tipográfica entre kanji japoneses y hanzi chinos provoca contaminación cruzada difícil de eliminar solo con prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atención lineal en capas concretas (p. ej. capa 37) y decodificación especulativa MTP |
| Parametros totales | 56.823.261.843 (safetensors); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones según la nomenclatura (no confirmado en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal) y FP8 (checkpoint separado) |
| Idiomas soportados | Japonés (ja), chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con entrada multimodal de imagen y texto. La información disponible menciona atención lineal (`linear_attn`) en la capa 37 y decodificación especulativa MTP (multi-token prediction), lo que indica una arquitectura híbrida con atención estándar y lineal combinadas. Esta edición no modifica la arquitectura: carga y ejecuta exactamente igual que el modelo base, incluida la decodificación especulativa.

No hubo entrenamiento ni fine-tuning. La intervención consiste en una edición de pesos en forma cerrada con restricciones LCMV aplicada a dos tensores: `lm_head` (la proyección que mapea los estados ocultos al vocabulario) y `model.language_model.layers.37.linear_attn.out_proj` (la proyección de salida de la atención lineal de la capa 37). La técnica proyecta los pesos en una dirección que penaliza la probabilidad de tokens chinos y de otros idiomas no deseados cuando el contexto es japonés, manteniendo las respuestas en chino e inglés correctas cuando el prompt las solicita explícitamente. La evaluación se realizó en BF16 con temperatura 0,8, top_p 0,95, esfuerzo de razonamiento bajo, semillas 7 y 8 y hasta 10.240 tokens nuevos por respuesta. El juicio de idioma se hizo con un juez LLM (DeepSeek V4.1 Flash 1017) más una comprobación de caracteres contra JIS X 0213.

## Capacidades

- Generación de texto y razonamiento en japonés, chino e inglés, con modo de razonamiento (thinking) controlable por esfuerzo.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Respuestas en japonés sin fuga de chino: el 96,5% de las respuestas a 100 preguntas japonesas no contienen chino según el juez LLM, frente al 41,7% del modelo base.
- Eliminación total de caracteres chinos simplificados fuera de JIS X 0213 en las cuatro baterías de evaluación (0,0%).
- Reducción de palabras sueltas en inglés al 18,2% (desde el 68,7% del base), y de coreano al 0,2%.
- Conservación del chino intencionado: cuando el prompt pide traducción al chino, citas o cadenas de código, el 83,3% de las respuestas mantienen el chino correcto.
- Conservación del inglés intencionado: 92,5% de respuestas correctas en 40 prompts que lo requieren.
- Tool calling y function calling: no se documenta explícitamente en la información disponible, aunque se hereda del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la información disponible.

## Casos de uso

- Asistentes conversacionales en japonés para atención al cliente: el modelo mantiene respuestas coherentes y sin mezcla de chino en conversaciones multi-turno, lo que evita respuestas incomprensibles o con caracteres que el usuario japonés no reconoce. Es adecuado porque la edición preserva la fluidez (3,68 sobre 5) y la precisión factual (92,5%) del base.
- Generación de contenido editorial en japonés: redacción de artículos, fichas de producto o correos donde la presencia de hanzi chinos (por ejemplo 的 en lugar de の) sería un error grave. El modelo reduce la fuga de chino al 3,5% en preguntas japonesas.
- Traducción y localización con control de idioma: el modelo conserva correctamente el chino cuando se le pide traducir (83,3%) y el inglés (92,5%), por lo que sirve en pipelines de localización ja-zh y ja-en sin contaminar la salida japonesa.
- Procesamiento de documentos con OCR y descripción de imágenes en japonés: al ser un modelo image-text-to-text, puede describir imágenes o extraer texto y responder en japonés limpio, útil en digitalización de archivos japoneses.
- Sistemas de búsqueda y resumen en japonés: la reducción de partículas repetidas (7,0%) y de palabras extranjeras sueltas mejora la legibilidad de resúmenes automáticos que luego se indexan o se muestran al usuario.
- Evaluación y auditoría de modelos multilingües: el repositorio y su batería de evaluación (cuatro conjuntos, 668 respuestas, métricas de NLL y fluidez) sirven como referencia metodológica para medir fuga lingüística en otros modelos.
- Despliegue en entornos con requisitos de idioma estrictos: al mantener la licencia Apache 2.0 y no requerir fine-tuning, se puede integrar en productos comerciales japoneses sin coste de entrenamiento adicional.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor. Todas las cifras se midieron en BF16 con el mismo harness; el modelo base es Qwen4-35B-A3B sin editar.

| Metrica | Base (BF16) | v5 (BF16) | Mejor valor |
|---|---|---|---|
| Preguntas japonesas (100 × 2): respuestas con algún chino | 58,3% | 3,5% | v5 |
| Preguntas de entidades nuevas (50 × 2): algún chino | 54,0% | 4,0% | v3 (3,0%) |
| Preguntas generales nuevas (50 × 2): algún chino | 81,8% | 9,2% | v5 |
| Prompts en inglés con "responde en japonés" (80 × 2): algún chino | 71,2% | 10,1% | v5 |
| Caracteres chinos simplificados fuera de JIS X 0213 (4 conjuntos) | 46,4% | 0,0% | v5 |
| Palabras sueltas en inglés en respuestas japonesas | 68,7% | 18,2% | v5 |
| Coreano suelto (hangul) | 4,2% | 0,2% | v5 |
| Español/portugués suelto | 2,4% | 1,3% | v4 (0,4%) |
| Otras lenguas sueltas | 12,6% | 2,6% | v5 |
| Chino intencionado correcto (54 prompts × 2) | 92,6% | 83,3% | Base |
| Inglés intencionado correcto (40 prompts × 2) | — | 92,5% | v4 (95,0%) |
| Precisión factual en 100 preguntas japonesas | 93,0% | 92,5% | v4 (94,5%) |
| Fluidez japonesa (juez LLM, 1-5) | — | 3,68 | v4 (3,73) |
| Respuestas con partículas repetidas | — | 7,0% | v3 (5,4%) |
| Cambio de NLL en inglés vs base | — | +0,001 | v2/v3 (+0,000) |
| Cambio de NLL en japonés vs base | — | -0,009 | v5 |
| Etiquetas think cerradas | 100,0% | 99,9% | Base |
| Respuestas terminadas | 99,0% | 99,3% | v3 (99,4%) |
| Respuestas degeneradas | 1,2% | 0,9% | v5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB de pesos, más overhead de activaciones y caché KV; se recomienda un nodo con al menos 160-192 GB de VRAM para inferencia cómoda con contexto largo.
- VRAM estimada en FP8: aproximadamente 57 GB de pesos; viable en una GPU de 80 GB (A100, H100) o en dos GPU de 48 GB.
- GPU recomendadas: H100 80 GB (una o dos), A100 80 GB (una o dos), H200. Para BF16 se necesitan dos A100/H100 de 80 GB o una GPU de 141 GB (H200).
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) con cuantización FP8 sin descarga a CPU; con cuantizaciones de 4 bits no documentadas podría ser posible, pero no se confirma en la información disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa MTP del modelo base se mantiene operativa, lo que debería mejorar el throughput respecto a decodificación autoregresiva estándar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-no-foreign-leak-v5 | 56,8B totales (35B-A3B nominal) | No disponible | ja, zh, en | Apache 2.0 | Edición de pesos sin entrenamiento; fuga de chino en japonés reducida al 3,5% |
| Qwen4-35B-A3B (base) | 56,8B totales (35B-A3B nominal) | No disponible | Multilingüe | Apache 2.0 | Modelo original; 58,3% de respuestas japonesas con chino |
| Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5 | Igual | No disponible | ja, zh, en | Apache 2.0 | Misma edición en FP8; mismas métricas de calidad según el autor |
| Versiones v1-v4 del mismo autor | Igual | No disponible | ja, zh, en | Apache 2.0 | Iteraciones previas; v4 mantiene mejor chino intencionado (89,8%) y fluidez (3,73) |

No se dispone de datos de benchmarks estándar ni de comparación con modelos de otros fabricantes (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- La edición reduce el chino intencionado correcto del 92,6% al 83,3%: en tareas de traducción al chino, citas o cadenas de código, el modelo puede degradar el contenido chino que debería conservar.
- El inglés intencionado baja del 95,0% (v4) al 92,5% (v5), y la fluidez japonesa baja ligeramente de 3,73 a 3,68 respecto a v4.
- La precisión factual en preguntas japonesas baja del 94,5% (v4) al 92,5%, y del 93,0% del base: hay una pérdida medible de recall de entidades locales.
- Las partículas repetidas (の の, のの) suben al 7,0% frente al 5,4% de v3.
- El español/portugués suelto sube al 1,3% frente al 0,4% de v4: la edición no es monotónicamente mejor en todas las métricas.
- La evaluación se hizo solo en BF16; el checkpoint FP8 aplica las mismas ediciones BF16 a los dos tensores de `modules_to_not_convert`, pero no se ha evaluado de forma independiente.
- El juicio de idioma depende de un juez LLM (DeepSeek V4.1 Flash 1017) más una comprobación JIS X 0213; los resultados pueden variar con otro juez o con otro harness.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; se hereda el comportamiento del modelo base.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que conviene verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- El modelo está orientado a japonés; su uso principal en chino o inglés sin prompts explícitos puede verse afectado por la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5
- Versión FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión v4 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v4
- Versión v4 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v4
- Versión v3 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v3
- Versión v3 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-ja-no-foreign-leak-v3
- Versión v2 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v2
- Versión v2 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v2
- Versión v1 BF16: https://huggingface.co/akkikiki/Qwen4-35B-A3B-steered-ja-no-zh-leak-lmhead-v1
- Versión v1 FP8: https://huggingface.co/akkikiki/Qwen4-35B-A3B-FP8-steered-ja-no-zh-leak-lmhead-v1
- README en japonés: https://huggingface.co/akkikiki/Qwen4-35B-A3B-ja-no-foreign-leak-v5/blob/main/README_ja.md
