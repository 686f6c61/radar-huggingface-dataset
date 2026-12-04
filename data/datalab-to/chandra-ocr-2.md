# datalab-to/chandra-ocr-2

## Resumen

Chandra OCR 2 es un modelo de visión-lenguaje especializado en extracción de texto y reconstrucción de estructura documental, desarrollado por Datalab. Convierte imágenes y PDF en Markdown, HTML o JSON preservando información de layout, y está diseñado para sustituir pipelines tradicionales de OCR en flujos documentales donde la estructura importa tanto como el texto. Su relevancia actual radica en que alcanza el estado del arte en el benchmark olmOCR (85,8 % global) superando a alternativas como dots.ocr 1.5, olmOCR 2 y DeepSeek OCR, además de mejorar un 12 % el rendimiento multilingüe respecto a Chandra 1.

El modelo se distribuye con licencia OpenRAIL, pesa 5.295 millones de parámetros (aproximadamente 5,3 B) y se empaqueta en formato safetensors dentro de la librería transformers, con pipeline `image-text-to-text`. La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada a tareas de OCR y comprensión de documentos.

La propuesta de valor es doble: por un lado, precisión de extracción en escenarios difíciles (escaneos antiguos, tablas financieras, formularios manuscritos, matemáticas); por otro, soporte de más de 90 idiomas y salida estructurada directamente consumible por sistemas downstream. El repositorio acumula más de un millón de descargas y 611 likes, lo que indica una adopción amplia en la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), tag `qwen3_5` |
| Parámetros totales | 5.295.564.288 (≈5,3 B) |
| Parámetros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; se recomienda bfloat16) |
| Idiomas soportados | más de 90 idiomas |
| Licencia | OpenRAIL |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chandra OCR 2 es un modelo de imagen-a-texto construido sobre una arquitectura transformer multimodal. El tag `qwen3_5` indica que la base lingüística proviene de la familia Qwen 3.5, a la que se añade un codificador visual y un adaptador para proyectar características de imagen al espacio del modelo de lenguaje. El pipeline declarado (`image-text-to-text`) y la clase de carga (`AutoModelForImageTextToText`) confirman este esquema. El modelo procesa la imagen de un documento y genera una secuencia de texto que codifica el contenido y la estructura de layout (bloques, tablas, fórmulas, formularios), que la librería `chandra-ocr` parsea a Markdown, HTML o JSON.

No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La model card sí documenta mejoras específicas respecto a Chandra 1: matemáticas, tablas, layouts complejos (especialmente documentos anchos), subtitulado de imágenes y un salto del 12 % en el benchmark multilingüe. También se menciona soporte excelente de escritura manuscrita y reconstrucción de formularios con casillas de verificación, lo que sugiere un entrenamiento centrado en documentos reales escaneados y formularios rellenados a mano.

## Capacidades

- Conversión de imágenes y PDF a Markdown, HTML o JSON con información detallada de layout.
- Extracción de texto de alta precisión en escaneos, documentos antiguos y páginas densas.
- Reconstrucción de tablas complejas, incluidas tablas financieras y de distribución estadística.
- Reconocimiento de fórmulas matemáticas y notación científica.
- Soporte de escritura manuscrita, incluidos formularios rellenados a mano y casillas de verificación.
- Extracción de imágenes y diagramas con subtítulos y datos estructurados.
- Soporte multilingüe de más de 90 idiomas.
- Salida conversacional (tag `conversational`) y compatibilidad con endpoints desplegables en Azure.
- Integración con vLLM (recomendado) y con HuggingFace Transformers.
- No se documenta soporte explícito de tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Digitalización masiva de archivos PDF: el modelo procesa lotes de documentos y devuelve Markdown con estructura, adecuado para ingestas masivas en repositorios documentales o bases de conocimiento.
- Extracción de tablas financieras: convierte balances, estados de resultados y tablas de datos en JSON estructurado, lo que permite alimentar pipelines analíticos sin post-procesado manual intensivo.
- Procesamiento de formularios manuscritos: reconstruye formularios de registro, contratos de alquiler y similares, incluidas casillas marcadas, gracias a su soporte específico de handwriting.
- Conversión de literatura científica y material docente: extrae texto y fórmulas de libros de texto (por ejemplo, apuntes de cursos) preservando notación matemática para su uso en plataformas educativas.
- Atención al cliente documental: integrado en un flujo de gestión de reclamaciones, extrae datos de facturas y justificantes escaneados y los estructura para el sistema de tickets.
- Pipeline de accesibilidad: genera versiones Markdown/HTML navegables de documentos escaneados para lectores de pantalla y sistemas de consulta.
- Archivística y cumplimiento normativo: digitaliza escaneos antiguos y documentos con encabezados y pies de página complejos, manteniendo trazabilidad del layout original.
- Extracción multilingüe: procesa documentación en más de 90 idiomas, útil en entornos con contratos y expedientes en varias lenguas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark olmOCR (porcentaje de acierto por categoría):

