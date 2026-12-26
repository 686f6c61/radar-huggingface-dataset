# ibrahima2222/mmbert-punctuation-truecase-small

## Resumen

mmbert-punctuation-truecase-small es un modelo multilingüe de etiquetado de tokens (token-classification) desarrollado por ibrahima2222 (usuario "ibusnowden") que restaura puntuación y capitalización —truecasing— de forma conjunta en una sola pasada sobre transcripciones de ASR. Está construido sobre jhu-clsp/mmBERT-small (140,7 M de parámetros), una arquitectura ModernBERT de codificador con atención de contexto largo propia de la familia mmBERT. Resuelve el problema típico de las salidas de reconocimiento automático de voz, que carecen de signos de puntuación, mayúsculas o formato: el modelo las devuelve puntuadas y con mayúsculas correctas.

Es relevante por tres motivos concretos: cubre 20 idiomas (incluidos español, francés, alemán, italiano, ruso, árabe, chino, japonés o coreano), procesa hasta 8.192 tokens de contexto nativo —frente a los 512 habituales en modelos de este tipo— y ofrece exportaciones ONNX en FP32 e INT8 con el 100 % de acuerdo de tokens frente a PyTorch. Con 141 M de parámetros, es entre 2 y 4 veces más pequeño que los modelos clásicos de restauración de puntuación de 560 M (tipo XLM-R large de oliverguhr), manteniendo o superando el F1 en las pruebas publicadas.

