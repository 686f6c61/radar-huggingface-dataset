# hf-intelligence-index/lora-extraction-r65ec8d92

## Resumen

`lora-extraction-r65ec8d92` es un adaptador LoRA de rango 64 (~64 MB de pesos) entrenado por `hf-intelligence-index` sobre el modelo base `Qwen/Qwen3-0.6B` (transformador denso de 0,6 mil millones de parámetros, con modo de razonamiento desactivable mediante etiquetas think). Su cometido es una tarea acotada de extracción estructurada: a partir del texto plano de una factura de proveedor devuelve un único objeto JSON con nueve campos (`supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount`, `total_amount`).

El adaptador está pensado para encajar en el pipeline de `transformers` + `peft`, cargando el base en `bfloat16` y generando con `do_sample=False`, `max_new_tokens=256` y `enable_thinking=False` para obtener salidas deterministas y de baja latencia. El repo ocupa 0,2 GB en formato `safetensors`, lo que permite ejecutarlo en CPU o en una GPU de gama de entrada.

Su relevancia práctica es la de un extractor de bajo coste para entradas semiestructuradas (facturas de proveedor, notas de crédito, documentos con tasas de impuesto múltiples): con un modelo de 0,6 B y latencia de milisegundos por documento, puede desplegarse como paso previo a un ERP o a un sistema de cuentas por pagar sin incurrir en costes de un modelo grande. Los metadatos públicos del repositorio muestran 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto recién publicado y sin validación externa conocida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3); adaptador LoRA de rango 64 (`peft`) |
| Parámetros totales | 0,6 B en el modelo base; parámetros del adaptador no disponibles |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base `Qwen/Qwen3-0.6B`; el repositorio no la declara) |
| Tipos de cuantización | No disponible (los pesos se publican en `safetensors`; el uso de cuantización posterior sobre el base no está documentado) |
| Idiomas soportados | No disponibles (el autor no declara lista de idiomas; la tarea objetivo es extracción de JSON) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (adaptador LoRA compatible con `peft` 0.22.0) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado sobre `Qwen/Qwen3-0.6B`, un transformer causal denso autoregresivo de la familia Qwen3 con capacidad de alternar entre modo de razonamiento y respuesta directa (en el ejemplo de la model card se invoca `enable_thinking=False`). El adaptador se carga con `PeftModel.from_pretrained` sobre el base en `bfloat16` y no modifica el tokenizador ni la plantilla de chat de Qwen, que se aplica con `apply_chat_template` sobre un Único mensaje de usuario que contiene el texto de la factura.

El autor indica que el ajuste se realizó sobre facturas "typed" (texto generado o nativo) más aumentación sintética que cubre entrada escaneada (OCR), notas de crédito y facturas con dos tipos de impuesto. No se publican el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo ajuste posterior por RLHF o DPO; el único dato de versión declarado es PEFT 0.22.0. La innovación buscada no es arquitectónica sino de formatos: el modelo está instruido para emitir un Único objeto JSON con los nueve campos, lo que simplifica el postprocesado en sistemas de extracción de documentos.

## Capacidades

- Extracción de estructuras: devuelve un objeto JSON con los campos `supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount` y `total_amount`.
- Generación de texto condicionada al texto de la factura, envuelta en la plantilla de chat de Qwen3.
- Marcado determinista: en el ejemplo de referencia se ejecuta con `do_sample=False` y `max_new_tokens=256`.
- Robustez declarada a dominios: entrada "typed", OCR de escaneos, notas de crédito y facturas con dos tipos de IVA.
- Modo de razonamiento desactivable: la plantilla de chat se aplica con `enable_thinking=False`, de modo que el modelo no emite etiquetas think ni bloques de cadena de pensamiento en el prompt de referencia.
- Soporte de tool calling y de uso como agente: no disponible (la model card no lo documenta).
- Capacidades multilingües: no disponibles (no se declara lista de idiomas).
- Capacidades de visión o audio: no disponibles; el artefacto trabaja únicamente sobre texto.

## Casos de uso

