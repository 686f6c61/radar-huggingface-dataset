# gradiated/linden-1

## Resumen

linden-1 es un modelo de decisión de 31B parámetros desarrollado por Gradiated, un fine-tune de Gemma 4 31B-it (Google). A diferencia de un modelo generativo al uso, linden-1 no produce texto: recibe un estado (una conversación, un correo, un diff, un ticket) y una o varias preguntas tipadas (sí/no, elección entre k opciones, o puntuación según rúbrica) y devuelve una probabilidad calibrada para cada opción en un único forward pass. Está pensado para sustituir llamadas a LLM generativos en tareas de clasificación y enrutamiento donde importa la latencia y la fiabilidad de la probabilidad.

El modelo se presenta como un "modelo system-one": respuestas rápidas e intuitivas en lugar de razonamiento multi-paso. Es relevante porque ataca un nicho concreto —decisiones tipadas y calibradas— donde los LLM generativos son caros, lentos y propensos a formatos inconsistentes. linden-1 devuelve directamente una distribución sobre opciones, con un error de calibración (ECE) notablemente bajo según el autor.

La arquitectura es un transformer denso de 31.273.088.876 parámetros, con licencia Apache 2.0 y pesos publicados en safetensors (FP8, 33 GB; BF16 en la rama `bf16`). El modelo base es `google/gemma-4-31B-it` y la información disponible no detalla la longitud de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Gemma 4 31B-it) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (33 GB, pesos publicados); BF16 en rama `bf16` |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers; compressed-tensors) |

## Arquitectura y entrenamiento

linden-1 parte de KnowLine-31B-Gen1.5 (PelaAI, Apache 2.0), un fine-tune de decisión de Gemma 4 31B, y se entrena en dos etapas con fine-tune completo, cómputo BF16 con pesos maestros FP32 y una función de pérdida de entropía cruzada suave sobre la distribución de opciones más 0.5 × Brier score. La etapa 1 usa 952k filas durante 1.155 pasos (0,25 epochs) con decisiones tipadas procedimentales, filas de licencia comercial del formato Jev de tasksource, los splits de entrenamiento oficiales de 14 benchmarks del Decision Index y conjuntos de sn92. La etapa 2 añade 563k filas en 1.000 pasos (0,35 epochs) centradas en las debilidades detectadas: razonamiento temporal y numérico (TempReason, TimeQA, TAT-QA, FinQA), políticas y contratos largos (ShARC, CUAD, MAUD, LexGLUE), juicio de preferencias (HelpSteer2/3, OASST2, Stack Exchange) y estado de diálogo (MultiWOZ), con aproximadamente un sexto de filas replicadas de la etapa 1. El coste total fue de unas 101 GPU-horas en B200/B300.

Los pesos liberados son una mezcla 0,5 × checkpoint inicial + 0,5 × checkpoint de etapa 2. Todos los datos de entrenamiento son públicos y se excluyeron fuentes con licencia que prohíbe uso comercial o no declarada, además de eliminar filas escritas por modelos de OpenAI, Anthropic o Google en fuentes de autoría mixta. Cada fuente se descontaminó (coincidencia exacta y solapamiento de 13-gramas) contra los tests del Decision Index 0.3, los pools de test del kit y los ítems de JevBench y del panel de lanzamiento de Gemini.

## Capacidades

- Clasificación binaria tipada (preguntas sí/no, formato `noul`) con probabilidad calibrada por opción.
- Elección entre k opciones (`choice`) devolviendo una distribución de probabilidad sobre las alternativas.
- Puntuación según rúbrica (`score`) con probabilidad por nivel.
- Múltiples preguntas simultáneas sobre un mismo estado en un único forward pass.
- Razonamiento temporal y numérico (entrenado explícitamente en TempReason, TimeQA, TAT-QA y FinQA).
- Comprensión de políticas y contratos largos (ShARC, CUAD, MAUD, LexGLUE).
- Juicio de preferencias y evaluación de respuestas (HelpSteer2/3, OASST2, Stack Exchange).
- Seguimiento de estado de diálogo (MultiWOZ).
- Procesamiento de imagen y texto (tag `image-text-to-text` heredado del modelo base).
- No genera texto libre: la salida es siempre una probabilidad por opción.
- Soporte de tool calling: no disponible como capacidad generativa, pero orientado a enrutamiento de herramientas mediante preguntas sí/no.
- Capacidades multilingües: limitadas al inglés (idioma declarado: `en`).

