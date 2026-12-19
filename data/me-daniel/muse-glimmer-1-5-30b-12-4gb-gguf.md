# Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal abierto de Meta orientado a programación y tareas de agente, capaz de leer texto, imágenes y vídeo y generar texto. Esta ficha corresponde a una cuantización GGUF de 12,4 GB publicada por Me-Daniel para llama.cpp, pensada para equipos con 24 GB de memoria unificada (Mac) o GPUs de 16 GB de VRAM. Los pesos completos del modelo base suman 27.854.794.240 parámetros (unos 27,85 mil millones), y la cuantización conserva la arquitectura original con 52 capas.

La ficha técnica del autor indica que la mezcla de precisiones se decidió mediante mediciones: cada capa recibe una cuantización distinta (IQ2_S e IQ3_XXS en las capas iniciales, IQ3_S en la mayoría, Q4_K en las capas 32 a 35 y Q5_K en la proyección descendente de las capas 28 a 31). Según sus datos, sobre 72 prompts reservados la divergencia KL media frente a la versión Q8_0 es de 0,025, un 14 % inferior a la de UD-Q2_K_XL (0,029) y un 19 % inferior en contexto largo (0,066 frente a 0,081).

El interés de esta publicación es práctico: permite ejecutar un modelo de 30B con visión y contexto largo en hardware de consumo, manteniendo una fidelidad numérica cercana a cuantizaciones de mayor tamaño (el Q4_K de Meta ocupa 15,69 GB y obtiene 0,027 de KL media).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y vídeo); 52 capas, con 13 capas que conservan el contexto completo |
| Parámetros totales | 27.854.794.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo; coste aproximado de 13 MB por cada 1.000 tokens adicionales |
| Tipos de cuantización | Mezcla por capa: IQ2_S, IQ3_XXS, IQ3_S, Q4_K y Q5_K; el proyector multimodal va en INT4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: modelo de 12,4 GB y proyector mmproj de 1,7 GB |

## Arquitectura y entrenamiento

