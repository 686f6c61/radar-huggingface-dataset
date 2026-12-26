# loay/pg-ocr-arabic-v1

## Resumen

PG-OCR Arabic v1 es un modelo de reconocimiento óptico de caracteres (OCR) para árabe desarrollado por el usuario loay dentro de la familia Pretty Good OCR (PG-OCR). Está pensado para digitalización de libros impresos, escaneos de archivo y documentos estructurados en árabe con escritura de derecha a izquierda (RTL), y se ejecuta íntegramente en CPU mediante ONNX Runtime, sin PyTorch ni GPU.

El modelo tiene aproximadamente 18 millones de parámetros y se distribuye en dos variantes ONNX (INT8 de 21,54 MB y FP16 de 34,25 MB), con un vocabulario de 338 clases y anchura dinámica de hasta 2048 píxeles. Se apoya en un runtime compartido (loay/pg-ocr-shared-v1) que aporta detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y fórmulas LaTeX, además de un enrutador CPU-a-VLM con indicadores de calidad de página (page_flags).

Su relevancia radica en el equilibrio entre coste y precisión: con ~18M de parámetros y ~2,4-2,8 segundos por página en 4 hilos de CPU, declara un CER relativo mediano del 1,86 % en el conjunto Arabic Eval50, frente al 5,33 % de un VLM de 0,85B ejecutado en GPU. La licencia Apache 2.0 y la ausencia de dependencias pesadas facilitan su despliegue en entornos de archivo con hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OCR CTC basado en red neuronal para lectura de líneas, exportado a ONNX (familia PG-OCR con runtime compartido para layout y orden de lectura) |
| Parametros totales | ~18M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; anchura dinámica de imagen de hasta 2048 px (H=80, 338 clases) |
| Tipos de cuantizacion | INT8 (model_int8.onnx, 21,54 MB) y FP16 (model_fp16.onnx, 34,25 MB) |
| Idiomas soportados | árabe (ar), con soporte RTL |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_int8.onnx, model_fp16.onnx, vocab.json, config.json) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de reconocimiento de texto por CTC (Connectionist Temporal Classification) para líneas de imagen, con salida sobre un vocabulario de 338 clases y altura fija de 80 píxeles con anchura dinámica hasta 2048 píxeles. La inferencia se realiza exclusivamente con onnxruntime, sin PyTorch, y el repositorio ocupa aproximadamente 0,1 GB. Para el procesamiento de página completa se combina con loay/pg-ocr-shared-v1, que se encarga de la detección de líneas, la segmentación de layout, la reconstrucción del orden lógico de lectura árabe, la extracción de tablas HTML y el reconocimiento de fórmulas LaTeX.

La documentación del autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Sí se indica que el modelo está orientado a texto impreso, escaneos de archivo y documentos estructurados, y que el runtime compartido incluye un enrutador CPU-a-VLM que emite indicadores de página (no_text, is_handwritten, hard_page_recommend_vlm) en torno a 7 ms por página, con el fin de derivar a un VLM las páginas más complejas.

## Capacidades

- Reconocimiento de texto impreso en árabe con escritura RTL y orden de lectura lógico.
- Procesamiento de libros de varias columnas, pareados de poesía y notas al pie.
- Extracción de tablas HTML complejas en RTL mediante el runtime compartido.
- Reconocimiento de fórmulas matemáticas en LaTeX (a través del runtime compartido).
- Lectura de líneas sueltas (modo line) y páginas completas (modo page) con salida Markdown.
- Salida estructurada en JSON con indicadores de página (page_flags) y latencia.
- Enrutador de calidad de página en ~7 ms/página para omitir páginas en blanco (no_text) o derivar páginas manuscritas o extremadamente complejas a un VLM.
- Ejecución pura en CPU con onnxruntime, sin GPU ni CUDA.

## Casos de uso

- Digitalización de archivos y fondos antiguos: el modelo procesa escaneos impresos en árabe con ~2,4-2,8 s por página en 4 hilos de CPU, lo que permite reconstruir corpus textuales de bibliotecas sin infraestructura GPU.
- Digitalización de libros de poesía y prosa de varias columnas: el runtime compartido reconstruye el orden de lectura RTL y separa pareados, notas al pie y columnas, algo crítico para preservar la estructura editorial.
- Extracción de tablas en documentos administrativos árabes: el pipeline produce HTML de tablas con orientación direccional evaluada (TEDS 64,0-81,2 % en Eval50), útil para migrar formularios y registros a formatos estructurados.
- Clasificación y enrutado previo de lotes de escaneos: los indicadores page_flags permiten descartar páginas en blanco y derivar manuscritos a un VLM con ~7 ms de coste por página, reduciendo el trabajo del modelo grande al 5-10 % de páginas más difíciles.
- Digitalización de publicaciones con fórmulas matemáticas: la conversión de fórmulas a LaTeX mediante el runtime compartido sirve para libros técnicos y material didáctico en árabe.
- OCR embebido en aplicaciones locales o de escritorio: al no requerir PyTorch ni GPU y pesar 21,54 MB en INT8, el modelo puede integrarse en herramientas de digitalización que corren en portátiles o servidores modestos.
- Procesamiento de documentos en entornos con restricciones de hardware: aplicaciones de archivo con CPU estándar pueden obtener un CER relativo mediano de 1,86 % en Eval50 sin depender de aceleradores.

