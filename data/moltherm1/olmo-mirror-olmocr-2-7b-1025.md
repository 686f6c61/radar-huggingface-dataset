# moltherm1/olmo-mirror-olmocr-2-7b-1025

## Resumen

olmOCR-2-7B-1025 es un modelo de visión-lenguaje especializado en la extracción de texto estructurado a partir de documentos PDF renderizados como imagen. Lo desarrolla el Allen Institute for AI (AI2) y se construye mediante ajuste fino supervisado (SFT) sobre Qwen2.5-VL-7B-Instruct, seguido de un entrenamiento con refuerzo GRPO orientado a mejorar la transcripción de ecuaciones matemáticas, tablas y casos OCR complejos. El repositorio analizado (moltherm1/olmo-mirror-olmocr-2-7b-1025) es un espejo comunitario de la versión completa en BF16 del modelo original publicado por AI2.

El modelo resuelve un problema muy concreto: convertir páginas de PDF en Markdown limpio y estructurado, incluyendo detección de rotación, clasificación de tablas y diagramas, e identificación de idioma primario. No es un modelo de propósito general, sino una herramienta de canalización OCR de alta fidelidad pensada para procesar colecciones documentales a gran escala.

Su relevancia actual radica en que el pipeline oficial (olmOCR toolkit v0.4.0) obtiene una puntuación global de 82,3 ± 1,1 en olmOCR-bench, con resultados especialmente sólidos en cabeceras y pies de página (95,7) y documentos base (99,7). La arquitectura subyacente es un transformer multimodal Qwen2.5-VL con 8.292.166.656 parámetros totales y licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL), vision-lenguaje |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (esta version); FP8 (version oficial recomendada) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 16,6 GB |
| Entrada esperada | Imagen de documento con dimension mayor de 1288 px |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal con torre de visión y modelo de lenguaje acoplados, capaz de procesar imágenes y texto conjuntamente. Sobre esa base, AI2 aplicó un ajuste fino supervisado con el dataset olmOCR-mix-1025, compuesto por pares de imágenes de páginas de documento y sus transcripciones estructuradas en Markdown con metadatos YAML (idioma primario, validez de rotación, corrección de rotación, indicadores de tabla y diagrama).

Posteriormente se aplicó entrenamiento con refuerzo GRPO (Group Relative Policy Optimization) usando el dataset olmOCR-synthmix-1025, con el objetivo específico de mejorar el rendimiento en ecuaciones matemáticas, tablas y casos OCR difíciles. El prompt de inferencia incorpora metadatos del documento y sigue una plantilla YAML específica (build_no_anchoring_v4_yaml_prompt) que el modelo espera recibir para producir salidas correctamente estructuradas. La versión FP8 oficial se recomienda para uso práctico, reservando la BF16 para ajuste fino posterior.

## Capacidades

- Extracción de texto OCR desde imágenes de páginas de documento, con salida en Markdown estructurado.
- Detección y corrección de rotación de página (campos is_rotation_valid y rotation_correction).
- Identificación del idioma primario del documento.
- Clasificación de contenido: detección de tablas (is_table) y diagramas (is_diagram).
- Transcripción de ecuaciones matemáticas y tablas complejas, reforzada mediante GRPO.
- Manejo de documentos con múltiples columnas, texto pequeño y escaneos antiguos.
- Procesamiento de cabeceras y pies de página con alta fidelidad.
- Integración con el olmOCR toolkit para renderizado, rotación y reintentos automáticos.
- Capacidad multimodal imagen-texto heredada de Qwen2.5-VL-7B-Instruct.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización masiva de bibliotecas académicas: el pipeline olmOCR con vLLM puede procesar millones de documentos, convirtiendo PDFs científicos en Markdown indexable para motores de búsqueda y RAG.
- Extracción de tablas financieras y científicas: el ajuste GRPO sobre tablas permite recuperar estructuras tabulares de informes y papers con fidelidad superior a OCR genérico.
- Procesamiento de escaneos históricos: la detección de rotación y la puntuación de 48,3 en Old Scans lo hacen apto para archivos patrimoniales con calidad de imagen degradada.
- Conversión de documentación técnica a Markdown para bases de conocimiento internas: la salida estructurada con metadatos YAML facilita el post-procesado y la ingesta en pipelines de datos.
- Extracción de ecuaciones en publicaciones matemáticas y físicas: el entrenamiento RL específico mejora la transcripción de fórmulas (82,1 en Old Scans Math).
- Automatización de ingesta documental en despachos jurídicos o administrativos: la clasificación de tablas, diagramas e idioma permite enrutar documentos automáticamente.
- Construcción de datasets de entrenamiento a partir de corpus PDF: la salida Markdown limpia sirve como material de preentrenamiento o ajuste fino posterior.

