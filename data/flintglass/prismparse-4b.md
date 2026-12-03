# flintglass/PrismParse-4B

## Resumen

Flintglass PrismParse-4B es un modelo de visión-lenguaje (VLM) especializado en el parseo de documentos y OCR, desarrollado por el usuario independiente flintglass. Se construye mediante fine-tuning supervisado sobre Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parámetros, y está diseñado para cubrir cinco tareas concretas de ingestión documental en producción: extracción de tablas de PDFs científicos a HTML, extracción de recibos a JSON, extracción de facturas a JSON, OCR de fórmulas matemáticas a LaTeX y OCR de página completa con orden de lectura, además de DocVQA.

Su relevancia radica en que, según la model card, supera al modelo base Qwen3.5-9B (el doble de grande) en tareas libres de esquema como tablas PubTabNet y OCR de matemáticas, manteniendo el 100% de JSON válido en recibos y facturas. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y el autor declara haber entrenado únicamente con datos con licencia permisiva y sin fugas entre entrenamiento y evaluación.

El modelo tiene 4.539.265.536 parámetros según los pesos safetensors, un repositorio de 9,1 GB y está pensado para despliegue con transformers. La longitud de contexto no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), basado en Qwen3.5-4B |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF con mmproj en repositorio separado (PrismParse-4B-GGUF) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso con capacidades de visión y lenguaje, y se especializa mediante fine-tuning supervisado en tareas de parseo documental. El autor indica que el entrenamiento se realizó de extremo a extremo sobre 40.044 imágenes de documentos con licencia estrictamente permisiva y sin fugas de datos; además, se eliminaron 482 posibles fugas de expresiones LaTeX de los conjuntos de entrenamiento para garantizar una evaluación limpia sobre 2.244 imágenes retenidas.

La evaluación se realizó con decodificación greedy determinista (temperature=0, enable_thinking=False). El modelo genera aproximadamente un 18% menos de tokens que los modelos base en PubTabNet (711,9 frente a 865,9), lo que sugiere una salida más concisa y estructurada. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación, ni la composición exacta del dataset más allá de las cinco tareas mencionadas.

## Capacidades

- Extracción de tablas de PDFs científicos y documentos a HTML estructurado con etiquetas table, thead y tbody.
- Extracción de recibos a JSON estructurado con claves como menu, sub_total y total, con el 100% de JSON válido según la evaluación del autor.
- Extracción de facturas a JSON estructurado con claves header, items y summary, también con el 100% de JSON válido.
- OCR de fórmulas matemáticas impresas y manuscritas a LaTeX exacto.
- OCR de página completa con orden de lectura natural de arriba abajo.
- Document QA (DocVQA): responde preguntas basándose únicamente en el texto visible en la imagen.
- Soporte multilingüe declarado (en, multilingual), aunque la evaluación se centra en inglés.
- Modo conversacional con plantilla de chat y control de thinking desactivado por defecto en las evaluaciones.
- No se menciona soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas en un ERP: el modelo recibe la imagen de la factura y devuelve un JSON con header, items y summary, lo que permite alimentar directamente un pipeline de contabilidad sin post-procesado manual, gracias al 100% de JSON válido reportado.
- Procesamiento de recibos de gastos: extracción de campos como menu, sub_total y total en formato JSON para sistemas de reembolso o conciliación de tarjetas, con salida estructurada y consistente.
- Conversión de tablas de artículos científicos a HTML: útil para repositorios de publicaciones o motores de búsqueda académicos que necesitan tablas semánticas a partir de PDFs, con una Cell F1 de 83,95% y HTML 1-NED de 93,00% en PubTabNet.
- OCR de fórmulas matemáticas para plataformas educativas: transcripción de ecuaciones impresas y manuscritas a LaTeX para editores de fórmulas o sistemas de corrección automática, con un Exact Match del 56,80% en impresas y 77,94% en manuscritas.
- Digitalización de documentos escaneados con orden de lectura: extracción de texto completo de páginas para archivos, accesibilidad o búsqueda full-text, respetando el orden natural de lectura.
- Asistente de consulta sobre documentos (DocVQA): respuesta a preguntas concretas sobre el contenido visible de una imagen, útil en atención al cliente o back-office para localizar datos sin leer el documento completo.
- Ingesta de documentos en pipelines de RAG: el modelo puede actuar como etapa de normalización que convierte imágenes de documentos en texto o JSON estructurado antes de indexar en una base vectorial.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 2.244 imágenes retenidas, decodificación greedy determinista:

| Modelo (todos Apache 2.0) | Media 5 benchmarks | CORD-v2 recibos (Field F1 / JSON válido) | Facturas (Field F1 / JSON válido) | PubTabNet tablas (Cell F1 / HTML 1-NED) | LaTeX-OCR (1-NED / Exact) | DocVQA (ANLS) |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-2B (base) | 49,65% | 2,87% / 99,0% | 3,08% / 100% | 61,99% / 64,50% | 90,71% / 37,68% | 89,62% |
| Qwen3.5-4B (base) | 53,83% | 7,75% / 100% | 3,60% / 78,9% | 72,84% / 67,84% | 91,59% / 40,67% | 93,36% |
| Qwen3.5-9B (base, 2x más grande) | 54,06% | 4,64% / 100% | 2,35% / 76,3% | 76,81% / 70,92% | 92,52% / 46,65% | 94,00% |
| PrismParse-2B (2,2B) | 88,44% | 87,27% / 100% | 91,45% / 100% | 79,58% / 90,98% | 95,07% / 57,04% | 88,82% |
| PrismParse-4B (4,5B) | 90,05% | 87,61% / 100% | 91,18% / 100% | 83,95% / 93,00% | 95,80% / 59,33% | 91,69% |

Desglose de LaTeX-OCR (impreso frente a manuscrito):

| Modelo | Impreso (n=500, 1-NED / Exact) | Manuscrito (n=68, 1-NED / Exact) |
|---|---:|---:|
| Qwen3.5-4B (base) | 91,28% / 35,80% | 93,84% / 76,47% |
| Qwen3.5-9B (base) | 92,23% / 42,60% | 94,64% / 76,47% |
| PrismParse-2B | 95,26% / 54,40% | 93,63% / 76,47% |
| PrismParse-4B | 95,79% / 56,80% | 95,89% / 77,94% |

El autor advierte que los modelos base generan JSON válido pero con claves arbitrarias en lugar del esquema CORD/Donut, lo que explica su bajo Field F1 en recibos y facturas. En tareas sin esquema fijo, PrismParse-4B supera a Qwen3.5-4B y Qwen3.5-9B generando además un 18% menos de tokens en PubTabNet.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos (4,54B parámetros a 2 bytes), más overhead de activaciones y del procesador de visión; en la práctica se recomienda disponer de 12-16 GB.
- Cuantizaciones GGUF disponibles en el repositorio PrismParse-4B-GGUF, con mmproj para el codificador visual; permiten reducir la huella para GPUs de consumo.
- GPU recomendadas: A100 o H100 para despliegue de producción en BF16; RTX 4090 (24 GB) para inferencia cómoda en BF16; GPUs de consumo con 8-12 GB mediante cuantización GGUF.
- Cabe en GPU de consumo: sí, en BF16 en RTX 3090/4090 y en cuantización Q4/Q5 en GPUs de 8 GB o superiores.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp, Ollama y LM Studio mediante los GGUF publicados; no se menciona soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 5 benchmarks | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismParse-4B | 4,54B | no disponible | 90,05% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| PrismParse-2B | 2,2B | no disponible | 88,44% | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B (base) | ~4B | no disponible | 53,83% | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | 54,06% | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos evaluados por el autor. PrismParse-4B ofrece la mejor media global de la tabla, con ventaja clara en tablas y matemáticas frente a modelos base del doble de tamaño, aunque Qwen3.5-9B mantiene un ANLS ligeramente superior en DocVQA (94,00% frente a 91,69%). No se dispone de comparación con otros especialistas en OCR documental en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks proceden del propio autor y no se han verificado de forma independiente; deben interpretarse con cautela.
- El modelo está especializado en tareas documentales; su rendimiento en conversación general o razonamiento abierto no se ha evaluado en la información disponible.
- El soporte multilingüe está declarado, pero la evaluación se centra en inglés; el rendimiento en castellano u otros idiomas no está cuantificado.
- Riesgo de alucinación en campos no visibles o ambiguos de documentos; el propio autor recomienda prompts que restrinjan la salida al texto visible.
- En DocVQA queda por debajo de Qwen3.5-9B (91,69% frente a 94,00%), por lo que no es la mejor opción si esa tarea es prioritaria.
- La longitud de contexto no se especifica, lo que dificulta planificar documentos de muchas páginas o conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B y de los datasets de entrenamiento citados por el autor.
- El modelo tiene muy poca tracción (37 descargas, 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- No se documentan sesgos específicos; al entrenarse sobre documentos con licencia permisiva, la distribución de dominios puede no cubrir todos los formatos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Hermano compacto 2B: https://huggingface.co/flintglass/PrismParse-2B
- GGUF 4B (llama.cpp / Ollama / LM Studio): https://huggingface.co/flintglass/PrismParse-4B-GGUF
- GGUF 2B: https://huggingface.co/flintglass/PrismParse-2B-GGUF
- Modelos base de referencia: https://huggingface.co/Qwen/Qwen3.5-2B y https://huggingface.co/Qwen/Qwen3.5-9B
