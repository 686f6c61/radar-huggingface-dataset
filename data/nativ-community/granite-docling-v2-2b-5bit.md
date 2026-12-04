# nativ-community/granite-docling-v2-2b-5bit

## Resumen

Granite Docling V2 2B · 5-bit es una cuantización en formato MLX del modelo multimodal IBM Granite Docling V2 2B, publicada por el usuario nativ-community para ejecutar conversión de documentos en Apple Silicon. El modelo original, desarrollado por IBM, está especializado en transformar imágenes de páginas (PDF renderizado, escaneos) en DocLang, un formato estructurado que preserva texto, disposición, tablas y fórmulas matemáticas. No es un modelo conversacional general: su propósito es el de un motor de OCR y análisis de layout orientado a pipelines de digitalización documental.

La relevancia de esta variante concreta radica en su empaquetado: reduce los pesos a aproximadamente 2,13 GB mediante cuantización afín de 5 bits con tamaño de grupo 64, manteniendo la pila de visión en BF16 y una ventana de contexto de 131.072 tokens. Esto permite desplegar un modelo de 2.201.851.376 parámetros en equipos Mac con memoria unificada modesta, algo inviable con los pesos originales en BF16.

El modelo base cuenta con 2.200 millones de parámetros y arquitectura multimodal image-text-to-text, con licencia Apache 2.0 y soporte declarado para doce idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués). Esta ficha describe la variante cuantizada MLX y remite al modelo original para detalles de entrenamiento no publicados en la model card de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (vision encoder + decoder transformer); detalles completos no disponibles en la model card de la cuantizacion |
| Parametros totales | 2.201.851.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 5-bit afín, group size 64 (pesos); pila de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 2,1 GB |
| Libreria | mlx (MLX-VLM 0.8.2) |
| Pipeline | image-text-to-text |
| Modelo base | ibm-granite/granite-docling-v2-2b |

## Arquitectura y entrenamiento

La model card de esta cuantización no detalla la arquitectura interna del modelo base más allá de describirlo como un modelo multimodal image-text-to-text con una pila de visión separada que se mantiene en BF16 tras la cuantización. El modelo procesa imágenes de página y genera DocLang, un formato de marcado que codifica texto, estructura de layout, tablas y fórmulas. La cuantización aplicada es afín de 5 bits con tamaño de grupo 64 sobre los pesos del decoder, y los checkpoints exportados corresponden a generación estándar: no incluyen los pesos del drafter MTP (multi-token prediction) que, según la model card, se distribuyen por separado.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones como decodificación especulativa más allá de la mención a los pesos MTP del modelo original. Para esos datos debe consultarse la model card de ibm-granite/granite-docling-v2-2b.

## Capacidades

- Conversión de imágenes de página a DocLang: texto, layout, tablas y fórmulas en una sola pasada.
- OCR multilingüe en doce idiomas declarados (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Análisis de layout: reconstrucción de la estructura de la página en el formato de salida.
- Reconocimiento de tablas: modo específico mediante el prompt `<doclang> [<table>]` para extraer solo tablas.
- Reconocimiento de fórmulas matemáticas dentro del flujo de conversión.
- Procesamiento de contexto largo: ventana de 131.072 tokens, adecuada para páginas densas y documentos de varias secciones.
- Modo de conversión por tarea: la model card indica que debe usarse con los prompts de tarea documentados (`<doclang>`, `<doclang> [<table>]`) en lugar de preguntas conversacionales.
- No soporta tool calling ni comportamiento de agente según la información disponible; es un modelo de conversión de documentos, no un asistente general.

## Casos de uso

- Digitalización masiva de archivos PDF: renderizar cada página a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener texto estructurado con layout preservado, apto para indexación posterior en motores de búsqueda o bases documentales.
- Extracción de tablas financieras: usar el prompt `<doclang> [<table>]` sobre páginas de informes anuales o balances para aislar tablas en DocLang y convertirlas después a CSV o JSON en un pipeline propio.
- Procesamiento de literatura científica: convertir páginas con ecuaciones y figuras a DocLang, conservando fórmulas matemáticas que un OCR plano perdería, para alimentar repositorios de investigación.
- Archivado de documentación multilingüe: al cubrir doce idiomas, permite procesar expedientes en español, alemán, árabe o japonés con un único modelo en lugar de mantener pipelines OCR por idioma.
- Despliegue local en Mac para equipos de investigación: con 2,13 GB de pesos y MLX, un Mac con memoria unificada puede ejecutar la conversión sin enviar documentos sensibles a servicios en la nube.
- Preprocesado para RAG documental: generar DocLang estructurado antes de trocear y vectorizar, de modo que la segmentación respete tablas y secciones en lugar de cortar por caracteres.
- Automatización de contratos y expedientes administrativos: conversión por lotes en estaciones de trabajo Apple para extraer cláusulas y datos estructurados de documentos escaneados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantización indica explícitamente que las comprobaciones realizadas son funcionales (conversión de página completa y de solo tablas), no una evaluación de benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 2,13 GB; con overhead de la pila de visión en BF16 y el contexto de 131.072 tokens, se recomienda al menos 8 GB de memoria unificada para páginas individuales y 16 GB o más para lotes o contextos muy largos.
- GPU compatibles: exclusivamente Apple Silicon mediante MLX; no está pensado para CUDA. En Mac, chips M1 o superiores con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y 8 GB o más de memoria unificada; no aplica a GPU NVIDIA/AMD por el formato MLX.
- Opciones de despliegue: MLX-VLM 0.8.2 (requerido según la model card) con `mlx_vlm.load` y `mlx_vlm.generate`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-2b-5bit | 2,2 B | 131.072 | MLX safetensors, 5-bit | Apache 2.0 | Cuantizacion para Apple Silicon; sin benchmarks publicados |
| ibm-granite/granite-docling-v2-2b | 2,2 B | 131.072 (segun variante) | safetensors (BF16) | Apache 2.0 | Modelo original; incluye pesos MTP drafter; requiere mas memoria |
| OCR clasicos (Tesseract, PaddleOCR) | No aplica (no neuronal generativo) | No aplica | Multiples | Apache 2.0 / varias | No preservan layout ni formulas en un formato unico; menor coste computacional |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada; la comparación se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo de conversión, no conversacional: la model card advierte de que debe usarse con los prompts de tarea documentados; las preguntas libres no producen resultados fiables.
- Requiere renderizar las páginas PDF a imagen antes de la inferencia; no acepta PDF directamente.
- Sin pesos MTP drafter: esta exportación no incluye el drafter de decodificación especulativa del modelo original, por lo que no se beneficia de esa aceleración.
- Riesgo de alucinación en tablas y fórmulas: como todo modelo generativo, puede inventar celdas o símbolos en documentos de baja calidad; se recomienda validación en producción.
- Sin benchmarks publicados para esta cuantización: el impacto de la cuantización de 5 bits en la precisión de conversión no está medido.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA sin reconversión.
- Idiomas: aunque declara doce idiomas, no se aportan métricas de calidad por idioma; el rendimiento en árabe o japonés puede diferir del inglés.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los términos del modelo base y de DocLang en la documentación de IBM.
- Sesgos: no se documentan en la información disponible; al tratarse de un modelo entrenado sobre documentos, puede heredar sesgos de representación de los corpus utilizados.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-5bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-5bit/blob/main/LICENSE
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Plataforma Nativ (demo local en Mac): https://runnativ.ai/
