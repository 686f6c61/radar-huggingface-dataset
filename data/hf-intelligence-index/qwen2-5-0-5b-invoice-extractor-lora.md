# hf-intelligence-index/qwen2.5-0.5b-invoice-extractor-lora

## Resumen

`qwen2.5-0.5b-invoice-extractor-lora` es un adaptador LoRA de 35 MB sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario hf-intelligence-index. Su proposito es convertir el texto plano de una factura de proveedor en un objeto JSON con nueve campos contables (proveedor, numero de factura, fechas, orden de compra, moneda, importe neto, impuesto y total). El adaptador fue entrenado mediante SFT con LoRA sobre el dataset `hf-intelligence-index/supplier-invoices` (500 facturas, 450 de entrenamiento y 50 de validacion).

La relevancia de esta ficha radica en que demuestra que un modelo de 0,5B parametros puede aprender una tarea de extraccion estructurada con un contrato de salida estricto y ejecutarse en CPU. No obstante, el propio autor advierte de que la evaluacion publicada (exact match de 1,00 en 50 facturas) es una saturacion y no una medida de margen de mejora: el adaptador no ha sido validado frente a diseños, proveedores o convenciones fuera de las 500 facturas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA PEFT |
| Parametros totales | 0,5B (modelo base) + 8,80M parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (secuencia de entrenamiento: 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA de 35 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con `trl` SFTTrainer usando LoRA con r=16, alpha=32, dropout 0,05 y `target_modules="all-linear"`, lo que resulta en 8,80M parametros entrenables. La perdida se calculo unicamente sobre los tokens del JSON de salida.

El regimen de entrenamiento fue de 4 epocas, 228 pasos, batch 8, learning rate 2e-4 con schedule coseno y 5% de warmup, en fp16 y con secuencia de 640 tokens (el ejemplo mas largo del set tenia 564 tokens, sin truncamiento). Todo el entrenamiento se ejecuto en una unica T4 en 249 segundos, con un pico de VRAM de 1,75 GB. El autor advierte de que la curva de perdida bajo a ~1e-4 en el primer paso registrado y la precision por token fue 1,0 desde el paso 1, por lo que la curva de entrenamiento no es una senal de calidad utilizable; solo la evaluacion sobre el conjunto reservado es informativa.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor en texto plano, devolviendo un JSON de una sola linea con nueve campos.
- Normalizacion de fechas a formato ISO `YYYY-MM-DD` a partir de formatos heterogeneos (`9 May 2026`, `23.08.26`, `28/07/2026`).
- Inferencia del codigo de moneda ISO (`GBP`, `EUR`, `USD`, `SEK`, `CHF`) a partir del simbolo o del contexto.
- Manejo de campos ausentes: devuelve `null` en `po_number` cuando la factura no lo incluye (43% del set de entrenamiento).
- Importes como numeros JSON, nunca como cadenas.
- Salida sin bloques de codigo ni prosa, cumpliendo el contrato de una linea.
- No dispone de capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Automatizacion de cuentas a pagar: el adaptador recibe el texto de una factura como unico mensaje de usuario y devuelve el JSON con los nueve campos, listo para volcar en un ERP o sistema contable sin intervencion manual.
- Digitalizacion de facturas en PDF con pipeline OCR previo: tras extraer el texto con un OCR, el adaptador estructura los campos; al ser un LoRA de 35 MB sobre un modelo de 0,5B, puede ejecutarse en CPU en entornos sin GPU.
- Validacion de facturas en procesos de conciliacion: el JSON resultante permite comprobar que `net_amount + tax_amount ≈ total_amount` antes de contabilizar, tal como recomienda el autor.
- Procesamiento por lotes de facturas de proveedores: el bajo coste computacional (pico de 1,75 GB de VRAM durante el entrenamiento y ejecucion en CPU) permite procesar volumenes altos en servidores modestos.
- Extraccion de ordenes de compra asociadas: el campo `po_number` con `null` explicito permite distinguir facturas con y sin orden de compra en flujos de aprobacion.
- Normalizacion de fechas para sistemas de vencimientos: la conversion a ISO `YYYY-MM-DD` simplifica la integracion con calendarios de pago y alertas de vencimiento.
- Prototipado de pipelines de extraccion documental: sirve como punto de partida para evaluar la viabilidad de un modelo pequeno antes de escalar a modelos mayores o a datos propios.

## Benchmarks y rendimiento

Evaluacion sobre 50 facturas reservadas, decodificacion greedy, exact match por campo (importes con tolerancia de 0,011). Una fila cuenta solo si coinciden los nueve campos.

| Metrica | Qwen2.5-0.5B-Instruct base | Este adaptador |
|---|---|---|
| JSON valido | 0,00 | 1,00 |
| Exact match por fila (9 campos) | 0,00 | 1,00 |
| Precision media por campo | 0,00 | 1,00 |
| supplier / invoice_number | 0,00 / 0,00 | 1,00 / 1,00 |
| invoice_date / due_date | 0,00 / 0,00 | 1,00 / 1,00 |
| po_number / currency | 0,00 / 0,00 | 1,00 / 1,00 |
| net / tax / total amount | 0,00 / 0,00 / 0,00 | 1,00 / 1,00 / 1,00 |

El autor senala explicitamente que el 1,00 es una saturacion y no una medida de margen: 50/50 filas y 450/450 campos no dejan espacio para mostrar cuan cerca esta el adaptador de fallar. El salto de 0 a 1 debe leerse principalmente como que el modelo aprendio a responder segun el contrato de salida, no como una medida de generalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 35 MB; el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB. El entrenamiento tuvo un pico de 1,75 GB de VRAM en una T4.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), segun el codigo de ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo (228 pasos, 4 epocas) tardo 249 segundos en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-invoice-extractor-lora | 0,5B + 8,80M LoRA | no disponible | Extraccion de facturas a JSON | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Instrucciones generales | apache-2.0 | Hugging Face |
| Modelos de extraccion documental de mayor tamano | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La unica comparacion disponible es contra el modelo base, recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- El exact match de 1,00 sobre 50 facturas es una saturacion; no hay evidencia de generalizacion a diseños, proveedores o convenciones fuera de las 500 facturas del dataset de entrenamiento.
- El prompt debe coincidir exactamente con el formato de entrenamiento: el texto de la factura solo, como mensaje de usuario, sin prefijo de instruccion. `apply_chat_template` anade el turno de sistema y el prompt de generacion.
- La decodificacion greedy (`do_sample=False`) es la evaluada; el muestreo provoca deriva en los importes.
- La curva de perdida de entrenamiento no es una senal de calidad utilizable (precision por token de 1,0 desde el paso 1).
- Capacidad multilingue limitada al ingles segun la model card.
- Riesgo de alucinacion no cuantificado fuera del conjunto de evaluacion; el autor recomienda validar antes de contabilizar (por ejemplo, comprobar que `net_amount + tax_amount ≈ total_amount`).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, permite uso comercial con las condiciones de la licencia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-invoice-extractor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
- Dashboard de entrenamiento (trackio): https://huggingface.co/spaces/hf-intelligence-index/qwen2-5-0-5b-invoice-extractor-lora-trackio
