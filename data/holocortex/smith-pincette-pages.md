# Holocortex/Smith-Pincette-Pages

## Resumen

Smith-Pincette-Pages v0.55 es un modelo de extracción de información documental desarrollado por Holocortex, diseñado específicamente para la cadena de documentos del ciclo de compra a factura en equipos de compras y cuentas a pagar. El modelo lee el texto de una página de documento comercial, identifica su tipo (entre nueve categorías) y devuelve los campos estructurados como spans de caracteres con sus offsets exactos, lo que lo convierte en una herramienta de extracción determinista y auditable frente a alternativas generativas.

Técnicamente es un encoder `jhu-clsp/mmBERT-small` de 141,5 millones de parámetros, aumentado con cabeceras de extracción de spans específicas del dominio documental. Se distribuye en formato ONNX y se ejecuta localmente mediante onnxruntime en CPU o GPU CUDA, sin dependencia de servicios externos. Procesa textos de cualquier longitud mediante ventanas de 2.048 tokens con solapamiento de 256 tokens.

La relevancia actual del modelo reside en su enfoque: frente a los grandes modelos generativos que producen JSON propenso a alucinaciones, Smith-Pincette-Pages devuelve offsets de caracteres verificables sobre el texto de entrada, lo que facilita la validación, la trazabilidad y el cumplimiento en entornos de facturación y contabilidad. Se trata de una versión preview (v0.55), por lo que tanto el modelo como la API pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (jhu-clsp/mmBERT-small) con cabeceras de extracción de spans documentales |
| Parametros totales | 141,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 2.048 tokens con solapamiento de 256 tokens; entrada de cualquier longitud |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime en CPU o CUDA) |

## Arquitectura y entrenamiento

El modelo parte del encoder multilingüe `jhu-clsp/mmBERT-small` (141,5 M de parámetros) y le añade cabeceras especializadas de extracción de spans para 153 campos organizados en siete grupos (partes y referencias, factura y abono, albarán, cadena de pedido, solicitud de oferta, datasheet de componentes y declaración ambiental de producto). La salida es de tipo token-classification: cada campo se devuelve como un span con offsets de caracteres `(start, end, label, score, text, page)`, lo que permite localizar el valor exacto en el texto original.

El procesamiento se realiza por ventanas de 2.048 tokens con 256 tokens de solapamiento, lo que permite abordar documentos de cualquier longitud. No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo no procesa píxeles: para PDFs escaneados o fotografías es necesario aplicar OCR previo (por ejemplo, Docling con RapidOCR) y pasar el texto resultante, de modo que la calidad depende del OCR.

## Capacidades

- Clasificación de tipo de documento entre nueve categorías: factura, abono, albarán, solicitud de oferta, datasheet de componente electrónico, declaración ambiental de producto (EPD), otro sin campos, confirmación de pedido y orden de compra.
- Extracción de 153 campos como spans de caracteres con offsets, puntuación y número de página; cada tipo de documento devuelve solo sus propios campos.
- Extracción de partes y referencias: nombres y direcciones de vendedor, comprador y entrega, NIF-IVA, número de registro, EORI, persona de contacto, email, teléfono.
- Extracción de datos de factura: número de factura, fechas, importes netos, IVA, total bruto, condiciones de pago, IBAN, BIC, referencia de pago.
- Extracción de datos de albarán: número, fechas de envío y entrega, transportista, seguimiento, SSCC, pesos, bultos, clasificación de exportación, número UN.
- Extracción de cadena de pedido: número de pedido de venta, línea, GTIN, descuentos, fechas confirmadas, referencias de recepción de mercancía, periodos de servicio.
- Extracción de datos de solicitud de oferta: número de RFQ, plazo de oferta, plano y revisión, grado de material, norma, volumen anual, precio objetivo.
- Extracción de datos técnicos de datasheet: fabricante, serie, encapsulado, código de pedido, parámetros con valores mínimo/típico/máximo, estado RoHS/REACH, cualificación automotriz, nivel MSL.
- Extracción de datos de EPD: número de registro, operador del programa, verificador, fechas de emisión y validez, unidad declarada, módulos de ciclo de vida, indicadores.
- Filtrado selectivo de campos mediante `extract(text, labels={...})` para conservar solo los campos deseados.
- Definiciones de campo consultables mediante `model.definitions[label]`.
- Ejecución totalmente local sin llamadas a servicios externos.

