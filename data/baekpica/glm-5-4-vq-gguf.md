# Baekpica/GLM-5.4-VQ-GGUF

## Resumen
GLM-5.4-VQ-GGUF es una conversión experimental a GGUF del modelo GLM-5.4 de Z.ai (referenciado como zai-org/GLM-5.4), un transformer con arquitectura de bucle (loop transformer) de 754B parámetros en BF16, publicado por el usuario Baekpica. El objetivo de esta release no es servir el modelo en su precisión original, sino comprimirlo de manera agresiva hasta unos 157 GB de partes GGUF para que quepa, con paginación desde SSD, en una única DGX Spark de 128 GB. Para lograrlo, los expertos enrutados —el 97% de los pesos— se almacenan con una cuantización vectorial (VQ) de 8 dimensiones a 1,5-1,6 bits por peso, muy por debajo de los cuantizados GGUF de 4 bits habituales.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión novedosa (hVQ, con codebooks ponderados por calibración y reasignación de códigos al estilo GPTQ/GPTVQ mediante realimentación de error); por otro, advierte de que se trata de un diseño publicado antes de que los pesos estén disponibles. La model card indica explícitamente que la conversión está en curso, que el runtime que daría soporte al formato (ds4-dfm-rs) no está escrito todavía y que las cifras marcadas como *planned* o *simulated* no son mediciones reales de inferencia.

El modelo conserva la arquitectura del original: MLA con atención dispersa DSA (top 2.048), bloques MoE con 256 expertos enrutados por capa (8 activos más 1 compartido), un bloque MTP para decodificación especulativa, torre de visión y una ventana de contexto de 1.048.576 tokens. Idiomas declarados: inglés, chino y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (loop transformer), MoE, MLA con atención dispersa DSA, bloque MTP |
| Parámetros totales | 754B (modelo base en BF16); el checkpoint GGUF cuantizado ocupa unos 157 GB en partes |
| Parámetros activos | 8 expertos enrutados de 256 (+1 compartido) por token; el dato exacto de parámetros activos no está disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | VQ (codebooks E4M3 de 8 dimensiones, 13 bits en capas de bucle y 12 bits en el resto), Q4_K con importancias por columna, Q8_0, BF16/F32 sin cuantizar para routers, gates y normas |
| Idiomas soportados | en, zh, ko |
| Licencia | glm-5.4-license (etiquetada como "other"; enlace LICENSE en el repo) |
| Formato de pesos | GGUF (partes separadas; el repo mide 82,5 GB en el momento de la consulta) |

## Arquitectura y entrenamiento
El modelo base es un transformer de 78 capas almacenadas con dimensión oculta 6.144, pero en lugar de ejecutarlas una sola vez, las capas 26-53 se ejecutan dos veces por token con los mismos pesos, de modo que un token atraviesa 106 capas. Las capas 0-2 son densas y las capas 3-77 son MoE con 256 expertos enrutados, 8 por token y 1 compartido. La atención usa MLA (Multi-head Latent Attention) con atención dispersa DSA de top 2.048, con 21 indexadores completos cuyas selecciones reutilizan el resto de capas. Además incluye un bloque MTP (multi-token prediction) para decodificación especulativa, una torre de visión y una ventana de contexto nativa de 1.048.576 tokens.

Sobre el entrenamiento del modelo original no se proporcionan en la información disponible detalles como número de tokens, composición del dataset ni si hubo RLHF o DPO: ese dato no está disponible. Lo que sí describe la model card es la receta de cuantización hVQ, que es el trabajo propio de esta release. Se aplican codebooks ponderados por calibración (matriz imatrix) y después se reasignan los códigos de cada experto enrutado con realimentación de error al estilo GPTQ/GPTVQ a través de la correlación de entrada del experto. Los expertos enrutados (734,4B de pesos) usan VQ de 8 dimensiones por fila, un codebook E4M3 por capa compartido por sus 256 expertos, una ganancia F16 por fila, y asignación hVQ: 13 bits (K = 8.192) en las 28 capas de bucle y 12 bits (K = 4.096) en las otras 47 capas y en el bloque MTP. Las proyecciones de query y salida de atención, expertos compartidos, FFN denso y la cabeza de salida van en Q4_K con importancias por columna; las proyecciones key/value de MLA y las proyecciones query/key de los indexadores DSA van en Q8_0; routers (BF16) y su sesgo (F32), pesos de cabeza de indexadores, loop gates y todas las normas se mantienen en precisión original. El embedding de tokens y la torre de visión se conservan en BF16 como partes propias, leídas desde SSD cuando se necesitan.

## Capacidades
- Generación de texto y razonamiento con ventana de contexto de 1.048.576 tokens, permitiendo conversaciones o documentos muy extensos sin truncado.
- Capacidades multilingües declaradas para inglés, chino y coreano.
- Procesamiento de imágenes mediante torre de visión (los pesos de visión se conservan en BF16).
- Decodificación especulativa mediante bloque MTP, orientada a reducir latencia en generación.
- Atención dispersa DSA (top 2.048) que reduce el coste computacional y de memoria en contexto largo.
- Mixture of Experts con 256 expertos enrutados por capa y 8 activos por token, con plan de offload de expertos desde SSD (no requiere poda de expertos).
- Soporte de tool calling y de agentes: no está especificado en la información disponible.
- Modo "thinking" (etiquetas think): no está especificado en la información disponible.