## Benchmarks y rendimiento

| Benchmark | Modelo / Motor | CER rel. mediano ↓ | CER rel. medio (micro/mean) ↓ | CER estricto mediano ↓ | Notas / TEDS / Velocidad |
|---|---|---:|---:|---:|---|
| Arabic Eval50 (n=50) | PG-OCR Arabic v1 (INT8, CPU) | 1,86 % | 11,10 % medio | 3,84 % | TEDS 64,0 % / 81,2 % dir-inv; 2,75 s/página |
| Arabic Eval50 (n=50) | PG-OCR Multilingual v1 (INT8, CPU) | 2,99 % | 10,91 % medio | 4,46 % | TEDS 64,2 %; 0,0 % bucles |
| Arabic Eval50 (n=50) | LightOnOCR-3-0.8B (VLM 0,85B) | 5,33 % | 20,01 % medio | 7,98 % | TEDS 80,3 %; 2,0 % bucles; 19,8 s/página |
| Arabic Eval50 (n=50) | kraken-ppocrv6-medium (CPU) | 17,35 % | 27,58 % medio | no disponible | 48,1 s/página CPU |
| Arabic Eval462 (n=462) | PG-OCR Arabic v1 (INT8, CPU) | 3,73 % | 12,91 % medio | 5,72 % | TEDS 53,5 % / 65,2 % dir-inv; 2,35 s/página |

Adicionalmente, en escaneos árabes de archivo independientes del autor (ocr-tests) el modelo logra un CER medio del 2,82 % con un 0,0 % de bucles de repetición.

## Requisitos de hardware

- Inferencia pura en CPU con onnxruntime; no requiere GPU ni CUDA.
- Tamaño de pesos: 21,54 MB (INT8, recomendado por defecto) o 34,25 MB (FP16).
- Rendimiento declarado: 2,4-2,8 segundos por página completa en 4 hilos de CPU; el enrutador page_flags añade ~7 ms por página.
- Cabe en cualquier CPU de consumo y en portátiles; no se especifica RAM mínima en la documentación.
- Despliegue mediante onnxruntime (Python), con scripts infer.py y la clase OnnxLineReader del paquete pg_ocr; el runtime compartido loay/pg-ocr-shared-v1 se localiza por variable de entorno, directorio hermano o descarga automática con huggingface_hub.
- No se indican cifras de throughput en batch ni latencia para GPU.

## Comparativa con modelos similares

| Modelo | Tipo y hardware | Parámetros / tamaño | CER rel. mediano Eval50 ↓ | CER rel. medio Eval50 ↓ | Tasa de bucles ↓ | Latencia mediana |
|---|---|---:|---:|---:|---:|---:|
| PG-OCR Arabic v1 | ONNX puro en CPU | ~18M (21,5 MB) | 1,86 % | 11,10 % | 0,0 % | 2,75 s/página |
| PG-OCR Multilingual v1 | ONNX puro en CPU | ~47M (51,5 MB) | 2,99 % | 10,91 % | 0,0 % | 8,7 s/página |
| LightOnOCR-3-0.8B (zero-shot) | VLM en GPU | 0,85B | 5,33 % | 20,01 % | 2,0 % | 19,8 s/página |
| kraken-ppocrv6-medium | CPU puro | 15,9M | 17,35 % | 27,58 % | 0,0 % | 48,1 s/página CPU |

En la comparativa publicada, PG-OCR Arabic v1 obtiene el mejor CER mediano de Eval50 y la menor latencia, aunque LightOnOCR-3-0.8B logra un TEDS superior en tablas (80,3 % frente a 64,0 % / 81,2 % dir-inv) y el modelo multilingüe de la misma familia consigue un CER medio ligeramente inferior (10,91 % frente a 11,10 %).

## Limitaciones y advertencias

- Orientado a texto impreso, escaneos de archivo y documentos estructurados; no está pensado para escritura manuscrita libre.
- Para páginas manuscritas, revistas ornamentadas o texto muy dañado se recomienda usar los indicadores is_handwritten y hard_page_recommend_vlm del runtime compartido y derivar esas páginas a un VLM.
- Los VLM en GPU de la franja 1B-5B pueden superar a los modelos CTC puros en CPU en determinados casos; el propio autor lo señala en la model card.
- El CER relativo medio (11,10 % en Eval50 y 12,91 % en Eval462) es notablemente superior al mediano (1,86 % y 3,73 %), lo que indica colas de error en páginas difíciles.
- Solo cubre el idioma árabe (variante multilingüe en modelo separado).
- La información sobre datos de entrenamiento, composición del corpus y sesgos no está publicada.
- Licencia Apache 2.0: uso comercial permitido, con obligación de conservar avisos de licencia y atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-arabic-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe de la familia: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección completa de modelos OCR: https://huggingface.co/collections/loay/open-vision-layout-and-ocr-models-by-loay
- Perfil del autor: https://huggingface.co/loay
