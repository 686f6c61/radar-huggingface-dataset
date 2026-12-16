# hf-intelligence-index/qwen2.5-0.5b-supplier-invoices-lora

## Resumen

`qwen2.5-0.5b-supplier-invoices-lora` es un adaptador LoRA (PEFT) publicado por el usuario `hf-intelligence-index` sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`. Su proposito es extraer campos estructurados de cuentas a pagar a partir de texto plano de facturas de proveedor, devolviendo un objeto JSON con nueve campos concretos (`supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount`, `total_amount`).

El adaptador se entrena sobre el dataset `hf-intelligence-index/supplier-invoices` y se distribuye en formato PEFT/safetensors con un tamano de repositorio de aproximadamente 0,1 GB, lo que refleja que solo contiene los pesos del adaptador y no el modelo completo. La relevancia practica radica en que permite desplegar una tarea de extraccion estructurada sobre un modelo de 0,5B parametros, con requisitos de hardware muy bajos y posibilidad de ejecucion en CPU o GPU consumer.

La informacion publicada es escasa: no se documentan hiperparametros de entrenamiento, metricas de evaluacion, licencia ni idiomas soportados. Cualquier evaluacion en produccion debe realizarse de forma independiente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | No disponible (modelo base: 0,5B; adaptador LoRA: no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PEFT/safetensors (adaptador LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | hf-intelligence-index/supplier-invoices |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de bajo rango acoplado al modelo `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros. El adaptador se carga mediante la libreria `peft` y modifica los pesos del modelo base sin reentrenarlo por completo, lo que explica el reducido tamano del repositorio (0,1 GB).

El entrenamiento se realiza sobre el dataset `hf-intelligence-index/supplier-invoices`, con un formato de prompt muy especifico: el texto de la factura se envia como unico mensaje de usuario y la respuesta esperada del asistente es un objeto JSON con los nueve campos ya citados. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el rango del adaptador, la tasa de aprendizaje ni si se aplico alguna tecnica de alineacion adicional. Tampoco se proporcionan detalles sobre el preprocesado del texto de facturas ni sobre el esquema de validacion del JSON de salida.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor en texto plano, devolviendo JSON con los campos `supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount` y `total_amount`.
- Generacion de texto y razonamiento basicos heredados del modelo base Qwen2.5-0.5B-Instruct.
- Capacidad multilingue heredada del modelo base (no documentada en la ficha del adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en el adaptador.
- No se documenta fiabilidad de la salida JSON ante entradas fuera de dominio.

## Casos de uso

- Automatizacion de cuentas a pagar: el adaptador convierte el texto plano de una factura de proveedor en un JSON con importes, fechas y numero de pedido, listo para volcarse a un ERP o a una base de datos contable sin intervencion manual.
- Digitalizacion de facturas en PDF escaneadas con OCR previo: tras aplicar OCR al documento, el texto resultante se envia al adaptador como mensaje de usuario y se obtiene la estructura de campos esperada.
- Conciliacion de pedidos de compra: el campo `po_number` extraido permite cruzar facturas con ordenes de compra existentes en el sistema de compras.
- Validacion de proveedores: el campo `supplier` normalizado se puede comparar contra un maestro de proveedores para detectar facturas de terceros no registrados.
- Clasificacion y enrutado de documentos: el JSON de salida alimenta reglas de negocio que deciden si una factura va a aprobacion, revision manual o pago automatico.
- Procesamiento por lotes en entornos con recursos limitados: al apoyarse en un modelo de 0,5B con adaptador LoRA, puede ejecutarse en CPU o en GPUs consumer para grandes volumenes de facturas.
- Prototipado rapido de pipelines de extraccion estructurada: sirve como linea base antes de invertir en modelos mayores o en entrenamientos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Modelo base de 0,5B parametros: la inferencia en precision completa (fp16/bf16) requiere aproximadamente 1-2 GB de VRAM, mas el adaptador LoRA, que anade una cantidad marginal.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y tambien en CPU mediante llama.cpp u Ollama, aunque estos ultimos no cargan adaptadores PEFT de forma nativa sin conversion previa.
- Opciones de despliegue: `transformers` con `peft` (carga directa del adaptador), vLLM con soporte LoRA, TGI con adaptadores, y conversion a GGUF mediante fusion del adaptador con el modelo base para usarlo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio del adaptador ocupa aproximadamente 0,1 GB; el modelo base debe descargarse aparte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-supplier-invoices-lora | 0,5B (base) + LoRA | No disponible | Extraccion de facturas via LoRA | No disponible | Hugging Face (0 descargas, 1 like) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en esta ficha | Modelo generalista | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de extraccion estructurada | No disponible | No disponible | Extraccion JSON | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de desplegar en produccion.
- Idiomas no documentados: aunque el modelo base Qwen2.5 es multilingue, el adaptador se ha entrenado sobre un dataset concreto y no se garantiza el comportamiento en idiomas distintos del de entrenamiento.
- No se documentan metricas de evaluacion: no hay evidencia publicada de precision, recall ni tasa de JSON valido sobre el conjunto de test.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar campos o importes si el texto de la factura es ambiguo, incompleto o esta fuera del dominio de entrenamiento.
- Salida JSON no garantizada: no se documenta un esquema de validacion estricto ni un mecanismo de reparacion de JSON; en produccion conviene validar la salida con un parser y un esquema.
- Sesgos: no se documentan sesgos conocidos, pero el modelo base puede arrastrar sesgos de su corpus de entrenamiento.
- Repositorio con 0 descargas y 1 like: se trata de un adaptador reciente y sin validacion comunitaria, por lo que su fiabilidad en produccion es incierta.
- El adaptador depende del modelo base `Qwen/Qwen2.5-0.5B-Instruct`; cualquier cambio o retirada del modelo base afecta a su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/qwen2.5-0.5b-supplier-invoices-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