## Benchmarks y rendimiento

Resultados en olmOCR-bench con el pipeline olmOCR v0.4.0 (incluye renderizado, rotación y reintentos automáticos):

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|---|---|---|---|---|---|---|---|---|
| olmOCR-2-7B-1025 (BF16) | 82,9 | 82,1 | 84,3 | 48,3 | 95,7 | 84,3 | 81,4 | 99,7 | 82,3 ± 1,1 |
| olmOCR-2-7B-1025-FP8 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,7 | 82,4 ± 1,1 |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda GPU con 24 GB o más.
- VRAM estimada en FP8: aproximadamente 8-9 GB para pesos, apto para GPUs de 16 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue a escala; RTX 4090 (24 GB) suficiente para BF16 en inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 4090 (BF16) y en GPUs de 16 GB con la versión FP8.
- Opciones de despliegue: vLLM (recomendado por el toolkit oficial para millones de documentos), transformers con Qwen2_5_VLForConditionalGeneration, text-generation-inference (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| olmOCR-2-7B-1025 | 8,29 B | no disponible | OCR de documentos a Markdown | Apache 2.0 | Hugging Face (AI2 y espejos) |
| Qwen2.5-VL-7B-Instruct | ~8 B | no disponible | Visión-lenguaje general | Apache 2.0 | Hugging Face |
| olmOCR-2-7B-1025-FP8 | 8,29 B | no disponible | OCR de documentos a Markdown (cuantizado) | Apache 2.0 | Hugging Face (AI2) |

La comparación con otros sistemas OCR especializados (por ejemplo, pipelines basados en Tesseract o modelos OCR comerciales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; el rendimiento en otros idiomas no está garantizado.
- Espera una imagen de entrada con la dimensión mayor renderizada a 1288 px; desviarse de ese formato degrada la salida.
- Requiere el prompt específico con metadatos YAML generado por el olmOCR toolkit; el prompting manual sin esa plantilla produce resultados subóptimos.
- El rendimiento en escaneos antiguos es notablemente inferior (48,3 en Old Scans) frente a documentos digitales nativos.
- Riesgo de alucinación en tablas y ecuaciones complejas, aunque mitigado por el entrenamiento GRPO.
- La versión BF16 es menos eficiente que la FP8 para producción; se recomienda FP8 salvo para ajuste fino.
- Es un modelo especializado en OCR: no debe emplearse como asistente conversacional general ni para tareas de razonamiento ajenas a la transcripción documental.
- El repositorio analizado es un espejo comunitario (moltherm1) con 94 descargas y 0 likes; para producción conviene usar el repositorio oficial de allenai.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento en su jurisdicción y contexto.

## Enlaces

- Repositorio analizado: https://huggingface.co/moltherm1/olmo-mirror-olmocr-2-7b-1025
- Modelo oficial FP8: https://huggingface.co/allenai/olmOCR-2-7B-1025-FP8
- Paper: https://olmocr.allenai.org/papers/olmocr.pdf
- Dataset SFT: https://huggingface.co/datasets/allenai/olmOCR-mix-1025
- Dataset RL: https://huggingface.co/datasets/allenai/olmOCR-synthmix-1025
- Benchmark: https://huggingface.co/datasets/allenai/olmOCR-bench
- Código: https://github.com/allenai/olmocr
- Demo: https://olmocr.allenai.org/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
