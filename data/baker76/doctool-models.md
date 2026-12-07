# baker76/doctool-models

## Resumen

doctool-models es un repositorio de modelos ONNX publicado por el desarrollador baker76 que reúne las piezas de inferencia de doctool, una herramienta de línea de comandos escrita en C++ que convierte PDF a Markdown, traduce documentos en el mismo sitio, identifica tipografías en imágenes, detecta campos de formulario y extrae las palabras de una página escaneada. No es un modelo entrenado por el autor: cada carpeta contiene una conversión de formato de pesos ajenos o una copia sin modificar, y se distribuye bajo la licencia del autor original.

El componente principal es DeepSeek-OCR-2, exportado a ONNX en tres precisiones (int4, fp16 y fp32), que cubre la conversión de PDF a Markdown con un codificador visual basado en SAM y Qwen2 y un decodificador de 12 capas con enrutamiento mixture-of-experts evaluado de forma densa. Le acompañan un modelo de traducción español-inglés de Helsinki-NLP (OPUS-MT), un clasificador de tipografías EfficientNet-B3, un detector de campos de formulario RF-DETR y los modelos móviles de PaddleOCR PP-OCRv4.

La relevancia del paquete es de ingeniería más que de investigación: permite ejecutar un pipeline documental completo sobre ONNX Runtime sin dependencia de Python, con exportaciones verificadas contra las implementaciones originales de PyTorch (coincidencia token a token en fp32 y diferencias mínimas en fp16 e int4). El repositorio ocupa 24 GB en total, aunque la descarga recomendada para conversión de PDF es de solo 2,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: SAM + encoder Qwen2 + decoder transformer de 12 capas con MoE (DeepSeek-OCR-2); transformer encoder-decoder (OPUS-MT); EfficientNet-B3 (clasificador de fuentes); RF-DETR Medium (deteccion de campos); DBNet + CTC (PP-OCRv4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el decoder MoE se evalua de forma densa, enmascarado a los 6 expertos superiores) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (decoder) + int8 (encoder visual) via ONNX Runtime MatMulNBits; fp16; fp32 |
| Idiomas soportados | no disponible en la model card; por componentes: OPUS-MT es espanol-ingles, PP-OCRv4 cubre latin, chino e ingles |
| Licencia | Apache-2.0 (global del repo); font-classify bajo MIT |
| Formato de pesos | ONNX (.onnx con pesos externos en .onnx.data), tokenizer.json, config.json, SentencePiece (.spm) |

## Arquitectura y entrenamiento

El autor no ha entrenado ni ajustado ningún modelo. Cada carpeta es una conversión de formato de pesos originales o una copia literal. DeepSeek-OCR-2 se descompone en cuatro grafos ONNX: dos etapas SAM para la vista completa de página y para los mosaicos (1024 y 768), un codificador visual basado en Qwen2 con su proyector, y un decodificador que integra embedding de tokens, fusión de características de imagen, 12 capas con caché de clave/valor y la cabeza de salida. El enrutamiento mixture-of-experts se evalúa de forma densa (todos los expertos, enmascarados a los 6 superiores), lo que reproduce el resultado del enrutamiento disperso original a costa de más cómputo.

La validación de las exportaciones está documentada: en una página de prueba, el export fp32 reprodujo la salida de PyTorch token a token; el fp16 generó el mismo texto con dos coordenadas de caja delimitadora desviadas en 1 unidad. La variante int4 almacena los pesos del decodificador en 4 bits y los del codificador visual en 8 bits, dejando los dos grafos SAM sin cambios; en cuatro páginas de prueba el texto coincidió con el modelo fp16 salvo diferencias de formato menores. OPUS-MT se exporta como encoder y decoder sin caché (el decoder se reejecuta en cada paso), con los SentencePiece y vocab.json originales, y sus logits coinciden con PyTorch dentro de 1e-5. FFDetr se exportó con RF-DETR 1.12 a su resolución de entrenamiento de 1024 x 1024, y en la página 1 del formulario IRS W-9 encuentra los mismos 25 campos que el modelo PyTorch.

## Capacidades

- Conversión de PDF a Markdown con reconocimiento de estructura y layout, incluyendo coordenadas de cajas delimitadoras.
- Traducción español-inglés de documentos preservando el formato del PDF original.
- Identificación de tipografías sobre imágenes de 320 x 320 entre unas 3.470 familias de Google Fonts.
- Detección de campos de formulario en tres clases: caja de texto, botón de opción y firma (300 cajas por página con logits de clase).
- Detección y reconocimiento de texto en páginas escaneadas (DBNet + CTC), con clasificador de orientación a 0 o 180 grados y extracción de cajas por palabra a partir de los timesteps del reconocedor.
- Ejecución íntegra sobre ONNX Runtime en C++, sin Python en tiempo de inferencia.
- Funcionamiento en CPU o GPU según la variante (int4 apta para CPU; fp16 orientada a GPU).

## Casos de uso

