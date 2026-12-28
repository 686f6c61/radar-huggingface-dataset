# m92/rapidocr-pp-ocrv6-small-onnx

## Resumen
`m92/rapidocr-pp-ocrv6-small-onnx` es un espejo no modificado en Hugging Face de los modelos ONNX de detección, reconocimiento y clasificación de orientación de líneas de texto de RapidOCR correspondientes a la gama PP-OCRv6 Small. El autor es el usuario m92 y el repositorio redistribuye los pesos originales publicados por RapidAI/RapidOCR v3.10.0 (derivados de PaddlePaddle/PaddleOCR), verificados mediante SHA-256. Su propósito es facilitar descargas fiables desde Hugging Face en pipelines de CI, contenedores Docker y despliegues cloud fuera de China, donde el acceso a ModelScope (ubicación original de los ficheros) puede ser problemático.

El paquete consta de tres componentes ONNX: un detector de texto basado en DBNet (`PP-OCRv6_det_small.onnx`, 9,47 MB), un reconocedor CTC (`PP-OCRv6_rec_small.onnx`, 20,25 MB) con diccionario embebido de 18.708 entradas multilingües (50 idiomas según la model card) y un clasificador opcional de orientación de línea (`ch_PP-LCNet_x0_25_textline_ori_cls_mobile.onnx`, 994,6 KB) procedente de PP-OCRv5. Es relevante ahora por dos motivos: ofrece OCR multilingüe de calidad con inferencia en CPU (sin GPU), y permite despliegues reproducibles mediante hashes verificables, algo poco común en espejos comunitarios de modelos OCR.

No es un modelo generativo de lenguaje: el pipeline declarado es `image-to-text`, pero se trata de un sistema OCR clásico (detección + reconocimiento) y no de un LLM. Su afinidad es con tools como RapidOCR, ONNX Runtime, Docling o ParseExtract, y su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet + reconocedor CTC (PP-OCRv6 small) + clasificador opcional LCNet x0.25 (PP-OCRv5) |
| Parametros totales | no disponible (solo pesos en ONNX; el repo no publica conteo de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (OCR por línea/página; entrada máxima controlada por `Det.limit_side_len=960`) |
| Tipos de cuantizacion | no disponible (los ONNX distribuidos son los pesos sin cuantización adicional explícita) |
| Idiomas soportados | 50 idiomas (según la model card; lista cerrada no publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con metadatos embebidos; diccionario dentro de `custom_metadata_map["character"]`) |

## Arquitectura y entrenamiento
El sistema sigue el esquema clásico de OCR en dos etapas: un detector DBNet (`PP-OCRv6_det_small.onnx`) localiza cajas de texto en la imagen y un reconocedor CTC (`PP-OCRv6_rec_small.onnx`) transcribe cada recorte. El reconocedor incorpora el diccionario completo (18.708 entradas, 37.415 caracteres) dentro de sus metadatos ONNX, por lo que no se precisa fichero auxiliar de vocabulario. Adicionalmente, se incluye un clasificador de orientación de línea LCNet x0.25 (0,25 factor de ancho) tomado de PP-OCRv5, opcional y que exige `Cls.ocr_version = OCRVersion.PPOCRV5` para usar la forma de entrada `[N, 3, 80, 160]`.

Los datos de entrenamiento no están detallados en la información disponible; se trata de pesos originales de PaddleOCR PP-OCRv6, no reentrenados por el autor del espejo. La verificación incluida en el repositorio comprueba integridad SHA-256, metadatos del grafo y del diccionario, y ejecución de pruebas de humo en 29 PDFs de Docling: 29/29 OK, 1.315 cajas detectadas, 43.574 caracteres reconocidos, confianza media 0,9765 y latencia media de 3.773,45 ms por página con 4 hilos de CPU y `use_cls=False`. El smoke test del clasificador opcional sobre `fixtures/bookmark_sample.pdf` obtuvo 10 cajas y 3.373,23 ms.

## Capacidades
- Detección de regiones de texto en imágenes y páginas escaneadas mediante DBNet.
- Reconocimiento de texto multilínea en 50 idiomas mediante decoder CTC con diccionario embebido.
- Clasificación opcional de orientación de línea de texto (0° frente a 180°) con `use_cls=True`.
- Inferencia autónoma con `onnxruntime` en Python, Rust, C#, Go y otros lenguajes, implementando pre/postprocesado DBNet/CTC.
- Integración directa con la librería `rapidocr` (parámetros `Global.use_cls`, `Det.model_path`, `Rec.model_path`, `Cls.model_path`, `Det.limit_side_len`, `Det.limit_type`, `Rec.rec_batch_num`, `EngineConfig.onnxruntime.intra_op_num_threads`).
- Verificación de integridad criptográfica (SHA-256) y script reproducible `verify_parity.py`.
- Compatible con pipelines de extracción de documentos (Docling, ParseExtract) que consumen `config.json` y los ONNX sin clasificador.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades generativas: es exclusivamente OCR.

## Casos de uso
- Digitalización de PDFs escaneados en pipelines CI/CD: la verificación SHA-256 y la autosuficiencia de los ONNX permiten fijar versiones deterministas en imágenes Docker sin depender de ModelScope. Un despliegue con RapidOCR sobre CPU de 4 hilos ofrece ~3,8 s por página con confianza media superior a 0,97 sobre el conjunto de prueba Docling.
- Extracción de texto en documentos administrativos multilingües: al cubrir 50 idiomas con diccionario embebido de 18.708 entradas, sirve para formularios, actas o correspondencia con mezcla de idiomas sin gestionar ficheros externos de vocabulario.
- OCR en entornos sin GPU: el tamaño (unos 30 MB en total sin clasificador) y el diseño para inferencia en CPU lo hacen apto para servidores modestos, Raspberry Pi y contenedores ligeros.
- Preprocesado para motores de búsqueda o RAG sobre corpus documental: la salida de cajas y transcripciones permite construir índices invertidos o alimentar embeddings a partir de PDFs escaneados.
- Extracción estructurada de tickets y facturas en ParseExtract: el repositorio está pensado para que ParseExtract descargue solo `PP-OCRv6_det_small.onnx`, `PP-OCRv6_rec_small.onnx` y `config.json` con `Global.use_cls = False`.
- Clasificación de orientación en digitalizaciones mixtas: activando `use_cls=True` (con `Cls.ocr_version = OCRVersion.PPOCRV5`) se detectan líneas invertidas 180°, útil en libros o escaneos con páginas giradas.
- Integración en aplicaciones nativas no Python: al ser ONNX estándar, clientes en Rust, C# o Go pueden ejecutar el modelo con `onnxruntime` propio y pre/postprocesado DBNet/CTC.
- Auditoría de integridad en producción: `verify_parity.py` y `checksums.sha256` permiten validar despliegues y detectar sustituciones de pesos en la cadena de suministro.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes; no aplican a OCR). El repositorio sí incluye métricas operativas verificadas:

