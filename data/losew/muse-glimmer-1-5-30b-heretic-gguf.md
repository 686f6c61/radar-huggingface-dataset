# Losew/Muse-Glimmer-1.5-30B-Heretic-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Heretic-GGUF es una derivación experimental del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicada por el usuario Losew. El modelo aplica la técnica Heretic (Arbitrary-Rank Ablation, ARA) para reducir los rechazos del modelo base, y se distribuye en formato GGUF con múltiples recetas de cuantización (desde BF16 hasta IQ1_S), además de un proyector de visión separado en BF16.

El modelo conserva la arquitectura densa de Muse Glimmer con 52 capas de texto y un codificador de visión independiente, con 27.854.794.240 parámetros en los pesos completos. La pipeline declarada es `image-text-to-text`, por lo que soporta entrada de imagen y texto. El repositorio ocupa 186,6 GB en total y la licencia es Apache 2.0.

Su relevancia radica en que ofrece una alternativa cuantizada y con rechazos reducidos del modelo base, pensada para despliegue local con llama.cpp y herramientas compatibles con GGUF. No obstante, el propio autor advierte de que se trata de una derivación experimental con compromisos de calidad medidos y no de un reemplazo equivalente al checkpoint original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Muse Glimmer) con codificador de visión separado |
| Parámetros totales | 27.854.794.240 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, MXFP4, FP4; proyector de visión BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, una arquitectura densa de 52 capas de texto con un proyector de visión separado. La derivación Heretic se aplicó con la herramienta Heretic versión `2.2.0.dev0` (commit `cd315cbceb0232755a1e4402ac42a5ffb10398e1`) mediante Arbitrary-Rank Ablation (ARA). La búsqueda de 50 ensayos utilizó 400 prompts buenos y 400 malos, con 100 prompts por objetivo de evaluación, y se omitió la línea base inicial de rechazos.

El candidato seleccionado fue el ensayo 39, con actualizaciones LoRA de rango 50 dirigidas a las proyecciones de salida de atención (`o_proj`) y de bajada del MLP (`down_proj`) en las capas de texto. El codificador de visión no fue ablacionado. El adaptador se optimizó y comprobó en un entorno NF4, y después se fusionó en los pesos BF16 originales con cálculos delta en FP32 y almacenamiento BF16 antes de la conversión a GGUF. El SHA-256 del adaptador es `b50aa0b5c55bbbaf482a10df3be0741e4bdf7bb7d4a8d0db1c29a6ae00f1817f`.

Las recetas de cuantización son mixtas: Q8_0 y las variantes Q/K usan los presets de llama.cpp, con normas unidimensionales en FP32. Las variantes IQ mantienen `token_embd.weight` en Q8_0 y usan una matriz de importancia propia. En MXFP4, las ocho matrices de proyección de atención y MLP de cada una de las 52 capas de texto (416 matrices) usan MXFP4, con embeddings y matriz de salida en Q8_0. En FP4, esas mismas 416 matrices usan NVFP4 con embeddings y salida en Q8_0, normalizando cada matriz con `amax / (6 × 448)` y un tensor de escala FP32 explícito.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Entrada multimodal de imagen y texto (`image-text-to-text`), mediante el proyector de visión BF16 separado.
- Razonamiento y tareas objetivas de texto, según las comprobaciones locales del autor.
- Generación de código: el autor reporta cuatro funciones Python que pasan 32/32 casos de prueba funcionales dentro de una suite de 12/12 tareas.
- Reducción de rechazos mediante ablación ARA sobre las capas de texto.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo multimodal de ~28B parámetros: las variantes Q4_K_M (16,94 GB) y Q5_K_M (19,81 GB) permiten ejecutar el modelo en equipos con GPU de consumo de gama alta o con CPU y RAM suficiente, usando llama.cpp u Ollama.
- Asistencia conversacional con entrada de imagen: el proyector de visión BF16 permite pasar imágenes junto con texto en aplicaciones de escritorio o servidores locales, siempre que se cargue el archivo `mmproj` correspondiente.
- Evaluación de técnicas de ablación de rechazos: investigadores interesados en ARA y en el efecto de la ablación sobre modelos densos pueden usar esta derivación como caso de estudio, comparando con el checkpoint original de Meta.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse localmente en GGUF, el modelo permite generar funciones Python sin enviar datos a servicios externos, aunque el autor advierte de que la calidad de código no está garantizada de forma general.
- Experimentación con cuantizaciones extremas: las variantes IQ1_S, IQ1_M e IQ2_XXS permiten estudiar el compromiso entre tamaño en disco y calidad en un modelo de ~28B parámetros.
- Pruebas de cuantización MXFP4 y NVFP4 en llama.cpp: las variantes MXFP4 y FP4 sirven para validar las recetas de cuantización de 4 bits nativas de llama.cpp (b13494) sobre un modelo denso de 52 capas.
- Análisis de sesgos y comportamiento de rechazo: la derivación permite medir cómo cambia la tasa de rechazos con la ablación, aunque el autor indica que las comprobaciones son heurísticas y no benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones locales del adaptador en el entorno NF4, que no son resultados de benchmarks para los archivos GGUF:

