# medalion-tech/pl-doc-type-router

## Resumen

pl-doc-type-router es un clasificador de documentos en formato ONNX desarrollado por medalion-tech, orientado a la segmentación y enrutado automático de páginas dentro de paquetes de escaneos empresariales, contables, de recursos humanos, administrativos y médicos. Está construido sobre un encoder de doble cabeza ajustado a partir de jhu-clsp/mmBERT-base (308 millones de parámetros), con una ventana de 1024 tokens que cubre los 640 tokens iniciales y los 382 finales de cada página.

El modelo asigna cada página a una de 37 categorías (incluyendo 20 tipos de documentos contables y fiscales alineados con el contexto KSeF 2026 en Polonia, más la clase `inne_poza_zakresem`), determina su posición dentro del paquete (`FIRST_OR_SINGLE_PAGE`, `CONTINUATION_PAGE` o `COVER_OR_EMPTY`) y devuelve señales auxiliares deterministas: validez del número KSeF con suma de control CRC-8, presencia de NIP del comprador en tickets fiscales, divisas extranjeras, numeración de páginas y dirección contable (`sale`, `purchase` o `unknown`) respecto al NIP de la empresa proporcionado.

Es relevante ahora porque resuelve un problema operativo concreto en despachos contables y sistemas DMS/ERP: separar automáticamente documentos que no son justificantes contables (proformas, pedidos, requerimientos de pago, contratos) de las facturas que sí deben contabilizarse, sin depender de PyTorch en producción (el paquete ONNX W8A32 de 312 MB funciona en CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de doble cabeza (basado en jhu-clsp/mmBERT-base / ModernBERT) |
| Parametros totales | 308 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (640 iniciales + 382 finales de página) |
| Tipos de cuantizacion | ONNX W8A32 (312 MB) |
| Idiomas soportados | pl, en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (runtime onnxruntime) |

## Arquitectura y entrenamiento

El modelo es un encoder de doble cabeza ajustado (fine-tuned) desde jhu-clsp/mmBERT-base, un modelo multilingüe basado en ModernBERT con 308 millones de parámetros. La ventana de 1024 tokens se reparte de forma asimétrica entre el inicio (640 tokens) y el final (382 tokens) de cada página, lo que permite capturar tanto los encabezados identificativos como los pies con numeración o totales. El modelo se combina con reglas de validación deterministas en `predict.py` para números KSeF (suma de control CRC-8) y NIP.

La model card indica que el conjunto de test consta de 1850 documentos generados por un modelo lingüístico separado (`Muse-Glimmer-30B`). No se proporcionan detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es el enfoque híbrido: clasificación neuronal más señales auxiliares deterministas (validación de KSeF, detección de NIP en tickets, dirección contable basada en reglas cuando aparece un encabezado explícito de rol como `Sprzedawca`/`Wystawca` o `Nabywca`/`Odbiorca`).

## Capacidades

- Clasificación de páginas en 37 categorías de documentos agrupadas en 7 dominios: contabilidad y facturación (9 clases), operaciones contables e impuestos (11), negocio/derecho/finanzas (6), RRHH y nóminas (4), administración y juzgados (2), medicina (4) y fuera de alcance (1).
- Detección de la rol de página dentro de un paquete: `FIRST_OR_SINGLE_PAGE`, `CONTINUATION_PAGE`, `COVER_OR_EMPTY`, con flag de revisión `page_role_needs_review`.
- Retorno de los tres mejores candidatos (`doc_type_top3`), confianza (`confidence`) y flag `needs_review` cuando la confianza baja de 0,80 o la ventaja sobre la segunda clase baja de 0,35.
- Señales deterministas auxiliares: `has_ksef_number` (validación CRC-8), `has_buyer_nip_on_receipt`, `foreign_currencies`, `page_numbering` y `accounting_direction`.
- Soporte multilingüe para polaco, inglés y alemán.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de texto, no un modelo generativo.

## Casos de uso

- Separación de paquetes de escaneos en despachos contables: el modelo identifica qué páginas corresponden a facturas contabilizables y cuáles son proformas, pedidos, requerimientos de pago o contratos, evitando que entren en la cola de contabilización. Es adecuado por su clasificación en 20 tipos contables y la flag `is_accounting_voucher`.
- Segmentación de PDF multipágina en sistemas DMS/ERP: mediante `page_role` y `page_role_needs_review`, el sistema detecta dónde empieza y termina cada documento dentro de un lote escaneado, incluyendo páginas de continuación sin encabezado.
- Validación de tickets fiscales: la señal `has_buyer_nip_on_receipt` permite comprobar si un ticket incluye el NIP completo del comprador con suma de control válida, requisito para deducción en el contexto fiscal polaco.
- Enrutado de documentación mixta en gestoría: el modelo separa documentos de RRHH, escritos judiciales y administrativos, y documentación médica de los paquetes contables, dirigiendo cada tipo al flujo correspondiente.
- Verificación de números KSeF: la validación CRC-8 del número KSeF en `predict.py` permite descartar facturas con identificadores inválidos antes de enviarlas al sistema de contabilidad.
- Clasificación previa en pipelines de OCR: al operar sobre texto extraído, puede colocarse como paso posterior al OCR para enrutar páginas antes de procesos más costosos, con un coste aproximado de 289 ms por página en CPU con 8 hilos.
- Determinación de dirección contable: cuando el texto contiene encabezados explícitos de rol, `accounting_direction` indica si el documento es de venta o de compra respecto al NIP de la empresa, útil para conciliaciones bancarias y contables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en 37 clases (1850 documentos de test) | 0,971 |
| Macro-F1 en 20 clases contables | 0,975 |
| Macro-F1 en detección de rol de página | 0,884 |
| Macro-F1 con ruido OCR | 0,964 (caída de 0,66 puntos porcentuales) |
| Macro-F1 en páginas de continuación sin encabezado | 0,944 (98,7% en Top-3) |
| Latencia ONNX W8A32 en CPU (8 hilos) | ~289 ms por página |

La model card indica que en ninguno de estos tests el modelo confundió con alta confianza proformas, pedidos, requerimientos de pago ni contratos con facturas VAT. No se han publicado resultados de benchmarks en la información disponible comparando con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el paquete ONNX W8A32 de 312 MB está diseñado para ejecutarse en CPU).
- GPU recomendadas: no disponibles; el modelo está orientado a ejecución en CPU con ONNX Runtime.
- Cabe en cualquier CPU moderna; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime (dependencias: `onnxruntime`, `tokenizers`, `numpy`, `huggingface_hub`).
- Latencia estimada: ~289 ms por página en CPU con 8 hilos (paquete W8A32).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-doc-type-router | 308 M | 1024 tokens | Clasificación de documentos (37 clases) + rol de página + señales KSeF/NIP | Apache 2.0 | ONNX en Hugging Face |
| jhu-clsp/mmBERT-base | 308 M | No disponible | Encoder multilingüe base (sin clasificación específica) | No disponible | Hugging Face |
| Clasificadores genéricos de documentos | no disponible | no disponible | Clasificación genérica de documentos | variable | variable |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. La comparativa con jhu-clsp/mmBERT-base es directa en cuanto a arquitectura base (el modelo es un fine-tuning de este), pero no se han publicado métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el entrenamiento se realizó sobre documentos generados por un modelo lingüístico (`Muse-Glimmer-30B`), lo que puede introducir diferencias respecto a documentos reales.
- Riesgo de alucinación: al ser un clasificador, no genera texto; el riesgo se manifiesta como clasificaciones erróneas en documentos atípicos o fuera de las 37 clases.
- Limitaciones de contexto: la ventana de 1024 tokens cubre solo 640 tokens iniciales y 382 finales; páginas con información clave en el centro podrían clasificarse peor.
- Limitaciones de idioma: soporta pl, en y de; documentos en otros idiomas caerán probablemente en `inne_poza_zakresem`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; verificar los términos completos en el repositorio.
- Caveat importante: el campo `is_accounting_voucher` es solo una cualificación preliminar de la clase para la cola contable y no sustituye la decisión fiscal; para tickets fiscales el sistema contable debe comprobar por separado la presencia del NIP del comprador y el límite de importe de la factura simplificada (450 PLN / 100 EUR).
- El modelo no separa en sus pesos "factura de compra" de "factura de venta"; la dirección se determina por reglas en `predict.py` solo cuando hay un encabezado explícito de rol.
- Las métricas publicadas se obtuvieron sobre un conjunto de test generado por un modelo lingüístico, no sobre documentos reales escaneados; el rendimiento en producción con escaneos reales no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/medalion-tech/pl-doc-type-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
