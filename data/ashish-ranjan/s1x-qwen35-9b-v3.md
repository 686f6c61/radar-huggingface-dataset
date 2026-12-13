# Ashish-Ranjan/s1x-qwen35-9b-v3

## Resumen

s1x-qwen35-9b-v3 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-9B orientado a una tarea muy concreta: la extracción estructurada de datos. Dado un contexto (hilo de correo, documento pasado por OCR o transcripción de llamada), una pregunta y un JSON Schema, el modelo devuelve un único objeto JSON que cumple ese esquema, sin texto de razonamiento intermedio. Lo desarrolla el usuario de Hugging Face Ashish-Ranjan y se publica bajo licencia Apache 2.0.

El modelo parte del checkpoint multimodal Qwen3.5-9B, al que se le eliminan la torre de visión y la cabeza MTP (multi-token prediction), quedándose con el decodificador de lenguaje puro (`Qwen3_5ForCausalLM`) de 8.953.803.264 parámetros en bf16. Conserva la ventana de contexto nativa de 262.144 tokens del modelo base, lo que permite procesar documentos y conversaciones muy largas en una sola pasada.

Su interés práctico reside en la especialización: en lugar de competir en capacidades generales, está entrenado para el "System One Extraction Challenge", un escenario de extracción en un solo paso. El ajuste se realizó con LoRA fusionado sobre todas las capas lineales del decodificador y datos generados programáticamente con etiquetas calculadas de forma exacta (facturas GST, extractos bancarios, pedidos, nóminas, notas de crédito y transcripciones de llamadas). El repositorio ocupa 17,9 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text-only, `Qwen3_5ForCausalLM`); incluye proyecciones Gated DeltaNet y MLP |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativa); el ejemplo de uso con vLLM emplea `max_model_len=32768` |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un decodificador de lenguaje derivado de Qwen3.5-9B. Del checkpoint original se eliminan la torre de visión y la cabeza MTP, de modo que la arquitectura resultante es texto puro, manteniendo las proyecciones Gated DeltaNet del bloque de atención y las capas MLP del decoder. Los pesos se distribuyen en bf16 y el repositorio completo pesa 17,9 GB.

El ajuste fino se hizo con LoRA de rango 64, alpha 128 y dropout 0 aplicado a todas las capas lineales del decodificador (atención, proyecciones Gated DeltaNet y MLP), con los adaptadores fusionados posteriormente en los pesos. Se usó el optimizador AdamW con learning rate 1e-4, decaimiento coseno, 3% de warmup, batch efectivo de 16 y 2 épocas. La pérdida se calcula únicamente sobre los tokens de la respuesta. Los datos de entrenamiento son registros generados programáticamente con etiquetas calculadas de forma exacta, cubriendo facturas GST, extractos bancarios y de tarjeta de crédito, órdenes de compra, nóminas, notas de crédito, hilos de pedidos por correo y transcripciones de llamadas de pedido y soporte, además del conjunto de práctica público. No se emplearon datos de SOB. La plantilla de chat incluida desactiva el modo de razonamiento por defecto, incluso sin pasar `enable_thinking`; con `enable_thinking=False` renderiza igual que la plantilla original de Qwen3.5.

## Capacidades

- Extracción estructurada: genera un único objeto JSON que cumple el JSON Schema proporcionado, sin texto de razonamiento.
- Procesamiento de contextos largos: ventana de 262.144 tokens para documentos, hilos de correo y transcripciones extensas.
- Extracción sobre documentos financieros y administrativos: facturas GST, extractos bancarios y de tarjeta, órdenes de compra, nóminas, notas de crédito.
- Extracción sobre comunicaciones: hilos de correo de pedidos y transcripciones de llamadas de pedido y soporte.
- Salida compatible con `structured_outputs` de vLLM mediante `StructuredOutputsParams(json=schema)`.
- Modo de razonamiento desactivable: la plantilla incluida evita por defecto la generación de etiquetas think.
- Capacidades multilingües: limitadas al inglés según la model card.
- No dispone de visión (torre eliminada) ni de audio.

## Casos de uso

- Digitalización de facturas: enviar el texto extraído por OCR de una factura GST junto con un esquema de campos (número, fecha, base imponible, impuestos, total) y obtener directamente el JSON para el ERP, sin postprocesado de texto libre.
- Conciliación bancaria: procesar extractos de cuenta y de tarjeta de crédito en lote para poblar tablas de movimientos con fecha, concepto e importe, aprovechando el contexto largo para documentos de muchas páginas.
- Automatización de compras: extraer líneas de pedido, cantidades y precios de órdenes de compra y de hilos de correo de pedidos para alimentar un sistema de gestión de pedidos.
- Procesamiento de nóminas: convertir nóminas en registros estructurados (salario bruto, deducciones, neto) para sistemas de RR. HH. o auditoría.
- Análisis de llamadas de soporte: transcribir la llamada y extraer campos como motivo, producto, resolución y datos del cliente mediante un esquema fijo, útil para CRM y métricas de calidad.
- Enrutado y validación con JSON Schema: al garantizar la conformidad con el esquema, el modelo puede integrarse en pipelines que validan la salida antes de insertarla en una base de datos o de disparar acciones posteriores.
- Procesamiento por lotes con vLLM: desplegar el modelo con `structured_outputs` para extraer campos de miles de documentos con temperatura 0 y salidas deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 18 GB solo para pesos, más memoria para KV cache; con 32.768 tokens de contexto y un lote moderado conviene reservar 24-40 GB según configuración.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para despliegues con contexto largo; una RTX 4090 (24 GB) puede servir para bf16 con contextos moderados o cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con cuantización o con `max_model_len` reducido; en GPUs de 16 GB requeriría cuantización de 8 bits o inferior (no documentada por el autor).
- Opciones de despliegue: vLLM es la vía documentada, con `StructuredOutputsParams` para forzar el esquema JSON. Otros motores (llama.cpp, Ollama, TGI) no están documentados y requerirían conversión de pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| s1x-qwen35-9b-v3 | 8,95B | 262.144 | Extracción JSON estructurada | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B aprox. | 262.144 | Modelo general multimodal | No disponible en la información | Hugging Face |
| Alternativas de extracción estructurada de 7-9B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación con el modelo base es directa en arquitectura y contexto, pero no se dispone de datos de rendimiento del ajuste frente al original. Para alternativas especializadas de la misma categoría no hay información suficiente en la documentación consultada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Especialización estrecha: está entrenado para extracción con esquema; su comportamiento en generación abierta, razonamiento general o código puede degradarse respecto al modelo base.
- Riesgo de alucinación en campos: aunque la salida cumpla el esquema, los valores pueden ser incorrectos si el contexto es ambiguo o el OCR es deficiente; conviene validar contra reglas de negocio.
- Sin visión: la torre visual fue eliminada, por lo que no procesa imágenes directamente; requiere un paso previo de OCR.
- Sin datos de benchmarks: no hay evidencia publicada de precisión en extracción que permita estimar tasas de error.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por la comunidad.
- Cuantizaciones no documentadas: no se publican versiones GGUF/AWQ/GPTQ, lo que limita el despliegue en hardware modesto sin trabajo adicional.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B para el uso combinado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/s1x-qwen35-9b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
