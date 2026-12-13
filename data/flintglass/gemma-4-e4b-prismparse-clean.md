# flintglass/Gemma-4-E4B-PrismParse-Clean

## Resumen

Gemma-4-E4B-PrismParse-Clean es un modelo de visión-lenguaje (VLM) especializado en OCR y parseo de documentos, desarrollado por Flintglass Labs mediante fine-tuning de `google/gemma-4-e4b-it`. Su propósito es convertir imágenes de documentos —tablas financieras, facturas, gráficos, documentos estructurados y ecuaciones LaTeX— en Markdown limpio y fiel, con especial énfasis en la preservación de la estructura tabular y la notación matemática.

El modelo parte de una arquitectura Gemma 4 con aproximadamente 7.940 millones de parámetros totales y se distribuye bajo licencia Apache-2.0, tanto en pesos safetensors como en cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0 con proyector multimodal F16). Su relevancia radica en la cadena de procedencia completamente permisiva: el autor declara entrenamiento exclusivo sobre un corpus propio de 6.000 imágenes renderizadas programáticamente, sin datos de terceros como CROHME, DocVQA, CORD o IDL.

El principal atractivo para equipos de producción es la mejora reportada frente a su modelo base en tareas de parseo estructurado: casi 100% de similitud de caracteres en categorías como facturas y tablas financieras, y un salto notable en conversión de gráficos a tabla. Todo ello con un tamaño que permite despliegue en hardware modesto y con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Gemma 4; visión + lenguaje |
| Parametros totales | 7.941.100.874 (~7,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q8_0 (con mmproj-F16); pesos BF16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del VLM `google/gemma-4-e4b-it`, que combina un codificador visual con un decodificador de lenguaje de la familia Gemma 4. El autor no detalla la arquitectura interna más allá de la designación "E4B" del modelo base, por lo que aspectos como el mecanismo de atención, el número de capas o la dimensión del proyector multimodal no están disponibles en la información proporcionada.

El entrenamiento se realizó exclusivamente sobre `flintglass/PrismParse-Clean-Corpus`, compuesto por 6.000 imágenes renderizadas programáticamente: 4.500 documentos multicategoría y 1.500 ecuaciones LaTeX generadas a partir de 10 familias de fórmulas. El corpus se divide en train, validation (750 imágenes) y test (500 imágenes), más un conjunto `latex_math/test` de 250 imágenes con 4 familias de fórmulas no vistas. El checkpoint seleccionado corresponde a la época 1, elegido estrictamente por pérdida de validación (0,006). No se menciona el uso de RLHF o DPO, ni el número de tokens de entrenamiento. La evaluación se realizó con decodificación greedy idéntica (temperatura 0,0, modo thinking desactivado) entre base y modelo afinado.

## Capacidades

- OCR de documentos completos a Markdown, preservando encabezados, listas y estructura.
- Conversión de tablas financieras y facturas/recibos a formato tabular Markdown.
- Transformación de gráficos (chart-to-table) en tablas de datos.
- Reconocimiento de ecuaciones LaTeX y notación matemática compleja.
- Parseo de documentos estructurados genéricos.
- Procesamiento de entrada imagen + texto (pipeline image-text-to-text).
- Generación conversacional multi-turno (etiqueta `conversational`).
- Capacidad multimodal heredada del modelo base Gemma 4 E4B.
- Soporte de modo thinking del modelo base (evaluado con thinking desactivado).
- Soporte de tool calling: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos: el modelo convierte imágenes de facturas en tablas Markdown con campos estructurados, con un 99,99% de similitud de caracteres reportada en la categoría `invoice_receipt`, lo que lo hace apto para pipelines de contabilidad automatizada.
- Extracción de tablas financieras: balances, estados de resultados y hojas de cálculo fotografiadas pueden transcribirse a Markdown tabular con alta fidelidad (99,85% CharSim), facilitando su ingesta en bases de datos o hojas de cálculo.
- Conversión de gráficos a datos: a partir de una imagen de gráfico de barras o líneas, el modelo genera la tabla subyacente de valores (99,97% CharSim en `chart_to_table`), útil para reportería y análisis retroactivo de informes en PDF o capturas.
- Procesamiento de documentación técnica con fórmulas: artículos científicos o apuntes con ecuaciones pueden convertirse a Markdown con LaTeX embebido, gracias a su entrenamiento específico en 10 familias de fórmulas y su rendimiento del 97,29% CharSim en matemáticas no vistas.
- Ingesta de documentos para RAG: al normalizar documentos escaneados a Markdown limpio, el modelo alimenta pipelines de recuperación aumentada con texto estructurado y tablas preservadas, reduciendo la pérdida de información frente a OCR plano.
- Automatización de back-office: digitalización masiva de formularios y documentos estructurados en entornos con requisitos de licencia permisiva, ya que todo el modelo y sus datos de entrenamiento son Apache-2.0.
- Preprocesado para modelos de lenguaje: uso como etapa previa que convierte imágenes documentales en Markdown que luego consume un LLM de mayor tamaño, aprovechando su reducido coste computacional.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificación greedy idéntica sobre `test_multi` (n=500) y `latex_math/test` (n=250):

| Modelo | Multi-Doc CharSim | Multi-Doc TokF1 | Math CharSim (n=250) | Math TokF1 (n=250) |
|---|---:|---:|---:|---:|
| google/gemma-4-e4b-it (base) | 77,33% | 88,41% | 83,22% | 68,72% |
| Gemma-4-E4B-PrismParse-Clean | 99,89% | 99,80% | 97,29% | 94,49% |
| Delta vs base | +22,56 pts | +11,39 pts | +14,07 pts | +25,77 pts |

Desglose por categoría en `test_multi` (n=500):

| Categoría | n | Base CharSim / TokF1 | Modelo CharSim / TokF1 | Delta |
|---|---:|---:|---:|---:|
| chart_to_table | 123 | 45,90% / 77,50% | 99,97% / 99,85% | +54,07 / +22,35 pts |
| financial_table | 123 | 81,93% / 88,66% | 99,85% / 99,96% | +17,92 / +11,30 pts |
| invoice_receipt | 122 | 86,94% / 93,64% | 99,99% / 99,99% | +13,05 / +6,35 pts |
| latex_math | 9 | 87,69% / 76,46% | 96,79% / 92,62% | +9,10 / +16,16 pts |
| structured_doc | 123 | 93,89% / 94,76% | 99,97% / 99,91% | +6,08 / +5,15 pts |

Referencias de VLMs no afinados sobre `test_multi` (n=500), según el autor:

| Modelo | CharSim | TokF1 |
|---|---:|---:|
| Gemma-4-31B-IT (ref. OpenRouter) | 88,26% | 95,50% |
| Qwen3.8-27B (ref. OpenRouter) | 87,30% | 95,46% |
| Gemma-4-26B-A4B-IT (ref. OpenRouter) | 83,21% | 92,99% |
| Qwen3-VL-8B-Instruct (ref. OpenRouter) | 81,76% | 91,83% |

Advertencia del autor: los conjuntos de test se generaron con el mismo pipeline de renderizado programático (matplotlib/PIL) que el entrenamiento, por lo que las métricas miden generalización a contenido no visto dentro de ese pipeline, no a fotografías escaneadas o escritura manual.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y del codificador visual; se recomienda 24 GB o más para inferencia cómoda.
- Cuantización Q8_0: en torno a 8-9 GB de VRAM; Q5_K_M alrededor de 6 GB; Q4_K_M alrededor de 5 GB (estimaciones a partir de los 7,94 mil millones de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción en BF16; RTX 4090 (24 GB) para BF16 ajustado; RTX 3090/4080 (16-24 GB) con cuantización Q8_0.
- Consumer GPU: sí cabe en GPUs de 8-16 GB con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados (con `mmproj-F16` para la parte visual); vLLM o TGI para servir los pesos safetensors en BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismParse-Clean | ~7,94 B | no disponible | OCR documental y LaTeX | Apache-2.0 | HF (safetensors + GGUF) |
| google/gemma-4-e4b-it (base) | ~7,94 B | no disponible | VLM generalista | Apache-2.0 (según model card) | HF |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | VLM generalista | no disponible | HF / OpenRouter |
| Gemma-4-26B-A4B-IT | 26 B (MoE, A4B) | no disponible | VLM generalista | no disponible | HF / OpenRouter |

Frente a los VLM generalistas de la tabla, el modelo de Flintglass sacrifica amplitud de tareas a cambio de una especialización muy marcada en parseo documental, con métricas de fidelidad de transcripción superiores en su dominio según los datos del autor. La comparación directa con herramientas OCR dedicadas (por ejemplo, pipelines basados en Tesseract o modelos OCR especializados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza calidad en documentos en castellano u otros idiomas.
- El corpus de evaluación procede del mismo pipeline de renderizado sintético que el entrenamiento; el rendimiento en fotografías reales, escaneos con ruido o escritura manual no está validado.
- Solo 6.000 imágenes de entrenamiento, lo que puede limitar la robustez ante dominios visuales no representados (sellos, firmas, tablas manuscritas, documentos degradados).
- Riesgo de alucinación en tablas y fórmulas: el modelo puede generar celdas o símbolos plausibles pero incorrectos cuando la imagen es ambigua o de baja calidad.
- Sesgos: no se documentan análisis de sesgo; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 y de sus pesos originales.
- El modo thinking se desactivó en las evaluaciones; el comportamiento con thinking activado no está documentado.
- No hay información sobre longitud de contexto, soporte de tool calling ni latencia, lo que dificulta planificar su integración en producción sin pruebas propias.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación independiente de terceros sobre los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse-Clean-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismParse-Clean-Corpus