## Casos de uso

- Automatización de cuentas a pagar: el modelo procesa el texto de facturas recibidas y extrae número, importes, IVA, IBAN y condiciones de pago como spans verificables, lo que permite validar cada valor contra el texto original antes de registrarlo en el ERP.
- Gestión de la cadena pedido-factura: al clasificar el tipo de documento y extraer referencias cruzadas (número de pedido, albarán, confirmación), facilita la conciliación de tres vías entre orden de compra, albarán y factura.
- Digitalización de albaranes y notas de entrega: extrae transportista, seguimiento, SSCC, pesos y bultos para alimentar sistemas de logística y control de recepciones.
- Procesamiento de solicitudes de oferta en compras técnicas: extrae plano, revisión, grado de material, norma, volumen anual y precio objetivo para preparar comparativas de proveedores.
- Enriquecimiento de catálogos de componentes electrónicos: extrae de datasheets parámetros con valores mínimo/típico/máximo, encapsulado, código de pedido y estado RoHS/REACH para bases de datos de ingeniería.
- Gestión de cumplimiento ambiental: extrae de EPD el número de registro, verificador, unidad declarada, módulos de ciclo de vida e indicadores para auditorías de sostenibilidad.
- Procesamiento por lotes en local: al ejecutarse con onnxruntime en CPU o GPU sin dependencias de red, es adecuado para pipelines que procesan grandes volúmenes de documentos con requisitos de confidencialidad.
- Clasificación y triaje documental: la salida de tipo de documento con puntuaciones permite enrutar documentos entrantes al flujo correspondiente antes de la extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 141,5 M de parámetros; en FP32 ocupa aproximadamente 0,57 GB de pesos, y en FP16 alrededor de 0,28 GB. La memoria total dependerá del tamaño de lote y de las ventanas de 2.048 tokens.
- GPU recomendadas: cualquier GPU CUDA con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con soporte CUDA; también funciona en CPU.
- Opciones de despliegue: onnxruntime (CPU o CUDA) a través de la librería `smith-pincette`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder ONNX de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Smith-Pincette-Pages v0.55 | 141,5 M | Ventanas de 2.048 tokens | Extracción de spans documentales (153 campos, 9 tipos) | Apache-2.0 | ONNX |
| LayoutLMv3 (referencia genérica) | ~133 M (base) | 512 tokens | Comprensión documental multimodal (texto + layout + imagen) | MIT / CC BY-NC-SA según variante | PyTorch |
| Donut (referencia genérica) | ~200 M | 2.048 tokens | OCR-free document understanding generativo | MIT | PyTorch |
| LiLT (referencia genérica) | ~130 M | 512 tokens | Comprensión de layout independiente del idioma | MIT | PyTorch |

Nota: los modelos de comparación son referencias genéricas de la categoría; no se dispone de datos de rendimiento comparativo publicados para Smith-Pincette-Pages en la información disponible.

## Limitaciones y advertencias

- Versión preview (v0.55): el autor advierte de que el modelo y la API pueden cambiar y de que existen asperezas por pulir.
- El modelo lee texto, nunca píxeles: para PDFs escaneados o fotografías es imprescindible aplicar OCR previo, y la calidad de extracción dependerá de la calidad del OCR.
- No se han publicado datos sobre idiomas soportados; el comportamiento multilingüe es incierto y debe validarse antes de usarlo en documentos no ingleses.
- No se han publicado detalles sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez.
- Riesgo de alucinación estructural bajo por el enfoque de extracción de spans (los valores se localizan en el texto), pero pueden producirse errores de etiquetado o spans incorrectos, especialmente con layouts atípicos o texto ruidoso.
- La cobertura se limita a los 153 campos y nueve tipos de documento definidos; documentos fuera de ese ámbito caerán en la categoría "other" sin extracción de campos.
- Licencia Apache-2.0: permite uso comercial, pero al ser una versión preview conviene evaluar la estabilidad de la API antes de integrarla en producción.
- El repositorio tiene 1,2 GB, lo que sugiere que incluye artefactos adicionales además de los pesos; conviene revisar el contenido antes de desplegarlo en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Holocortex/Smith-Pincette-Pages
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio del paquete: https://github.com/holocortex/Smith-Pincette-Models
- Docling (OCR recomendado para escaneos): https://github.com/docling-project/docling
