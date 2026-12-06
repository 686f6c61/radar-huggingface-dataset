# masterofaudio2077/arabic-nougat-egyptian-receipts-json

## Resumen

Arabic Nougat Egyptian Receipts JSON es un modelo de vision-encoder-decoder especializado en la transcripcion de recibos y facturas egipcias a JSON estructurado. Lo desarrolla el usuario independiente masterofaudio2077 y deriva de un ajuste fino completo (full fine-tune) de su modelo base arabic-nougat-base-books-ocr, orientado originalmente a OCR de libros en arabe. El modelo resuelve un problema concreto: extraer campos estructurados (comercio, direccion, numero de recibo, fecha, total e items con nombre, cantidad, precio unitario e importe) a partir de la imagen de un ticket, manteniendo los digitos tal como aparecen impresos, incluidos los indicos.

Con 348,7 millones de parametros y un repositorio de 2,8 GB en safetensors, el modelo se distribuye bajo licencia Apache 2.0 y esta etiquetado para el pipeline image-to-text. Su relevancia actual radica en la escasez de modelos OCR especializados en arabe egipcio con salida JSON directamente consumible por pipelines de automatizacion contable. La version 2, descrita en la model card, corrige el principal defecto de la version 1 (invencion de comercio y direccion cuando el recibo no los incluye) mediante un entrenamiento con recortes aleatorios de cabecera y pie en el 40% de los ejemplos.

Es importante senalar que todos los resultados publicados en la model card se han medido sobre recibos sinteticos, no reales, y que la unica foto real probada revela limitaciones significativas en la extraccion de items. El modelo es, por tanto, una base prometedora pero no un sistema listo para produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (VisionEncoderDecoderModel de transformers) |
| Parametros totales | 348.736.012 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32/safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | arabe (ar), con enfasis en arabe egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | masterofaudio2077/arabic-nougat-base-books-ocr |
| Dataset de ajuste | masterofaudio2077/egyptian-receipts-ocr (CC-BY-4.0) |
| Tamano del repositorio | 2,8 GB |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Nougat, un esquema vision-encoder-decoder en el que un encoder visual procesa la imagen del documento y un decoder autorregresivo genera la secuencia de texto, en este caso un objeto JSON. El modelo base arabic-nougat-base-books-ocr fue entrenado para OCR de libros en arabe; este ajuste lo especializa en recibos egipcios. El entrenamiento se realizo como full fine-tune sobre el dataset sintetico egyptian-receipts-ocr, con anotaciones marcadas como synthetic_exact.

La version 2, la actual en la rama main, entrena durante 2000 pasos e introduce una innovacion clave respecto a la version 1: recorta aleatoriamente la cabecera y/o el pie del 40% de los recibos de entrenamiento y reescribe el objetivo para incluir solo los campos visibles. Esto ataca el fallo de la version 1, que convertia la primera linea impresa en el nombre del comercio porque todos los ejemplos de entrenamiento tenian cabecera. Ademas, la definicion de "JSON valido" se endurece en la version 2 (una clave repetida invalida la salida), por lo que sus metricas no son directamente comparables con el 97,5% de la version 1. No se documentan detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO; la generacion se evalua con decodificacion greedy en fp32 sobre CPU.

## Capacidades

- Extraccion de texto de imagenes de recibos y facturas en arabe egipcio y conversion directa a JSON estructurado.
- Generacion de un esquema fijo con los campos merchant, merchant_en, address, receipt_no, date, total e items (name, qty, unit_price, amount).
- Preservacion literal de los valores tal como estan impresos, incluidos los digitos indicos.
- Manejo de recibos con cabecera y pie ausentes o recortados, gracias al entrenamiento con recortes aleatorios de la version 2.
- Supresion de campos inventados: en la version 2, si el comercio o la direccion no aparecen en la imagen, se omiten en lugar de fabricarse.
- Salida JSON parseable con alta tasa de validez sobre datos sinteticos (98,2% en el conjunto de test completo).
- No se documenta soporte de tool calling, function calling, agentes, vision general, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al arabe; el campo merchant_en sugiere cierto manejo de nombres de comercio en caracteres latinos, pero no se detalla.

## Casos de uso

- Digitalizacion de tickets de compra para contabilidad: el modelo convierte la foto de un recibo en un JSON con total, fecha e items, que puede volcarse directamente a un ERP o a una hoja de calculo. Es adecuado por su esquema fijo y su alta validez JSON en datos sinteticos, aunque requiere validacion de importes en fotos reales.
- Automatizacion de gastos de empleados: a partir de la imagen de una factura de restaurante o comercio, se extraen los campos necesarios para reembolsos, con la ventaja de que la version 2 no inventa comercio ni direccion cuando no aparecen.
- Procesamiento por lotes de archivos de recibos escaneados: al ser un modelo pequeno (348,7 M de parametros), puede ejecutarse en CPU en fp32 para lotes moderados, lo que facilita pipelines de digitalizacion masiva sin GPU dedicada.
- Extraccion de lineas de detalle para analitica de compras: los campos items permiten reconstruir el desglose de productos, util para estudios de precios o control de inventario, siempre que se verifiquen los importes por linea.
- Integracion en aplicaciones moviles de gestion de gastos: el tamano reducido del modelo permite despliegues en servidores modestos o incluso en dispositivos con suficiente memoria, sirviendo de motor OCR para una app de finanzas personales.
- Preprocesamiento para sistemas de auditoria fiscal: el JSON generado puede alimentar validadores que comprueben coherencia entre total, items y fecha, reduciendo la revision manual de tickets egipcios.
- Generacion de datos de entrenamiento o evaluacion: al producir JSON estructurado, el modelo puede usarse para etiquetar automaticamente grandes volumenes de imagenes de recibos, con revision humana posterior.

