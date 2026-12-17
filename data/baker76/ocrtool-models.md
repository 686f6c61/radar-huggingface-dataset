# baker76/ocrtool-models

## Resumen

`baker76/ocrtool-models` es un repositorio de modelos ONNX empaquetados para **doctool**, una herramienta de línea de comandos en C++ que convierte PDF a Markdown, traduce PDFs, identifica tipografías en imágenes, detecta campos en formularios PDF y extrae palabras de páginas escaneadas. No es un modelo entrenado por el autor: cada carpeta es una conversión de formato o una copia sin modificar de pesos de terceros, manteniendo la licencia original.

El componente principal es una exportación ONNX de **DeepSeek-OCR-2** (arquitectura vision-language con encoder basado en Qwen2 y decoder de 12 capas con routing MoE evaluado densamente sobre los 6 expertos superiores), disponible en tres precisiones: int4 (2,9 GB), fp16 (6,6 GB) y fp32 (13 GB). Se complementa con OPUS-MT es→en para traducción, un clasificador de fuentes EfficientNet-B3, el detector FFDetr (RF-DETR Medium) para campos de formulario y los modelos PP-OCRv4 mobile de PaddleOCR para detección y reconocimiento de texto.

Su relevancia radica en ofrecer un pipeline OCR + traducción + análisis de documentos ejecutable íntegramente sobre ONNX Runtime sin dependencias de Python, con el modelo principal ocupando 2,9 GB en cuantización int4, lo que permite despliegue en CPU o GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (DeepSeek-OCR-2: encoder Qwen2 + decoder 12 capas con MoE denso top-6); OPUS-MT transformer encoder-decoder; EfficientNet-B3; RF-DETR Medium; PP-OCRv4 (DBNet + CTC) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (MoE evaluado densamente en el export ONNX) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (decoder) + int8 (vision encoder) via ONNX Runtime MatMulNBits; fp16; fp32 |
| Idiomas soportados | No disponibles en metadatos; OPUS-MT es→en; PP-OCRv4 soporta inglés y chino; detección DBNet funciona con alfabeto latino |
| Licencia | Apache-2.0 (el conjunto); font-classify es MIT |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data`), tokenizer.json, config.json |
| Tamano del repo | 24,0 GB |
| Libreria | onnx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El autor no ha entrenado ni ajustado ningún modelo; el repositorio agrupa exportaciones y copias. La exportación de DeepSeek-OCR-2 separa el pipeline en `vision_sam_1024.onnx` y `vision_sam_768.onnx` (etapa SAM para vista completa y tiles), `vision_encoder.onnx` (encoder Qwen2 + proyector) y `decoder.onnx` (embedding de tokens, fusión de características de imagen, decoder de 12 capas con caché KV y cabeza de salida). El routing MoE se evalúa de forma densa (todos los expertos, enmascarados a los 6 superiores), lo que reproduce el resultado del routing disperso original. En una página de prueba, el export fp32 reprodujo la salida de PyTorch token a token; el fp16 generó el mismo texto con dos coordenadas de bounding box con diferencia de 1.

El resto de componentes son conversiones directas: OPUS-MT con `encoder.onnx` y `decoder.onnx` sin caché (logits coinciden con PyTorch dentro de 1e-5); font-classify es una copia sin modificar de EfficientNet-B3 entrenado por Storia sobre imágenes sintéticas de unas 3.470 Google Fonts; FFDetr es RF-DETR Medium entrenado por Joe Barrow sobre CommonForms y exportado a 1024×1024; PP-OCRv4 son copias de las conversiones ONNX de RapidOCR (DBNet, clasificador de orientación y reconocedores CTC). No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Conversión de PDF a Markdown con OCR de página completa y tiles (DeepSeek-OCR-2).
- Traducción de PDFs in situ de español a inglés (OPUS-MT es→en).
- Identificación de tipografías en imágenes entre unas 3.470 clases de Google Fonts (EfficientNet-B3).
- Detección de campos de formulario PDF: cajas de texto, botones de opción y firma (FFDetr, 300 detecciones con umbral por defecto 0,4).
- Detección y reconocimiento de texto en páginas escaneadas con PP-OCRv4 mobile (DBNet + clasificador de orientación 0/180° + CTC).
- Ejecución en ONNX Runtime sin Python, mediante la herramienta doctool en C++.
- Soporte multilingüe parcial: reconocedores para inglés/latino y chino/inglés; traducción es→en.

## Casos de uso

- Digitalización de PDFs a Markdown: usar `deepseek-ocr2-int4` con `doctool convert` para convertir documentos escaneados o nativos a Markdown estructurado en CPU o GPU, con 2,9 GB de descarga.
- Traducción de documentos en lote: `doctool translate` con `opus-mt-es-en` traduce PDFs en español al inglés manteniendo el formato del documento.
- Análisis de tipografías en material gráfico: `doctool fonts` identifica la fuente de una imagen (320×320) contra el catálogo de Google Fonts para control de marca o auditoría de diseño.
- Conversión de formularios a rellenable: `doctool form detect` con FFDetr localiza cajas de texto, botones y firmas en un PDF plano y genera un formulario rellenable.
- Extracción de palabras con coordenadas: `doctool words` con PP-OCRv4 devuelve las palabras de una página escaneada con sus cajas, útil para indexación o búsqueda sobre documentos.
- Pipeline documental sin Python: integrar los modelos ONNX en herramientas C++ o servicios embebidos donde no se quiere desplegar un stack Python/PyTorch.
- Procesamiento en GPU consumer: el export fp16 de DeepSeek-OCR-2 (~80 tokens/s en RTX 4090 según el autor) permite procesar páginas a velocidad interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Datos de rendimiento declarados por el autor (no son benchmarks estándar):

| Metrica | Valor |
|---|---|
| Velocidad DeepSeek-OCR-2 int4 en RTX 4090 | ~50 tokens/s |
| Velocidad DeepSeek-OCR-2 fp16 en RTX 4090 | ~80 tokens/s |
| Fidelidad fp32 vs PyTorch | Salida idéntica token a token en una página de prueba |
| Fidelidad fp16 vs PyTorch | Mismo texto; 2 coordenadas de bbox con diferencia de 1 |
| Fidelidad int4 vs fp16 | Mismo texto en 4 páginas con diferencias menores de formato |
| Fidelidad OPUS-MT vs PyTorch | Logits dentro de 1e-5 |
| FFDetr vs PyTorch (IRS W-9, pág. 1) | Mismos 25 campos detectados |

## Requisitos de hardware

- VRAM estimada: DeepSeek-OCR-2 int4 ~2,9 GB de pesos; fp16 ~6,6 GB; fp32 ~13 GB (más overhead de activaciones y caché KV).
- GPU recomendadas: RTX 4090 para fp16 (~80 tokens/s) o int4 (~50 tokens/s); el export int4 está pensado también para CPU.
- Cabe en GPU consumer: sí, el export int4 en GPUs con 4-6 GB y el fp16 en GPUs con 8-12 GB.
- Opciones de despliegue: ONNX Runtime (único runtime soportado); la herramienta doctool en C++ orquesta los modelos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~50 tokens/s (int4) y ~80 tokens/s (fp16) en RTX 4090 para DeepSeek-OCR-2; el resto de modelos no tienen cifras publicadas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con modelos alternativos de OCR o traducción.

## Limitaciones y advertencias

- El repositorio no contiene modelos entrenados por el autor: son conversiones o copias; los méritos y limitaciones son los de los modelos originales.
- El decoder de DeepSeek-OCR-2 evalúa el MoE de forma densa (todos los expertos), lo que puede implicar mayor coste de cómputo que el routing disperso original.
- El decoder de OPUS-MT no usa caché y se re-ejecuta en cada paso, lo que penaliza la latencia en secuencias largas.
- La cuantización int4 introduce diferencias menores de formato y decodifica más lento que fp16 en GPU (~50 vs ~80 tokens/s).
- Los reconocedores PP-OCRv4 cubren inglés/latino y chino/inglés; no se documenta cobertura de otros alfabetos.
- La detección DBNet funciona con alfabeto latino según el autor, pero no hay garantía documentada para otras escrituras.
- Licencias mixtas: Apache-2.0 para la mayoría, MIT para font-classify; verificar la licencia de cada carpeta antes de uso comercial.
- Riesgo de alucinación inherente a los modelos vision-language en OCR de documentos degradados; no se documentan evaluaciones de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baker76/ocrtool-models
- DeepSeek-OCR-2: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- OPUS-MT es→en: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- FFDetr: https://huggingface.co/jbarrow/FFDetr
- Dataset CommonForms: https://huggingface.co/datasets/jbarrow/CommonForms
- font-classify-onnx: https://huggingface.co/storia/font-classify-onnx
- Repositorio de entrenamiento de font-classify: https://github.com/Storia-AI/font-classify
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- RapidOCR (ModelScope): https://www.modelscope.cn/models/RapidAI/RapidOCR