- Digitalización de archivos PDF a Markdown para bases de conocimiento: la variante int4 (2,9 GB) permite procesar documentos página a página en CPU, generando Markdown con estructura y coordenadas para pipelines de RAG o documentación técnica.
- Traducción de documentación en español a inglés sin perder maquetación: el comando `translate` usa OPUS-MT para reescribir el PDF en el mismo sitio, útil para publicar manuales bilingües manteniendo el diseño original.
- Rellenado automatizado de formularios administrativos: FFDetr detecta cajas de texto, botones y firmas en formularios como el IRS W-9, permitiendo generar versiones rellenables o validar la estructura antes de un proceso de captura.
- Auditoría de identidad visual de marca: el clasificador de fuentes identifica la tipografía de una captura o cartel contra el catálogo de Google Fonts, útil para equipos de diseño que revisan materiales de terceros.
- Extracción de texto de libros escaneados: PP-OCRv4 con el reconocedor inglés y el clasificador de orientación recupera líneas y palabras con sus cajas, adecuado para digitalizar escaneos sin capa de texto.
- Procesamiento por lotes en servidores sin entorno Python: al ejecutarse sobre ONNX Runtime desde una CLI en C++, el pipeline se puede integrar en contenedores mínimos, cron jobs o servicios internos con dependencias reducidas.
- Verificación de conversiones en producción: las variantes fp32, fp16 e int4 permiten elegir el equilibrio entre fidelidad y velocidad; fp16 alcanza unos 80 tokens por segundo en una RTX 4090 frente a unos 50 del int4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta comparaciones de fidelidad entre exportaciones: coincidencia token a token de fp32 con PyTorch en una página de prueba, diferencias de dos coordenadas en fp16, y coincidencia de texto con diferencias de formato en int4 sobre cuatro páginas. Como dato de throughput, el autor indica aproximadamente 50 tokens por segundo para int4 y 80 para fp16 en una RTX 4090.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, la variante int4 ocupa 2,9 GB, fp16 6,6 GB y fp32 13 GB en disco, sin contar activaciones ni caché de clave/valor.
- GPU recomendadas: RTX 4090 para fp16 (unos 80 tokens por segundo según el autor); A100 o H100 para mayor concurrencia, aunque no hay cifras publicadas.
- Cabe en GPU de consumo: sí, la variante int4 en GPUs con 4-6 GB de VRAM y fp16 en GPUs de 8-12 GB; int4 también está pensada para CPU.
- Opciones de despliegue: ONNX Runtime (requisito del paquete), a través de la CLI doctool; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo el dato de 50 frente a 80 tokens por segundo en RTX 4090 (int4 frente a fp16); el resto de componentes no tiene cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| doctool-models (DeepSeek-OCR-2 ONNX) | no disponible | no disponible | Apache-2.0 | ONNX | Pipeline documental completo en C++; verificado contra PyTorch |
| deepseek-ai/DeepSeek-OCR-2 (original) | no disponible | no disponible | Apache-2.0 | safetensors (PyTorch) | Requiere Python y PyTorch; referencia de fidelidad del export |
| PaddleOCR PP-OCRv4 | no disponible | no aplica | Apache-2.0 | ONNX / Paddle | Solo detección y reconocimiento de texto, sin conversión a Markdown |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | Apache-2.0 | safetensors / ONNX | Traducción es-en incluida en el paquete; alternativa ligera y específica |

La comparativa con modelos de la misma categoría (conversión de PDF a Markdown multimodal) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor no ha entrenado los modelos: cualquier sesgo o error de los pesos originales se hereda sin cambios.
- El decoder MoE se evalúa de forma densa, lo que incrementa el coste computacional respecto al enrutamiento disperso original aunque preserve el resultado.
- La variante int4 decodifica más despacio que fp16 en GPU (50 frente a 80 tokens por segundo) y puede introducir diferencias de formato en el texto.
- La traducción cubre únicamente español-inglés; no hay otros pares de idiomas en el paquete.
- El reconocedor inglés de PP-OCRv4 está limitado al alfabeto latino; para chino hay que usar el modelo `ch_PP-OCRv4_rec_infer.onnx`.
- FFDetr solo tiene entrenadas tres clases (texto, botón, firma); el resto de logits no son clases válidas.
- La licencia global es Apache-2.0, pero font-classify es MIT y cada carpeta conserva la licencia de su autor original: conviene revisarlas por separado antes de uso comercial.
- El repositorio pesa 24 GB; hay que descargar carpetas completas y mantener los nombres de archivo, ya que cada `.onnx` carga pesos del `.onnx.data` adyacente.
- No se documentan límites de contexto ni comportamiento multilingüe del componente DeepSeek-OCR-2 en esta model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/baker76/doctool-models
- DeepSeek-OCR-2 original: https://huggingface.co/deepseek-ai/DeepSeek-OCR-2
- Helsinki-NLP/opus-mt-es-en: https://huggingface.co/Helsinki-NLP/opus-mt-es-en
- storia/font-classify-onnx: https://huggingface.co/storia/font-classify-onnx
- Repositorio de entrenamiento de font-classify: https://github.com/Storia-AI/font-classify
- jbarrow/FFDetr: https://huggingface.co/jbarrow/FFDetr
- Dataset CommonForms: https://huggingface.co/datasets/jbarrow/CommonForms
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- RapidOCR en ModelScope: https://www.modelscope.cn/models/RapidAI/RapidOCR
