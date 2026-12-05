# lm-kit/paddle-ocr-vl-1.8-lmk

## Resumen

PaddleOCR-VL 1.8 es un modelo compacto de reconocimiento documental multimodal desarrollado por PaddlePaddle (Baidu), empaquetado y cuantizado por LM-Kit para su uso en el ecosistema .NET y en runtimes GGUF. El modelo original es un VLM especializado en tareas de OCR y comprensión de documentos: extracción de texto, tablas, fórmulas, gráficos y sellos, además de localización de líneas de texto (text spotting). La versión 1.8 mejora el reconocimiento de caracteres chinos poco frecuentes y de lenguas con escrituras como el tibetano, el uigur y el mongol tradicional.

Este repositorio concreto (lm-kit/paddle-ocr-vl-1.8-lmk) no contiene los pesos originales en safetensors, sino una conversión a GGUF en F16 y una cuantización Q4_K_M, empaquetadas en un archivo .lmk propietario de LM-Kit y en pares GGUF + mmproj para runtimes compatibles con llama.cpp. El modelo tiene 466.654.208 parámetros (~0,47B, denominado comercialmente "0.9B" por el autor) e incluye el proyector visual necesario para procesar imágenes.

Su relevancia radica en ofrecer capacidades de document AI de calidad en un tamaño muy reducido, lo que permite desplegarlo en hardware modesto, incluso en CPU, y en entornos .NET mediante el SDK de LM-Kit. Es una alternativa ligera a VLMs generalistas para pipelines de digitalización documental, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal con proyector visual); detalles internos no disponibles |
| Parametros totales | 466.654.208 (~0,47B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración recomendada en el ejemplo de llama-server) |
| Tipos de cuantizacion | F16 y Q4_K_M |
| Idiomas soportados | Multilingüe; mejora específica en chino (incluidos caracteres raros), tibetano, uigur y mongol tradicional; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16 y Q4_K_M), LMK (archivo empaquetado de LM-Kit), mmproj para el proyector visual |

## Arquitectura y entrenamiento

El modelo es un VLM compuesto por un modelo de reconocimiento y un proyector visual (mmproj), tal como indica la model card. El repositorio empaqueta ambos componentes; el modelo de layout de página (PP-DocLayoutV4) se distribuye por separado dentro del pipeline completo de PaddleOCR y no está incluido aquí. No se dispone de información detallada sobre la arquitectura interna (número de capas, tipo de atención, dimensión de embeddings) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

La innovación destacable de la versión 1.8 es la mejora en el reconocimiento de escrituras de baja frecuencia y de lenguas con alfabetos no latinos poco representados (tibetano, uigur, mongol tradicional). El proceso de conversión lo realizó LM-Kit con su propio conversor de llama.cpp a F16 GGUF, seguido de cuantización Q4_K_M con `llama-quantize` y empaquetado en un archivo LMK sin compresión. Las tareas se seleccionan mediante prompts entrenados (`OCR:`, `Spotting:`), lo que sugiere un ajuste específico por tarea.

## Capacidades

- Reconocimiento de texto en imágenes y documentos (OCR plano).
- Extracción de tablas, fórmulas, gráficos y sellos.
- Text spotting: localización de líneas de texto con coordenadas sobre la imagen de origen.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte multilingüe, con énfasis en chino y lenguas de escrituras complejas.
- Integración con el SDK LM-Kit.NET mediante intenciones de OCR predefinidas (PlainText, OcrWithCoordinates).
- Compatible con endpoints OpenAI-compatible en llama.cpp (envío de imagen seguida de prompt de tarea).
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalización masiva de documentos escaneados: el modelo extrae texto plano de facturas, contratos y formularios con un prompt `OCR:`, adecuado por su bajo coste computacional y su capacidad de ejecutarse en CPU.
- Extracción de tablas financieras: reconocimiento de estructuras tabulares en informes y estados de cuenta, útil para pipelines de ingesta de datos estructurados.
- Procesamiento de documentos históricos o multilingües: la mejora en tibetano, uigur y mongol tradicional lo hace apto para archivos y colecciones con escrituras poco frecuentes.
- Localización de texto para anonimización: con `Spotting:` y coordenadas, permite identificar regiones de texto en imágenes para enmascarar datos sensibles antes de su publicación.
- Automatización de la digitalización de sellos y firmas: reconocimiento de sellos oficiales en documentos administrativos o legales.
- Integración en aplicaciones .NET empresariales: mediante LM-Kit.NET se puede incorporar OCR en flujos de trabajo de escritorio o servidor sin depender de servicios en la nube.
- Extracción de fórmulas en documentación técnica o científica: reconocimiento de expresiones matemáticas en PDFs e imágenes para su posterior conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M empaquetado ocupa 785.975.579 bytes (~0,79 GB), por lo que la inferencia cuantizada requiere aproximadamente 1-2 GB de memoria, incluyendo el proyector visual y el contexto.
- La versión F16 requiere aproximadamente el doble de memoria (~1,5-2 GB solo de pesos).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU por su reducido tamaño.
- Cabe holgadamente en GPUs de consumo e incluso en dispositivos de gama baja.
- Opciones de despliegue: llama.cpp (llama-server con `--mmproj`), LM-Kit.NET, y runtimes GGUF con soporte de PaddleOCR-VL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL 1.8 (este) | ~0,47B | 8.192 | Apache 2.0 | GGUF, LMK | OCR especializado, multilingüe con escrituras complejas |
| PaddleOCR-VL 1.6 | ~0,9B (denominación del autor) | No disponible | Apache 2.0 | No disponible | Versión anterior, sustituida por 1.8 |
| VLMs generalistas pequeños (p. ej. Qwen2-VL-2B) | ~2B | Mayor | Apache 2.0 / otras | Safetensors, GGUF | Más versátiles pero menos especializados en OCR documental |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado en OCR y document AI; no es un VLM generalista para diálogo abierto o razonamiento complejo.
- Requiere prompts de tarea específicos (`OCR:`, `Spotting:`); un uso fuera de las intenciones entrenadas puede degradar los resultados.
- No incluye el modelo de layout de página (PP-DocLayoutV4), que debe obtenerse por separado para pipelines completos de PaddleOCR.
- La lista completa de idiomas soportados no está documentada; el rendimiento en lenguas distintas de las mencionadas es incierto.
- Riesgo de alucinación en texto borroso o de baja calidad, inherente a los modelos OCR.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del empaquetado LMK de LM-Kit para su distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un empaquetado reciente sin validación comunitaria extensa.
- El contexto máximo práctico recomendado es de 8.192 tokens; documentos muy extensos deben dividirse en páginas o regiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/paddle-ocr-vl-1.8-lmk
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Revisión de origen del modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/ca6cbfe01cd8f7a226fdc4d0fcfed35f81695e0f
- Guía de OCR con VLM en LM-Kit.NET: https://docs.lm-kit.com/lm-kit-net/guides/how-to/extract-text-with-vlm-ocr.html
