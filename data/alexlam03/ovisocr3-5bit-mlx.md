# alexLam03/OvisOCR3-5bit-mlx

## Resumen

OvisOCR3-5bit-mlx es una conversión cuantizada en formato MLX del modelo OvisOCR3 de ATH-MaaS, un modelo de visión-lenguaje de 0,8B de parámetros orientado al análisis de documentos. Lo desarrolla el usuario alexLam03 y está pensado para ejecutarse en Apple Silicon (Mac con chip M-series) mediante la librería mlx-vlm. El modelo convierte imágenes de páginas en Markdown estructurado, incluyendo texto, tablas en HTML y fórmulas en LaTeX.

La relevancia de esta versión reside en su eficiencia: pesa 628 MB (frente a 1,71 GB del original en BF16) gracias a cuantizar el modelo de lenguaje a 5 bits y la parte de visión a 8 bits, manteniendo una calidad muy cercana al original. Según las mediciones del autor en un M4 Pro, alcanza 257 tok/s y 5,2 s por página de mediana, con un 99,78 % de texto recuperado en páginas en inglés.

El modelo está construido sobre Qwen3.5-0.8B, admite inglés, ruso y chino, y se distribuye bajo licencia Apache-2.0. Su principal valor es ofrecer OCR de documentos de alta calidad de forma local en hardware de consumo Apple, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer basado en Qwen3.5-0.8B (modalidad image-text-to-text) |
| Parámetros totales | 0,8B (según la model card; el recuento de parámetros del repo no está verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 5 bits (modelo de lenguaje y tabla de embeddings) + 8 bits (capas lineales de visión), afín con group size 64; embeddings de posición, proyección de patch y normalización en BF16 |
| Idiomas soportados | Inglés (en), ruso (ru), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-vlm |

## Arquitectura y entrenamiento

OvisOCR3-5bit-mlx es una conversión cuantizada del modelo OvisOCR3 de ATH-MaaS, que a su vez se basa en Qwen3.5-0.8B. La arquitectura combina un codificador de visión con un modelo de lenguaje transformer; en esta conversión, el modelo de lenguaje y su tabla de embeddings se cuantizan a 5 bits y las capas lineales de la parte de visión a 8 bits mediante cuantización afín con group size 64. Los embeddings de posición, la proyección de patch y las capas de normalización permanecen en BF16 para preservar precisión en las etapas sensibles.

La conversión se realizó a partir de la revisión `5836ee09721235682afe7229595b688e7ba750bb` del modelo base. Se conservan los prompts originales y la plantilla de chat, y se omiten `vocab.json` y `merges.txt` porque `tokenizer.json` ya los contiene. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos detalles corresponden al modelo base OvisOCR3.

## Capacidades

- Conversión de imágenes de páginas a Markdown estructurado.
- Reconocimiento de texto impreso en inglés, ruso y chino.
- Extracción de tablas en formato HTML.
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Análisis de layout de página (disposición de elementos).
- Extracción de pares clave-valor.
- Traducción (según los prompts incluidos).
- Procesamiento de gráficos e imágenes, con prompts específicos.
- Modo pensamiento desactivable mediante la etiqueta think de la plantilla de chat (se recomienda mantenerlo desactivado).

## Casos de uso

- Digitalización de documentos en Mac: convertir páginas escaneadas o PDF en Markdown editable localmente, sin enviar datos a la nube, aprovechando su tamaño reducido (628 MB) y su velocidad en Apple Silicon.
- Extracción de tablas de informes y estados financieros: el modelo genera tablas HTML a partir de imágenes, útil para pipelines de extracción de datos estructurados en documentos de empresa.
- Procesamiento de artículos científicos: reconocimiento de fórmulas LaTeX y texto con layout complejo en papers, con soporte multilingüe para inglés y chino.
- Automatización de extracción de formularios: mediante el prompt de pares clave-valor, extraer campos de documentos administrativos o facturas en un flujo de trabajo local.
- Traducción de páginas de imagen a imagen o a texto: con el prompt de traducción, convertir el contenido de una página en otro idioma.
- OCR de documentos en ruso con calidad controlada: el autor reporta un 0,03 % de caracteres erróneos en páginas limpias y un 0,10 % en páginas tipo escaneo, adecuado para archivos históricos.
- Integración en pipelines de análisis documental en entornos macOS: con mlx-vlm se puede invocar el modelo desde Python para procesar lotes de páginas con temperatura 0 y decodificación greedy.

## Benchmarks y rendimiento

Los datos de rendimiento comparan esta build con la de 6 bits y el original BF16, medidos en Apple M4 Pro de 24 GB con mlx-vlm 0.8.6, MLX 0.33.0, decodificación greedy, prompt `document_markdown` y máximo 4096 tokens nuevos:

| Métrica | Esta build (5-bit) | 6-bit | BF16 original |
|---|---:|---:|---:|
| Pesos | 628 MB | 813 MB | 1,71 GB |
| Velocidad de escritura en M4 Pro | 257 tok/s | 241 tok/s | 132 tok/s |
| Tiempo por página (mediana) | 5,2 s | 5,3 s | 7,1 s |
| Texto encontrado, páginas en inglés | 99,78 % | 99,79 % | 99,79 % |
| Texto encontrado, páginas en chino | 99,12 % | 99,11 % | 99,11 % |
| Caracteres erróneos, ruso limpio | 0,03 % | 0,03 % | 0,03 % |
| Caracteres erróneos, ruso tipo escaneo | 0,10 % | 0,09 % | 0,09 % |

Además, en 58 de 70 páginas las letras y dígitos coincidieron exactamente con el original BF16 (62 en la build de 6 bits), y en tablas 955 de 982 celdas fueron iguales (965 en la de 6 bits). El autor indica que una versión de 4 bits produjo de dos a tres veces más caracteres erróneos en ruso. Estos números provienen de una métrica propia del autor, no de la puntuación oficial de OmniDocBench. Para los benchmarks oficiales del modelo original hay que consultar la model card de OvisOCR3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 628 MB, por lo que la memoria necesaria será del orden de 1 GB o algo superior durante la inferencia.
- Hardware objetivo: Apple Silicon (chips M-series), dado que usa MLX; el autor midió en un M4 Pro de 24 GB.
- GPU compatibles: no aplica para CUDA; el modelo no está preparado para GPUs NVIDIA en este formato MLX.
- Despliegue: librería mlx-vlm (instalable con `pip install -U mlx-vlm`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 257 tok/s de escritura y 5,2 s de mediana por página en M4 Pro de 24 GB.
- Recomendaciones de uso: mantener thinking desactivado, temperatura a 0, usar los prompts de `prompts/` literalmente y reducir páginas grandes a unos 1650 x 2340 píxeles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (páginas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OvisOCR3-5bit-mlx (esta build) | 0,8B (5-bit LM + 8-bit visión) | No disponible | 5,2 s/página, 99,78 % texto EN | Apache-2.0 | Hugging Face, mlx-vlm |
| OvisOCR3-6bit-mlx | 0,8B (6-bit) | No disponible | 5,3 s/página, 99,79 % texto EN | Apache-2.0 | Hugging Face, mlx-vlm |
| OvisOCR3 BF16 (base) | 0,8B | No disponible | 7,1 s/página, 99,79 % texto EN | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El recuento de parámetros del repo no está verificado; el dato de 0,8B procede de la model card.
- La longitud de contexto no está documentada en la información disponible.
- Las métricas de calidad son propias del autor y no corresponden a la puntuación oficial de OmniDocBench; no evalúan tablas ni fórmulas.
- Las imágenes muy grandes ralentizan la inferencia; se recomienda escalar a 1650 x 2340 píxeles.
- Los escaneos reales y fotografías pueden ser más difíciles que las páginas sintéticas usadas en las pruebas de ruso.
- Si la exactitud en celdas de tabla es crítica, el autor recomienda la build de 6 bits (965 vs 955 celdas correctas de 982).
- El modelo está orientado a Apple Silicon vía MLX; no es directamente desplegable en GPUs NVIDIA con este formato.
- Riesgo de alucinación en OCR: no se han publicado estudios al respecto en la información disponible, pero es un riesgo inherente a modelos generativos de visión-lenguaje.
- Soporte multilingüe limitado a inglés, ruso y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexLam03/OvisOCR3-5bit-mlx
- Modelo base OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3
- Build de 6 bits: https://huggingface.co/alexLam03/OvisOCR3-6bit-mlx
- Dataset OmniDocBench: https://huggingface.co/datasets/opendatalab/OmniDocBench
