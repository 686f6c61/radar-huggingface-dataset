# m92/rapidocr-pp-ocrv6-medium-onnx

## Resumen

Este repositorio es un espejo (mirror) no modificado de los modelos ONNX de la familia PP-OCRv6 en su variante medium, publicados originalmente por RapidAI / RapidOCR a partir de la tecnología de PaddleOCR. El paquete reúne tres artefactos: un detector de texto basado en DBNet (`PP-OCRv6_det_medium.onnx`, 59,24 MB), un reconocedor CTC (`PP-OCRv6_rec_medium.onnx`, 73,08 MB) con diccionario embebido de 18.708 entradas, y un clasificador opcional de orientación de línea de texto (`ch_PP-LCNet_x1_0_textline_ori_cls_server.onnx`, 6,46 MB) procedente de PP-OCRv5.

El objetivo es permitir descargas fiables desde Hugging Face de ficheros que en origen se alojan en ModelScope, un aspecto crítico para pipelines de CI/CD y despliegues en contenedores fuera de China. Los pesos son byte a byte idénticos a los publicados por RapidAI en la versión 3.9.2, verificables mediante los ficheros `checksums.sha256` y `parity_report.json` incluidos en el repositorio.

Es relevante porque representa el tier de mayor precisión dentro de PP-OCRv6 para OCR multilingüe (más de 50 idiomas según la model card), con inferencia en CPU vía ONNX Runtime y sin necesidad de diccionarios externos. El coste es un rendering lento en CPU: la prueba de humo reportada tarda 37,85 segundos por página en un único hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet + reconocedor CTC + clasificador de orientación LCNet (pipeline OCR de tres etapas) |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para OCR; entrada de imagen con `Det.limit_side_len=960` por defecto y clasificador con entrada `[N, 3, 80, 160]`) |
| Tipos de cuantizacion | No disponible en la información proporcionada (solo ficheros ONNX en precisión original) |
| Idiomas soportados | Multilingüe, más de 50 idiomas según la model card; diccionario embebido de 18.708 entradas y 37.415 caracteres |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime en Python, Rust, C#, Go) |

## Arquitectura y entrenamiento

El pipeline sigue el esquema clásico de PaddleOCR: un detector de cajas de texto basado en DBNet (`PP-OCRv6_det_medium.onnx`), un reconocedor de secuencia con pérdida CTC (`PP-OCRv6_rec_medium.onnx`) que incrusta el diccionario de caracteres en los metadatos ONNX bajo `custom_metadata_map["character"]`, y un clasificador opcional de orientación de línea de texto (`ch_PP-LCNet_x1_0_textline_ori_cls_server.onnx`, variante server de PP-OCRv5 con backbone LCNet x1.0). Los preprocesados y postprocesados de DBNet y CTC se delegan a la librería `rapidocr` o deben implementarse manualmente si se usa ONNX Runtime en crudo.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO. En este repositorio no se ha entrenado ni modificado ningún peso: se trata de un espejo de los ficheros ONNX originales de `RapidAI/RapidOCR` v3.9.2. Como innovación práctica destacable, el reconocedor es autocontenido (no requiere fichero de diccionario externo) y el clasificador de orientación emplea una forma de entrada distinta a la de PP-OCRv4 (`[N, 3, 80, 160]` frente a `[N, 3, 48, 192]`), lo que obliga a configurar `Cls.ocr_version = OCRVersion.PPOCRV5` cuando se activa `use_cls=True`.

## Capacidades

- Detección de regiones de texto en imágenes de página completa mediante DBNet.
- Reconocimiento de texto multilingüe (más de 50 idiomas) con más de 18.700 entradas de diccionario embebidas.
- Clasificación opcional de orientación de línea de texto para corregir líneas invertidas (`use_cls=True`).
- Extracción de texto de PDF e imágenes (con soporte de documentos con capa de texto invisible, como el fixture `invisible_text_layer.pdf` de la prueba de humo).
- Ejecución en CPU con ONNX Runtime; también admite otros execution providers como GPU u OpenVINO.
- Integración directa con `rapidocr`, y uso standalone con ONNX Runtime si se implementan pre/postprocesado.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de visión especializado en OCR.
- No dispone de capacidades de generación de texto libre, visión generalista ni audio.

## Casos de uso

- Digitalización de archivo y escaneo masivo: procesar lotes de PDF escaneados con el pipeline det+rec y obtener texto indexable; la variante medium es adecuada cuando prima la precisión sobre el rendimiento y se dispone de GPU u OpenVINO.
- Pipeline CI/CD de descarga de modelos: usar este espejo para fijar versiones verificables por SHA-256 en builds reproducibles sin depender de ModelScope, con `sha256sum -c checksums.sha256` como gate de integridad.
- Extracción de texto en documentos con capa de texto invisible: el caso `invisible_text_layer.pdf` de la prueba de humo demuestra que el modelo recupera texto renderizado visualmente aunque el PDF contenga metadatos de texto no visibles, útil en verificación de documentos.
- Procesamiento de documentos corporativos multilingües: la cobertura de más de 50 idiomas y el diccionario de 18.708 entradas permiten gestionar facturas, contratos y formularios en varios idiomas con un único pipeline.
- Integración en aplicaciones de escritorio o servidores sin GPU: al ejecutarse con ONNX Runtime en CPU (Rust, C#, Go, Python), puede embeberse en herramientas on-premise que no pueden depender de CUDA.
- Preprocesado para pipelines de RAG y búsqueda documental: convertir PDFs e imágenes a texto antes de chunking e indexación semántica, con scores de confianza por línea (ejemplo: 0,9783 en el smoke test) para filtrar extracciones dudosas.
- Captura de pantalla y accesibilidad: reconocer texto en capturas o interfaces para transcripción o lectura asistida, con el clasificador de orientación activado en caso de líneas rotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K o equivalentes de OCR como ICDAR) en la información disponible. Los únicos datos de rendimiento incluidos son los de la prueba de humo:

| Metrica | Valor | Contexto |
|---|---|---|
| Latencia (smoke test) | 37.852,10 ms | 1 página, `scale=1.0`, 1 hilo de CPU, `use_cls=True` |
| Cajas detectadas | 1 | fixture `invisible_text_layer.pdf` |
| Caracteres reconocidos | 20 | texto: "Visible heading line" |
| Confianza media | 0,9783 | sobre la línea detectada |
| Integridad | Checksums SHA-256 coincidentes | todos los `.onnx` frente a `checksums.sha256` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los modelos suman 59,24 MB (det) + 73,08 MB (rec) + 6,46 MB (cls) en disco, por lo que el consumo de memoria es reducido y dependiente del tamaño de la imagen de entrada (`Det.limit_side_len=960` por defecto).
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU compatible con ONNX Runtime CUDA execution provider es candidata, pero la model card recomienda GPU u OpenVINO frente al modo CPU.
- Cabe en cualquier GPU de consumo y también en CPU: el repositorio está etiquetado como `cpu-inference` y con una ruta de configuración de 1 a 4 hilos de CPU.
- Opciones de despliegue: `rapidocr` + `onnxruntime` (Python, Rust, C#, Go), ONNX Runtime con CUDA o OpenVINO execution providers. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de OCR ONNX).
- Latencia y throughput estimados: la model card advierte de "decenas de segundos por página" en CPU con 1–4 hilos; el smoke test midió 37,85 s en 1 hilo. No hay throughput estimado en GPU. Para pipelines CPU recomienda la variante `m92/rapidocr-pp-ocrv6-small-onnx`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Idiomas | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| `m92/rapidocr-pp-ocrv6-medium-onnx` (este) | Pipeline OCR ONNX (det+rec+cls) | 59,24 MB det + 73,08 MB rec + 6,46 MB cls | Más de 50 | Apache 2.0 | Tier de mayor precisión de PP-OCRv6; tens de segundos por página en CPU |
| `m92/rapidocr-pp-ocrv6-small-onnx` | Pipeline OCR ONNX | No disponible | No disponible | No disponible | Recomendado por la model card para pipelines en CPU; menor precisión asumida |
| `RapidAI/RapidOCR` (original en ModelScope, v3.9.2) | Pipeline OCR ONNX | Idéntico | Más de 50 | Apache 2.0 | Mismos pesos exactos (este repo es un espejo) |
| `PaddleOCR` PP-OCRv6 (frameworks Paddle) | Pipeline OCR | No disponible | Más de 50 | Apache 2.0 | Mismo origen; requiere runtime Paddle en lugar de ONNX Runtime |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: no incluye entrenamiento adicional, correcciones ni cuantización. La calidad es la de PaddleOCR / RapidOCR v3.9.2.
- Rendimiento en CPU lento: decenas de segundos por página con 1–4 hilos (37,85 s medidos en el smoke test). No apto para servicios de baja latencia en CPU sin GPU u OpenVINO.
- Restricción de configuración del clasificador: al activar `use_cls=True` es obligatorio pasar `"Cls.ocr_version": OCRVersion.PPOCRV5`; RapidOCR ignora `Cls.cls_image_shape` y deriva la forma de entrada `[3, 80, 160]` de esa versión. Configurarlo como PP-OCRv4 provoca errores de forma.
- No es autocontenido respecto al pre/postprocesado: usar directamente con `onnxruntime` exige implementar DBNet y CTC a mano; se recomienda la librería `rapidocr`.
- El repositorio no incluye fichero de diccionario separado: el diccionario vive embebido en los metadatos del reconocedor y se pierde si se reexporta el modelo sin conservar esos metadatos.
- Riesgo de alucinación y errores de reconocimiento en documentos de baja calidad, idiomas no cubiertos o tipografías atípicas: no se han publicado métricas de error por idioma.
- Metadatos incompletos: la información proporcionada no detalla parámetros, cuantizaciones ni idiomas exactos, solo la afirmación de más de 50 idiomas.
- Licencia Apache 2.0 sin restricciones de uso comercial, sujeta a mantener la atribución a PaddlePaddle / PaddleOCR y RapidAI / RapidOCR.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/m92/rapidocr-pp-ocrv6-medium-onnx
- Variante small para CPU: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx
- Licencia RapidOCR: https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Ficheros de verificación incluidos: `checksums.sha256`, `parity_report.json`, `verify_parity.py` (en el propio repositorio de Hugging Face)
