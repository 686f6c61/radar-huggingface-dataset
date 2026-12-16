# litert-community/Unlimited-OCR-2

## Resumen

Unlimited-OCR-2 es un modelo de vision-lenguaje especializado en parsing de documentos, desarrollado originalmente por Baidu (publicado el 27 de octubre de 2026) y convertido a LiteRT-LM por la comunidad litert-community para su ejecución en dispositivos (on-device). El modelo combina un codificador visual DeepEncoder (SAM ViT-B + CLIP-L con proyector, 401M parámetros) con un decodificador de texto DeepSeek-V2 de 12 capas y 2.9B parámetros, lo que da un total de 3.3B parámetros. Su salida no es texto plano, sino una representación estructurada de la página: bloques de layout con etiqueta (`title`, `text`, `table`, `equation`, etc.), caja delimitadora y contenido (tablas en HTML, fórmulas en LaTeX).

La relevancia de esta conversión radica en que permite ejecutar OCR de documentos complejos completamente en local, sobre hardware de consumo (iPhone, Mac, Android con Snapdragon), sin depender de servicios en la nube. El repositorio ofrece dos ficheros `.litertlm` de ~3.8 GB: una variante "all-experts" que computa los 64 expertos enrutados del decodificador, y una variante para LiteRT-LM 0.20.1 que computa solo los 6 expertos seleccionados por el router por token, reduciendo el coste de inferencia. Cada fichero procesa una página por petición como una vista de 1.024 × 1.024 (273 tokens de imagen).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder DeepEncoder (SAM ViT-B + CLIP-L + proyector) + text decoder DeepSeek-V2 (12 capas, MoE con DASH block-sparse attention) |
| Parametros totales | 3.3B (401M vision encoder + 2.9B text decoder) |
| Parametros activos | 6 de 64 expertos enrutados por token (variante 0.20.1); 2 expertos compartidos; primera capa densa + 11 capas MoE |
| Longitud de contexto | No disponible explícitamente; una página por petición como vista de 1.024 × 1.024 = 273 tokens de imagen |
| Tipos de cuantizacion | int8 (pesos de expertos, capas lineales del decoder, tabla de embeddings); fp16 (vision encoder y proyector); fp32 (activaciones GPU, proyecciones query/key del router DASH y tabla de posiciones) |
| Idiomas soportados | Multilingüe |
| Licencia | MIT |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: `Unlimited-OCR-2_int8_litert-lm-0.20.1.litertlm` (3.79 GB) y `Unlimited-OCR-2_int8.litertlm` (3.81 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de vision-lenguaje en dos etapas. El codificador visual DeepEncoder integra SAM ViT-B y CLIP-L con un proyector que mapea las características visuales al espacio del decodificador. El decodificador de texto es un DeepSeek-V2 de 12 capas: la primera es densa y las 11 restantes son capas de mezcla de expertos (MoE) con 64 expertos enrutados (6 activos por token) y 2 expertos compartidos. La atención es DASH (block-sparse attention): por cada query, un router selecciona 12 bloques de 32 posiciones a los que atender, lo que reduce el coste computacional frente a atención densa.

La conversión a LiteRT-LM mantiene dos ficheros con el mismo checkpoint: la variante "all-experts" computa los 64 expertos enrutados, mientras que la variante para LiteRT-LM 0.20.1 utiliza la operación `moe` de LiteRT para computar solo los 6 expertos seleccionados por token (11 en la firma de decode, 10 en la de prefill), con pesos int8 por experto y fila de salida. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La innovación técnica destacable es la atención block-sparse DASH y la cuantización selectiva int8/fp16/fp32 orientada a inferencia on-device.

## Capacidades

- Parsing de documentos con salida estructurada: bloques de layout con etiqueta (`title`, `text`, `table`, `equation`, etc.), caja delimitadora y contenido.
- Reconocimiento de tablas en formato HTML.
- Reconocimiento de fórmulas matemáticas en formato LaTeX.
- Comprensión de imágenes de documentos (visión-lenguaje, pipeline `image-text-to-text`).
- Capacidades multilingües.
- Ejecución on-device en LiteRT-LM (GPU Metal en iPhone/Mac, CPU/GPU en Android Snapdragon).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos en móvil: el modelo lee una página por petición y devuelve bloques estructurados con etiquetas y cajas, adecuado para apps de contabilidad que necesitan extraer líneas de tabla en HTML sin conexión.
- Extracción de tablas de informes financieros: la salida de tablas en HTML permite integrar directamente el resultado en pipelines de análisis de datos, evitando post-procesado manual.
- Conversión de artículos científicos a Markdown/LaTeX: el reconocimiento de fórmulas como LaTeX y de bloques `equation` facilita la reindexación de papers para motores de búsqueda o bases de conocimiento.
- Accesibilidad en dispositivos: lectura de documentos en un iPhone o Mac sin enviar datos a la nube, útil para usuarios con discapacidad visual o para entornos con requisitos de privacidad.
- Procesamiento de documentos confidenciales en local: al ejecutarse on-device con licencia MIT, permite OCR de contratos o historiales clínicos sin salida de datos del dispositivo.
- Digitalización de formularios en Android con Snapdragon: la variante all-experts funciona en CPU de Galaxy S26 (19–25 s por página), adecuada para apps de campo que capturan formularios en papel.
- Pipeline de ingesta documental en Mac: con GPU Metal alcanza 98–99 tok/s (18/19 tests superados), viable para lotes moderados de digitalización en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de rendimiento reportados por el autor son de latencia y tasa de acierto en pruebas propias:

| Escenario | Hardware | Resultado |
|---|---|---|
| Lectura de una página (fichero 0.20.1) | iPhone 18 Pro, GPU Metal | 6,59 s (mediana de peticiones en caliente, con creación del motor incluida) |
| Lectura de una página (fichero all-experts) | iPhone 18 Pro, GPU Metal | 12,45 s |
| Lectura de una página (all-experts) | Galaxy S26, CPU | 19–25 s |
| Lectura de una página (all-experts) | Galaxy S26, decoder en GPU | 25–31 s |
| Decodificación (all-experts) | Mac, GPU | 98–99 tok/s; 18/19 tests superados |
| Decodificación (all-experts) | Mac, CPU | 55–56 tok/s; 17/19 tests superados |

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros pesan 3,79 GB y 3,81 GB; el modelo completo requiere al menos ~4 GB de memoria disponible para pesos, más overhead del runtime. En Galaxy S26 con decoder y vision encoder en GPU la memoria disponible cayó a 0,82 GiB y el proceso se detuvo.
- GPU recomendadas: GPU Metal en iPhone 18 Pro y Mac M4 Max; GPU de Snapdragon Galaxy S26 (con el fichero all-experts); CPU de Galaxy S26 e iPhone.
- Compatibilidad con GPU de consumo: no se documenta soporte en RTX 4090, A100 ni H100; el runtime objetivo es LiteRT-LM en dispositivos móviles y Mac.
- Opciones de despliegue: LiteRT-LM (>=0.20.1 para el fichero 0.20.1; 0.20.0 o anterior para el fichero all-experts), con el script `ocr_unlimited.py`. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (6,59 s/página en iPhone 18 Pro GPU; 98–99 tok/s en Mac GPU).
- Advertencia de memoria: en Pixel 8a (8 GB Android) no se pudo ejecutar una build anterior a velocidad usable.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo base es `baidu/Unlimited-OCR-2` (mismo checkpoint, sin conversión a LiteRT-LM y con capacidad de leer varias páginas por petición); esta conversión sacrifica el procesamiento multi-página por petición a cambio de ejecución on-device.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| litert-community/Unlimited-OCR-2 | 3.3B (401M vision + 2.9B decoder) | 1 página por petición (273 tokens de imagen) | MIT | LiteRT-LM on-device |
| baidu/Unlimited-OCR-2 | 3.3B | Multi-página por petición | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Cada fichero procesa una sola página por petición (vista de 1.024 × 1.024), a diferencia del modelo original que admite multi-página.
- La variante 0.20.1 falla en LiteRT-LM 0.19.0 (Linux x86-64, CPU) porque el runtime reporta la operación `moe` como stub; no se probó LiteRT-LM 0.20.0.
- En Galaxy S26 con decoder y vision encoder ambos en GPU, la memoria disponible cae a 0,82 GiB y el proceso se detiene; con vision encoder en CPU y decoder en GPU se pierden el recibo y la página de ecuaciones densas que la CPU sí lee correctamente.
- En iPhone 18 Pro, GPU y CPU fallan en fotos distintas (GPU falla en el recibo; CPU falla en el formulario).
- En Pixel 8a (8 GB Android) no se pudo ejecutar una build anterior a velocidad usable.
- Riesgo de alucinación en OCR no cuantificado en la información disponible; la salida estructurada (HTML/LaTeX) puede requerir validación en producción.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones adicionales documentadas.
- El modelo está orientado a documentos; no se documentan capacidades fuera de OCR/parsing.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/Unlimited-OCR-2
- Modelo base: https://huggingface.co/baidu/Unlimited-OCR-2
- Repositorio de conversión hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Script de inferencia: https://github.com/john-rocky/hf-to-litertlm/blob/main/unlimitedocr2_work/ocr_unlimited.py
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
