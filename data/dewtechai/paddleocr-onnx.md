# DewTechAI/paddleocr-onnx

## Resumen
paddleocr-onnx es un paquete de modelos OCR de PaddlePaddle PP-OCR convertidos a formato ONNX y publicados en Hugging Face por DewTechAI (con referencias a la cuenta monkt). Reúne 16 modelos que cubren más de 48 idiomas: 11 de PP-OCRv5 (la generación más reciente y precisa) y 5 de PP-OCRv3 (legado, para idiomas no cubiertos por v5). El problema que resuelve es el de disponer de detección y reconocimiento de texto en imágenes y documentos con un pipeline listo para producción, sin depender del framework original de Paddle.

La relevancia del paquete radica en su formato y tamaño: los pesos ONNX están optimizados para inferencia y el repo completo ocupa 0,3 GB, con modelos de reconocimiento de entre 7,4 MB y 13 MB (81 MB para chino/japonés) y detectores de 84 MB (v5) y 2,3 MB (v3). Se puede ejecutar con `rapidocr-onnxruntime`, lo que permite desplegar OCR multilingüe en CPU o GPU de forma muy ligera.

Al no tratarse de un modelo de lenguaje, no hay parámetros en el sentido habitual ni ventana de contexto: las especificaciones relevantes son la arquitectura de red, los tamaños de los ficheros de pesos y las agrupaciones idiomáticas incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión para OCR en dos etapas (detección de líneas de texto + reconocimiento), exportada a ONNX; no disponible el detalle exacto de cada backbone |
| Parametros totales | No disponible (los pesos se distribuyen como ficheros ONNX de 2,3 MB a 84 MB según modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el "contexto" es la imagen de entrada, dimensiones no indicadas |
| Tipos de cuantizacion | No disponible (el paquete se distribuye en ONNX optimizado para inferencia; no se detalla si hay variantes int8/FP16) |
| Idiomas soportados | 48+ idiomas: 32 en escritura latina (en, fr, de, es, it, pt, nl, pl, cs, sk, hr, bs, sr, sl, da, no, sv, is, et, lt, hu, sq, cy, ga, tr, id, ms, af, sw, tl, uz, la), 4 cirílicos (ru, bg, uk, be), chino y japonés, coreano, tailandés, griego; en v3: hindi, marathi, nepalí, sánscrito, tamil, telugu, árabe, urdu y farsi |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con ficheros `dict.txt` auxiliares para el vocabulario de reconocimiento) |

## Arquitectura y entrenamiento
El paquete agrupa modelos de detección de texto y de reconocimiento de texto procedentes de la colección PaddlePaddle PP-OCRv5 y PP-OCRv3, convertidos a ONNX. La detección localiza líneas de texto en la imagen y el reconocimiento transcribe cada recorte; ambos se combinan en un pipeline que, con el cliente `rapidocr-onnxruntime`, devuelve las cadenas extraídas y el tiempo de ejecución. Se incluyen además modelos opcionales de preprocesado: orientación de documento (0°, 90°, 180°, 270°, con precisión declarada del 99,06 %), orientación de línea de texto (0°/180°, 98,85 %) y corrección de deformación de documentos (deswarping).

No se han publicado en la información disponible detalles sobre el conjunto de datos de entrenamiento, el número de tokens o el proceso de alineación/ajuste de los modelos originales. El autor indica que los modelos provienen de la colección PP-OCRv5 de PaddlePaddle y que han sido convertidos a ONNX para despliegue en producción.

## Capacidades
- Detección de líneas de texto en imágenes y documentos escaneados.
- Reconocimiento de texto (OCR) en más de 48 idiomas, agrupados por escritura y familia idiomática.
- Preprocesado opcional: corrección de orientación de documento y de línea de texto, y descurvado de documentos deformados.
- Reconocimiento multilingüe con modelos específicos: inglés, latín (32 idiomas), eslavo oriental, coreano, chino/japonés, tailandés, griego, devanagari, árabe, tamil y telugu.
- Ejecución con ONNX Runtime, lo que permite inferencia en CPU y GPU sin depender de PaddlePaddle.
- Salida de texto por línea con coordenadas/estructura del resultado de RapidOCR (según el ejemplo de uso de la model card).

## Casos de uso
- Digitalización de facturas y documentos administrativos: el detector v5 localiza líneas de texto y el reconocedor latino cubre español, francés, alemán, italiano y portugués en el mismo modelo, ideal para documentos multilingües en una sola pasada.
- Procesamiento de expedientes escaneados con orientación incorrecta: los modelos de preprocesado corrigen rotaciones de 0°/90°/180°/270° (99,06 % de precisión declarada) y texto invertido antes de reconocer, reduciendo errores en lotes de escaneo.
- OCR en archivos históricos o documentos curvados: el modelo de unwarping (30 MB) corrige deformaciones de páginas antes de la detección de texto.
- Atención al cliente sobre documentos adjuntos: reconocimiento de recibos y justificantes en varios idiomas para extraer texto y alimentar sistemas de tickets o clasificación, con inferencia ligera en CPU.
- Extracción de texto en aplicaciones móviles o de escritorio: al ser ficheros ONNX de 7 a 13 MB, el reconocedor y el detector v3 (2,3 MB) caben en dispositivos con recursos limitados.
- Indexación y búsqueda de PDFs escaneados en archivos corporativos multilingües: modelos chino/japonés, coreano, griego, tailandés y árabe permiten cubrir fondos documentales diversos con un único flujo.
- Extracción de matrículas, carteles o rótulos en imagen: detección y reconocimiento en imágenes de cámara con el pipeline RapidOCR.

