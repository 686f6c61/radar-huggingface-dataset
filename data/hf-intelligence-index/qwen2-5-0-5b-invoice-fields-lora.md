# hf-intelligence-index/qwen2.5-0.5b-invoice-fields-lora

## Resumen

`qwen2.5-0.5b-invoice-fields-lora` es un adaptador LoRA sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario hf-intelligence-index. Su proposito es extraer los campos estructurados de una factura de proveedor que se le entrega como texto plano y devolver un unico objeto JSON con nueve claves fijas: proveedor, numero de factura, fecha de factura, fecha de vencimiento, numero de pedido, moneda, importe neto, impuesto y total.

El adaptador se entrena mediante SFT (supervised fine-tuning) sobre el dataset `hf-intelligence-index/supplier-invoices`, compuesto por 500 facturas en formato texto con sus campos anotados. La arquitectura subyacente es la del modelo Qwen2.5-0.5B-Instruct (transformer decoder-only de 0,5 mil millones de parametros), y el adaptador anade 8,80 millones de parametros entrenables con rango LoRA 16 sobre todas las capas lineales.

Su relevancia practica es acotada pero clara: demuestra que un modelo de 0,5B con un adaptador ligero puede resolver una tarea de extraccion estructurada con alta precision dentro de la distribucion de entrenamiento, a un coste de computo minimo (90 segundos de entrenamiento en una A10G). Es un ejemplo de automatizacion de extraccion documental en entornos con recursos limitados, aunque su generalizacion fuera del dominio de entrenamiento no esta medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base) + 8,80 millones entrenables (adaptador LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (max_length de entrenamiento); el contexto nativo del base Qwen2.5-0.5B-Instruct no se detalla en la ficha |
| Tipos de cuantizacion | no disponible (el adaptador se usa en bf16 segun el ejemplo de la model card) |
| Idiomas soportados | no disponible (entrenado sobre facturas en estilo UK y EU, GBP y EUR) |
| Licencia | Apache-2.0 (sigue la del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El adaptador LoRA usa r=16, alpha=32, dropout 0,05 y se aplica a todas las capas lineales (`all-linear`), lo que da 8,80 millones de parametros entrenables.

El entrenamiento se hizo con SFT sobre 500 facturas del dataset `hf-intelligence-index/supplier-invoices`, divididas en 450 de entrenamiento y 50 de validacion (split aleatorio, semilla 42). La funcion de perdida es completion-only sobre el JSON del asistente: el prompt es el texto crudo de la factura, sin system prompt ni envoltorio de instruccion. La longitud maxima fue de 1024 tokens (media 430, p95 522, maximo 564). Se entrenaron 3 epocas, 87 pasos, batch 8 con acumulacion de gradiente 2, learning rate 1e-4 con cosine y 3% de warmup, en bf16. El entrenamiento completo duro 90 segundos en una A10G small con un pico de 8,55 GiB de 24 GB. La perdida de entrenamiento bajo de 0,533 a 0,0004 y la precision media por token llego a 0,9999 a mitad de entrenamiento.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor a partir de texto plano, devolviendo un objeto JSON con nueve claves siempre presentes (`supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount`, `total_amount`).
- Normalizacion de salida: fechas en ISO-8601, importes como floats redondeados a dos decimales, moneda como codigo ISO inferido de los simbolos presentes en la factura.
- Manejo de campos ausentes: devuelve `null` cuando la factura no contiene el valor.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-0.5B-Instruct.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de facturas de proveedor en un ERP: el modelo recibe el texto extraido por OCR de una factura y devuelve los nueve campos en JSON listo para validar contra el esquema contable antes de contabilizar. Es adecuado porque la tarea es de extraccion pura y el modelo se entreno especificamente para ese formato de salida.
- Clasificacion y enrutado de cuentas a pagar: en un pipeline que procesa lotes de facturas, el JSON de salida permite agrupar por proveedor, moneda o fecha de vencimiento sin postprocesado adicional.
- Automatizacion de conciliacion de pedidos: el campo `po_number` permite cruzar facturas con ordenes de compra existentes; cuando es `null` el flujo puede marcar la factura para revision manual.
- Prototipado rapido de pipelines documentales: al requerir solo 0,5B de parametros y un adaptador de 8,80M, se puede desplegar en una GPU consumer o incluso en CPU para validar un caso de uso antes de invertir en un modelo mayor.
- Extraccion en entornos con restricciones de privacidad: al poder ejecutarse en local con llama.cpp o similar (si se convierte el adaptador a GGUF), permite procesar facturas sin enviar datos a servicios externos.
- Generacion de datos sinteticos etiquetados: el modelo puede usarse para preanotar facturas de proveedores conocidos y acelerar la revision humana en procesos de alta de nuevos proveedores.

## Benchmarks y rendimiento

Evaluacion sobre 50 facturas no vistas en entrenamiento, decodificacion greedy, salida parseada como JSON y comparada campo a campo (numeros a dos decimales, cadenas normalizadas en espacios y mayusculas/minusculas):

| Metrica | Valor |
|---|---|
| JSON parseable | 1,00 |
| Los 9 campos exactamente correctos | 1,00 |
| supplier / invoice_number / invoice_date / due_date / po_number | 1,00 / 1,00 / 1,00 / 1,00 / 1,00 |
| currency / net_amount / tax_amount / total_amount | 1,00 / 1,00 / 1,00 / 1,00 / 1,00 |

La propia model card advierte que esta evaluacion es una comprobacion dentro de la distribucion: el hold-out es un 10% aleatorio del mismo conjunto, por lo que las familias de diseno de factura son las mismas que en entrenamiento. La precision sobre facturas de un proveedor cuyo diseno no aparezca en el dataset no se ha medido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en bf16 ocupa aproximadamente 1 GB de pesos; con el adaptador LoRA (8,80M parametros) el consumo total es inferior a 2 GB en bf16, mas la memoria de activaciones y KV cache para contexto de hasta 1024 tokens.
- GPU recomendadas: el entrenamiento se hizo en una A10G small (24 GB) con pico de 8,55 GiB. Para inferencia es suficiente cualquier GPU con 4 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT (segun el ejemplo de la model card), y previsiblemente llama.cpp, Ollama o vLLM si se fusiona el adaptador en el modelo base y se convierte a GGUF, aunque la model card no documenta explicitamente estas rutas.
- Latencia y throughput: no disponible; no se publican mediciones de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-invoice-fields-lora | 0,5B + 8,80M LoRA | 1024 tokens (entrenamiento) | Extraccion de campos de facturas | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en esta ficha | Generacion de texto general | Apache-2.0 | Hugging Face |
| Modelos de extraccion documental de mayor tamano (p. ej. basados en 7B) | 7B o superior | variable | Extraccion documental | variable | variable |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo de 0,5B: reproduce el patron de extraccion que se le mostro; disenos inusuales, facturas multipagina, ruido de OCR y escritura manual no estan probados.
- El texto de factura de mas de aproximadamente 1000 tokens se trunca por el final.
- En totales ambiguos (gastos de envio, descuentos, multiples tipos de IVA) el modelo puede emitir un numero plausible sin senalar incertidumbre.
- Entrenado solo con facturas de estilo UK y EU en GBP y EUR; no hay evidencia de funcionamiento con otras monedas o formatos regionales.
- La evaluacion de hold-out es dentro de la distribucion; la precision sobre plantillas de proveedor no vistas no se ha medido.
- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de Qwen2.5-0.5B-Instruct hereda los del modelo base.
- Riesgo de alucinacion: presente en campos ambiguos o ausentes; se recomienda validar siempre el JSON contra el esquema contable antes de contabilizar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar tambien la licencia del modelo base y del dataset de entrenamiento.
- Caveat para produccion: si las facturas a procesar tienen disenos distintos a los del dataset, hay que reservar una muestra de esos disenos y reentrenar antes de confiar en la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-invoice-fields-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Enlace de evaluacion interactiva (ML Intern): https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20hf-intelligence-index%2Fqwen2.5-0.5b-invoice-fields-lora%20on%20my%20own%20invoices
- Enlace de reentrenamiento con hold-out mas dificil: https://hf.co/chat?mode=ml-intern&prompt=Retrain%20hf-intelligence-index%2Fqwen2.5-0.5b-invoice-fields-lora%20with%20a%20harder%20held-out%20split%20of%20supplier%20invoices
