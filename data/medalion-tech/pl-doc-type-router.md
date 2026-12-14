# medalion-tech/pl-doc-type-router

## Resumen

pl-doc-type-router es un clasificador y divisor de documentos desarrollado por medalion-tech, especializado en el tratamiento de documentos empresariales, contables, laborales, administrativos y médicos del contexto polaco. Se construye sobre el modelo base jhu-clsp/mmBERT-base (307M parámetros) y añade cabezas de clasificación para un total de aproximadamente 308M parámetros, con una ventana de contexto de 1024 tokens. Su relevancia actual radica en su alineación con el sistema KSeF (Krajowy System e-Faktur) polaco previsto para 2026, ya que incorpora 20 clases contable-financiero-fiscales adaptadas a esa realidad normativa.

El modelo resuelve dos problemas concretos: la clasificación de documentos en 37 tipos mutuamente excluyentes distribuidos en 6 dominios más una clase abierta (`inne_poza_zakresem`), y la determinación del rol de cada página dentro de un paquete de escaneos (`FIRST_OR_SINGLE_PAGE`, `CONTINUATION_PAGE`, `COVER_OR_EMPTY`), lo que permite segmentar documentos multipágina sin necesidad de un paso previo de OCR estructurado. Además, devuelve señales deterministas como la validación del número KSeF mediante CRC-8, la presencia de NIP del comprador en un recibo, la detección de divisas extranjeras o la dirección contable (`sale`/`purchase`/`unknown`) a partir del NIP de la empresa.