| Metrica | Valor | Condiciones |
|---|---|---|
| PDFs procesados correctamente | 29/29 | Docling test set, `scale=2.0`, 4 hilos CPU, `use_cls=False` |
| Cajas de texto detectadas | 1.315 | mismo conjunto |
| Caracteres reconocidos | 43.574 | mismo conjunto |
| Confianza media | 0,9765 | mismo conjunto |
| Latencia media | 3.773,45 ms/página | mismo conjunto |
| Smoke test con clasificador | 10 cajas, 3.373,23 ms | `fixtures/bookmark_sample.pdf`, `use_cls=True`, `Cls.ocr_version=PPOCRV5` |
| Tamaño total de pesos (sin cls) | ~29,7 MB | det 9,47 MB + rec 20,25 MB |
| Tamaño con clasificador | ~30,7 MB | añade 994,6 KB |

## Requisitos de hardware
- VRAM: no aplica; el modelo está pensado para inferencia en CPU. En GPU puede ejecutarse con ONNX Runtime, con un consumo mínimo (por debajo de 1 GB) no medido en la model card.
- GPU recomendadas: no especificadas. Cualquier GPU compatible con ONNX Runtime serviría (RTX 3060+, A10, A100/H100 para lotes grandes), aunque no hay datos de throughput en GPU.
- Cabe en equipos consumer sin GPU dedicada: la inferencia de referencia se ha medido con 4 hilos de CPU.
- Opciones de despliegue: `rapidocr` + `onnxruntime` (Python), `onnxruntime` puro en Python/Rust/C#/Go, integración vía ParseExtract (solo det + rec + config) y Docling para pipelines de PDF.
- Rendimiento observado: ~3,8 s/página en CPU de 4 hilos sobre PDFs escaneados a `scale=2.0`; la configuración expone `Rec.rec_batch_num`, `Det.limit_side_len` y `intra_op_num_threads` para ajustar latencia.
- `use_cls=True` añade una pasada de clasificación por línea, con impacto de latencia no cuantificado (el smoke test de 10 cajas tardó ~3,4 s).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Idiomas | Licencia | Contexto/entrada | Disponibilidad |
|---|---|---|---|---|---|---|
| `m92/rapidocr-pp-ocrv6-small-onnx` | OCR (det+rec ONNX) | ~29,7 MB (sin cls) | 50 | Apache 2.0 | `limit_side_len=960` configurable | Hugging Face (espejo verificado) |
| RapidAI/RapidOCR PP-OCRv6 (upstream) | OCR (det+rec ONNX) | idéntico (es el mismo fichero) | 50 | Apache 2.0 | idéntico | ModelScope (fuente original) |
| PaddleOCR PP-OCRv6 small (PaddlePaddle) | OCR framework | no disponible aquí | 50 | Apache 2.0 | no disponible aquí | GitHub PaddleOCR |
| Tesseract 5.x | OCR clásico (LSTM) | ~10-100 MB según idioma | 100+ | Apache 2.0 | imagen con `--psm` configurable | Repositorio oficial / distros |

