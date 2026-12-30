# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF es una derivación comunitaria no oficial de Qwen/Qwen3.8-27B publicada por GCSA-AiLab, distribuida en formato GGUF y pensada para su uso con llama.cpp. El modelo base es un transformer denso multimodal de 27B parámetros y 64 capas que acepta texto, imágenes y vídeo, y que añade soporte para multi-token prediction (MTP) y decodificación especulativa. El prefijo "Abliterated" alude a una modificación experimental del comportamiento de rechazo del modelo original.

La ficha cubre dos aspectos distintos: el modelo subyacente (Qwen3.8-27B, con arquitectura híbrida Gated DeltaNet + atención con compuerta, ventana nativa de 262.144 tokens ampliable a 1.000.000 con YaRN) y el empaquetado que ofrece este repositorio, que es un archivo de colección con cuatro cuantizaciones (Q4_K_S, Q4_K_M, Q6_K, Q8_0) más un archivo MTP opcional en BF16 y ficheros `mmproj` para entrada de imagen.

Es relevante ahora porque permite ejecutar localmente un modelo multimodal de 27B con contexto de hasta 1M tokens en hardware de consumo a partir de ~15 GiB de disco para Q4_K_M, y porque el uso de MTP puede acelerar la generación por decodificación especulativa. El repositorio acumula 3.358 descargas y 1 like, con un tamaño total de 91 GB, por lo que la propia model card recomienda descargar una única variante en lugar del archivo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas, agrupadas en bloques de 3 capas Gated DeltaNet y 1 capa de atención con compuerta; soporte de multi-token prediction (MTP) |
| Parámetros totales | 26.895.998.464 (~27B), según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantización | GGUF: Q4_K_S (14,985 GiB), Q4_K_M (15,897 GiB), Q6_K (21,142 GiB), Q8_0 (27,218 GiB); MTP opcional en BF16 |
| Idiomas soportados | Multilingüe (lista de idiomas no detallada en la información disponible) |
| Licencia | Apache-2.0 (heredada del modelo base Qwen/Qwen3.8-27B) |
| Formato de pesos | GGUF para el modelo principal; BF16 para el archivo MTP opcional; `mmproj` para el proyector de visión |
| Entrada / salida | Texto, imagen y vídeo → texto, código y peticiones de llamada a herramientas |
| Pipeline (Hub) | image-text-to-text |
| Tamaño del repositorio | 91,0 GB (archivo de colección con todas las variantes) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros y 64 capas que sustituye parte de la atención clásica por capas Gated DeltaNet: cada grupo de cuatro capas contiene tres Gated DeltaNet seguidas de una capa de atención con compuerta. Esta combinación híbrida reduce el coste del contexto largo frente a una atención densa completa y explica la ventana nativa de 262.144 tokens, extensible a 1.000.000 mediante YaRN. El modelo incluye además una cabeza de multi-token prediction (MTP), exportada aquí como archivo BF16 separado y opcional, que permite decodificación especulativa para aumentar el rendimiento de generación.

La model card recoge las especificaciones del modelo original (Qwen/Qwen3.8-27B) y no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí menciona que la profundidad de razonamiento es ajustable por petición y que el modelo puede planificar tareas de varios pasos revisando sus pasos siguientes según los resultados de herramientas. La variante "Abliterated" aplica, según el autor, cambios experimentales sobre el comportamiento de rechazo del modelo original, lo que altera sus salvaguardas. No se aportan detalles sobre el procedimiento de abliteración, el dataset utilizado ni el impacto medido en capacidades.

## Capacidades

- Generación de texto y razonamiento con profundidad de razonamiento ajustable por petición.
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text), incluyendo lectura de diagramas técnicos y documentos.
- Generación de código y soporte para peticiones de llamada a herramientas (tool calling), tal como indica la descripción de entrada/salida del modelo base.
- Planificación multi-paso y revisión de pasos siguientes a partir de resultados de herramientas, orientada a flujos de agentes.
- Capacidades multilingües (conjunto exacto de idiomas no disponible).
- Modo de conversación (etiqueta `conversational` en el Hub).
- Soporte de MTP opcional para decodificación especulativa en llama.cpp, mediante archivo BF16 independiente.
- Compatibilidad con entrada de imagen mediante ficheros `mmproj` del mismo repositorio GGUF, siempre que el runtime soporte este modelo.

## Casos de uso

