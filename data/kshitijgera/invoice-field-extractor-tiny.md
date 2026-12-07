# kshitijgera/invoice-field-extractor-tiny

## Resumen

invoice-field-extractor-tiny es un modelo de clasificación de tokens (token classification) desarrollado por el usuario kshitijgera, pensado para extraer cinco campos estructurados de texto plano de facturas: proveedor (vendor), número de factura (invoice_number), fecha (date), fecha de vencimiento (due_date) e importe total (total). El modelo devuelve estos campos como un objeto JSON. Se trata de un proyecto de aprendizaje sobre extracción estructurada, tal y como el propio autor declara de forma explícita en la model card, y no de un parser de facturas listo para producción.

Técnicamente es un ajuste fino (fine-tuning) de BERT-tiny (google/bert_uncased_L-2_H-128_A-2), con 4.370.827 parámetros totales, 2 capas y dimensión oculta de 128. El entrenamiento se realizó sobre 5.000 ejemplos sintéticos generados por plantillas, con 6 épocas en CPU y un tiempo aproximado de 2 minutos. El modelo opera sobre texto plano, con una longitud máxima de 96 word pieces, y no incorpora OCR ni procesamiento de layout o imágenes.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo mínimo y reproducible de un pipeline de extracción de información con etiquetado BIO, con scripts de generación de datos y entrenamiento incluidos en el repositorio, y con una exportación ONNX que alimenta una demo ejecutable en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-tiny (transformer encoder, 2 capas, hidden 128, 2 cabezas de atención) |
| Parametros totales | 4.370.827 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 word pieces (truncado) |
| Tipos de cuantizacion | no disponible (existe exportación ONNX de los mismos pesos) |
| Idiomas soportados | inglés (texto de entrenamiento en inglés; no se declaran otros idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model.onnx) |

## Arquitectura y entrenamiento

El modelo parte de google/bert_uncased_L-2_H-128_A-2, un encoder BERT de 2 capas con dimensión oculta 128, sobre el que se añade una cabeza de clasificación de tokens con etiquetado BIO (un par de etiquetas por cada uno de los cinco campos). El vocabulario es el uncased estándar de BERT. No se entrena desde cero: se realiza un ajuste fino supervisado sobre la tarea de extracción.

Los datos provienen de un generador basado en plantillas que produce 5.000 ejemplos de entrenamiento (dataset kshitijgera/synthetic-invoice-fields), con nombres de proveedor, números y fechas ficticios y un conjunto reducido de layouts y divisas (USD, INR, EUR, SGD, AED, GBP). El entrenamiento usó 6 épocas, optimizador AdamW, learning rate 1e-3, batch size 32 y longitud máxima 96, ejecutado en CPU en unos 2 minutos. No se documenta uso de RLHF, DPO ni decodificación especulativa; la innovación técnica destacable es la simplicidad y reproducibilidad del pipeline (scripts gen.py y train.py en el repositorio) y la exportación ONNX verificada frente a PyTorch con una diferencia máxima de logits de aproximadamente 1e-5.

## Capacidades