## Benchmarks y rendimiento
La model card proporciona precisiones declaradas por modelo de reconocimiento. No se han publicado resultados de benchmarks estándar (tipo F1 de detección o CER/WER) comparados con otros motores OCR en la información disponible.

| Modelo de reconocimiento | Grupo idiomático | Precisión declarada | Tamaño |
|---|---|---|---|
| PP-OCRv5 English | Inglés | 85,25 % | 7,5 MB |
| PP-OCRv5 Latin | 32 idiomas latinos | 84,7 % | 7,5 MB |
| PP-OCRv5 East Slavic | Ruso, búlgaro, ucraniano, bielorruso | 81,6 % | 7,5 MB |
| PP-OCRv5 Korean | Coreano | 88,0 % | 13 MB |
| PP-OCRv5 Chinese/Japanese | Chino y japonés | No disponible | 81 MB |
| PP-OCRv5 Thai | Tailandés | 82,68 % | 7,5 MB |
| PP-OCRv5 Greek | Griego | 89,28 % | 7,4 MB |
| PP-OCRv3 Devanagari | Hindi, marathi, nepalí, sánscrito | No disponible | 8,6 MB |
| PP-OCRv3 Arabic | Árabe, urdu, farsi | No disponible | 8,6 MB |
| PP-OCRv3 Tamil | Tamil | No disponible | 8,6 MB |
| PP-OCRv3 Telugu | Telugu | No disponible | 8,6 MB |

Modelos de detección y preprocesado:

| Modelo | Versión | Precisión declarada | Tamaño |
|---|---|---|---|
| PP-OCRv5 Detection | v5 | No disponible | 84 MB |
| PP-OCRv3 Detection | v3 | No disponible | 2,3 MB |
| Document Orientation | v5 | 99,06 % | 6,5 MB |
| Text Line Orientation | v5 | 98,85 % | 6,5 MB |
| Document Unwarping | v5 | No disponible | 30 MB |

## Requisitos de hardware
- Inferencia en CPU: viable con ONNX Runtime; el reconocedor latino/inglés ocupa 7,5 MB y el detector v3, 2,3 MB, por lo que el pipeline cabe en cualquier equipo convencional.
- GPU: no requiere GPU; el tamaño del repo completo (0,3 GB) es compatible incluso con GPUs de gama de entrada, aunque la documentación no especifica requisitos de VRAM. El reparto de memoria dependerá del modelo de detección elegido (84 MB en v5 o 2,3 MB en v3) y del reconocedor (hasta 81 MB en chino/japonés).
- Consumer GPU: sí, cabe en cualquier GPU consumer (p. ej., series RTX GTX/RTX de NVIDIA) y también en aparatos sin GPU.
- Opciones de despliegue: `rapidocr-onnxruntime` (el recomendado en la model card), ONNX Runtime directamente, y cualquier runtime compatible con ONNX (ONNX Runtime Web, OpenVINO si se convierte, etc.). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. El ejemplo de uso devuelve `elapsed`, pero no se publican cifras de referencia.

## Comparativa con modelos similares
No se dispone de comparativas publicadas en la información suministrada. Se indica no disponible la comparación con alternativas como Tesseract, EasyOCR o los propios PP-OCR originales.

## Limitaciones y advertencias
- Es un paquete OCR, no un modelo de lenguaje generativo: no admite tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No se detallan los datos de entrenamiento ni los sesgos específicos de cada modelo; los sesgos de reconocimiento dependerán del dominio y la tipografía del entrenamiento original de PP-OCR.
- El uso de modelos v3 y v5 requiere emparejamiento correcto: la model card indica usar detección v5 con reconocimiento v5, y detección v3 con reconocimiento v3.
- Los idiomas cubiertos por v3 (devanagari, árabe, tamil, telugu) son legados y podrían tener menor precisión que v5; no se publican cifras para ellos.
- El modelo no incluye evaluación de calidad por dominio (facturas, manuscritos, documentos curvados) más allá de la precisión declarada.
- La licencia Apache-2.0 permite uso comercial con atribución, sin restricción de campo de uso.
- El repo pertenece a DewTechAI y la model card referencia la cuenta `monkt` y el sitio monkt.com; conviene verificar la cadena de autoría antes de integrarlo en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/DewTechAI/paddleocr-onnx
- Colección PP-OCRv5 de PaddlePaddle: https://huggingface.co/collections/PaddlePaddle/pp-ocrv5-684a5356aef5b4b1d7b85e4b
- Sitio referenciado en la model card: https://monkt.com
