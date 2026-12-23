# medalion-tech/pl-ocr-quality-gate

## Resumen

`pl-ocr-quality-gate` es un clasificador de texto en tres clases desarrollado por medalion-tech que evalúa la calidad técnica del texto extraído de una página de PDF o de un OCR y decide si puede pasar directamente a un parser rápido (`PASS_FAST`), si requiere una corrección ligera (`WARN_LIGHT_FIX`) o si debe reenviarse a un modelo de visión (VLM) para releer la página desde la imagen (`ESCALATE_VLM`). Está afinado a partir de `jhu-clsp/mmBERT-base` (308 millones de parámetros, ventana de 1024 tokens) y se distribuye también como variante ONNX cuantizada W8A32 de 312 MB que funciona en CPU sin PyTorch.

El modelo resuelve un problema concreto de coste en pipelines de documentos: filtrar páginas limpias antes de invocar un VLM o un motor OCR pesado. Sobre un conjunto de test de 2001 páginas de 723 documentos fuera de entrenamiento, alcanza un macro-F1 de 0,965 en la selección de acción (frente a 0,885 de una línea base TF-IDF con n-gramas de caracteres y regresión logística) y 0,939 en la detección de seis categorías de defecto, con una tasa de falsos positivos del 0,40% en páginas limpias.

Su relevancia actual radica en que combina una capa de reglas determinista (menos de 0,1 ms) con un encoder multilingüe (unos 262 ms por página en CPU con 8 hilos), lo que permite desplegarlo en infraestructura sin GPU en flujos de facturación, contabilidad y RAG documental en polaco, inglés y alemán.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-cabeza (fine-tune de `jhu-clsp/mmBERT-base` / ModernBERT) más capa previa de reglas deterministas |
| Parametros totales | 308 millones (encoder); el repo completo ocupa 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (compuestos por inicio, centro y final de la página) |
| Tipos de cuantizacion | ONNX W8A32 (312 MB); pesos originales del encoder en precisión completa |
| Idiomas soportados | Polaco (pl), inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (variante cuantizada W8A32) y pesos del modelo base; el repo incluye `predict.py` para inferencia con `onnxruntime` |

## Arquitectura y entrenamiento

La bramera combina dos capas. La capa 1 (`layer = 1`) es un conjunto de reglas que comprueba primero la presencia de mapeos de fuente rotos `(cid:...)`, caracteres de reemplazo `\ufffd`, caracteres del área privada de Unicode y caracteres de control (`SEVERE_CONTROL_OR_CID`). A continuación trata las páginas vacías: si `page_has_images=False` devuelve `PASS_FAST` (`BLANK_TEXT_ONLY_PAGE`), y si la página es un escaneo vacío (`True` o `None`) o el texto tiene menos de 25 caracteres alfanuméricos fuerza `ESCALATE_VLM` (`EMPTY_OR_NEAR_EMPTY`).

