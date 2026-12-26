# loay/pg-ocr-telugu-v1

## Resumen

PG-OCR Telugu v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en telugu, desarrollado por el usuario loay como parte de la familia Pretty Good OCR (PG-OCR). Está pensado para digitalización de libros impresos, escaneos de archivo y documentos estructurados, y funciona íntegramente en CPU mediante ONNX Runtime, sin dependencias de PyTorch, CUDA ni GPU.

El modelo adopta una arquitectura de reconocimiento por líneas basada en CTC (Connectionist Temporal Classification) con unas 18 millones de parámetros activas y una salida de 296 clases de caracteres. Se distribuye en dos precisiones (INT8 y FP16) e incluye un modelo de lenguaje de caracteres opcional de 6-gramas (`charlm6.npz`, 2,5 MB) para remuestreo de haz (beam rescoring). Al emparejarse con el runtime compartido `loay/pg-ocr-shared-v1`, ofrece salida estructurada de página completa: detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas LaTeX.

Su relevancia radica en que cubre un nicho poco atendido —OCR de calidad para telugu en hardware modesto— con una tasa de error de caracteres (CER) relativa mediana del 2,98 % sobre un conjunto de 80 páginas, frente al 7,25 % de OCRia-nano, el 8,65 % de Tesseract 5.5.0 y el 15,52 % de PaddleOCR PP-OCRv5 en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de líneas por CTC sobre red neuronal (detalles internos de capas no disponibles) |
| Parametros totales | ~18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; anchura dinámica de imagen hasta 2048 px (H=80) |
| Tipos de cuantizacion | INT8 (por defecto, 21,52 MB) y FP16 (34,22 MB) |
| Idiomas soportados | Telugu (te) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), vocabulario JSON y `charlm6.npz` |

## Arquitectura y entrenamiento

PG-OCR Telugu v1 es un modelo de OCR de líneas con decodificación CTC y un vocabulario de 296 clases de caracteres diseñado para cubrir signos vocálicos y grupos consonánticos subscritos del telugu (`ottulu`). El reconocedor procesa recortes de línea con altura fija de 80 píxeles y anchura dinámica de hasta 2048 píxeles. Se acompaña de un LM de caracteres de 6-gramas (`charlm6.npz`, 2,5 MB) que aplica remuestreo de haz sobre las salidas CTC para reducir errores en texto impreso.

El modelo no incluye en la información disponible cifras sobre volumen de tokens, composición del conjunto de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no disponibles, y en cualquier caso poco habituales en OCR). Sí se documenta que la familia PG-OCR incorpora un router de página en CPU (`page_flags`) que emite indicadores como `no_text`, `is_handwritten` y `hard_page_recommend_vlm` en unos 7 ms por página, permitiendo derivar páginas manuscritas o muy degradadas a un VLM mayor mientras el resto se procesa localmente.

## Capacidades

- Reconocimiento de texto impreso en telugu, incluyendo signos vocálicos y clusters consonánticos subscritos.
- Salida estructurada de página completa al combinarse con `loay/pg-ocr-shared-v1`: detección de líneas, segmentación de layout, orden de lectura, tablas en HTML y fórmulas LaTeX.
- Router de calidad por página en CPU (`page_flags`: `no_text`, `is_handwritten`, `hard_page_recommend_vlm`) para enrutamiento selectivo a VLM.
- Decodificación CTC con remuestreo de haz opcional mediante LM de caracteres de 6-gramas.
- Inferencia en CPU pura con ONNX Runtime, sin PyTorch ni GPU.
- Modos de operación: línea individual (`--mode line`) y página completa (`--mode page`), con salida JSON opcional.
- No soporta tool calling, agentes, visión general ni otros idiomas distintos del telugu.

## Casos de uso

