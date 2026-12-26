# loay/pg-ocr-khmer-v1

## Resumen

PG-OCR Khmer v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura jemer (camboyana), desarrollado por el autor independiente loay como parte de su proyecto Pretty Good OCR (PG-OCR). El modelo resuelve el reconocimiento de texto impreso y escaneado en jemer, con especial atención a las consonantes subíndice apiladas (coeng) y al material de archivo, un escenario historicamente mal cubierto por los motores OCR generalistas.

Tecnicamente es un modelo CTC de aproximadamente 18 millones de parámetros, distribuido en formato ONNX y diseñado para ejecutarse íntegramente en CPU con onnxruntime, sin dependencia de PyTorch ni de GPU. Cuenta con un vocabulario de 351 clases, entrada de altura fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles, y se acompaña de un léxico opcional de frecuencias de superficie para remuestreo beam de CTC.

Su relevancia actual radica en la combinación de coste de despliegue mínimo (21,54 MB en INT8, 32 ms por línea en CPU) con una precisión medida muy superior a Tesseract y OCRia-nano en páginas jemeres de archivo, además de integrarse con un runtime compartido que aporta segmentación de layout, extracción de tablas HTML y enrutado de páginas difíciles hacia modelos VLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para OCR de líneas de texto (image-to-text); arquitectura interna no detallada en la información disponible |
| Parametros totales | ~18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen con altura fija de 80 px y anchura dinámica de hasta 2048 px |
| Tipos de cuantizacion | INT8 (model_int8.onnx, recomendado) y FP16 (model_fp16.onnx) |
| Idiomas soportados | Jemer (km) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (onnxruntime); incluye vocab.json, config.json y surface_freq.tsv.gz |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas basado en CTC (Connectionist Temporal Classification) con 351 clases de salida, entrenado para decodificar texto impreso en escritura jemer, incluyendo consonantes subíndice (coeng) apiladas. Se distribuye en dos precisiones: INT8, con ~18 M de parámetros y 21,54 MB, y FP16, con 34,26 MB. La salida se apoya en un léxico opcional de frecuencias de superficie (surface_freq.tsv.gz, 0,49 MB) para realizar beam rescoring sobre las probabilidades CTC y reducir errores de carácter.

No se dispone en la información proporcionada de detalles sobre el número de tokens o páginas de entrenamiento, la composición del dataset, ni sobre el uso de técnicas como RLHF o DPO, que en un modelo CTC de este tipo no serían el mecanismo habitual. El modelo forma parte de un ecosistema mayor: el runtime compartido loay/pg-ocr-shared-v1 añade detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX, y un enrutador CPU-a-VLM que emite indicadores de calidad de página (no_text, is_handwritten, hard_page_recommend_vlm) en torno a 7 ms por página.

## Capacidades

- Reconocimiento de texto impreso en jemer (km) sobre recortes de línea o páginas completas en modo línea o modo página.
- Decodificación precisa de consonantes subíndice jemeres (coeng) con 351 clases, con una reducción del CER micro de 2,6 a 3,3 veces frente a Tesseract y OCRia-nano según la model card.
- Salida estructurada de página completa en Markdown, con tablas HTML y fórmulas LaTeX cuando se combina con el runtime compartido loay/pg-ocr-shared-v1.
- Enrutado de calidad de página en CPU (page_flags: no_text, is_handwritten, hard_page_recommend_vlm) para descartar páginas vacías y escalar páginas manuscritas o muy degradadas a un VLM.
- Rescorado opcional de la decodificación CTC mediante léxico de frecuencias.
- Ejecución pura en CPU con onnxruntime, sin PyTorch, CUDA ni GPU.
- Interfaz de línea de comandos (infer.py, con modos line y page y salida JSON) y API de Python (OnnxLineReader).
- No soporta tool calling, ni razonamiento de agentes, ni visión general fuera del reconocimiento de texto.

## Casos de uso

- Digitalización de archivos y colecciones jemeres: el modelo procesa escaneos de libros y documentos impresos en CPU a 32 ms por línea, lo que permite digitalizar grandes volúmenes sin infraestructura GPU y con un CER relativo mediano del 1,32% en el conjunto de evaluación.
- Reconocimiento de textos con consonantes coeng apiladas: en vocabulario jemer, las consonantes subíndice son un punto débil habitual de los OCR generalistas; el modelo las cubre explícitamente con 351 clases, lo que reduce el CER micro hasta 3,3 veces frente a Tesseract.
- Extracción de tablas y fórmulas en documentos administrativos: combinado con loay/pg-ocr-shared-v1, el flujo en modo página devuelve Markdown con tablas HTML y fórmulas LaTeX, útil para ingesta de informes y formularios escaneados.
- Enrutado híbrido CPU/VLM en pipelines de OCR: los indicadores page_flags permiten saltar páginas en blanco y reclasificar páginas manuscritas o muy deterioradas hacia un VLM, de modo que solo el 5-10% de las páginas más difíciles consume GPU.
- Búsqueda y recuperación documental en corpus jemeres: el texto reconocido puede indexarse en un motor de búsqueda para habilitar consultas sobre archivos digitalizados previamente inaccesibles.
- Despliegue en edge o entornos sin GPU: con 21,54 MB en INT8 y onnxruntime, el modelo cabe en portátiles, servidores pequeños o contenedores ligeros, lo que encaja en proyectos de digitalización con presupuesto computacional limitado.
- Corrección asistida de OCR heredado: el léxico surface_freq.tsv.gz permite rescoring beam de CTC sobre salidas existentes, mejorando transcripciones sin cambiar el motor base.

