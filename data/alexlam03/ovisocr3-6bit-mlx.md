# alexLam03/OvisOCR3-6bit-mlx

## Resumen

OvisOCR3-6bit-mlx es una conversión cuantizada a 6 bits en formato MLX del modelo OvisOCR3, un modelo de visión-lenguaje de 0,8B parámetros desarrollado por ATH-MaaS y construido sobre Qwen3.5-0.8B. Su propósito es convertir imágenes de páginas de documentos en Markdown estructurado, incluyendo texto, tablas en HTML y fórmulas en LaTeX. La conversión ha sido realizada por el usuario alexLam03 y está orientada a ejecución local en Apple Silicon mediante la librería mlx-vlm.

La relevancia de esta versión radica en su eficiencia: reduce el tamaño en disco de 1,71 GB (BF16 original) a 813 MB, con un rendimiento equivalente en calidad de extracción de texto según las mediciones del autor (96,2% de texto encontrado en páginas en inglés, 94,1% en chino, 0,05% de caracteres erróneos en ruso limpio). En un Apple M4 Pro con 24 GB, procesa una página típica en 6,3 segundos a 234 tok/s, frente a los 9,0 segundos del original.

El modelo soporta inglés, ruso y chino, se distribuye bajo licencia Apache-2.0 y está pensado para tareas de parsing de documentos, extracción de tablas y fórmulas, y conversión de imágenes a Markdown en entornos locales de Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en Qwen3.5-0.8B (parte de lenguaje cuantizada a 6 bits, parte de visión en BF16) |
| Parámetros totales | 0,8B (según la model card del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits afín con group size 64 (media de 7,63 bits por peso incluyendo la parte de visión en BF16) |
| Idiomas soportados | Inglés, ruso, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX) |

## Arquitectura y entrenamiento

OvisOCR3 es un modelo de visión-lenguaje de 0,8B parámetros construido sobre Qwen3.5-0.8B por ATH-MaaS. La arquitectura combina un codificador de visión con un modelo de lenguaje transformer; en esta conversión MLX, la parte de lenguaje se cuantiza a 6 bits (afín, group size 64) mientras que la parte de visión permanece en BF16. El resultado es una media de 7,63 bits por peso. La conversión se realizó con mlx-vlm 0.8.5 a partir de la revisión `5836ee09721235682afe7229595b688e7ba750bb` del modelo base.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo fue entrenado con prompts específicos (document_markdown, texto plano, layout de página, fórmulas, gráficos, extracción clave-valor, traducción, etc.) y que estos prompts deben usarse literalmente para obtener buenos resultados. Se recomienda mantener el modo de razonamiento desactivado (etiquetas think desactivadas) y temperatura 0 durante la inferencia.

## Capacidades

- Conversión de imágenes de páginas de documentos a Markdown estructurado.
- Extracción de texto plano, encabezados y párrafos.
- Reconocimiento y conversión de tablas a HTML.
- Reconocimiento y conversión de fórmulas matemáticas a LaTeX.
- Análisis de layout de página (detección de estructura y regiones).
- Extracción de pares clave-valor.
- Interpretación de gráficos.
- Traducción de contenido extraído.
- Soporte multilingüe en inglés, ruso y chino.
- Modo conversacional (pipeline image-text-to-text).
- Ejecución como servidor local mediante `mlx_vlm.server`.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos y bibliotecas: convertir páginas escaneadas de libros, revistas y documentos históricos a Markdown estructurado para su indexación y búsqueda, aprovechando el soporte de inglés, ruso y chino y la capacidad de preservar tablas y fórmulas.
- Procesamiento de artículos científicos: extraer texto, ecuaciones en LaTeX y tablas HTML de papers para alimentar bases de conocimiento o pipelines de revisión bibliográfica, gracias al prompt específico de fórmulas y al reconocimiento de tablas.
- Automatización de flujos documentales en macOS: integrar el modelo en aplicaciones locales de Apple Silicon mediante mlx-vlm para convertir facturas, informes y formularios a Markdown sin depender de servicios en la nube, con un consumo de 813 MB en disco.
- Extracción de datos estructurados: usar los prompts de extracción clave-valor para obtener campos concretos de documentos (formularios, contratos, recibos) y volcarlos a bases de datos o sistemas ERP.
- Traducción de documentos: emplear el prompt de traducción para convertir páginas en inglés, ruso o chino a otro idioma manteniendo la estructura Markdown, útil en entornos multilingües.
- Servidor OCR local: desplegar `mlx_vlm.server` en un Mac para ofrecer un endpoint HTTP de conversión de imágenes a Markdown a otras aplicaciones de la red local, con latencias de ~6 segundos por página típica en M4 Pro.
- Análisis de layout y gráficos: usar los prompts de layout y charts para extraer la estructura de diapositivas, informes o gráficos y generar representaciones textuales procesables.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones del autor de la conversión (no son benchmarks oficiales de OmniDocBench):