## Casos de uso
- Análisis de repositorios y documentos extensos: la ventana nativa de 1.048.576 tokens permite procesar código, libros o expedientes completos en una sola pasada sin fragmentación, lo que resulta útil para resúmenes legales, auditorías o revisiones de código a escala de repo.
- Asistentes multilingües para mercados de Asia Oriental: el soporte de en, zh y ko lo hace apto para atención al cliente y documentación técnica en esos tres idiomas con el mismo modelo.
- Investigación en cuantización de modelos: la release documenta una receta completa (hVQ + error feedback + imatrix) y datos simulados de offload de expertos, lo que la convierte en material de estudio para investigadores que experimentan con compresión inferior a 4 bits.
- Despliegue en hardware de borde de gran memoria (DGX Spark 128 GB): el diseño busca un caso reproducible de inferencia de un modelo de 754B en un único nodo, con un 70,2% de expertos residentes y el resto paginados desde SSD (40,4 lecturas por token, 296 MB, unos 48 ms a 6,2 GB/s según simulación).
- Procesamiento visual con contexto largo: combinando la torre de visión y el contexto de 1M tokens se pueden analizar series de capturas o documentos escaneados en un mismo contexto.
- Evaluación de decodificación especulativa: el bloque MTP incluido es un banco de pruebas directo para medir el impacto de MTP en latencia y throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye tablas comparativas de tamaño y simulaciones de routing (no mediciones de calidad), con los siguientes datos de diseño:

| Configuración de expertos | Tamaño | Residentes | Lecturas servidas desde memoria | Lecturas SSD por token | Estrés a 6,2 GB/s (simulado) |
|---|---:|---:|---:|---:|---:|
| 13-bit en todas las capas | 137,7 GiB | 66,8% | 94,1% | 48,7 expertos, 375 MB | 61 ms |
| 13-bit en bucle, 12-bit en el resto (esta release) | 131,1 GiB | 70,2% | 95,1% | 40,4 expertos, 296 MB | 48 ms |
| 12-bit en todas las capas | 127,1 GiB | 72,4% | 95,8% | 35,1 expertos, 249 MB | 40 ms |

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: unos 157 GB de partes GGUF en total; el plan asume un pool residente de 92 GiB, con alrededor del 70% de los expertos en memoria y el resto en SSD.
- Hardware objetivo: una DGX Spark de 128 GB (GB10); la model card menciona también el runtime ds4-dfm-rs para DGX Spark.
- Cabe en GPU de consumo: no en la configuración prevista; el tamaño total de partes (157 GB) y el pool residencial (92 GiB) superan las GPUs de consumo habituales.
- Opciones de despliegue: el formato está pensado para el runtime ds4-dfm-rs (familia nueva, aún no escrita); el soporte en vLLM, llama.cpp, Ollama o TGI no está especificado en la información disponible.
- Latencia y throughput: no hay mediciones reales. Las únicas cifras son simuladas: 40,4 lecturas de experto por token (296 MB) y unos 48 ms de lectura por token a 6,2 GB/s al hilo del offload de expertos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-VQ-GGUF (esta release) | 754B (BF16 original), ~157 GB en GGUF VQ | 1.048.576 | VQ 12-13 bits + Q4_K + Q8_0, GGUF | glm-5.4-license ("other") | Diseño publicado; conversión en curso; runtime pendiente |
| GLM-5.4 (zai-org/GLM-5.4) | 754B | 1.048.576 | BF16 / MXFP8 originales | glm-5.4-license | Disponible en Hugging Face como modelo base |
| GLM-5.4-BF16 (zai-org/GLM-5.4-BF16) | 754B | 1.048.576 | BF16 (1,51 TB) | glm-5.4-license | Disponible en Hugging Face; fuente de esta conversión |

No se dispone de comparativas con alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Conversión incompleta: la model card indica que las partes GGUF, las mediciones contra el original y la tabla de ficheros se añadirán cuando finalice la conversión. Las cifras marcadas como *planned* y *simulated* no son mediciones de un runtime real.
- Sin runtime operativo: la familia ds4-dfm-rs que daría servicio a este formato en DGX Spark no está escrita, por lo que el modelo no puede ejecutarse en la práctica con esta release.
- Cuantización de calidad incierta: los expertos enrutados (97% de los pesos) se almacenan a 1,5-1,6 bits por peso, muy por debajo de los cuantizados GGUF de 4 bits; no hay evaluaciones de calidad publicadas que confirmen la pérdida de precisión frente al original.
- Riesgo de alucinación: no está cuantificado en la información disponible, aunque la compresión extrema de los expertos hace recomendable validar en producción.
- Dependencia de SSD: el plan de despliegue depende de lecturas por token (~296 MB, ~48 ms simulados a 6,2 GB/s). Sesiones cortas o cambios entre sesiones no relacionadas provocarán más fallos de caché hasta que el pool se caliente; las simulaciones cubren sesiones de 2.048 tokens o más.
- Idiomas: solo en, zh y ko están declarados; el comportamiento en castellano no está verificado.
- Licencia: glm-5.4-license con condiciones de uso comercial no detalladas en la información disponible; hay que revisar el fichero LICENSE antes de uso en producción.
- Sesgos: no disponibles en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Baekpica/GLM-5.4-VQ-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Checkpoint BF16 fuente: https://huggingface.co/zai-org/GLM-5.4-BF16 (revisión `a546af7b525aac32187222e5fcff6a67ed960a08`)
- Runtime previsto (ds4-dfm-rs): https://github.com/Baekpica/ds4-dfm-rs
