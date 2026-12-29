# loay/pg-ocr-amharic-v1

## Resumen
PG-OCR Amharic (Ethiopic) v1 es un modelo de reconocimiento óptico de caracteres (OCR) para escritura etíope (Ge'ez), publicado por el usuario loay en Hugging Face. Cubre el silabario fidel completo con 561 clases, lo que incluye amárico, tigriña y ge'ez, además de puntuación etíope como ።, ፣ y ፤. El modelo está orientado a libros impresos y escaneos de archivo, y funciona íntegramente en CPU mediante ONNX Runtime, sin necesidad de PyTorch ni GPU.

El modelo forma parte de la familia PG-OCR (Pretty Good OCR), que combina un lector de líneas basado en CTC con el runtime compartido `loay/pg-ocr-shared-v1`, encargado de la detección de líneas, la segmentación de layout, la reconstrucción del orden de lectura y la extracción de tablas HTML y fórmulas LaTeX. Con unos 18 millones de parámetros y un repositorio de 0,1 GB, el modelo está pensado para flujos de digitalización de documentos en entornos con recursos limitados.

Su relevancia actual reside en dos puntos: ofrece un rendimiento competitivo frente a Tesseract y otros OCR ligeros en amárico (CER micro del 3,64 % frente al 7,79 % de Tesseract), y aporta un enrutador integrado de calidad de página que emite indicadores (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página para derivar páginas complejas a un modelo visión-lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OCR basado en CTC (clasificador de secuencia sobre recortes de línea, H=80, 561 clases) |
| Parámetros totales | Aproximadamente 18 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa recortes de línea de anchura dinámica hasta 2048 px) |
| Tipos de cuantización | INT8 (`model_int8.onnx`, recomendado) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Amárico (am), tigriña (ti), ge'ez (gez) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, `model_fp16.onnx`), más `vocab.json`, `config.json` y `surface_freq.tsv.gz` |

## Arquitectura y entrenamiento
El modelo es un lector de líneas OCR con decodificación CTC y un vocabulario de 561 clases que cubre el silabario fidel. Los recortes de línea se normalizan a una altura de 80 píxeles con anchura dinámica de hasta 2048 píxeles y se procesan en ONNX Runtime sin dependencia de PyTorch. La decodificación puede complementarse con un lexicón de frecuencias de palabras (`surface_freq.tsv.gz`) para re-puntuación con búsqueda por haz (CTC beam rescoring).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicó ajuste por refuerzo o DPO. El modelo se distribuye junto con el runtime compartido `loay/pg-ocr-shared-v1` (versión v2.0.0), que añade detección de líneas, segmentación de layout, reconstrucción del orden de lectura, extracción de tablas HTML y reconocimiento de fórmulas LaTeX. También incorpora un enrutador de calidad de página (`page_flags`) que emite indicadores en aproximadamente 7 ms por página.

## Capacidades
- Reconocimiento de texto impreso en escritura etíope (amárico, tigriña y ge'ez) con cobertura del silabario fidel completo (561 clases).
- Reconocimiento de puntuación etíope (።, ፣, ፤).
- Lectura de recortes de línea individuales (`--mode line`) y de páginas completas (`--mode page`) con salida en Markdown.
- Extracción de tablas HTML y fórmulas LaTeX en modo página, en combinación con el runtime compartido `pg-ocr-shared-v1`.
- Reconstrucción del orden de lectura en documentos estructurados.
- Enrutador de calidad de página: indicadores `no_text`, `is_handwritten` y `hard_page_recommend_vlm`.
- Salida estructurada en JSON con indicadores de página y latencia (`--output-json`).
- Inferencia exclusivamente en CPU mediante ONNX Runtime, sin GPU ni CUDA.
- API de Python (`OnnxLineReader`) para integración en pipelines.

## Casos de uso
- Digitalización de archivos y libros impresos en amárico: el modelo procesa páginas completas en CPU con el runtime compartido y genera Markdown con el orden de lectura reconstruido, adecuado para bibliotecas y archivos históricos.
- Palabras en tigriña y ge'ez en documentos administrativos o eclesiásticos: la cobertura de 561 clases fidel permite transcribir documentos en los tres idiomas sin modelos separados.
- Extracción de tablas en documentos de oficina: la combinación con `pg-ocr-shared-v1` convierte tablas en HTML, útil para digitalizar inventarios, registros contables o formularios escaneados.
- Filtrado previo de páginas en pipelines de digitalización masiva: los indicadores `no_text` e `is_handwritten` permiten descartar láminas en blanco o derivar páginas manuscritas a un VLM en unos 7 ms por página.
- Reconocimiento de fórmulas matemáticas en apuntes o libros técnicos: el modo página exporta fórmulas a LaTeX, útil para digitalizar material educativo.
- Despliegue en entornos sin GPU: con 21,62 MB en INT8 y ONNX Runtime, el modelo se ejecuta en servidores modestos, portátiles o dispositivos de borde para tareas de OCR en lote.
- Integración en pipelines de extracción de texto con salida JSON: la API de Python y la salida estructurada facilitan el encadenamiento con sistemas de indexación o búsqueda documental.

## Benchmarks y rendimiento

Benchmark de líneas en amárico/etíope (n=300 líneas, CPU):

| Benchmark | Motor | CER relativo mediano ↓ | CER relativo micro/medio ↓ | CER estricto ↓ | WER / velocidad |
|---|---|---:|---:|---:|---|
| Amharic / Ethiopic | PG-OCR Amharic v1 (INT8 + lexicón, CPU) | 0,00 % | 3,64 % | 4,16 % | 6,29 % WER · 116 ms/línea |
| Amharic / Ethiopic | Tesseract-5.5.0 (CPU) | 4,54 % | 7,79 % | 7,81 % | 22,1 % WER · 460 ms/línea |
| Amharic / Ethiopic | kraken-ppocrv6-medium (CPU) | 8,38 % | 11,53 % | — | 4,16 s/línea |
| Amharic / Ethiopic | OCRia-nano-1.5.2 (CPU) | 2,25 % | 14,80 % | 15,28 % | 23,5 % WER · 310 ms/línea |

Benchmark público de parsing de documentos (con `loay/pg-ocr-shared-v1` v2.0.0):

| Benchmark | Split | Métricas oficiales | PG-OCR Amharic v1 (CPU) |
|---|---|---|---|
| ahmedheakl/DocAtlas-Bench | Amharic | Text Edit / RO Edit / Table TEDS / Overall | Text 0,057 · RO 0,008 · TEDS 13,63 · 53,94 |

## Requisitos de hardware
- Inferencia exclusivamente en CPU: no requiere GPU ni CUDA; el modelo INT8 ocupa 21,62 MB y el FP16 34,41 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para ONNX Runtime en CPU.
- Cabe en cualquier CPU consumer; no se necesita VRAM.
- Opciones de despliegue: ONNX Runtime (único runtime soportado de forma nativa), con el runtime compartido `loay/pg-ocr-shared-v1` para procesamiento de página completa.
- Latencia declarada: 116 ms por línea en amárico con INT8 y lexicón; aproximadamente 7 ms por página para el cálculo de `page_flags`.
- Throughput: no disponible de forma agregada; puede estimarse a partir de la latencia por línea y por página.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento amárico (CER micro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-OCR Amharic v1 | ~18 M | Líneas hasta 2048 px de anchura | 3,64 % | Apache 2.0 | ONNX, Hugging Face |
| Tesseract-5.5.0 | No disponible | Imagen de página/línea | 7,79 % | Apache 2.0 | Motor clásico, múltiples plataformas |
| kraken-ppocrv6-medium | No disponible | Recortes de línea | 11,53 % | No disponible | Modelo OCR, múltiples plataformas |
| OCRia-nano-1.5.2 | No disponible | Recortes de línea | 14,80 % | No disponible | Modelo OCR |

## Limitaciones y advertencias
- El modelo está orientado a texto impreso y escaneos de archivo; no está pensado para escritura manuscrita cursiva libre.
- En páginas manuscritas, revistas ornamentadas o documentos muy complejos se recomienda usar el enrutador `hard_page_recommend_vlm` para derivar la página a un VLM.
- Los resultados de DocAtlas-Bench en tablas (TEDS 13,63) indican un rendimiento limitado en extracción de tablas en amárico, inferior al de tareas de texto (Text Edit 0,057, RO Edit 0,008).
- Riesgo de alucinación inherente a los modelos CTC en secuencias parciales o recortes con ruido; no se han publicado estudios específicos de sesgo.
- La cobertura lingüística se limita a amárico, tigriña y ge'ez; no hay soporte para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de evaluar la precisión en su dominio concreto.
- No se dispone de información sobre los datos de entrenamiento, lo que impide auditar posibles sesgos de composición del dataset.
- El modelo depende del runtime compartido `loay/pg-ocr-shared-v1` para el modo página; sin él, solo ofrece lectura de líneas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-amharic-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset de benchmark: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Perfil del autor: https://huggingface.co/loay