| Métrica | 6-bit MLX | BF16 original |
|---|---:|---:|
| Tamaño en disco | 813 MB | 1,71 GB |
| Velocidad de escritura en M4 Pro | 234 tok/s | 131 tok/s |
| Tiempo por página típica | 6,3 s | 9,0 s |
| Texto encontrado, páginas en inglés | 96,2% | 96,2% |
| Texto encontrado, páginas en chino | 94,1% | 94,0% |
| Caracteres erróneos, ruso limpio | 0,05% | 0,05% |
| Caracteres erróneos, ruso tipo escaneo | 0,10% | 0,10% |

Condiciones de medición: mlx-vlm 0.8.6, MLX 0.33.0, Apple M4 Pro con 24 GB, decodificación greedy, prompt `document_markdown`, máximo 4096 tokens nuevos. En 38 de 70 páginas ambos builds produjeron exactamente el mismo Markdown; en el resto, las salidas fueron ~98% idénticas de media. La métrica "texto encontrado" es una medida propia del autor, no la puntuación oficial de OmniDocBench, y no evalúa tablas ni fórmulas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el modelo ocupa 813 MB en disco; una página de ~1650 x 2340 px requiere ~6 segundos en M4 Pro con 24 GB; una página de revista de 5000 x 6571 px consumió 4 GB de memoria y 42 segundos.
- GPU recomendadas: Apple Silicon (M4 Pro con 24 GB es el entorno de referencia); no se mencionan GPU NVIDIA en la información disponible.
- Compatibilidad con GPU de consumo: diseñado específicamente para Apple Silicon mediante MLX; no se indica soporte para RTX 4090 u otras GPU NVIDIA.
- Opciones de despliegue: mlx-vlm (librería Python) y `mlx_vlm.server` para servidor local.
- Latencia y throughput: 234 tok/s y ~6,3 s por página típica en M4 Pro con 24 GB (mediciones del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OvisOCR3-6bit-mlx (este) | 0,8B | No disponible | Apache-2.0 | Safetensors (MLX) | 813 MB, 6 bits, Apple Silicon |
| OvisOCR3 (BF16 original) | 0,8B | No disponible | Apache-2.0 | Safetensors | 1,71 GB, referencia de calidad |
| Alternativas OCR VLM | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se han proporcionado datos de benchmarks comparativos con otros modelos OCR de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Riesgo de alucinación en documentos de baja calidad: la propia model card advierte que los escaneos y fotos reales pueden ser más difíciles que las páginas renderizadas de prueba.
- Limitación de idiomas: solo se declara soporte para inglés, ruso y chino; no se garantiza calidad en otros idiomas.
- Dependencia de prompts específicos: el modelo fue entrenado con prompts concretos y debe usarse con los prompts de `prompts/` palabra por palabra; desviarse de ellos puede degradar los resultados.
- Configuración de inferencia: se recomienda mantener el razonamiento desactivado (etiquetas think desactivadas) y temperatura 0; no seguir esta configuración puede afectar la calidad.
- Imágenes muy grandes: el procesamiento de páginas de alta resolución (p. ej. 5000 x 6571 px) es lento (42 s) y consume hasta 4 GB de memoria.
- Licencia: Apache-2.0 permite uso comercial, pero ATH-MaaS es el creador del modelo base, los prompts y el tokenizador; conviene revisar las condiciones del modelo base.
- Exclusividad de plataforma: la conversión MLX está orientada a Apple Silicon; no es directamente portable a CUDA sin reconversión.
- Métricas del autor: las cifras de calidad son mediciones propias del autor de la conversión, no puntuaciones oficiales de OmniDocBench, y no evalúan tablas ni fórmulas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexLam03/OvisOCR3-6bit-mlx
- Modelo base OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