La licencia Apache-2.0 y la disponibilidad en safetensors y ONNX permiten integrarlo tanto en backends Python (transformers) como en entornos web y de borde vía transformers.js o llama.cpp-style runtimes. Sin embargo, su tamaño reducido y su naturaleza de encoder lo hacen muy rápido pero limitado exclusivamente a tareas de etiquetado, no de generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT / mmBERT (encoder transformer, token-classification) |
| Parámetros totales | 140.650.776 (140,7 M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (nativo); el snippet de quickstart usa max_length=512 |
| Tipos de cuantización | FP32 y INT8 (exportaciones ONNX verificadas) |
| Idiomas soportados | 20 idiomas: en, es, fr, de, it, pt, ru, nl, pl, tr, ar, zh, ja, ko, hi, uk, vi, id, sv, cs y "multilingual" |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo deriva de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT optimizado para eficiencia de contexto largo (8.192 tokens) y con atención "alternating" entre capas locales y globales. La cabeza de clasificación es de etiquetado por token con etiquetas combinadas tipo `{L,C,U}_{O,PERIOD,COMMA,QUESTION,EXCLAM,COLON,SEMICOLON,DASH}` —es decir, dos decisiones conjuntas (capitalización y puntuación) resueltas en una única pasada hacia adelante. Esta es la innovación principal frente a pipelines tradicionales que ejecutan truecasing y puntuación como dos modelos separados.

El entrenamiento se realizó sobre 140.000 párrafos multilingües extraídos de OpenAssistant/oasst2 (Apache-2.0) y CohereLabs/aya_dataset. El autor no documenta si hubo fases de RLHF o DPO; al ser un modelo de etiquetado, lo esperable es entrenamiento supervisado sobre las etiquetas reconstruidas. Los resultados se evalúan sobre 4.500 párrafos estrictamente reservados (validación de oasst2 + test de aya_dataset, sin solapamiento train/test). El repositorio incluye código reproducible en github.com/ibusnowden/cookbook.

## Capacidades

- Restauración conjunta de puntuación (`. , ? ! : ; -`) y capitalización (minúsculas, Title Case, ALL CAPS) en una única pasada.
- Cubre 20 idiomas con entrenamiento multilingüe y evaluación separada para lenguas "fuera de las cuatro principales" (es, ru, pt, zh, ar, tr…).
- Procesa ventanas largas de hasta 8.192 tokens de forma nativa, adecuado para párrafos enteros sin trocear.
- Etiquetado por token con etiquetas descompuestas case_tag + punct_tag (24 combinaciones posibles).
- Soporte para razonamiento multi-paso no aplica; es un modelo de clasificación, no generativo.
- No hay soporte de tool calling, agentes, visión ni audio; su rol es exclusivamente postprocesado de ASR.
- Exportaciones ONNX FP32 e INT8 listas para transformers.js, ONNX Runtime y despliegues en navegador o edge.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Postprocesado de transcripciones de ASR en producción: se integra como paso final tras Whisper u otro motor de voz para dotar al texto de puntuación y mayúsculas coherentes con el idioma detectado.
- Subtitulado y accesibilidad: convierte transcripciones automáticas sin formato en texto legible para subtítulos, lectores de pantalla y resúmenes posteriores.
- Enriquecimiento de diarios y libros hablados: segmenta párrafos largos (hasta 8.192 tokens) sin perder la coherencia de puntuación a lo largo de capítulos completos.
- Análisis de opiniones de clientes multilingües: antes de pasar el texto a un clasificador de sentimiento o NER, restaura la puntuación para mejorar el rendimiento del pipeline descendente.
- Indexación lingüística: al recuperar texto de grabaciones (reuniones, entrevistas) se usa el modelo para corregir mayúsculas de entidades y separar oraciones antes de almacenar en un buscador.
- Preprocesado para modelos generativos: alimentar a LLMs con texto ASR limpiado reduce tokens malformados y mejora el enrutamiento de citas o períodos.
- Despliegue web sin servidor: gracias a su exportación ONNX INT8 y compatibilidad con transformers.js, se puede ejecutar en el navegador para privacidad total del audio transcrito antes de enviar.
- Corrección editorial rápida: rellena puntuación y mayúsculas en borradores tecleados todo en minúsculas sin signos y en varios idiomas a la vez.

## Benchmarks y rendimiento

Evaluación sobre 4.500 párrafos estrictamente reservados (oasst2 validation + aya_dataset test):

| Benchmark / Métrica | Ours small (141M) | Ours base (307M) | oliverguhr XLM-R large (560M) |
|---|---:|---:|---:|
| Parámetros | 140,7 M | 307,5 M | 558,8 M |
| Throughput en H100 (docs/s) | 625,2 | 771,2 | 779,8 |
| Todos los idiomas — Core Punct Macro F1 (`. , ?`) | **0,8316** | 0,8208 | 0,7125 |
| Todos los idiomas — All 7 Punct Micro F1 | **0,8314** | 0,8186 | 0,6734 |
| EN / DE / FR / IT — Core Punct Macro F1 | 0,8679 | **0,8705** | 0,8100 |
| EN / DE / FR / IT — Period F1 | 0,9156 | **0,9213** | 0,8317 |
| EN / DE / FR / IT — Comma F1 | 0,8489 | **0,8557** | 0,7621 |
| EN / DE / FR / IT — Question F1 | **0,8392** | 0,8344 | 0,8361 |
| Fuera de 4 idiomas (ES/RU/PT/ZH/AR/TR/…) — Core Punct Macro F1 | **0,7908** | 0,7672 | 0,5977 |
| Truecasing Word Accuracy (Lower/Title/UPPER) | **0,9781** | 0,9764 | N/A |
| Truecasing Capitalized-Word F1 | **0,8948** | 0,8845 | N/A |

Latencia ONNX (CPU, 128 tokens, 4 hilos):

| Artefacto | Tamaño | Acuerdo vs PyTorch | Latencia CPU |
|---|---:|---:|---:|
| `onnx/model.onnx` (FP32) | 563,1 MB | 100,00 % | 59,34 ms |
| `onnx/model_quantized.onnx` (INT8) | 268,4 MB | 100,00 % | 57,86 ms |

## Requisitos de hardware

- VRAM de inferencia: el checkpoint FP32 en safetensors ocupa alrededor de 563 MB de pesos; con overhead de activaciones por batch pequeño, menos de 1 GB de VRAM en GPU, o ejecución directa en CPU.
- GPUs recomendadas: A100 o H100 para procesamiento masivo (throughput de 625 docs/s en H100 según el benchmark publicado). En GPUs consumer (RTX 4090, 4080, 3080, 3090) cabe holgadamente porque el modelo pesa 140 M de parámetros.
- Consumer GPU: sí, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; incluso en CPU es viable a decenas de milisegundos por fragmento de 128 tokens.
- Opciones de despliegue: transformers (Python), ONNX Runtime (FP32 o INT8), transformers.js (navegador/Node), y compatibilidad con endpoints de Hugging Face. No obstante, no es un modelo vLLM-friendly (no es generativo); llama.cpp/Ollama no aplican al ser un encoder de clasificación.
- Latencia y throughput: 59,34 ms / 57,86 ms por 128 tokens en CPU de 4 hilos (FP32 / INT8 respectivamente); 625,2 docs/s en H100 para la versión small.

## Comparativa con modelos similares

| Modelo | Params | Contexto | F1 Puntuación (multilingüe macro) | Licencia | Notas |
|---|---:|---:|---:|---|---|
| mmbert-punctuation-truecase-small | 140,7 M | 8.192 | 0,8316 (Core Punct Macro F1) | Apache-2.0 | Restaura puntuación + truecasing |
| mmbert-punctuation-truecase-base | 307,5 M | 8.192 | 0,8208 | Apache-2.0 | Hermano del mismo autor, más parámetros |
| oliverguhr XLM-R large | 558,8 M | 512 | 0,7125 | No disponible en la fuente | Solo puntuación, sin truecasing |
| Alternativas de puntuación (ej. bert-base-multilingual-cased + CRF) | ≈180 M | 512 | No cuantificado en la fuente | — | No truecasing conjunto |

## Limitaciones y advertencias

- El modelo no genera texto ni responde preguntas: es exclusivamente un etiquetador de tokens por palabra; para la mayoría de casos el flujo debe hacer el paso `words = raw_text.lower().split()` y reconstruir según `case_tag` y `punct_tag`.
- No incluye ninguna capacidad de gestión de diálogo ni de tool calling; cualquier aplicación conversacional necesita un LLM aparte.
- Los resultados del benchmark se reportan sobre un test interno del autor (oasst2 + aya); no hay evaluación en benchmarks estándar de la comunidad (por ejemplo, IWSLT, WikiText) que permita verificación independiente.
- En idiomas "fuera de las cuatro principales" cae el Core Punct Macro F1 a 0,7908, considerablemente por debajo del 0,8679 de EN/DE/FR/IT; conviene validar por idioma antes de producción.
- Riesgo de alucinación bajo (es clasificación), pero puede insertar puntuación donde el ASR no la tenía y forzar Title Case en entidades que no lo necesitaban.
- Truecasing se limita a tres clases (lowercase, Title Case, ALL CAPS): no captura formatos intermedios como camelCase o CamelCase.
- Licencia Apache-2.0: sin restricciones significativas para uso comercial, siempre que se preserve el aviso de licencia.
- Rendimiento dependiente del tokenizador: el quickstart requiere `add_prefix_space=True`; omitirlo degrada la calidad.
- Aunque el contexto es de 8.192 tokens, el snippet de ejemplo hace truncation a max_length=512 (predeterminado); para ventanas largas es necesario ajustar los parámetros de tokenización.
- Modelo creado el 2026-12-26, con 0 descargas y 0 likes: es un lanzamiento reciente sin validación independiente todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibrahima2222/mmbert-punctuation-truecase-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo hermano (base, 307M): https://huggingface.co/ibrahima2222/mmbert-punctuation-truecase-base
- Código reproducible: https://github.com/ibusnowden/cookbook
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Referencia comparativa (oliverguhr XLM-R large): no disponible como URL explícita en la información proporcionada