- Análisis de documentación técnica con imágenes: extracción de información de diagramas, esquemas y capturas mediante el proyector de visión, aprovechando la ventana nativa de 262.144 tokens para procesar documentos completos en una sola pasada.
- Asistente local de programación: el soporte de tool calling y la salida de código permiten integrarlo en editores o scripts de CI/CD para generar parches y llamar a herramientas del entorno, ejecutándolo en cuantizaciones Q4_K_M en GPUs de consumo.
- Revisión de vídeo y capturas en flujos de soporte: el modelo acepta vídeo y texto combinados, útil para clasificar incidencias a partir de grabaciones cortas o explicar contenidos visuales, siempre con revisión humana dada la reducción de filtros de seguridad.
- Agentes de varios pasos con herramientas: la capacidad de planificar y revisar pasos siguientes según resultados permite orquestar tareas como consultas a APIs internas seguidas de resúmenes o generación de informes.
- Despliegue experimental en entornos aislados con llama.cpp: las variantes GGUF (desde 14,985 GiB en Q4_K_S) permiten probar un 27B multimodal en estaciones de trabajo sin GPU de datacenter, usando el archivo MTP BF16 para acelerar la decodificación.
- Investigación sobre comportamiento de rechazo: al ser una derivación abliterada, puede utilizarse como objeto de estudio en entornos controlados para medir cómo cambian las respuestas ante peticiones sensibles frente al modelo original.
- Procesamiento multilingüe de contenido mixto texto-imagen: análisis de catálogos, informes o capturas con texto en varios idiomas, con la salvedad de que la lista concreta de idiomas no está publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin contar KV cache): aproximadamente 15 GiB en Q4_K_S, 16 GiB en Q4_K_M, ~21 GiB en Q6_K y ~27 GiB en Q8_0, según los tamaños de archivo publicados. Hay que añadir el KV cache del contexto (fuertemente dependiente de la longitud) y, si se usa visión, el proyector `mmproj`.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, las cuantizaciones Q4 caben en GPUs de consumo de 24 GB (RTX 3090/4090) o en placas de 32 GB o más, mientras que Q8_0 requiere alrededor de 28-32 GB y resulta más cómoda en A100/H100 o GPUs de 40-80 GB.
- Cabe en GPU de consumo: sí para Q4_K_S y Q4_K_M en tarjetas de 24 GB con contexto moderado; para contextos largos habrá que reducir la ventana efectiva o usar cuantizaciones más agresivas no publicadas aquí.
- Opciones de despliegue: llama.cpp (formato GGUF nativo, con la etiqueta `llama.cpp` en el Hub); no se documentan otras opciones como vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El archivo MTP BF16 opcional está destinado a decodificación especulativa, lo que sugiere ganancias de rendimiento, pero no se publican cifras.
- Almacenamiento: el repositorio de archivo ocupa 91,0 GB; la model card recomienda descargar un único repositorio de cuantización en lugar de la colección completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF (esta ficha) | ~27B denso | 262.144 (hasta 1M con YaRN) | Texto, imagen, vídeo → texto | Apache-2.0 | Público en Hugging Face (3.358 descargas) |
| Qwen/Qwen3.8-27B (base) | ~27B denso | 262.144 (hasta 1M con YaRN) | Texto, imagen, vídeo → texto | Apache-2.0 | Público en Hugging Face, lanzado por el desarrollador original |
| Otras cuantizaciones GGUF de la misma colección (Q4_K_S, Q6_K, Q8_0, MTP BF16) | ~27B denso | Igual | Igual | Apache-2.0 | Repositorios individuales enlazados desde el archivo |

La información disponible no incluye modelos de terceros comparables con datos verificables, por lo que la comparativa se limita a las variantes de la propia familia.

## Limitaciones y advertencias

- La model card advierte de que el filtrado de seguridad se ha reducido significativamente: el modelo puede generar contenido sensible, controvertido o inapropiado.
- No es adecuado para entornos públicos, usuarios menores de edad ni aplicaciones con requisitos altos de seguridad, según las advertencias del autor.
- El autor recomienda uso en investigación, pruebas o entornos controlados y evitar el despliegue directo en producción o en aplicaciones comerciales de cara al público.
- Se recomienda monitorización en tiempo real y revisión manual de las salidas.
- La licencia Apache-2.0 es permisiva, pero el autor remite a los términos legales del modelo base y a la normativa aplicable.
- La lista concreta de idiomas soportados no está publicada; solo figura la etiqueta genérica "multilingual".
- No hay datos sobre sesgos, tasas de alucinación ni impacto de la abliteración en capacidades como código o matemáticas.
- Las cuantizaciones de 4 bits introducen pérdida de precisión respecto al modelo original en BF16, no cuantificado en la información disponible.
- Para entrada de imagen es obligatorio mantener el fichero `mmproj` correspondiente al mismo repositorio GGUF y disponer de un runtime compatible.
- El repositorio completo ocupa 91 GB; descargarlo entero sin seleccionar una variante es un error práctico señalado por el propio autor.

## Enlaces

- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF
- Cuantización Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_M
- Cuantización Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Cuantización Q6_K: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q6_K
- Cuantización Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q8_0
- MTP opcional en BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Directorios del archivo: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/tree/main/Q4_K_M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Guía de uso (inglés): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/en.md
- Guía de uso (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/zh-CN.md
- Guía de uso (chino tradicional): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/zh-TW.md
- Guía de uso (japonés): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/ja.md
- Guía de uso (coreano): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/ko.md
- Guía de uso (francés): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/fr.md
- Guía de uso (portugués): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/pt.md
- Detalles técnicos (inglés): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-en.md
- Detalles técnicos (chino simplificado): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/main/docs/technical-zh-CN.md