| Modelo | ArXiv | Old Scans Math | Tables | Old Scans | Headers/Footers | Multi column | Long tiny text | Base | Overall |
|---|---|---|---|---|---|---|---|---|---|
| Datalab API | 90,4 | 90,2 | 90,7 | 54,6 | 91,6 | 83,7 | 92,3 | 99,9 | 86,7 ± 0,8 |
| Chandra 2 | 86,9 | 89,1 | 92,1 | 51,1 | 91,4 | 82,1 | 93,7 | 99,9 | 85,8 ± 0,8 |
| dots.ocr 1.5 | 85,9 | 85,5 | 90,7 | 48,2 | 94,0 | 85,3 | 81,6 | 99,7 | 83,9 |
| Chandra 1 | 82,2 | 80,3 | 88,0 | 50,4 | 90,8 | 81,2 | 92,3 | 99,9 | 83,1 ± 0,9 |
| olmOCR 2 | 83,0 | 82,3 | 84,9 | 47,7 | 96,1 | 83,7 | 81,9 | 99,6 | 82,4 |
| dots.ocr | 82,1 | 64,2 | 88,3 | 40,9 | 94,1 | 82,4 | 81,2 | 99,5 | 79,1 ± 1,0 |
| olmOCR v0.3.0 | 78,6 | 79,9 | 72,9 | 43,9 | 95,1 | 77,3 | 81,2 | 98,9 | 78,5 ± 1,1 |
| Datalab Marker v1.10.0 | 83,8 | 69,7 | 74,8 | 32,3 | 86,6 | 79,4 | 85,7 | 99,6 | 76,5 ± 1,0 |
| DeepSeek OCR | 75,2 | 72,3 | 79,7 | 33,3 | 96,1 | 66,7 | 80,1 | 99,7 | 75,4 ± 1,0 |
| Mistral OCR API | 77,2 | 67,5 | 60,6 | 29,3 | 93,6 | 71,3 | 77,1 | 99,4 | 72,0 ± 1,1 |
| GPT-4o (Anchored) | 53,5 | 74,5 | 70,0 | 40,7 | 93,8 | 69,3 | 60,6 | 96,8 | 69,9 ± 1,1 |
| Qwen 3 VL 8B | 70,2 | 75,1 | 45,6 | 37,5 | 89,1 | 62,1 | 43,0 | 94,3 | 64,6 ± 1,1 |
| Gemini Flash 2 (Anchored) | 54,5 | 56,1 | 72,1 | 34,2 | 64,7 | 61,5 | 71,5 | 95,6 | 63,8 ± 1,2 |