Su empaquetado en ONNX W8A32 (312,0 MB, compresión 4,0× respecto a 1 234,6 MB en FP32) permite inferencia local en CPU sin dependencia de PyTorch ni GPU, lo que lo hace adecuado para despliegues en sistemas de gestión documental (DMS) con requisitos de privacidad y coste bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con cabezas de clasificación múltiples |
| Parametros totales | ≈ 308M (307M base + cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (head 640 + tail 382 + 2 tokens especiales) |
| Tipos de cuantizacion | ONNX W8A32 (pesos int8, activaciones fp32) |
| Idiomas soportados | pl, en, de |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (W8A32, 312,0 MB); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de 307M parámetros con cobertura UTF-8 completa, sobre el que se añaden cabezas de clasificación para las tareas de tipo de documento, rol de página y señales auxiliares. La ventana de 1024 tokens se reparte de forma asimétrica entre el inicio (640 tokens) y el final (382 tokens) del documento, más 2 tokens especiales, una estrategia que prioriza la cabecera (donde aparecen los datos identificativos del documento) sin descartar el pie (donde suelen figurar importes, firmas o numeraciones).

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que la evaluación se realizó sobre un test congelado generado por una familia independiente de modelos (Muse-Glimmer-30B, n = 1 850 documentos, 37 clases), lo que sugiere un esfuerzo deliberado por evitar fuga de datos entre entrenamiento y evaluación. La innovación técnica destacable es la combinación de clasificación neuronal con señales deterministas (validación CRC-8 del número KSeF, detección de NIP, divisas, numeración de páginas) que se exponen como salidas estructuradas junto a las predicciones del modelo.

## Capacidades

- Clasificación de documentos en 37 clases mutuamente excluyentes distribuidas en 6 dominios (contabilidad-facturación, operaciones contables e impuestos, negocio-derecho-finanzas, RRHH-nóminas, administración-justicia, medicina) más una clase abierta.
- Clasificación del rol de página en paquetes de escaneos: `FIRST_OR_SINGLE_PAGE`, `CONTINUATION_PAGE`, `COVER_OR_EMPTY`, con flag de incertidumbre `page_role_needs_review`.
- Flag auxiliar de cualificación contable (`is_accounting_voucher`) para encaminar documentos a colas de contabilidad.
- Señales deterministas: `has_ksef_number` (validación CRC-8), `has_buyer_nip_on_receipt`, `foreign_currencies`, `page_numbering` y dirección contable `sale`/`purchase`/`unknown` cuando se proporciona el NIP de la empresa.
- Capacidades multilingües limitadas a polaco, inglés y alemán.
- No se mencionan soporte de tool calling, function calling, agentes ni modos de razonamiento extendido; es un modelo exclusivamente de clasificación.

## Casos de uso

- Segmentación de paquetes de escaneos en sistemas DMS: el modelo identifica qué páginas constituyen la primera página de un documento y cuáles son continuaciones, permitiendo dividir automáticamente un PDF multipágina en documentos individuales antes de su archivado.
- Enrutamiento de facturas en flujos KSeF: clasifica facturas VAT, correctivas, proforma, de anticipo, extranjeras y recibos, y valida el número KSeF mediante CRC-8, lo que permite dirigir cada documento a la cola contable adecuada.
- Automatización de la contabilidad de compras y ventas: con el NIP de la empresa, determina la dirección `sale`/`purchase` de cada factura y marca `is_accounting_voucher` para decidir si entra en la cola de justificantes.
- Gestión documental de RRHH: clasifica nóminas, contratos, certificados, solicitudes y CV, separando los documentos que requieren tratamiento contable (nóminas) del resto.
- Digitalización de expedientes médicos: distingue historiales, resultados de laboratorio, informes de imagen y recetas/derivaciones, facilitando el archivado por categoría en sistemas clínicos.
- Tramitación administrativa y judicial: clasifica escritos oficiales, resoluciones, documentos judiciales y de cobro, permitiendo su derivación al departamento correspondiente.
- Filtrado de documentos fuera de alcance: la clase `inne_poza_zakresem` permite descartar folletos, artículos o correspondencia general antes de pasarlos a pipelines más costosos.

## Benchmarks y rendimiento

| Conjunto de evaluación | n | macro-F1 | Acc@1 | Top-3 |
|---|---|---|---|---|
| test_muse (37 clases) | 1 850 | 0,9707 | 97,08% | 99,41% |
| test_muse, subconjunto contable (20 clases) | no disponible | 0,9750 | no disponible | no disponible |
| test_muse_ocr_noisy (37 clases) | 1 850 | 0,9641 | no disponible | no disponible |
| test_muse_ocr_noisy, subconjunto contable | no disponible | 0,9700 | no disponible | no disponible |
| test_muse_cont_headerless | 771 | 0,9440 | no disponible | 98,70% |
| page_role (test_muse) | no disponible | 0,8837 | no disponible | no disponible |
| page_role (cont_headerless) | no disponible | 0,9033 | no disponible | no disponible |

Además, la model card reporta 0,00% de errores seguros (0/200 y 0/74) al asignar proformas, pedidos, requerimientos o contratos a `faktura_vat`, y 100,0% (360/360) en pares de plantillas confundibles.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el formato ONNX W8A32 (312,0 MB) está diseñado para ejecutarse en CPU con onnxruntime.
- Memoria RAM estimada: no disponible de forma explícita, pero el tamaño del modelo (0,3 GB) sugiere un consumo moderado en CPU.
- GPU recomendadas: no aplica; el modelo no requiere GPU. Podría ejecutarse en GPU, pero no se documenta.
- Cabe en cualquier equipo consumer con CPU moderna; no se especifican requisitos mínimos de núcleos.
- Opciones de despliegue: onnxruntime (CPU), con dependencias `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| pl-doc-type-router | ≈ 308M | 1024 | apache-2.0 | Clasificación documental polaca (37 clases) + rol de página |
| jhu-clsp/mmBERT-base | 307M | no disponible | no disponible | Encoder multilingüe base, sin cabezas de clasificación |
| Clasificadores BERT genéricos | variable | variable | variable | Clasificación de texto general, sin taxonomía documental específica |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada; la comparativa se limita a señalar la relación con el modelo base y la ausencia de alternativas documentadas con la misma taxonomía.

## Limitaciones y advertencias

- El modelo no separa facturas de compra y venta a nivel de pesos; la dirección se infiere de forma determinista a partir de la etiqueta de rol que precede al NIP, devolviendo `unknown` si no hay encabezado inequívoco.
- `is_accounting_voucher` es solo una bandera de cualificación de clase, no una decisión fiscal ni una confirmación de integridad del justificante; para recibos debe verificarse aparte `has_buyer_nip_on_receipt` y el límite de 450 zł / 100 EUR de la factura simplificada.
- El modelo está entrenado para el contexto normativo polaco (KSeF 2026); su uso fuera de ese marco puede degradar la clasificación.
- Idiomas soportados limitados a polaco, inglés y alemán.
- Ventana de contexto de 1024 tokens con reparto asimétrico; documentos muy largos pueden perder información intermedia.
- Riesgo de alucinación en la clasificación cuando el documento no presenta encabezados claros, aunque se mitiga con la flag `page_role_needs_review` y la clase `inne_poza_zakresem`.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a OCR de baja calidad más allá del conjunto `test_muse_ocr_noisy`.
- Licencia apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-doc-type-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Resultados de búsqueda web: no se han encontrado enlaces relevantes adicionales (el único resultado disponible trata sobre computación en la nube y no guarda relación con el modelo).