Las páginas restantes pasan a la capa 2 (`layer = 2`), un encoder multi-cabeza afinado desde `jhu-clsp/mmBERT-base` que devuelve la distribución de probabilidad sobre las tres acciones (`probs`, `confidence`), las puntuaciones brutas de seis defectos (`defect_scores`), la lista de defectos que superan umbral (`defects`), un indicador continuo de degradación `severity_score` entre 0 y 1 y una bandera `needs_review`. Las seis categorías de defecto son: errores de codificación o mapeo de fuente, ausencia de caracteres diacríticos polacos, ruido de caracteres OCR, orden de columnas y tablas roto, campos numéricos dañados y texto ilegible o escaneo rotado. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Clasificación de texto en tres acciones operativas: `PASS_FAST`, `WARN_LIGHT_FIX` y `ESCALATE_VLM`.
- Detección de seis categorías de defecto: `mojibake_encoding`, `missing_diacritics`, `ocr_char_noise`, `broken_layout_order`, `numeric_field_damage` y `gibberish_or_rotated`.
- Puntuación continua de degradación (`severity_score`, 0-1) y bandera de incertidumbre (`needs_review`) para enrutamiento fino.
- Procesamiento por lotes (`predict_batch`) con inferencia ONNX en CPU sin dependencia de PyTorch.
- Soporte multilingüe para polaco, inglés y alemán.
- Capa de reglas previa que resuelve casos triviales (páginas vacías, mapeos `(cid:...)`, caracteres de control) en menos de 0,1 ms.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutamiento previo en pipelines de extracción de PDF: el modelo filtra páginas limpias extraídas con `PyMuPDF` o `pdfplumber` y las envía directamente al parser o al clasificador de documentos (`pl-doc-type-router`), reservando el VLM solo para páginas con daños graves, lo que reduce el coste por documento.
- Procesamiento de facturas y documentos contables polacos: detecta campos numéricos dañados (`numeric_field_damage`) y errores de codificación en importes netos, IVA y brutos antes de que lleguen al ERP, donde deben combinarse con validaciones de NIP, IBAN y KSeF.
- Ingesta de documentos para bases vectoriales RAG: evita indexar texto con ruido OCR o con orden de columnas roto, que degradaría la recuperación semántica; las páginas con `WARN_LIGHT_FIX` pueden pasar por una corrección ligera antes de la indexación.
- Digitalización de extractos bancarios y recibos: separa páginas que solo han perdido los diacríticos polacos (corregibles con una pasada ligera) de escaneos ilegibles o rotados que requieren relectura desde imagen.
- Control de calidad en pipelines OCR masivos: mide la tasa de degradación por lote mediante `severity_score` y la bandera `needs_review`, y permite decidir si un motor OCR concreto está produciendo resultados aceptables sobre un corpus.
- Despliegue en entornos sin GPU: la variante ONNX W8A32 (312 MB) se ejecuta en CPU con `onnxruntime` a unos 262 ms por página con 8 hilos, adecuada para servicios de back-office con volumen moderado.
- Filtrado previo en sistemas de gestión documental de pymes: descarta páginas vacías o con mapeos de fuente rotos antes de invocar modelos de visión, con una tasa de falsos positivos del 0,40% en páginas limpias.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de test de 2001 páginas de 723 documentos fuera de entrenamiento:

| Metrica | pl-ocr-quality-gate | TF-IDF n-gramas + regresion logistica |
|---|---|---|
| Macro-F1 seleccion de accion | 0,965 | 0,885 |
| F1 deteccion de seis categorias de defecto | 0,939 | no disponible |
| Paginas de escalado no detectadas (de 1104) | 0 | no disponible |
| Falsos positivos en paginas limpias | 0,40% (3 de 750) | no disponible |
| Latencia capa de reglas | < 0,1 ms | no disponible |
| Latencia encoder (CPU, 8 hilos) | ~262 ms por pagina | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la variante ONNX W8A32, que se ejecuta en CPU; el encoder completo de 308 millones de parámetros puede cargarse en GPU con unos 1,2-2 GB en FP16, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el caso de uso documentado es CPU con `onnxruntime`.
- Cabe en GPU de consumo: sí, el encoder de 308 millones de parámetros cabe en cualquier GPU con 2 GB o más, aunque no es el escenario objetivo.
- Opciones de despliegue: `onnxruntime` con `tokenizers`, `numpy` y `huggingface_hub` (dependencias indicadas por el autor); el repositorio incluye `predict.py` con la clase `OcrQualityGateONNX`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: menos de 0,1 ms para la capa de reglas y unos 262 ms por página para el encoder en CPU con 8 hilos; el throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-ocr-quality-gate | 308 M (encoder) | 1024 tokens | Clasificacion de calidad OCR en 3 acciones y 6 defectos | Apache 2.0 | ONNX y pesos del modelo base |
| TF-IDF n-gramas + regresion logistica (linea base del autor) | No aplica | No aplica | Clasificacion de calidad OCR | No disponible | No disponible |
| jhu-clsp/mmBERT-base | 308 M (base) | 8192 tokens (modelo base) | Encoder multilingue general | No disponible en la informacion | Hugging Face |

No se han identificado en la información proporcionada otros modelos comparables específicos para enrutamiento de calidad OCR.

## Limitaciones y advertencias

- Evalúa únicamente la calidad técnica del texto extraído, no la corrección semántica ni contable del documento; en sistemas contables debe combinarse con validaciones de campos (sumas de neto, IVA y bruto, checksums de NIP, IBAN y KSeF).
- La capa de reglas puede forzar `ESCALATE_VLM` en páginas con menos de 25 caracteres alfanuméricos, lo que afecta a documentos con portadas o separadores legítimos.
- El contexto de 1024 tokens se construye con inicio, centro y final de la página, por lo que defectos localizados en zonas intermedias no muestreadas podrían no detectarse.
- Los idiomas soportados son polaco, inglés y alemán; el rendimiento en otros idiomas no está documentado.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica al ser un clasificador) ni comportamiento con documentos manuscritos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de adopción externa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-base` debe verificarse por separado si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/medalion-tech/pl-ocr-quality-gate
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