Chandra 2 lidera la puntuación global entre los modelos open source comparados (85,8), solo por detrás de la API propietaria de Datalab (86,7). Destaca especialmente en tablas (92,1, la mejor de la tabla) y en texto pequeño en documentos largos (93,7). En el benchmark multilingüe la model card reporta 77,8 %, un 12 % mejor que Chandra 1. No se publican resultados de MMLU, HumanEval ni GSM8K, que no son aplicables a la tarea del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,3 B parámetros, en bfloat16 requiere aproximadamente 11 GB solo para pesos, más memoria para el codificador visual y el KV cache; en la práctica se recomienda un mínimo de 16-24 GB.
- Cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente) reducirían el peso a unos 6 GB o 3 GB, pero el autor no distribuye GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegues de producción con vLLM y procesamiento por lotes; RTX 4090 (24 GB) es viable para inferencia individual en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, presumiblemente, en tarjetas con 16 GB o más si se aplica cuantización; no se confirma en la información disponible para GPUs de 8-12 GB.
- Opciones de despliegue: vLLM (recomendado por el autor mediante el comando `chandra_vllm`), HuggingFace Transformers con `AutoModelForImageTextToText`, y la CLI `chandra` del paquete `chandra-ocr`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | olmOCR overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chandra OCR 2 | ≈5,3 B | no disponible | 85,8 | OpenRAIL | HuggingFace, vLLM, API |
| dots.ocr 1.5 | no disponible | no disponible | 83,9 | no disponible | repo dots.ocr |
| olmOCR 2 | no disponible | no disponible | 82,4 | no disponible | repo olmocr |
| DeepSeek OCR | no disponible | no disponible | 75,4 | no disponible | no disponible |
| Mistral OCR API | propietario | no disponible | 72,0 | propietaria | API de pago |

Frente a dots.ocr 1.5 y olmOCR 2, Chandra 2 ofrece mayor puntuación global y mejor rendimiento en tablas, aunque olmOCR 2 le supera en encabezados y pies de página (96,1 frente a 91,4) y dots.ocr 1.5 en documentos multicolumna (85,3 frente a 82,1). La ventaja de Chandra 2 es que combina pesos abiertos con licencia OpenRAIL y un rendimiento cercano a la API propietaria de Datalab.

## Limitaciones y advertencias

- La model card no documenta sesgos específicos; al ser un modelo entrenado sobre documentos, puede heredar sesgos de los corpus utilizados, especialmente en representación de nombres, idiomas minoritarios y formatos culturales.
- Riesgo de alucinación en documentos con baja calidad de imagen, texto muy degradado o layouts atípicos; conviene validar la salida en flujos críticos.
- La longitud de contexto no está publicada, lo que dificulta planificar el procesamiento de documentos de muchas páginas sin segmentación previa.
- El rendimiento en escaneos antiguos (51,1 en Old Scans) es notablemente inferior al de otras categorías, por lo que documentos históricos requieren revisión.
- La licencia OpenRAIL impone restricciones de uso (cláusulas de uso aceptable); es necesario revisar el archivo LICENSE antes de un despliegue comercial.
- No se distribuyen cuantizaciones oficiales ni formatos GGUF, lo que limita el despliegue en hardware de gama baja.
- El soporte de más de 90 idiomas se declara de forma agregada; no se publican métricas por idioma, por lo que el rendimiento en lenguas concretas puede variar.
- La dependencia de vLLM como método recomendado añade complejidad operativa frente a una integración directa con Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datalab-to/chandra-ocr-2
- Playground gratuito: https://www.datalab.to/playground
- API alojada de Datalab: https://www.datalab.to/
- Repositorio GitHub de Chandra: https://github.com/datalab-to/chandra
- Ejemplos de tablas: https://github.com/datalab-to/chandra/blob/master/assets/examples/tables/complex_tables.png
- Ejemplo de tabla financiera: https://github.com/datalab-to/chandra/blob/master/assets/examples/tables/financial_table.png
- Ejemplo de formulario manuscrito: https://github.com/datalab-to/chandra/blob/master/assets/examples/forms/handwritten_form.png
- Ejemplo de formulario de alquiler: https://github.com/datalab-to/chandra/blob/master/assets/examples/forms/lease_filled.png
- Ejemplo de matemáticas (CS229): https://github.com/datalab-to/chandra/blob/master/assets/examples/math/cs229
