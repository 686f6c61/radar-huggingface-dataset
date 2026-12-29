# loay/pg-ocr-greek-v1

## Resumen

PG-OCR Greek v1 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en griego moderno (monotónico) y griego clásico (politónico), desarrollado por el usuario loay dentro del proyecto Pretty Good OCR (PG-OCR). Resuelve un problema concreto: la digitalización de documentos impresos y archivísticos en griego con diacríticos completos (espíritus, acentos y marcas politónicas) en entornos sin GPU, ya que se distribuye como modelo ONNX ejecutable íntegramente en CPU con `onnxruntime`, sin dependencias de PyTorch.

El modelo forma parte de un conjunto más amplio (PG-OCR v1) junto a un runtime compartido (`loay/pg-ocr-shared-v1`) que aporta detección de líneas, segmentación de maquetación, reconstrucción del orden de lectura, extracción de tablas en HTML y fórmulas LaTeX. Con un vocabulario de 484 clases y en torno a 18 millones de parámetros, el modelo pesa 21,59 MB en INT8 y 34,35 MB en FP16. Su relevancia actual radica en la combinación de precisión competitiva (0,00 % CER mediano y 2,17 % CER micro sobre 300 líneas griegas, según el autor) con un coste de despliegue mínimo y latencia de 69 ms por línea en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo OCR con decodificación CTC; arquitectura de la red no detallada en la model card) |
| Parametros totales | Aproximadamente 18 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a texto); ancho de entrada dinámico hasta 2048 px con H=80 |
| Tipos de cuantizacion | INT8 (`model_int8.onnx`) y FP16 (`model_fp16.onnx`) |
| Idiomas soportados | Griego moderno (el) y griego clásico antiguo (grc), en variantes monotónica y politónica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx`), con vocabulario en `vocab.json` y configuración en `config.json` |

| Otros datos | Valor |
|---|---|
| Clases de vocabulario | 484 |
| Tamaño del repositorio | 0,1 GB |
| Biblioteca | onnxruntime |
| Pipeline | image-to-text |
| Descargas / likes | 53 descargas, 0 likes |
| Fecha de creación | 2026-12-26 |
| Última actualización | 2026-12-28 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red más allá de indicar que el modelo utiliza decodificación CTC y que entra en la familia de modelos PG-OCR v1 de Pretty Good OCR. La inferencia se realiza mediante ONNX Runtime en CPU, sin PyTorch ni CUDA, con una entrada de altura fija H=80 y ancho dinámico de hasta 2048 px, y un vocabulario de salida de 484 clases que cubre caracteres griegos monotónicos y politónicos con sus diacríticos. El modelo trabaja a nivel de línea (recorte de línea a texto) y se combina con el runtime compartido `loay/pg-ocr-shared-v1` para procesar páginas completas: detección de líneas, segmentación de maquetación, reconstrucción del orden de lectura, extracción de tablas en HTML y reconocimiento de fórmulas LaTeX.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de técnicas de alineación (RLHF, DPO) ni el proceso de cuantificación. La model card menciona además un mecanismo de enrutado CPU-a-VLM (`page_flags`) implementado en el runtime compartido, que emite indicadores ligeros de calidad de página (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en unos 7 ms por página para omitir páginas en blanco o derivar páginas manuscritas o muy complejas a un modelo de visión-lenguaje.

## Capacidades

- Reconocimiento de texto impreso en griego moderno monotónico y griego clásico politónico, preservando espíritus, acentos y diacríticos clásicos (484 clases de vocabulario).
- Procesamiento a nivel de línea (recorte de imagen a cadena de texto) y, junto al runtime compartido, procesamiento de página completa con salida estructurada.
- Detección de líneas, segmentación de maquetación y reconstrucción del orden de lectura cuando se usa con `loay/pg-ocr-shared-v1`.
- Extracción de tablas en HTML y reconocimiento de fórmulas matemáticas en LaTeX (funcionalidad del runtime compartido).
- Enrutado automático de calidad de página mediante `page_flags` (`no_text`, `is_handwritten`, `hard_page_recommend_vlm`) en aproximadamente 7 ms por página.
- Ejecución íntegra en CPU con ONNX Runtime, sin GPU, CUDA ni PyTorch.
- Salida en JSON estructurado con marcas de página y latencias mediante la opción `--output-json` de la herramienta de inferencia.
- No dispone de tool calling, razonamiento multietapa ni modo de pensamiento: es un modelo OCR puro de imagen a texto.

## Casos de uso

- Digitalización de fondos bibliográficos griegos clásicos: el modelo reconoce correctamente la tipografía politónica con espíritus y acentos, lo que permite convertir escaneos de ediciones críticas en texto plano o Markdown sin deteriorar los diacríticos, un punto donde los OCR genéricos suelen fallar.
- Archivo de prensa y boletines históricos en griego: combinado con `pg-ocr-shared-v1` para segmentar páginas y reconstruir el orden de lectura, permite procesar lotes de escaneos en servidores sin GPU y generar transcripciones con tablas extraídas en HTML.
- Procesamiento por lotes en infraestructura de bajo coste: al ejecutarse en CPU con ONNX Runtime y ocupar solo 21,59 MB en INT8, puede desplegarse en contenedores sin GPU ni CUDA y escalar horizontalmente para digitalizar grandes volúmenes documentales con una latencia de 69 ms por línea.
- Enrutado híbrido con modelos VLM: el router `page_flags` identifica páginas en blanco, manuscritas o especialmente difíciles en unos 7 ms y las deriva a un modelo de visión-lenguaje, de modo que el OCR en CPU se reserva para páginas impresas convencionales y se reduce el coste global.
- Extracción de datos de documentos administrativos griegos estructurados: la integración con el runtime compartido permite obtener tablas en HTML y fórmulas en LaTeX, útil para digitalizar informes, facturas o registros con maquetación tabular.
- Investigación en OCR histórico y filología: al ser un modelo pequeño, de licencia Apache 2.0 y con vocabulario y configuración abiertos (`vocab.json`, `config.json`), sirve como base para experimentos de reconocimiento de griego arcaico, evaluación de diacríticos o ajuste fino sobre corpus propios.
- Aplicaciones offline o en el borde: la ausencia de dependencias pesadas permite integrar el modelo en herramientas de escritorio o entornos aislados sin conexión para escanear documentos griegos localmente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (sin verificación independiente) sobre 300 líneas griegas, en CPU con ONNX:

| Benchmark | Modelo / motor | CER relativo mediano | CER relativo micro / medio | CER estricto | Notas |
|---|---|---|---|---|---|
| Griego (n=300 líneas) | PG-OCR Greek v1 (INT8, CPU) | 0,00 % | 2,17 % | 2,33 % | 8,61 % WER; 69 ms por línea |
| Griego (n=300 líneas) | kraken-ppocrv6-medium (CPU) | 3,23 % | 15,49 % | No disponible | 2,31 s por línea |
| Griego (n=300 líneas) | OCRia-nano-1.5.2 (CPU) | 12,22 % | 16,79 % | 16,64 % | 55,8 % WER |
| Griego (n=300 líneas) | Tesseract-5.5.0 (CPU) | 5,88 % | 18,73 % | 20,29 % | 44,4 % WER |
| Griego (n=300 líneas) | PaddleOCR PP-OCRv5 (ONNX CPU) | 15,54 % | 19,98 % | 21,06 % | 61,4 % WER |

Benchmark público de análisis de documentos, con `loay/pg-ocr-shared-v1` v2.0.0:

| Benchmark | Split | Métricas oficiales | PG-OCR Greek v1 (CPU) |
|---|---|---|---|
| ahmedheakl/DocAtlas-Bench | Greek (test_greek) | Text Edit / RO Edit / Table TEDS / Overall | Text 0,089 · RO 0,031 · TEDS 40,62 · Overall 65,84 |

Los valores del DocAtlas-Bench figuran en el model-index del autor con el campo `verified: false`; el resto de resultados provienen de la model card y tampoco cuentan con verificación independiente en la información disponible.

## Requisitos de hardware

- Inferencia íntegra en CPU con `onnxruntime`; no requiere GPU, CUDA ni PyTorch.
- Huella en disco: 21,59 MB para `model_int8.onnx` (opción recomendada) y 34,35 MB para `model_fp16.onnx`, más `vocab.json` (0,005 MB) y `config.json`.
- VRAM estimada: no aplica en el modo CPU; el tamaño del modelo (en torno a 18 M de parámetros) permite ejecutarlo en cualquier CPU convencional y, en caso de usar una GPU, cabría holgadamente en tarjetas de consumo como RTX 3060 o superiores, aunque el flujo oficial es CPU.
- Latencia declarada: 69 ms por línea en CPU para INT8 y aproximadamente 7 ms por página para el cálculo de `page_flags` en el runtime compartido.
- Throughput estimado: no disponible de forma explícita; puede inferirse proporcionalmente a partir de los 69 ms por línea con `num_threads` configurable (el ejemplo de la API usa 4 hilos).
- Opciones de despliegue: ONNX Runtime en Python mediante el script `infer.py` o la clase `OnnxLineReader`; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Requiere además el runtime compartido `loay/pg-ocr-shared-v1` para el procesamiento de página completa, localizable por `--shared-dir`, la variable de entorno `PG_OCR_SHARED_DIR`, un directorio hermano `../pg-ocr-shared-v1` o descarga automática con `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | CER micro (griego, n=300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PG-OCR Greek v1 | OCR CTC en ONNX, CPU | Aproximadamente 18 M | Línea, ancho hasta 2048 px | 2,17 % | Apache 2.0 | Hugging Face (53 descargas) |
| Tesseract 5.5.0 | OCR clásico en CPU | No disponible | Página completa | 18,73 % | Apache 2.0 | Muy extendido |
| PaddleOCR PP-OCRv5 | OCR en ONNX/CPU | No disponible | Página completa | 19,98 % | Apache 2.0 | Muy extendido |
| kraken-ppocrv6-medium | OCR en CPU | No disponible | Línea | 15,49 % (2,31 s por línea) | No disponible | Disponible |
| OCRia-nano-1.5.2 | OCR en CPU | No disponible | Línea | 16,79 % | No disponible | Disponible |

La ventaja del modelo reside en la especialización en griego politónico y monotónico con 484 clases de salida, un tamaño de 21,59 MB en INT8 y una latencia de 69 ms por línea, frente a los 2,31 s por línea de kraken-ppocrv6-medium en el mismo conjunto de evaluación declarado por el autor.

## Limitaciones y advertencias

- Diseñado para texto impreso, escaneos archivísticos y documentos estructurados; no está pensado para escritura manuscrita libre. Para páginas manuscritas o muy dañadas el propio autor recomienda el enrutado a un modelo VLM.
- Los resultados de benchmarks proceden del autor y figuran como no verificados (`verified: false` en el model-index), por lo que conviene reproducirlos en el dominio propio antes de tomar decisiones de producción.
- El reconocimiento de tablas y fórmulas depende del runtime compartido `loay/pg-ocr-shared-v1`; sin él, el modelo solo ofrece reconocimiento a nivel de línea. El valor de Table TEDS de 40,62 en DocAtlas-Bench sugiere margen de mejora en la extracción tabular.
- Cobertura lingüística limitada a griego moderno (el) y griego antiguo (grc); no se documenta soporte de otros idiomas ni de texto mezclado con alfabetos latinos.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez frente a ruido, inclinación de página o baja resolución.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no impone restricciones adicionales conocidas.
- Modelo con muy poca tracción en la plataforma (53 descargas, 0 likes) y creado en diciembre de 2026: la comunidad y el soporte son reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loay/pg-ocr-greek-v1
- Runtime compartido: https://huggingface.co/loay/pg-ocr-shared-v1
- Modelo multilingüe: https://huggingface.co/loay/pg-ocr-multilingual-v1
- Colección PG-OCR v1: https://huggingface.co/collections/loay/pretty-good-ocr-pg-ocr-v1
- Dataset de benchmark: https://huggingface.co/datasets/ahmedheakl/DocAtlas-Bench
- Perfil del autor: https://huggingface.co/loay
