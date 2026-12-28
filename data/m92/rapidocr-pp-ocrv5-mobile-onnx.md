# m92/rapidocr-pp-ocrv5-mobile-onnx

## Resumen

`m92/rapidocr-pp-ocrv5-mobile-onnx` es un espejo (mirror) en Hugging Face del paquete de modelos ONNX mobile de PP-OCRv5 de RapidOCR, publicado por el usuario m92. No se trata de un modelo entrenado por el autor: los pesos son exactamente los de PaddlePaddle/PaddleOCR y RapidAI/RapidOCR (licencia Apache 2.0), replicados desde ModelScope para facilitar descargas fiables desde Hugging Face en entornos de CI, Docker y cloud fuera de China.

El repositorio incluye el detector de texto DBNet (`4,60 MB`), el reconocedor CTC por defecto con diccionario embebido de 18.383 entradas (`15,86 MB`), un clasificador opcional de orientación de línea (`994,6 KB`) y once modelos de reconocimiento regionales (inglés, latino, coreano, eslavo, tailandés, griego, árabe, cirílico, devanagari, tamil y telugu), todos en formato ONNX para ejecución en CPU con ONNX Runtime. Su relevancia radica en que ofrece un pipeline OCR completo, verificable por SHA-256 y autocontenido (sin ficheros de diccionario externos), orientado a inferencia en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de tres etapas: deteccion de texto DBNet + reconocimiento CTC (CRNN) + clasificador de orientacion LCNet opcional |
| Parametros totales | No disponible (pesos ONNX: det `4,60 MB`, rec principal `15,86 MB`, cls `994,6 KB`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada por imagen) |
| Tipos de cuantizacion | No disponible (los ficheros se distribuyen ya en formato ONNX mobile, sin variantes cuantizadas publicadas) |
| Idiomas soportados | Chino (modelo principal `ch_`) y 11 scripts/regiones adicionales: en, latin, korean, eslav, th, el, arabic, cyrillic, devanagari, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El paquete reproduce la arquitectura estándar de PP-OCRv5 en su variante mobile: un detector DBNet que localiza cajas de texto en la imagen, un reconocedor basado en CTC con diccionario de caracteres embebido en los metadatos ONNX (`custom_metadata_map["character"]`, 18.383 entradas y 36.775 caracteres para el modelo chino) y un clasificador de orientación de línea opcional basado en LCNet x0.25 con forma de entrada `[N, 3, 80, 160]`.

No se ha realizado ningún reentrenamiento ni modificación de pesos: el autor declara explícitamente que se trata de un espejo de los ficheros publicados por RapidAI/RapidOCR v3.9.2. Los modelos proceden del entrenamiento original de PaddleOCR/PP-OCRv5; la model card no detalla composición del dataset, número de tokens ni uso de RLHF/DPO, por lo que esos datos no están disponibles. La innovación práctica del repositorio es de distribución: modelos autocontenidos (con diccionario embebido), verificados por SHA-256 y con un script reproducible (`verify_parity.py`) que valida integridad, firmas de grafo, diccionarios y una prueba de humo en runtime.

## Capacidades