## Benchmarks y rendimiento

Resultados publicados en la model card para jemer sobre un conjunto de 266 líneas, en CPU:

| Benchmark | Modelo / Motor | CER rel. mediano ↓ | CER rel. micro / medio ↓ | CER estricto ↓ | WER | Velocidad |
|---|---:|---:|---:|---:|---:|---:|
| Khmer (n=266 líneas) | PG-OCR Khmer v1 (INT8 + léxico, CPU) | 1,32% | 4,77% | 6,05% | 29,8% | 32 ms/línea |
| Khmer (n=266 líneas) | Tesseract-5.5.0 (CPU) | 7,26% | 12,59% | 14,16% | 51,9% | 610 ms/línea |
| Khmer (n=266 líneas) | OCRia-nano-1.5.2 (CPU) | 10,69% | 15,57% | 17,20% | 57,1% | 110 ms/línea |

No consta en la información proporcionada latencia del enrutador más allá de los ~7 ms por página indicados en la model card.

## Requisitos de hardware

- Inferencia en CPU exclusivamente: no requiere GPU, CUDA ni PyTorch; basta onnxruntime.
- Huella de disco: 21,54 MB (INT8) o 34,26 MB (FP16), más vocab.json, config.json y, si se usa, surface_freq.tsv.gz (0,49 MB).
- RAM estimada: no disponible con exactitud; por tamaño del modelo (7,79 M de parámetros) cabe holgadamente en cualquier equipo con unos pocos cientos de MB libres para el runtime y el motor de解码.
- GPUs recomendadas: no aplica; el diseño es CPU-first. Cualquier GPU compatible con onnxruntime serviría, pero no es el escenario objetivo.
- Cabe en GPU de consumo y en CPU de consumo: sí, en ambos casos; no hay dependencia de VRAM.
- Opciones de despliegue: onnxruntime (Python, incluida la librería onnxruntime o la API OnnxLineReader), infer.py por línea de comandos, y despliegue servidor mediante FastAPI o similar envolviendo la API Python. El runtime compartido loay/pg-ocr-shared-v1 se integra mediante --shared-dir, la variable PG_OCR_SHARED_DIR, directorio hermano o descarga vía huggingface_hub.
- Rendimiento: 32 ms por línea en CPU con INT8 y rescoring con léxico; enrutador de calidad de página a ~7 ms por página.
- Latencia y throughput para FP16: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idiomas | CER micro rel. (khmer) | Velocidad CPU | Licencia |
|---|---|---|---|---|---|---|
| PG-OCR Khmer v1 | CTC + ONNX | ~18 M | Jemer (km) | 4,77% | 32 ms/línea | Apache-2.0 |
| Tesseract 5.5.0 | OCR clásico | No disponible | Multilingüe (incluye km) | 12,59% | 610 ms/línea | Apache-2.0 |
| OCRia-nano-1.5.2 | OCR ligero | No disponible | No disponible | 15,57% | 110 ms/línea | No disponible |

PG-OCR Khmer v1 supera a Tesseract 5.5.0 y a OCRia-nano-1.5.2 en CER relativo y WER sobre el conjunto de evaluación de la model card, con una latencia por línea entre 3 y 19 veces menor. Frente a VLMs de 1B-5B parámetros en GPU, la propia model card reconoce que estos pueden superar a un CTC puro en CPU en páginas severamente degradadas donde el contexto semántico ayuda a reconstruir tinta ausente; no se publican cifras comparativas directas frente a esos VLMs.

## Limitaciones y advertencias

- El modelo está diseñado para texto impreso, escaneos de archivo y documentos estructurados; no es apto para escritura manual cursiva libre.
- Es monolingüe (jemer); no reconoce otros idiomas aunque aparezcan en la página.
- En páginas muy degradadas, manuscritas o de revistas ornamentadas, los VLM de 1B-5B en GPU pueden obtener mejores resultados; el diseño prevé escalar esas páginas mediante los indicadores is_handwritten y hard_page_recommend_vlm.
- Riesgo de alucinación bajo en un modelo CTC (no generativo), pero los errores de reconocimiento en coeng y diacríticos pueden producir tokens inexistentes que requieren validación léxica.
- No se publican datos sobre sesgos ni sobre diversidad del conjunto de entrenamiento.
- Licencia Apache-2.0: permite uso comercial y modificación, con obligación de conservar avisos de copyright y licencia; no prevé cláusulas de uso restringido adicionales en la información disponible.
- El proyecto es personal e independiente, sin benchmarks oficiales de terceros; los números proceden de la model card del autor y deberían validarse en el corpus concreto de producción.
- Se recomienda fijar la semilla y la construcción del dataset de referencia para comparar resultados de versión en versión, ya que la versión actual es v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-khmer-v1
- Perfil del autor: https://huggingface.co/loay
- Runtime compartido PG-OCR: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe PG-OCR: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección Open Vision, Layout & OCR Models: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
