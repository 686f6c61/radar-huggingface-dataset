# medalion-tech/pl-ocr-quality-gate

## Resumen

pl-ocr-quality-gate es un clasificador de texto desarrollado por medalion-tech que actúa como puerta de calidad sobre texto extraído de PDF y OCR. Su función es decidir, página a página, si el texto extraído puede enviarse directamente a un parser rápido o a un índice RAG (`PASS_FAST`), si requiere una corrección ligera (`WARN_LIGHT_FIX`) o si debe escalarse a un modelo visión-lenguaje o a un OCR más pesado (`ESCALATE_VLM`). El modelo está pensado para entornos de contabilidad y procesamiento documental en polaco, con soporte adicional para inglés y alemán.

Técnicamente combina una capa determinista de reglas (menos de 0,1 ms) para detectar páginas vacías, caracteres de sustitución, control o PUA y mapeos de fuente corruptos del tipo `(cid:*)`, con una segunda capa basada en un encoder multi-cabeza afinado desde jhu-clsp/mmBERT-base. El backbone tiene 307M parámetros y el conjunto con cabeceras de clasificación ronda los 308M, con una ventana de 1024 tokens compuesta por `head 512 + mid 254 + tail 256` más los tokens especiales `[CLS]` y `[SEP]`.

Su relevancia actual reside en que ofrece inferencia local en CPU mediante ONNX W8A32 (311,9 MB frente a 1.234,5 MB en FP32, compresión de 4,0×) sin dependencia de PyTorch, lo que abarata el filtrado previo de páginas antes de invocar modelos de visión mucho más costosos. Además de la acción de routing, devuelve seis flags de defectos, un indicador continuo de degradación `severity_score` (0..1) y una bandera de incertidumbre `needs_review`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer multi-cabeza (ModernBERT/mmBERT) con cabeceras de clasificación; capa previa de reglas deterministas |
| Parametros totales | ~308M (307M backbone + cabeceras) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`head 512 + mid 254 + tail 256` + 2 tokens especiales) |
| Tipos de cuantizacion | ONNX W8A32 (pesos int8, activaciones fp32); FP32 de referencia |
| Idiomas soportados | pl, en, de |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (W8A32, 311,9 MB); checkpoint base en safetensors del modelo origen |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (familia mmBERT) afinado desde jhu-clsp/mmBERT-base con cabeceras de clasificación múltiple. La entrada se construye tomando 512 tokens del inicio, 254 del centro y 256 del final del texto de la página, lo que permite capturar cabeceras, cuerpo y pie de una página OCR sin exceder el contexto de 1024 tokens. Sobre esa representación se resuelven tres tareas simultáneas: la acción de routing (tres clases), las seis flags de defectos (`mojibake_encoding`, `missing_diacritics`, `ocr_char_noise`, `broken_layout_order`, `numeric_field_damage`, `gibberish_or_rotated`), el `severity_score` continuo y la bandera `needs_review`.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí indica que se evaluó sobre un conjunto sintético congelado (`test_synth`, n = 2.001 páginas de 723 documentos fuente distintos) y sobre 716 salidas OCR de 358 escaneos reales polacos con referencia VLM (gemma-4-31b-it). Se menciona un conjunto `train_v2` y se reportan métricas tras excluir 38 coincidencias textuales exactas entre entrenamiento y test, lo que sugiere un cuidado explícito por evitar filtración de datos. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineación.

## Capacidades

- Clasificación de routing en tres clases por página: `PASS_FAST`, `WARN_LIGHT_FIX`, `ESCALATE_VLM`.
- Detección de seis defectos de extracción: mojibake de codificación, ausencia de diacríticos polacos, ruido de caracteres OCR, orden de layout roto, daño en campos numéricos y texto basura o rotado.
- Indicador continuo de degradación `severity_score` en rango 0..1.
- Bandera de incertidumbre `needs_review` para revisión humana o escalado.
- Capa determinista ultrarrápida (<0,1 ms) para casos triviales: páginas vacías, caracteres de sustitución/control/PUA y mapeos `(cid:*)`.
- Multilingüe para pl, en y de, con especial énfasis en documentos contables polacos (facturas VAT, extractos, recibos) y facturas EN/DE.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.
- No soporta tool calling ni razonamiento multi-paso; su rol es el de filtro/clasificador dentro de un pipeline mayor.

## Casos de uso

- Routing adaptativo PDF/OCR: colocar el modelo como front-end antes de un VLM o de un OCR pesado, de modo que las páginas limpias extraídas con PyMuPDF o pdfplumber vayan directas al parser y solo las dañadas se escalen, reduciendo el coste por página.
- Control de calidad en contabilidad polaca: procesar facturas VAT, extractos bancarios y recibos, detectando columnas rotas y daños en campos numéricos antes de que los datos lleguen a un sistema de registro; la model card reporta 0 de 424 falsos positivos en documentos limpios EN/DE del conjunto sintético.
- Protección de índices RAG y DMS: filtrar extracciones basura antes de indexarlas en una base vectorial, evitando que texto corrupto degrade la búsqueda semántica.
- Integración con pl-doc-type-router: las páginas clasificadas como `PASS_FAST` o `WARN_LIGHT_FIX` pueden pasar al clasificador de tipo documental (tolerante a ruido OCR leve), mientras que las marcadas como `ESCALATE_VLM` se reenvían a lectura visual.
- Auditoría de pipelines OCR existentes: ejecutar el modelo sobre muestras históricas para medir la tasa de extracciones defectuosas y priorizar la mejora de fuentes o plantillas.
- Procesamiento en CPU sin GPU: al funcionar en ONNX W8A32 con onnxruntime, permite desplegar el filtro en servidores sin acelerador, útil en entornos on-premise con requisitos de residencia de datos.
- Detección de diacríticos perdidos: identificar textos polacos sin caracteres diacríticos para aplicar una corrección ligera en lugar de un OCR completo.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto sintético congelado `test_synth` (n = 2.001 páginas de 723 documentos):