- Detección de texto en imágenes mediante DBNet (`ch_PP-OCRv5_det_mobile.onnx`).
- Reconocimiento de texto mediante CTC con diccionario embebido (`ch_PP-OCRv5_rec_mobile.onnx`, 18.383 entradas).
- Clasificación opcional de orientación de línea de texto (`use_cls=True`).
- Reconocimiento multilingüe y multiescritura con 11 modelos regionales independientes (inglés, latino, coreano, eslavo, tailandés, griego, árabe, cirílico, devanagari, tamil y telugu).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Uso directo desde `rapidocr` o desde cualquier binding de ONNX Runtime (Python, Rust, C#, Go) implementando el pre y postprocesado DBNet/CTC.
- Pipeline `image-to-text` según la metadata de Hugging Face.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá del OCR de imagen.

## Casos de uso

- Digitalización de PDF escaneados en pipelines de CI/CD: el bundle completo (det + rec + cls opcional) puede procesar páginas renderizadas a escala 2.0; en la verificación del autor, 29 PDFs Docling produjeron 1.351 cajas y 44.365 caracteres con confianza media 0,9518.
- Extracción de texto en servidores sin GPU: todos los ficheros son ONNX de pocos megabytes pensados para CPU, aptos para contenedores ligeros y funciones serverless.
- Procesamiento documental multilingüe: seleccionando el modelo regional adecuado (`en`, `latin`, `arabic`, `cyrillic`, etc.) se cubren documentos en scripts muy diversos reutilizando el mismo detector.
- Automatización de facturas y formularios: detección de cajas + reconocimiento CTC permite segmentar líneas y extraer campos estructurados sin dependencias de servicios en la nube.
- Digitalización de archivos históricos o administrativos en español: el modelo `latin_PP-OCRv5_rec_mobile.onnx` (502 entradas, `7,54 MB`) cubre el alfabeto latino con acentos.
- Aplicaciones de accesibilidad y lectura asistida: OCR local en dispositivos o entornos de escritorio sin conexión, con latencia controlable mediante hilos de CPU (el autor reporta 15.473,95 ms/página con 4 hilos en su conjunto de prueba).
- Indexación de documentos para RAG: integración con bibliotecas como Docling para convertir PDFs en texto antes de generar embeddings, usando un espejo fiable desde Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. El autor sí aporta métricas de verificación propias:

| Prueba | Configuración | Resultado |
|---|---|---|
| Conjunto de 29 PDFs Docling | `scale=2.0`, 4 hilos CPU, `use_cls=False` | 29/29 OK, 1.351 cajas, 44.365 caracteres, confianza media 0,9518, latencia media 15.473,95 ms/página |
| Prueba de humo con clasificador | `use_cls=True`, `Cls.ocr_version=OCRVersion.PPOCRV5`, `bookmark_sample.pdf` | OK, 10 cajas, 9.363,72 ms |
| Integridad SHA-256 | Todos los `.onnx` | Coinciden con `checksums.sha256` |
| Diccionario embebido | `ch_PP-OCRv5_rec_mobile.onnx` | 18.383 entradas / 36.775 caracteres verificados |
| Modelos regionales | 11 modelos `rec` | SHA-256, carga en ONNX Runtime y diccionarios verificados |

## Requisitos de hardware

- VRAM: no aplica en el caso habitual; el paquete está diseñado para inferencia en CPU. El tamaño total del repositorio es de 0,1 GB.
- GPU recomendadas: no especificadas; ONNX Runtime puede ejecutar en CPU o GPU, pero la model card prioriza CPU.
- Caben en cualquier equipo consumer: el modelo principal de reconocimiento ocupa `15,86 MB` y el detector `4,60 MB`, por lo que funciona en portátiles, Raspberry Pi o contenedores pequeños.
- Opciones de despliegue: `rapidocr` (recomendado, con pre/postprocesado incluido) o directamente `onnxruntime` en Python, Rust, C#, Go.
- Latencia y throughput estimados: 15.473,95 ms/página en CPU de 4 hilos con `scale=2.0` sobre el conjunto de 29 PDFs de Docling; 9.363,72 ms en la prueba con clasificador. Son cifras de referencia del autor en su entorno, no un benchmark normalizado.
- Nota de configuración: con `use_cls=True` es obligatorio pasar `"Cls.ocr_version": OCRVersion.PPOCRV5`, porque el clasificador PP-OCRv5 espera `[N, 3, 80, 160]` en lugar de la forma `[N, 3, 48, 192]` de PP-OCRv4.

## Comparativa con modelos similares

| Aspecto | m92/rapidocr-pp-ocrv5-mobile-onnx | RapidOCR PP-OCRv5 (ModelScope, fuente original) | PaddleOCR PP-OCRv5 (oficial) |
|---|---|---|---|
| Detección | DBNet (`4,60 MB`) | DBNet idéntico | Incluye variantes mobile y server |
| Reconocimiento | CTC con dict embebido (`15,86 MB`) | Idéntico | Mismos pesos en formato Paddle |
| Modelos regionales | 11 scripts incluidos | Disponibles en origen | Disponibles en PaddleOCR |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Formato | ONNX | ONNX | Paddle + exportación a ONNX/inferencia |
| Disponibilidad | Hugging Face, verificado SHA-256 | ModelScope (puede ser lento fuera de China) | GitHub, pip, HF |
| Runtime | ONNX Runtime / rapidocr | ONNX Runtime / rapidocr | PaddlePaddle / rapidocr |

No se dispone de datos comparativos de precisión frente a otros OCR (Tesseract, TrOCR, Surya) en la información proporcionada.

## Limitaciones y advertencias

- Es un espejo: el autor no ofrece soporte de modelo ni garantiza actualizaciones más allá de replicar los ficheros de RapidAI/RapidOCR v3.9.2; cualquier corrección debe venir del proyecto original.
- No es un modelo de lenguaje: no responde a prompts, no genera texto libre ni soporta tool calling ni agentes.
- Riesgo de errores de reconocimiento en imágenes de baja calidad, texto manuscrito o layouts complejos; el propio autor reporta confianza media 0,9518 en su prueba, no un valor garantizado.
- El clasificador de orientación requiere configuración específica (`Cls.ocr_version=PPOCRV5`); usar la forma de entrada de PP-OCRv4 ([3, 48, 192]) produce resultados incorrectos.
- Latencia considerable en CPU para páginas densas (más de 15 s/página con `scale=2.0` y 4 hilos en el entorno del autor); puede ser insuficiente para escenarios de tiempo real sin optimización.
- Licencia Apache 2.0 permite uso comercial con atribución a PaddlePaddle/PaddleOCR y RapidAI/RapidOCR; conviene conservar el fichero `LICENSE`.
- Sin datos publicados de sesgos, cobertura idiomática exacta por modelo regional ni evaluación independiente fuera del conjunto de verificación del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es de publicación muy reciente (27-12-2026) y su mantenimiento a largo plazo no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/m92/rapidocr-pp-ocrv5-mobile-onnx
- Licencia RapidOCR: https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Fuente original en ModelScope: `RapidAI/RapidOCR` (referenciada en la model card)
- Script de verificación incluido en el repo: `verify_parity.py`
- Informe de verificación: `parity_report.json`