| Comprobación | Resultado |
|---|---|
| Evaluación de búsqueda (coincidencias de palabras clave de rechazo) | 5/100 |
| Divergencia KL | 0,2794 |
| Suite de tareas inicial | 12/12 (cuatro funciones Python con 32/32 casos de prueba) |
| Controles objetivos cortos | 18/20 (frente a 19/20 del modelo NF4 original) |

El autor indica que la evaluación de rechazos es una heurística de palabras clave en inglés, no una evaluación semántica, y que al omitirse la línea base inicial no puede afirmarse una reducción medida antes/después.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el autor indica que los tamaños en disco no equivalen a la VRAM necesaria.
- Tamaños en disco por variante (GB decimales): BF16 55,73; Q8_0 29,61; Q6_K 22,87; Q5_K_M 19,81; Q4_K_M 16,94; proyector de visión BF16 3,85. Las variantes Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S, MXFP4 y FP4 están pendientes de construcción o subida y no tienen tamaño estimado.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamaño en disco, Q4_K_M (16,94 GB) y Q5_K_M (19,81 GB) podrían caber en GPU de consumo de gama alta con suficiente VRAM, pero no hay confirmación oficial.
- Opciones de despliegue: llama.cpp (formato GGUF y kernels de referencia GGML b13494 para FP4), Ollama y cualquier runtime compatible con GGUF; el Hub marca `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto de este modelo, por lo que la comparativa se limita a parámetros y licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-GGUF (este) | 27.854.794.240 | No disponible | Apache 2.0 | GGUF en Hugging Face (subida en curso) |
| meta-models/Muse-Glimmer-1.5-30B (base) | No disponible | No disponible | No disponible | Checkpoint BF16 de Meta; releases INT4/NVFP4 |
| Alternativas de ~28-30B densas | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias

- Derivación experimental: el autor la describe como una derivación experimental de Heretic ARA, no como un reemplazo equivalente del checkpoint de Meta.
- Compromiso de calidad: el adaptador se optimizó en NF4 y se fusionó en BF16 con cálculos FP32; el autor advierte de que esta transferencia puede cambiar las respuestas.
- Rechazos no eliminados: la evaluación de 5/100 coincidencias de palabras clave es heurística y en inglés; no se establece la ausencia de rechazos.
- Calidad de código no garantizada: el autor indica que los resultados no establecen capacidades sin cambios ni calidad general de código.
- Resultados del modelo original no aplicables: los resultados reportados para el checkpoint original de Meta no describen esta versión modificada.
- Codificador de visión no ablacionado: la ablación solo afectó a capas de texto; el comportamiento multimodal puede diferir del esperado.
- Subida incompleta: solo 2 de 15 artefactos estaban subidos en el momento de la ficha; muchas variantes están pendientes.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Losew/Muse-Glimmer-1.5-30B-Heretic-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Heretic (herramienta ARA): https://github.com/p-e-w/heretic