- Digitalización de libros impresos en telugu: el modelo procesa páginas completas con el runtime compartido y reconstruye el orden de lectura, lo que permite generar Markdown o texto indexable para bibliotecas digitales.
- Archivo y preservación documental: los escaneos de archivo en telugu pueden procesarse por lotes en servidores sin GPU, con el router `page_flags` descartando páginas en blanco (`no_text`) y marcando manuscritas para revisión manual.
- Extracción de tablas de documentos administrativos: la integración con `pg-ocr-shared-v1` produce tablas HTML que pueden convertirse a CSV para análisis posterior.
- Digitalización de formularios y expedientes gubernamentales: el modelo reconoce texto impreso en telugu con una CER relativa mediana del 2,98 %, adecuada para extracción estructurada en flujos de trabajo documentales.
- Reconocimiento de texto en dispositivos sin GPU: al ejecutarse en CPU con ONNX Runtime (INT8, 21,52 MB), puede desplegarse en portátiles, servidores ligeros o entornos embebidos sin aceleración.
- Enrutamiento híbrido CPU-VLM en pipelines de OCR masivo: las páginas fáciles se procesan localmente en ~2 s por página y solo el 5-10 % más difícil se escala a un VLM, reduciendo coste computacional.
- Indexación de corpus académicos o periodísticos en telugu: el modelo puede alimentar motores de búsqueda con texto limpio extraído de escaneos de revistas y publicaciones impresas.

## Benchmarks y rendimiento

Resultados publicados por el autor en CPU con ONNX, sobre un conjunto de 80 páginas en telugu (`n=80p`):

| Benchmark | Modelo / motor | CER rel. mediana ↓ | CER rel. micro/media ↓ | CER estricta ↓ | WER | Velocidad |
|---|---|---:|---:|---:|---:|---:|
| Telugu (`n=80p`) | **PG-OCR Telugu v1** (INT8 + CharLM6, CPU) | 2,98 % | 6,03 % | 6,58 % | 26,4 % | 2,02 s/pág |
| Telugu (`n=80p`) | PaddleOCR PP-OCRv5 (ONNX CPU) | 15,52 % | 16,31 % | 16,71 % | 54,9 % | 20,9 s/pág |
| Telugu (`n=80p`) | OCRia-nano-1.5.2 (CPU) | 7,25 % | 19,59 % | 20,11 % | 36,2 % | 1,01 s/pág |
| Telugu (`n=80p`) | Tesseract 5.5.0 (CPU) | 8,65 % | 20,36 % | 21,35 % | 51,3 % | 0,90 s/pág |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es exclusivamente en CPU con ONNX Runtime.
- Tamaño en disco: 21,52 MB (INT8) o 34,22 MB (FP16), más 2,5 MB del LM de caracteres y archivos de configuración/vocabulario.
- GPU recomendadas: no aplica; si se dispone de GPU, el modelo no la aprovecha (diseñado para CPU).
- Cabe en cualquier equipo consumer con CPU estándar, incluidos portátiles y dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (librería oficial del repo), `infer.py` para línea y página, integración con `pg-ocr-shared-v1` para pipelines de página completa.
- Latencia: ~2,02 s por página en CPU con INT8 + CharLM6; el router de `page_flags` añade ~7 ms por página.
- Throughput: no disponible de forma agregada; con 2 s/página equivale a ~30 páginas por minuto por proceso en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER rel. mediana (telugu, n=80p) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PG-OCR Telugu v1 | ~18 M | Anchura hasta 2048 px | 2,98 % | Apache-2.0 | Hugging Face |
| PaddleOCR PP-OCRv5 | No disponible | No disponible | 15,52 % | Apache-2.0 (según proyecto PaddleOCR) | Hugging Face / GitHub |
| OCRia-nano-1.5.2 | No disponible | No disponible | 7,25 % | No disponible | No disponible |
| Tesseract 5.5.0 | No disponible | No disponible | 8,65 % | Apache-2.0 | GitHub |

## Limitaciones y advertencias

- Diseñado para texto impreso, escaneos de archivo y documentos estructurados; no está pensado para escritura cursiva libre.
- En páginas gravemente degradadas, donde el contexto semántico profundo ayuda a resolver tinta ausente, los VLM de 1-5 B en GPU pueden superar a este modelo CTC en CPU.
- Solo soporta telugu; no reconoce otros idiomas escritos.
- Es un proyecto personal independiente de un único autor (`loay`), con 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de mantenimiento garantizado.
- Para páginas manuscritas o de maquetación ornamentada debe usarse el router `page_flags` para escalarlas a un VLM; usarlo como OCR generalista dará resultados deficientes.
- La licencia Apache-2.0 permite uso comercial y modificación, siempre que se conserven los avisos de copyright y la licencia.
- La composición del dataset de entrenamiento y posibles sesgos no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-telugu-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de modelos OCR de loay: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