| Metrica | Valor |
|---|---|
| Macro-F1 en `action` | 0,9646 |
| Accuracy en `action` | 98,55% |
| Macro-F1 en 6 defectos | 0,9388 |
| Omisiones críticas (`ESCALATE_VLM` → `PASS_FAST`) | 0,00% (0 / 1.104) |
| Falsos positivos (`PASS_FAST` → `ESCALATE_VLM`) | 0,40% (3 / 750) |
| Falsos positivos en documentos contables limpios EN/DE | 0,00% (0 / 424) |
| Pares mínimos correctos | 100,0% (342 / 342) |

Tras excluir 38 coincidencias textuales exactas entre `train_v2` y `test_synth` (n = 1.963): macro-F1 0,9694, accuracy 98,73%, omisiones críticas 0,00% (0 / 1.079), falsos positivos 0,41% (3 / 740) y macro-F1 de defectos 0,9494.

Comparativa interna citada en la model card:

| Modelo | Macro-F1 en `action` |
|---|---|
| pl-ocr-quality-gate | 0,9646 |
| TF-IDF char 2–5-gram + LogReg | 0,8854 |
| Estadísticas de caracteres | 0,4665 |

Sobre 716 salidas OCR de 358 escaneos reales polacos (referencia VLM gemma-4-31b-it, distribución 9 PASS / 51 WARN / 656 ESC):

| Metrica | Valor |
|---|---|
| Accuracy | 90,64% |
| Omisiones críticas | 1,07% (7 / 656), IC 95% [0,31%, 1,84%] |
| F1 en `ocr_char_noise` | 0,9622 |
| Baseline `always-ESCALATE_VLM` | 91,62% accuracy |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse sin GPU mediante onnxruntime, tokenizers, numpy y huggingface_hub.
- VRAM: no requiere VRAM; el artefacto ONNX W8A32 ocupa 311,9 MB en disco (FP32 de referencia: 1.234,5 MB).
- GPU: no es necesaria; en caso de usarse, cualquier GPU con soporte ONNX Runtime (CUDA o ROCm) puede acelerar el batching.
- Cabe en cualquier equipo consumer: el requisito es CPU y RAM suficiente para cargar el modelo (~0,3 GB) más el lote de inferencia.
- Despliegue: onnxruntime (recomendado por el autor), integrable en servicios Python; no se mencionan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de clasificador.
- Latencia: la capa de reglas se declara por debajo de 0,1 ms por página; no se publica latencia ni throughput end-to-end del encoder en la información disponible.
- El script `predict.py` incluido en el repo expone la clase `OcrQualityGateONNX` con parámetro de hilos (`threads=8`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| pl-ocr-quality-gate | Clasificador de calidad OCR (encoder + reglas) | ~308M | 1024 tokens | Macro-F1 0,9646 en routing (test sintético) | apache-2.0 |
| TF-IDF char 2–5-gram + LogReg | Baseline clásico | no aplica | no aplica | Macro-F1 0,8854 | no disponible |
| Estadísticas de caracteres | Baseline heurístico | no aplica | no aplica | Macro-F1 0,4665 | no disponible |
| always-ESCALATE_VLM | Baseline trivial | no aplica | no aplica | 91,62% accuracy en escaneos reales | no disponible |

No se dispone en la información proporcionada de comparaciones con otros clasificadores de calidad OCR de la misma categoría (por ejemplo, modelos basados en LayoutLM o Donut); esos datos figuran como no disponibles.

## Limitaciones y advertencias

- La puerta evalúa la integridad de la extracción de texto, no la corrección sustantiva ni aritmética del documento contable; no valida importes ni cuadres.
- El rendimiento se ha medido principalmente en dominios contables y de facturación polacos; su generalización a otros tipos documentales no está cuantificada.
- Sobre escaneos reales, las omisiones críticas son del 1,07% (7 de 656), por lo que persiste un riesgo residual de que una página dañada se clasifique como `PASS_FAST`.
- El baseline trivial `always-ESCALATE_VLM` alcanza 91,62% de accuracy en el conjunto real, superior al 90,64% del modelo; el valor del modelo está en reducir escalados innecesarios, no en maximizar accuracy bruta en distribuciones muy desbalanceadas.
- La evaluación sintética puede no reflejar la variedad de fuentes, plantillas y calidades de escaneo del mundo real.
- Soporte limitado a pl, en y de; otros idiomas no están cubiertos.
- Ventana de 1024 tokens con muestreo head/mid/tail: el contenido de la zona no muestreada del documento no influye en la decisión.
- Licencia apache-2.0 permite uso comercial, pero el modelo depende del backbone jhu-clsp/mmBERT-base, cuyas condiciones conviene verificar por separado.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-ocr-quality-gate
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo complementario del pipeline: https://huggingface.co/medalion-tech/pl-doc-type-router
- Imagen de ejemplo (tema claro): https://huggingface.co/medalion-tech/pl-ocr-quality-gate/resolve/main/assets/example_light.png
- Imagen de ejemplo (tema oscuro): https://huggingface.co/medalion-tech/pl-ocr-quality-gate/resolve/main/assets/example_dark.png
