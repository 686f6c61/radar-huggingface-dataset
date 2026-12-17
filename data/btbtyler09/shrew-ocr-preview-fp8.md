# btbtyler09/shrew-ocr-preview-FP8

## Resumen

shrew-ocr-preview-FP8 es la cuantización en FP8 (W8A8, formato e4m3 con escalas de activación estáticas) del modelo shrew-ocr-preview v0.6, un modelo de visión-lenguaje especializado en OCR, inteligencia documental y extracción estructurada. Lo publica el usuario btbtyler09 y deriva de la base ibm-granite/granite-vision-5.0-4b (familia Granite 4 Vision de IBM), con aproximadamente 4.000 millones de parámetros. La cuantización afecta a las 280 capas lineales del modelo de lenguaje, mientras que la torre de visión, los proyectores, los embeddings, las normas y el lm_head permanecen en bf16.

El modelo está orientado a pipelines de extracción de información de documentos: conversión de PDF e imágenes a texto estructurado, tablas, fórmulas y contenido semántico para sistemas RAG. Su relevancia radica en que reduce el peso de los pesos a FP8 para servir el modelo en vLLM con menor huella de memoria, manteniendo la torre de visión en bf16 para preservar la calidad de la percepción visual. El contexto máximo configurado en el ejemplo de despliegue es de 32.768 tokens y el modelo está etiquetado únicamente para inglés.

Esta variante FP8 está pensada para GPUs con soporte nativo de FP8 y presenta una limitación conocida: puede perder tablas pequeñas y su texto cuando aparecen junto a figuras, por lo que se recomienda usar la versión bf16 o GPTQ-8bit cuando las tablas sean críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Granite 4 Vision, familia granite4_vision) |
| Parametros totales | 3.997.203.904 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 W8A8 (e4m3, escalas de activación estáticas) en 280 capas lineales del LM; torre de visión, proyectores, embeddings, normas y lm_head en bf16 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es una cuantización de shrew-ocr-preview v0.6, que a su vez se construye sobre ibm-granite/granite-vision-5.0-4b, un modelo de visión-lenguaje de la familia Granite 4 Vision. La arquitectura combina una torre de visión con un modelo de lenguaje transformer de aproximadamente 4.000 millones de parámetros totales. En esta versión FP8, las 280 capas lineales del modelo de lenguaje se almacenan en FP8 (W8A8, e4m3) con escalas de activación estáticas, mientras que los componentes sensibles a la precisión (torre de visión, proyectores, embeddings, normas y lm_head) se mantienen en bf16. El formato de pesos es safetensors con compresión mediante compressed-tensors.

El entrenamiento del modelo base incluye datos sintéticos de documentos generados a partir de libros de OpenStax (Rice University) bajo licencia CC BY 4.0, así como páginas originales de esos libros rasterizadas a 200 dpi para un conjunto de entrenamiento de tablas y fórmulas. Los renders sintéticos incluyen tablas, maquetación y contenido propio, con atribución por fila. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión v0.6 cambia el modelo base respecto a v0.5 y anteriores.

## Capacidades