## Casos de uso

- Moderación de contenido: clasificar un comentario de foro (~150 tokens) con una pregunta sí/no sobre si infringe las normas; el autor reporta 53 ms de latencia mediana, adecuado para filtrado en tiempo real en pipelines de publicación.
- Enrutamiento de herramientas: dada una conversación corta y cinco herramientas disponibles, formular cinco preguntas sí/no para decidir qué herramienta invocar; la latencia de ~103 ms lo hace viable en un bucle de agente.
- Triaje de soporte al cliente: procesar un correo de cliente (~1.000 tokens) con una pregunta de elección (departamento), una de puntuación (urgencia) y una sí/no (¿requiere reembolso?), devolviendo probabilidades calibradas para priorizar la cola.
- Revisión de contratos: analizar un acuerdo de servicios (~3.400 tokens) con preguntas de elección y sí/no para detectar cláusulas de riesgo o clasificar el tipo de contrato; la calibración permite fijar umbrales de escalado a revisión humana.
- Análisis de incidentes: sobre un postmortem (~8.500 tokens), responder preguntas sí/no sobre si se identificó la causa raíz o si hay acciones correctivas asignadas, con 367 ms de latencia mediana.
- Evaluación de preferencias y anotación: usar el modelo como juez de calidad de respuestas generadas (entrenado en HelpSteer2/3 y OASST2) para filtrar datos de entrenamiento o comparar variantes de un asistente.
- Clasificación de productos y consultas: aprovechar el entrenamiento en Amazon ESCI para etiquetar la relevancia de resultados de búsqueda o la intención de una consulta de comercio electrónico.
- Enrutamiento de decisiones en pipelines de CI/CD: clasificar un diff o un ticket con preguntas tipadas para decidir si requiere revisión manual, qué equipo debe atenderlo o si cumple una política.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparados con TypeSafe Jev 1.14 y GPT-6 Luna con el mismo scorer:

| Benchmark | linden-1 | TypeSafe Jev 1.14 | GPT-6 Luna |
|---|---|---|---|
| Decision Index 0.3, tests públicos | 71,3 | 60,5 | 47,3 |
| JevBench (split público, 231) | 92,2 | 88,3 | 89,6 |
| Amazon ESCI (5.000, macro-F1) | 63,6 | 56,9 | 53,7 |
| New Yorker caption contest (528) | 87,1 | 72,0 | 69,5 |
| PubMedQA (1.000) | 81,3 | 79,4 | 71,9 |
| Global-MMLU-Lite, no inglés (8.800) | 84,2 | 84,7 | 80,4 |
| When2Call (3.652) | 91,2 | 81,9 | 69,1 |
| Error de calibración top-1 (ECE), media de los seis, menor es mejor | 0,030 | 0,067 | 0,093 |

Latencia (mediana y p90 de 15 peticiones por caso, sin caché de prefijo; linden-1 medido en una NVIDIA B300, los competidores vía API pública):

