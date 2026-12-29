# loay/pg-ocr-bengali-v1

## Resumen

PG-OCR Bengali v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en bengalí (bangla), desarrollado por el usuario loay como parte del proyecto personal Pretty Good OCR (PG-OCR). Se distribuye en formato ONNX y está diseñado para ejecutarse íntegramente en CPU mediante `onnxruntime`, sin necesidad de PyTorch, CUDA ni GPU. El modelo ocupa apenas 21,54 MB en su variante INT8 y procesa una página completa en 0,47 s/pg en CPU.

El modelo resuelve la digitalización de libros impresos, escaneos de archivo y documentos estructurados en bengalí, un idioma con una ortografía compleja (conjuntos consonánticos o juktakkhor, matras y numerales propios) donde los motores genéricos como Tesseract cometen errores elevados. Según la model card, alcanza un CER mediano relativo del 1,10 % y un CER micro del 3,45 % en un conjunto de 80 páginas, frente al 9,86 % y 21,04 % de Tesseract 5.5.0.

Su relevancia actual radica en combinar precisión alta con un coste computacional mínimo: se integra con el runtime compartido `loay/pg-ocr-shared-v1` para detección de líneas, segmentación de layout, orden de lectura, extracción de tablas HTML y fórmulas LaTeX, e incluye un router CPU-to-VLM que emite flags de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página para derivar solo las páginas más difíciles a un VLM mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para reconocimiento de líneas de texto (image-to-text), inferencia en ONNX Runtime; entrada con altura fija H=80 y ancho dinámico hasta 2048 px |
| Parametros totales | Aproximadamente 18M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de imagen de hasta 2048 px de ancho y H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`, 21,54 MB, opción recomendada) y FP16 (`model_fp16.onnx`, 34,25 MB) |
| Idiomas soportados | Bengalí (bangla, código `bn`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`); vocabulario en `vocab.json` (336 clases) y configuración en `config.json` |

## Arquitectura y entrenamiento

PG-OCR Bengali v1 es un modelo de reconocimiento de texto basado en CTC (Connectionist Temporal Classification) que opera sobre recortes de línea con altura fija de 80 píxeles y ancho dinámico de hasta 2048 píxeles. El vocabulario comprende 336 clases, suficiente para cubrir el alfabeto bengalí, los conjuntos consonánticos, las matras y los numerales. El modelo se exporta a ONNX en dos precisiones (INT8 y FP16) y se ejecuta con `onnxruntime` puro, sin dependencias de PyTorch.

El modelo forma parte de un pipeline más amplio junto a `loay/pg-ocr-shared-v1`, que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y conversión de fórmulas matemáticas a LaTeX. Además, el runtime compartido incluye un router CPU-to-VLM que clasifica cada página en unos 7 ms mediante los flags `no_text`, `is_handwritten` y `hard_page_recommend_vlm`, permitiendo escalar solo el 5-10 % de páginas más difíciles a un VLM mayor. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso en bengalí (bangla) sobre recortes de línea y páginas completas.
- Preservación de conjuntos consonánticos (juktakkhor), matras y numerales bengalíes.
- Procesamiento de página completa con salida estructurada en Markdown, tablas HTML y fórmulas LaTeX cuando se combina con el runtime compartido.
- Router de calidad de página integrado (`page_flags`) con detección de páginas sin texto, manuscritas o que requieren VLM.
- Inferencia pura en CPU con `onnxruntime`, sin GPU ni frameworks de deep learning pesados.
- Salida en JSON estructurado con flags de página y latencia.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo especializado exclusivamente en OCR.

## Casos de uso

