# nativ-community/granite-docling-v2-2b-4bit

## Resumen

Granite Docling V2 2B 4-bit es una versión cuantizada a 4 bits, en formato MLX, del modelo multimodal ibm-granite/granite-docling-v2-2b de IBM. Lo publica la comunidad nativ-community y está pensado para ejecutar conversión de documentos en Apple silicon. El modelo recibe imágenes de páginas (por ejemplo, PDFs renderizados) y genera DocLang, un formato estructurado que preserva texto, maquetación, tablas y fórmulas matemáticas.

Se trata de un modelo de 2.201.851.376 parámetros (~2,2 B) con una ventana de contexto de 131.072 tokens, según la model card. La cuantización es afín de 4 bits con tamaño de grupo 64, lo que reduce los pesos a 1,91 GB, mientras que el stack de visión se mantiene en BF16. El repositorio ocupa 1,9 GB y la licencia es Apache 2.0.

Su relevancia práctica es clara: permite realizar OCR estructurado y análisis de maquetación de forma local en un Mac, sin depender de servicios en la nube. No es un modelo conversacional general, sino una herramienta especializada de conversión de documentos que debe invocarse con sus prompts de tarea documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: ibm-granite/granite-docling-v2-2b) |
| Parametros totales | 2.201.851.376 (~2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 4-bit afín (affine), group size 64; stack de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de que se trata de un modelo image-text-to-text basado en ibm-granite/granite-docling-v2-2b. Este export es una cuantización del modelo original, no un reentrenamiento: los pesos se han convertido a MLX en 4 bits afín con group size 64, manteniendo el stack de visión en BF16. No se incluyen los pesos del drafter MTP (multi-token prediction) por separado; se trata de checkpoints de generación estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. El modelo está especializado en tareas de conversión documental mediante prompts de tarea (por ejemplo, etiquetas doclang para página completa o para tablas), lo que sugiere un entrenamiento orientado a la generación de DocLang.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, maquetación, tablas y fórmulas.
- OCR y reconocimiento de estructura de documentos (layout analysis).
- Reconocimiento de tablas (table recognition) y de fórmulas (formula recognition).
- Conversión de documentos completos o restringida a tablas mediante el prompt `<doclang> [<table>]`.
- Soporte multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- No es un modelo conversacional: la model card indica explícitamente que deben usarse sus prompts de tarea documentados en lugar de preguntas conversacionales.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de archivos PDF en local: renderizar cada página a imagen y pasar el modelo para obtener DocLang con texto y estructura, útil en entornos con requisitos de privacidad donde no se puede enviar documentación a la nube.
- Extracción de tablas financieras: usando el prompt de solo tablas, se pueden aislar tablas de informes y convertirlas a una representación estructurada para su posterior carga en bases de datos.
- Procesamiento de artículos científicos: el modelo reconoce fórmulas y maquetación, lo que facilita convertir papers en texto estructurado conservando ecuaciones y secciones.
- Pipeline de ingesta documental en Apple silicon: integración con MLX-VLM para procesar lotes de documentos en un Mac con GPU unificada, con un peso de 1,91 GB que cabe en memoria sin problemas.
- Accesibilidad y reflow de documentos: convertir páginas escaneadas en DocLang para regenerar versiones legibles o adaptadas a otros formatos.
- Normalización multilingüe de contratos y facturas: al soportar 12 idiomas, puede procesar documentos en distintos idiomas dentro de un mismo flujo de trabajo.
- Preprocesado para RAG: generar representaciones estructuradas de documentos antes de trocearlos e indexarlos, mejorando la calidad de la recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las comprobaciones realizadas son funcionales (conversión de página completa y de solo tablas), no evaluaciones de benchmark.

## Requisitos de hardware

- Pesos de 1,91 GB en 4 bits, más el stack de visión en BF16; el repositorio completo ocupa 1,9 GB.
- Diseñado para Apple silicon (MLX); requiere un Mac con GPU unificada.
- Al ser un modelo de ~2,2 B, cabe holgadamente en la memoria unificada de la mayoría de Macs modernos; no se especifican requisitos mínimos exactos.
- Despliegue mediante MLX-VLM (`pip install -U mlx-vlm`).
- No se documentan opciones para vLLM, llama.cpp, Ollama o TGI en este export MLX.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-docling-v2-2b-4bit (este) | ~2,2 B | 131.072 | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b | ~2,2 B | 131.072 (según este export) | safetensors (original) | Apache 2.0 | Hugging Face |
| Otros modelos de conversión documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. El modelo original de IBM es la referencia natural, del que este export es una cuantización MLX.

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas en lugar de sus prompts de tarea produce resultados no fiables.
- Requiere renderizar previamente las páginas de PDF a imágenes antes de la inferencia.
- No incluye los pesos del drafter MTP, por lo que no se puede usar decodificación especulativa con este export.
- Las comprobaciones del autor son funcionales, no benchmarks; el rendimiento real en producción no está cuantificado.
- Riesgo de alucinación en la transcripción de texto, tablas o fórmulas, especialmente con documentos de baja calidad o maquetaciones complejas.
- Solo está disponible en formato MLX para Apple silicon; no es directamente utilizable en GPUs NVIDIA sin conversión.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las condiciones del modelo base de IBM.
- El soporte de idiomas se limita a los 12 indicados; otros idiomas pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