## Benchmarks y rendimiento

Resultados sobre recibos sinteticos de test con decodificacion greedy, segun la model card:

| Filas de test | n | JSON valido | Numeros exactos | CER nombre de item | CER de pagina | Total exacto | Fecha exacta | receipt_no exacto | Comercio inventado |
|---|---|---|---|---|---|---|---|---|---|
| Todas | 433 | 98,2% | 87,0% | 0,367 | 0,096 | 86,2% | 78,0% | 74,8% | 0,0% |
| Legibles (>= 8 px) | 409 | 98,8% | 89,7% | 0,284 | 0,072 | 89,6% | 81,4% | 78,2% | 0,0% |
| Recortadas (sin cabecera/pie) | 160 | 98,1% | 85,0% | 0,429 | 0,132 | 87,5% | 73,9% | 69,2% | 1,6% |

En la unica foto real probada (un ticket de restaurante sin cabecera), la version 2 acerto el total exacto (296,46) y no invento comercio ni direccion, pero devolvio solo 2 de 5 items y con importes pertenecientes a otras filas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que la tarea no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 348,7 M de parametros en fp32, los pesos ocupan aproximadamente 1,4 GB; con overhead de activaciones y encoder visual, se estima un consumo de 2-3 GB en fp32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060 o superiores; tambien funciona en A100/H100 para despliegues por lotes de alto rendimiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien se ha probado en CPU en fp32.
- Opciones de despliegue: transformers con VisionEncoderDecoderModel.from_pretrained; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo vision-encoder-decoder es probable que estas herramientas no lo soporten directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que la evaluacion se hizo con decodificacion greedy en fp32 sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-nougat-egyptian-receipts-json (este) | 348,7 M | no disponible | OCR de recibos egipcios a JSON | Apache 2.0 | Hugging Face, 82 descargas |
| arabic-nougat-base-books-ocr | no disponible | no disponible | OCR de libros en arabe | no disponible | Hugging Face (modelo base) |
| Nougat (Meta) | no disponible en la informacion | no disponible | OCR de documentos academicos a Markdown | no disponible en la informacion | Hugging Face |
| Otros OCR arabes genericos | no disponible | no disponible | OCR de texto arabe | variable | variable |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Todos los resultados publicados se han medido sobre recibos sinteticos no verificados (annotation_source: synthetic_exact); no hay conjunto de test con fotos reales.
- En la unica foto real probada, el modelo omitio 3 de 5 items y asigno importes de otras filas a los items devueltos; no deben usarse los importes por linea de fotos reales sin verificacion manual.
- En recortes sin total visible, el modelo puede inventar un total (se observo 67,3 en un caso).
- Con las lineas superiores recortadas, los totales pueden desviarse un digito (295,46 y 296,45 frente a 296,46).
- La version 1 (rama v1-invents-header) inventaba comercio y direccion de forma sistematica; no debe usarse en produccion.
- El modelo esta entrenado exclusivamente con recibos egipcios sinteticos; fuentes tipograficas de TPV, etiquetas en ingles (Total, Discount, Service, Tax) y marcas como "-.-" no estan representadas en los datos de entrenamiento.
- El CER de nombres de item es alto (0,367 en el conjunto completo, 0,429 en recortados), lo que indica errores frecuentes de transcripcion en nombres de producto.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de ajuste es CC-BY-4.0 y las anotaciones son sinteticas; conviene revisar las condiciones de atribucion.
- Riesgo de alucinacion en campos ausentes, aunque reducido en la version 2 (1,6% de comercio inventado y 1,0% de direccion inventada en filas recortadas).
- No se documentan sesgos especificos, pero al entrenarse solo con datos sinteticos egipcios, la generalizacion a otros paises, idiomas o formatos de recibo es incierta.
- Solo soporta arabe; no se documenta capacidad para otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/arabic-nougat-egyptian-receipts-json
- Modelo base: https://huggingface.co/masterofaudio2077/arabic-nougat-base-books-ocr
- Dataset de ajuste: https://huggingface.co/datasets/masterofaudio2077/egyptian-receipts-ocr
- Version 1 (rama v1-invents-header): https://huggingface.co/masterofaudio2077/arabic-nougat-egyptian-receipts-json/tree/v1-invents-header