- Digitalización de libros impresos en bengalí: el modelo procesa páginas completas en 0,47 s/pg en CPU y produce Markdown con orden de lectura reconstruido, adecuado para corpus de investigación y bibliotecas digitales.
- Archivo y preservación documental: la combinación de bajo coste computacional y CER mediano del 1,10 % permite procesar grandes volúmenes de escaneos históricos en infraestructura sin GPU.
- Extracción de tablas de documentos administrativos: mediante el runtime compartido se obtienen tablas en HTML a partir de formularios y registros impresos en bengalí.
- Pipeline híbrido CPU-VLM para manuscritos: el router `page_flags` identifica páginas manuscritas o dañadas en unos 7 ms y solo esas se derivan a un VLM, reduciendo el coste total de procesamiento.
- Digitalización de publicaciones con fórmulas matemáticas: el runtime compartido convierte fórmulas a LaTeX, útil para textos técnicos y académicos en bengalí.
- Procesamiento en dispositivos sin GPU: al requerir solo `onnxruntime` y 21,54 MB en INT8, puede desplegarse en servidores modestos, portátiles o entornos embebidos.
- Indexación y búsqueda de documentos escaneados: la salida JSON estructurada con flags de página facilita la ingesta automatizada en sistemas de recuperación documental.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de 80 páginas en bengalí, inferencia en CPU):

| Modelo / motor | CER mediano rel. ↓ | CER micro / medio rel. ↓ | CER estricto ↓ | WER | Velocidad |
|---|---:|---:|---:|---:|---:|
| PG-OCR Bengali v1 (INT8, CPU) | 1,10 % | 3,45 % | 4,32 % | 12,5 % | 0,47 s/pg |
| OCRia-nano-1.5.2 (CPU) | 5,19 % | 13,97 % | 14,92 % | 29,4 % | 0,86 s/pg |
| Tesseract-5.5.0 (CPU) | 9,86 % | 21,04 % | 22,00 % | 41,8 % | 0,58 s/pg |

Según la model card, el error es 4 veces menor que OCRia-nano-1.5.2 y 6 veces menor que Tesseract en CER mediano. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K), que no aplican a un modelo OCR.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para inferencia exclusiva en CPU.
- GPU recomendadas: no requiere GPU. Funciona en cualquier CPU estándar con `onnxruntime`.
- Modelo INT8 de 21,54 MB y FP16 de 34,25 MB; el repositorio completo ocupa 0,1 GB, por lo que cabe en cualquier equipo.
- Opciones de despliegue: `onnxruntime` (biblioteca declarada), con script `infer.py` para línea, página y salida JSON. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,47 s/pg en CPU para páginas completas y aproximadamente 7 ms/pg para el router de calidad de página.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | CER mediano rel. (bengalí) | Velocidad CPU | Licencia |
|---|---|---|---:|---:|---|
| PG-OCR Bengali v1 | OCR CTC ONNX | ~18M params (21,54 MB INT8) | 1,10 % | 0,47 s/pg | Apache-2.0 |
| OCRia-nano-1.5.2 | OCR CPU | No disponible | 5,19 % | 0,86 s/pg | No disponible |
| Tesseract-5.5.0 | OCR clásico | No disponible | 9,86 % | 0,58 s/pg | Apache-2.0 |
| VLMs GPU de 1B-5B | Vision-language | 1B-5B params | No disponible | Requiere GPU | Variable |

La model card señala que los VLMs GPU de 1B-5B pueden superar a los modelos CTC puros en CPU en páginas gravemente degradadas donde el contexto semántico profundo ayuda a resolver tinta faltante.

## Limitaciones y advertencias

- Enfocado a texto impreso, escaneos de archivo y documentos estructurados; no está pensado para escritura manuscrita cursiva libre.
- El modelo solo cubre bengalí (`bn`); no reconoce otros idiomas.
- En páginas muy degradadas, los VLMs GPU de 1B-5B pueden obtener mejores resultados que este modelo CTC en CPU.
- Riesgo de alucinación no documentado en OCR, pero el CTC puede producir caracteres espurios en regiones dañadas o con ruido.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- Es un proyecto personal independiente; no hay garantías de soporte ni mantenimiento continuado.
- La precisión del pipeline de página completa depende del runtime compartido `loay/pg-ocr-shared-v1`, que debe descargarse o referenciarse por separado.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-bengali-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Perfil del autor: https://huggingface.co/loay