Nota: los ONNX de este repositorio son bit a bit los mismos que los publicados upstream en RapidAI/RapidOCR v3.10.0, según los hashes SHA-256 documentados. No se dispone de números de benchmarks comparativos frente a Tesseract u otras alternativas en la información proporcionada.

## Limitaciones y advertencias
- Es un espejo comunitario (`m92`), no el repositorio oficial; aunque los pesos coinciden por SHA-256 con RapidAI/RapidOCR v3.10.0, la responsabilidad del mantenimiento recae en el autor del espejo.
- No es un modelo de lenguaje: no genera texto original, no razona y no tiene ventana de contexto; las peticiones fuera del pipeline `image-to-text` (OCR) no aplican.
- La lista completa de 50 idiomas no se publica en la model card; la cobertura efectiva por idioma debe validarse empíricamente.
- La orientación de línea solo se corrige si se activa `use_cls=True` y se pasa explícitamente `Cls.ocr_version = OCRVersion.PPOCRV5`; de lo contrario RapidOCR usará una forma de entrada incorrecta (PP-OCRv4 `[N, 3, 48, 192]` frente a la esperada `[N, 3, 80, 160]`).
- El clasificador procede de la carpeta PP-OCRv5, no PP-OCRv6: mezcla de versiones por diseño, no por error del espejo.
- Usar `onnxruntime` sin `rapidocr` exige implementar manualmente el pre/postprocesado DBNet y CTC; no se incluye código de inferencia ni ejemplos fuera de Python.
- La precisión cae esperablemente en texto muy solapado, manuscrito, fuentes ornamentales o imágenes de baja resolución; la model card no documenta tasas de error por tipo de documento.
- Riesgo de alucinación en OCR: el decoder CTC puede producir transcripciones plausibles pero incorrectas en fragmentos borrosos; conviene usar el campo `scores` con umbrales para filtrar.
- Sin cuantizaciones adicionales publicadas; los ficheros ONNX no están cuantizados a int8, por lo que el tamaño mínimo queda en ~30 MB.
- La licencia Apache 2.0 permite uso comercial y modificación, pero las atribuciones a PaddlePaddle y RapidAI deben mantenerse.
- La fecha de creación del repositorio (2026-12-25) es muy reciente y el número de descargas (55) y likes (0) son bajos: la comunidad aún no lo ha validado ampliamente.

## Enlaces
- Hugging Face: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx
- Licencia upstream RapidOCR: https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
- Repositorio RapidAI/RapidOCR: https://github.com/RapidAI/RapidOCR
- Repositorio PaddlePaddle/PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Upstream de pesos en ModelScope: RapidAI/RapidOCR (v3.10.0), no disponible como URL directa en la información proporcionada
- Ficheros incluidos en el repo: `PP-OCRv6_det_small.onnx`, `PP-OCRv6_rec_small.onnx`, `ch_PP-LCNet_x0_25_textline_ori_cls_mobile.onnx`, `config.json`, `parity_report.json`, `verify_parity.py`, `checksums.sha256`, `LICENSE`
- Librería de inferencia recomendada: `rapidocr` (PyPI) y `onnxruntime`
- Consumidor citado en la model card: ParseExtract (descarga det + rec + `config.json`)
- Conjunto de prueba de verificación: Docling PDFs (`scale=2.0`, 4 hilos CPU)