- Extracción de cinco campos concretos de texto de facturas: vendor, invoice_number, date, due_date y total.
- Salida estructurada en formato JSON a partir de texto plano.
- Etiquetado BIO de tokens para delimitar los valores de cada campo.
- Ejecución en CPU y en navegador mediante la exportación ONNX.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de capacidades multilingües declaradas.
- No procesa imágenes, OCR, tablas ni líneas de detalle de factura.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Prototipado educativo de extracción de información: sirve para demostrar un pipeline completo (generación de datos sintéticos, etiquetado BIO, entrenamiento y evaluación) en cuestión de minutos y en CPU, lo que lo hace adecuado para docencia y pruebas de concepto.
- Extracción de campos en texto ya digitalizado: si un sistema previo (OCR o parser de PDF) ya ha producido texto plano con un formato similar a las plantillas, el modelo puede recuperar vendor, número de factura, fechas e importe como JSON.
- Demo interactiva en navegador: la exportación ONNX permite ejecutar el modelo localmente en una página web (Space invoice-field-extractor-demo) sin backend, útil para validar la viabilidad de inferencia en cliente.
- Generación de datos sintéticos para otras tareas: el script gen.py y el dataset asociado pueden reutilizarse como base para crear corpus etiquetados de facturas con fines de experimentación.
- Baseline de referencia: al ser un modelo de 4,4 M de parámetros con métricas conocidas sobre datos sintéticos, sirve como línea base mínima contra la que comparar modelos mayores en tareas de extracción estructurada.
- Pruebas de integración de un pipeline de extracción: permite validar el contrato de salida JSON (nombres de campo y formato) antes de sustituir el modelo por uno entrenado con datos reales.

## Benchmarks y rendimiento

Exactitud de coincidencia exacta por campo sobre 500 ejemplos reservados del mismo generador sintético:

| Campo | Exactitud |
|---|---|
| vendor | 1.000 |
| invoice_number | 1.000 |
| date | 0.992 |
| due_date | 0.994 |
| total | 0.984 |
| all_fields_exact | 0.976 |

Estos resultados reflejan el aprendizaje de las plantillas del generador y no el rendimiento sobre facturas reales. El autor solo probó dos ejemplos escritos manualmente fuera de las plantillas: acertó la mayoría de campos y falló el proveedor cuando el texto empezaba con una cabecera «TAX INVOICE». No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (4,4 M de parámetros); en la práctica cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU y en el navegador mediante ONNX.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (incluido el Space de demostración en navegador); no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma medida; el entrenamiento completo en CPU tardó unos 2 minutos, lo que da una idea del reducido coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| invoice-field-extractor-tiny | 4,4 M | 96 word pieces | Extracción de 5 campos de facturas (texto plano) | Apache-2.0 | Hugging Face, ONNX, demo en navegador |
| google/bert_uncased_L-2_H-128_A-2 (modelo base) | ~4,4 M | 512 word pieces (arquitectura BERT) | Representaciones generales; requiere cabeza de tarea | Apache-2.0 | Hugging Face |
| Modelos de extracción de documentos con layout (por ejemplo, LayoutLM y familia) | decenas a cientos de millones | variable | Extracción sobre imagen y layout de documento | variable según modelo | Hugging Face |

La comparación con modelos de extracción documental con layout es solo orientativa: este modelo no procesa imágenes ni layout, por lo que la categoría de uso no es equivalente. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con texto sintético en inglés, de un solo bloque, con un puñado de layouts y divisas; no se ha probado con documentos reales.
- Acepta solo texto plano: no hay OCR, tablas, líneas de detalle, layout ni imágenes.
- No se ha probado en otros idiomas ni con entradas largas; trunca a 96 word pieces.
- Las métricas publicadas miden el ajuste a las plantillas del generador, no la generalización a facturas reales.
- El propio autor advierte de que no debe usarse para contabilidad o pagos sin verificar cada valor.
- No es un parser de facturas para producción; es un proyecto de aprendizaje.
- Riesgo de alucinación y de asignación incorrecta de campos en formatos no vistos (por ejemplo, cabeceras tipo «TAX INVOICE»).
- Licencia Apache-2.0: permite uso comercial, pero sin garantías del autor sobre idoneidad para producción.
- No se declaran sesgos específicos más allá de los derivados de los datos sintéticos y del dominio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijgera/invoice-field-extractor-tiny
- Dataset sintético: https://huggingface.co/datasets/kshitijgera/synthetic-invoice-fields
- Demo en navegador (ONNX): https://huggingface.co/spaces/kshitijgera/invoice-field-extractor-demo
- Modelo base: https://huggingface.co/google/bert_uncased_L-2_H-128_A-2