| Petición | linden-1 | TypeSafe Jev 1.14 | GPT-6 Luna |
|---|---|---|---|
| Moderación: comentario de foro (~150 tokens), 1 sí/no | 53 ms (p90 54) | 165 ms (p90 187) | 334 ms (p90 415) |
| Enrutamiento de herramientas: chat corto y 5 herramientas (~400 tokens), 5 sí/no | 103 ms (p90 103) | 158 ms (p90 177) | 333 ms (p90 513) |
| Triaje de soporte: correo de cliente (~1.000 tokens), elección, puntuación y sí/no | 159 ms (p90 160) | 163 ms (p90 188) | 284 ms (p90 463) |
| Revisión de contratos: acuerdo de servicios (~3.400 tokens), elección y sí/no | 248 ms (p90 249) | 172 ms (p90 181) | 344 ms (p90 397) |
| Informe de incidente: postmortem (~8.500 tokens), 1 sí/no | 367 ms (p90 368) | 219 ms (p90 228) | 275 ms (p90 341) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~33 GB en FP8 (pesos publicados); ~62 GB en BF16 (31,27B parámetros × 2 bytes) más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA B200/B300 (usadas en el entrenamiento y la medición de latencia), A100 80 GB, H100 80 GB para FP8/BF16 sin cuantización adicional.
- Cabe en GPU de consumo: en BF16 no cabe en ninguna GPU consumer actual (24 GB máximos en RTX 4090). En FP8 tampoco cabe en 24 GB; requiere al menos 40-48 GB, por lo que una RTX 4090 no es suficiente sin cuantización adicional a 4 bits (no publicada oficialmente).
- Opciones de despliegue: transformers (librería declarada), compressed-tensors para los pesos FP8; vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: latencias medianas de 53 ms (entrada corta) a 367 ms (entrada de ~8.500 tokens) en una B300 con el cliente en el mismo host; el autor indica que es más rápido que las APIs comparadas en peticiones cortas y estable en todos los tamaños, pero más lento que Jev 1.14 a partir de ~1.000 tokens porque lee dos veces las entradas cortas para mejorar la precisión y su coste crece con la longitud de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decision Index 0.3 | ECE (menor mejor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| linden-1 | 31,27B (denso) | no disponible | 71,3 | 0,030 | Apache 2.0 | Pesos en HF + API Gradiated |
| TypeSafe Jev 1.14 | no disponible | no disponible | 60,5 | 0,067 | no disponible (solo API) | API TypeSafe |
| GPT-6 Luna | no disponible | no disponible | 47,3 | 0,093 | propietaria | API OpenAI (Decisions API) |

linden-1 lidera en Decision Index, JevBench, ESCI, New Yorker, PubMedQA y When2Call, y solo cede ligeramente frente a Jev 1.14 en Global-MMLU-Lite no inglés (84,2 frente a 84,7). Su ventaja principal es la calibración (ECE de 0,030 frente a 0,067 y 0,093) y la latencia en peticiones cortas; Jev 1.14 es más rápido en entradas de 1.000 tokens o más.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se declaran capacidades multilingües pese a que el modelo base sí las tiene.
- No genera texto: cualquier caso de uso que requiera salida libre, resúmenes o razonamiento explícito multi-paso queda fuera de su alcance.
- La longitud de contexto no está documentada; el autor mide hasta ~8.500 tokens, pero no se especifica el máximo soportado.
- Riesgo de alucinación estructural: al devolver probabilidades calibradas, un umbral mal fijado puede producir decisiones erróneas con apariencia de confianza; es necesario validar la calibración en el dominio propio.
- Los benchmarks son autoinformados por el autor y las comparaciones con Jev 1.14 y GPT-6 Luna se ejecutaron con el scorer propio; no hay verificación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 31B-it tiene sus propios términos que deben revisarse.
- Los pesos publicados están en FP8; la rama BF16 está disponible pero no se indica su tamaño exacto en el repositorio (95,8 GB en total).
- Solo 151 descargas y 0 likes en el momento de la ficha: ecosistema pequeño, poca validación comunitaria y soporte limitado.
- El pipeline declarado es `text-classification`, aunque los tags incluyen `image-text-to-text`; no está claro si las capacidades de visión del modelo base se conservan tras el fine-tune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gradiated/linden-1
- Rama BF16: https://huggingface.co/gradiated/linden-1/tree/bf16
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Documentación de la API Gradiated: https://gradiated.com/docs
- Decision Index (kit y benchmarks): https://github.com/apolinario/decision-index