- Extracción de cabeceras de factura en un ERP: el adaptador convierte el texto de una factura de proveedor en un JSON con los nueve campos, listo para insertar en tablas de cuentas por pagar sin parseo heurístico adicional.
- Digitalización de archivo con OCR previo: al estar entrenado para entrada escaneada, puede colocarse detrás de un Tesseract o de una API de OCR para extraer campos de documentos papelizados en lotes nocturnos.
- Validación y conciliación de órdenes de compra: el campo `po_number` extraído permite cruzar facturas con órdenes registradas y marcar discrepancias antes de contabilizar.
- Procesamiento de notas de crédito: el autor cita este dominio en el entrenamiento; el modelo puede extraer importes negativos o de devolución con la misma estructura de nueve campos.
- Facturas con múltiples tipos de IVA: el entrenamiento con dos tasas permite separar `net_amount`, `tax_amount` y `total_amount` en documentos donde aparecen varias líneas impositivas.
- Servicio de baja latencia en CPU: con 0,6 B y `bfloat16`, el despliegue puede hacerse en contenedores sin GPU para volúmenes bajos de documentos, con `transformers` + `peft` como único stack.
- Prototipado de pipelines de documento: sirve como extractor base para una POC de gestión documental, con la ventaja de que todo el repositorio pesa 0,2 GB y se despliega rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, exact match de campos ni comparativas con otras aproximaciones (por ejemplo, parseo regex o modelos más grandes).

## Requisitos de hardware

- VRAM estimada para inferencia: 0,6 B de parámetros en `bfloat16` ocupan aproximadamente 1,2 GB de pesos más estados; el adaptador LoRA añade ~64 MB. Con KV cache para contextos cortos, cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: no disponibles en la documentación del autor. Por tamaño, cualquier GPU de 4 GB o más es suficiente; las instrucciones de la model card no fijan una GPU concreta.
- Cabe en GPU de consumo: sí, en tarjetas de gama de entrada (por ejemplo, RTX 3050 8 GB, RTX 4060 8 GB, GTX 1660 6 GB) y, con cuantizaciones adicionales del base, en GPUs de 4 GB.
- Opciones de despliegue: `transformers` + `peft` (uso documentado), y `vLLM`, `TGI`, `llama.cpp` u Ollama resultan genéricamente compatibles con el base Qwen3-0.6B, aunque el autor solo documenta el primero.
- Latencia y throughput estimados: no disponibles. El uso de `max_new_tokens=256` y `do_sample=False` apunta a generaciones cortas y deterministas, pero no se publican medidas.
- Carga en CPU: viable por tamaño del modelo; no se documenta guía específica para este adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-intelligence-index/lora-extraction-r65ec8d92` (LoRA sobre Qwen3-0.6B) | 0,6 B base + LoRA r=64 | No disponible | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3-0.6B` (base sin adaptador) | 0,6 B | No disponible en la información | Genérico, sin extracción JSON específica | No disponible en la información | Hugging Face |
| Otros adaptadores LoRA de extracción sobre Qwen3-0.6B | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: el campo de licencia figura como "no disponible", por lo que no puede asumirse uso comercial libre; conviene consultar al autor antes de integrarlo en producción.
- Idiomas no declarados: no se especifica la lista de idiomas soportados ni si el ajuste es multilingüe; el dominio de entrenamiento son facturas con formato y texto que el autor describe como "typed".
- Riesgo de alucinación en campos ausentes: al ser un modelo generativo, podría inventar valores para `po_number`, `due_date` o importes si el texto de entrada no los contiene; no se documenta un comportamiento de "no encontrado" ni una salida de rechazo.
- Sin métricas publicadas: la ausencia de benchmarks impede estimar la precisión por campo en dominios distintos del conjunto de entrenamiento.
- Tarea acotada: el adaptador está especializado en nueve campos concretos de factura de proveedor; no debe esperarse buen rendimiento en otros documentos o en otras tareas de extracción.
- Tamaño del modelo base: Qwen3-0.6B es un modelo pequeño y con contexto no declarado en esta ficha; entradas muy largas pueden truncarse o degradar la extracción.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; el artefacto no ha pasado por una evaluación externa conocida.
- Dependencia de la plantilla de chat: el ejemplo de uso requiere `enable_thinking=False`; cambios en la plantilla o en la versión de PEFT pueden alterar la salida JSON.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/lora-extraction-r65ec8d92
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Librería PEFT: https://pypi.org/project/peft/ (versión declarada en la model card: 0.22.0)