La información disponible describe un modelo multimodal de 52 capas que procesa texto, imágenes y vídeo y genera texto. Un detalle arquitectónico relevante es que solo 13 de las 52 capas mantienen el contexto completo, lo que reduce de forma notable el coste de memoria y cómputo en contextos largos. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`; esta publicación es una cuantización derivada, no un entrenamiento nuevo.

El proceso de cuantización parte de los ficheros GGUF de Unsloth y asigna precisiones por capa según mediciones de divergencia KL frente a la versión Q8_0. El autor indica que los pesos provienen sin cambios de esos ficheros y que la selección de precisión se hizo con 72 prompts reservados, más 6 prompts de contexto largo de unos 12.000 tokens. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El modelo base incluye un modo de razonamiento configurable con cuatro niveles (`low`, `medium`, `high`, `xhigh`), lo que sugiere entrenamiento específico para razonamiento y uso de herramientas, aunque la model card no detalla el método.

## Capacidades

- Generación de texto con modo de razonamiento ajustable en cuatro niveles (`low`, `medium`, `high`, `xhigh`); el valor por defecto es `xhigh` y Meta recomienda `high` para programación, agentes y problemas difíciles.
- Comprensión de imágenes y vídeo mediante el proyector multimodal (`mmproj`), con salida en texto.
- Programación y tareas de agente, según la descripción del modelo base como modelo para coding y agent work.
- Uso de herramientas: la tabla de resultados del autor evalúa explícitamente un conjunto de tareas de "tool use", lo que confirma soporte de function calling.
- Razonamiento multi-paso y matemáticas: se evalúan en el conjunto "Chat and maths".
- Contexto largo: 32.768 tokens en la configuración recomendada, con coste de memoria bajo por el diseño de capas que retienen el contexto completo.
- Conversacional multi-turno (etiqueta `conversational` en el Hub).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y revisar código en un portátil con 24 GB de memoria unificada o una GPU de 16 GB, usando `--reasoning-effort high` para tareas complejas y `low` para consultas rápidas. Es adecuado porque el modelo base está orientado a coding y la cuantización mantiene una KL de 0,036 en el conjunto de código.
- Agentes con uso de herramientas: con soporte de tool calling y razonamiento multi-paso, se puede integrar en flujos que consulten APIs, ejecuten comandos o encadenen llamadas. La KL de 0,012 en tareas de tool use es la más baja de los conjuntos evaluados, lo que indica que la cuantización degrada poco esta capacidad.
- Análisis de documentos con imágenes: informes, capturas de pantalla o gráficos procesados junto con texto, gracias al proyector INT4 de 1,7 GB y al contexto de 32K tokens.
- Procesamiento de vídeo en local: con `ffmpeg` y `ffprobe` instalados, el modelo puede describir o resumir vídeo sin enviar datos a servicios externos, algo relevante en entornos con requisitos de privacidad.
- Atención al cliente o soporte técnico: conversaciones multi-turno con contexto largo, donde el coste adicional de 13 MB por cada 1.000 tokens permite mantener historiales extensos sin agotar la VRAM.
- Automatización de tareas de análisis en Mac: en un Mac de 24 GB con 16 o 17,8 GiB disponibles para la GPU, el fichero de 12,4 GB cabe con el proyector (13,4 GiB) y deja margen para el contexto.
- Evaluación e investigación de cuantizaciones: la publicación incluye metodología reproducible de divergencia KL frente a Q8_0, útil para comparar esquemas de cuantización por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de divergencia KL frente a la versión Q8_0 del modelo, sobre respuestas generadas por Q8_0 a prompts reservados (máximo 640 tokens por respuesta, 512 en los prompts largos):

| Fichero | Tamaño | Tool use | Code | Chat y matemáticas | Media (72 prompts) | Contexto largo |
|---|---:|---:|---:|---:|---:|---:|
| Este fichero | 12,44 GB | 0,012 | 0,036 | 0,027 | 0,025 | 0,066 |
| UD-IQ2_M (Unsloth) | 12,25 GB | 0,015 | 0,045 | 0,032 | 0,030 | 0,084 |
| IQ3_XS (bartowski) | 12,32 GB | 0,035 | 0,092 | 0,067 | 0,065 | 0,157 |
| UD-Q2_K_XL (Unsloth) | 12,44 GB | 0,014 | 0,042 | 0,030 | 0,029 | 0,081 |
| IQ3_S (AtomicChat) | 12,52 GB | 0,032 | 0,071 | 0,052 | 0,051 | 0,134 |
| KLDQ-v4 IQ3_S (Akahsizrr) | 12,52 GB | 0,023 | 0,060 | 0,043 | 0,042 | 0,080 |
| UD-IQ3_XXS (Unsloth) | 13,12 GB | 0,012 | 0,035 | 0,025 | 0,024 | 0,071 |
| Q4_K (Meta INT4) | 15,69 GB | 0,015 | 0,039 | 0,027 | 0,027 | 0,082 |

Menor KL implica mayor fidelidad respecto a Q8_0. El contexto largo se midió con 6 prompts de unos 12.000 tokens. El autor indica además que tres conjuntos de tareas públicos no mostraron pérdida frente a UD-Q2_K_XL.

## Requisitos de hardware

- VRAM estimada: unos 11,6 GiB a 32K de contexto solo con texto; unos 13,4 GiB añadiendo el proyector de imágenes. En un Mac de 24 GB, la GPU dispone por defecto de 16 o 17,8 GiB, por lo que el fichero cabe en ambos casos.
- Memoria adicional: los embeddings de tokens ocupan unos 0,7 GiB de memoria normal; cada 1.000 tokens extra de contexto añaden unos 13 MB.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM (por ejemplo RTX 4080, RTX 4090, A100, H100). En GPUs de 16 GB con pantalla conectada, el autor sugiere `--no-mmproj-offload` para dejar el proyector en memoria normal.
- Mac: equipos con 24 GB de memoria unificada o más.
- Despliegue: llama.cpp (build del 18 de diciembre de 2026 o posterior, con PR 35153), mediante `llama-server`. El Hub indica `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Ajustes de muestreo recomendados: temperatura 1,0, top-p 0,95, top-k 64 y `--min-p 0` (llama.cpp aplica min-p 0,05 por defecto).
- Latencia y throughput: no disponibles. El autor menciona la posibilidad de un "drafter" (borrador para decodificación especulativa) en equipos con más memoria, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad (KL vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (Muse-Glimmer-1.5-30B, 12,4 GB) | 27,85B | 32K (configuración de ejemplo) | 0,025 media / 0,066 largo | Apache 2.0 | GGUF en Hugging Face |
| UD-Q2_K_XL (Unsloth) | 27,85B | no disponible | 0,029 media / 0,081 largo | Apache 2.0 (heredada) | GGUF en Hugging Face |
| IQ3_S (AtomicChat) | 27,85B | no disponible | 0,051 media / 0,134 largo | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Q4_K (Meta INT4) | 27,85B | no disponible | 0,027 media / 0,082 largo | Apache 2.0 | GGUF en Hugging Face (15,69 GB) |

La comparativa se limita a cuantizaciones del mismo modelo base, que es la información disponible. No se han encontrado en la información proporcionada modelos comparables de otros desarrolladores con los que contrastar parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Alucinación: es un modelo de lenguaje de 27,85B; no hay datos publicados sobre tasas de alucinación ni sobre evaluación factual.
- La cuantización introduce pérdida respecto a BF16 y Q8_0: la KL media de 0,025 y la de 0,066 en contexto largo implican desviaciones medibles en la distribución de salida, más acusadas en respuestas largas.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en idiomas distintos del inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base (`meta-models/Muse-Glimmer-1.5-30B`) y del proyector de Meta, que se distribuye sin cambios.
- Dependencia de versión: requiere una build de llama.cpp del 18 de diciembre de 2026 o posterior con el PR 35153; versiones anteriores no cargarán el modelo correctamente.
- El vídeo requiere `ffmpeg` y `ffprobe` en el PATH.
- En GPUs de 16 GB con pantalla conectada, el driver y el escritorio consumen memoria adicional; puede ser necesario descargar el proyector a memoria normal, con mayor latencia en el procesamiento de imágenes.
- El modo de razonamiento por defecto (`xhigh`) incrementa el número de tokens generados y, por tanto, la latencia; para consultas simples conviene bajarlo a `low`.
- La publicación tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Los datos de rendimiento proceden del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Me-Daniel/Muse-Glimmer-1.5-30B-12.4GB-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/35153
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