- Generación de texto a partir de imágenes y documentos (pipeline image-text-to-text).
- OCR y extracción de texto de documentos escaneados o renderizados.
- Extracción estructurada de información: tablas, fórmulas, títulos, resúmenes, palabras clave y descripciones.
- Inteligencia documental orientada a pipelines RAG (chunking, metadatos, contenido semántico).
- Conversación multi-turno con entrada de imagen (etiqueta conversational).
- Procesamiento de documentos PDF a través de la herramienta shrew-server (conversión vía endpoint `/v1/convert`).
- Soporte de inglés como único idioma declarado.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de PDFs y documentos escaneados: el modelo convierte páginas a texto estructurado mediante shrew-server, que acepta un PDF y devuelve el contenido extraído; es adecuado por su especialización en OCR y su contexto de 32.768 tokens para documentos largos.
- Construcción de bases de conocimiento para RAG: la extracción de títulos, resúmenes, palabras clave y descripciones permite generar chunks con metadatos semánticos listos para indexación vectorial.
- Extracción de tablas y fórmulas en documentos técnicos y científicos: el entrenamiento con páginas de OpenStax (física, química, matemáticas) lo hace adecuado para contenido académico, aunque con la advertencia de que esta build FP8 puede perder tablas pequeñas junto a figuras.
- Procesamiento de documentación empresarial y administrativa: extracción de campos estructurados de formularios, informes y contratos en inglés para automatizar flujos de back-office.
- Atención al cliente con entrada visual: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o documentos, gracias a su naturaleza conversacional y su ventana de contexto.
- Análisis de literatura técnica y manuales: extracción de diagramas, gráficos y tablas con sus citas para alimentar sistemas de búsqueda y resumen documental.
- Pipelines de CI/CD para validación documental: integrado vía vLLM con la API compatible con OpenAI, puede servir como paso de verificación de extracción en procesos automatizados de ingesta documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,7 GB en safetensors; con pesos FP8 en las capas lineales del LM y el resto en bf16, se estima un consumo en torno a 6-8 GB de VRAM para los pesos, más overhead de KV cache para contexto de hasta 32.768 tokens.
- GPU recomendadas: GPUs con soporte nativo de FP8, como AMD Radeon RX 9070 (gfx1201), probada por el autor con vLLM 0.30; también GPUs NVIDIA con FP8 nativo (Hopper/Ada).
- GPUs sin FP8 nativo (por ejemplo AMD MI100, gfx908) no pueden ejecutar este archivo; en esos casos hay que usar la versión bf16 o GPTQ-8bit.
- Cabe en GPU de consumo con soporte FP8 (la RX 9070 es una GPU de consumo); para GPUs sin FP8 nativo se recomienda la variante bf16 o GPTQ-8bit.
- Opciones de despliegue: vLLM (probado con vLLM 0.30, requiere un parche local de una línea para el kernel FP8 channel-wise de PyTorch; no necesita `--trust-remote-code`), y shrew-server 0.6.0 o superior como capa de servicio documental.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shrew-ocr-preview-FP8 (este) | ~4B | 32.768 tokens | Apache-2.0 | Hugging Face, safetensors FP8 | Cuantización FP8 para vLLM; requiere GPU con FP8 nativo |
| shrew-ocr-preview (bf16) | ~4B | 32.768 tokens (según configuración) | Apache-2.0 | Hugging Face | Versión sin cuantizar; recomendada si las tablas son críticas o no hay FP8 nativo |
| shrew-ocr-preview GPTQ-8bit | ~4B | no disponible | Apache-2.0 | Hugging Face | Alternativa de cuantización para GPUs sin FP8 nativo |
| ibm-granite/granite-vision-5.0-4b | ~4B | no disponible | Apache-2.0 | Hugging Face | Modelo base de IBM; visión-lenguaje generalista, no especializado en OCR documental |

## Limitaciones y advertencias

- La build FP8 puede perder tablas pequeñas y su texto cuando están junto a figuras; usar bf16 o GPTQ-8bit si las tablas son críticas.
- No puede ejecutarse en GPUs sin FP8 nativo (por ejemplo AMD MI100, gfx908).
- Requiere vLLM 0.30 con un parche local para el kernel FP8 channel-wise de PyTorch (`scaled_mm/pytorch.py`), ya que la versión estándar no arranca con este archivo.
- Solo soporta inglés según la etiqueta de idioma declarada.
- El modelo está especializado en documentos; su rendimiento en tareas generales de visión-lenguaje fuera de ese dominio no está documentado.
- Riesgo de alucinación en la extracción de texto y estructuras no está cuantificado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero la atribución de los datos de entrenamiento (libros OpenStax CC BY 4.0) debe respetarse según los términos descritos en la model card.
- La versión v0.6 cambia el modelo base respecto a v0.5; hay que fijar `--revision v0.6` o `--revision v0.5` explícitamente para evitar ambigüedad.
- Configuración recomendada para llamadas directas: temperature 0.4 y presence_penalty 0.3.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/btbtyler09/shrew-ocr-preview-FP8
- Modelo base shrew-ocr-preview: https://huggingface.co/btbtyler09/shrew-ocr-preview
- Modelo base original de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Repositorio shrew-server: https://github.com/btbtyler09/shrew-server
- OpenStax (fuente de datos de atribución): https://openstax.org
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
