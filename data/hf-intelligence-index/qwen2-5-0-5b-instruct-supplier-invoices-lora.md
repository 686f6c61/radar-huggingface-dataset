# hf-intelligence-index/Qwen2.5-0.5B-Instruct-supplier-invoices-lora

## Resumen

El modelo `Qwen2.5-0.5B-Instruct-supplier-invoices-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario `hf-intelligence-index`. Su unica tarea es la extraccion de campos estructurados a partir de texto plano de facturas de proveedor, devolviendo un objeto JSON con nueve campos definidos (proveedor, numero de factura, fechas, moneda, importes neto, impuestos y total). El adaptador se ha entrenado sobre un conjunto de 500 ejemplos del dataset `hf-intelligence-index/supplier-invoices`, con 460 ejemplos de entrenamiento y 40 de validacion reservada.

La relevancia practica del modelo radica en su enfoque de bajo coste: al ser un adaptador LoRA sobre un modelo de 0,5 mil millones de parametros, puede ejecutarse en hardware muy modesto (incluso en CPU o en GPUs de consumo), lo que lo hace adecuado para pipelines de extraccion documental en entornos con recursos limitados. El adaptador esta especializado exclusivamente en facturas en ingles y no pretende ser un modelo de proposito general.

La informacion disponible sobre el modelo es limitada: la model card no detalla la arquitectura interna del modelo base ni el proceso de entrenamiento mas alla de los hiperparametros del LoRA, y no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.). Las unicas metricas reportadas son las de validacion interna sobre el conjunto de 40 ejemplos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | No disponible (el modelo base Qwen2.5-0.5B-Instruct tiene aproximadamente 0,5 mil millones; el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_sequence_length` de 1024 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-0.5B-Instruct`, un modelo de lenguaje de tipo transformer decoder-only con atencion causal. La model card no describe la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismos de atencion), por lo que estos datos no estan disponibles en la informacion proporcionada.

El entrenamiento del LoRA utilizo los siguientes hiperparametros: rango r=16, alpha=32, dropout=0.05, aplicado a todas las proyecciones lineales. Se entrenaron 4 epocas con tamano de lote efectivo 8, tasa de aprendizaje 2e-4 con schedule coseno, precision fp16 y longitud maxima de secuencia de 1024 tokens. El entrenamiento se realizo en una unica GPU NVIDIA T4 mediante HF Jobs. El dataset de entrenamiento contiene 500 ejemplos (460 de entrenamiento y 40 de validacion reservada) del conjunto `hf-intelligence-index/supplier-invoices`. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

La innovacion tecnica principal es la especializacion extrema: en lugar de un modelo grande de proposito general, se utiliza un adaptador pequeno sobre un modelo de 0,5B para una tarea de extraccion estructurada muy acotada, lo que reduce los requisitos de hardware y la latencia.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor en texto plano, devolviendo un objeto JSON con nueve campos: `supplier`, `invoice_number`, `invoice_date`, `due_date`, `po_number`, `currency`, `net_amount`, `tax_amount` y `total_amount`.
- Generacion de JSON valido como unico formato de respuesta del asistente (la model card reporta una tasa de parseo JSON valido del 100% en validacion).
- Manejo de valores nulos para el campo `po_number` (`string or null`).
- Soporte de monedas restringido a GBP, EUR, USD, SEK y CHF segun el esquema de salida.
- Formato de fecha ISO 8601 (`YYYY-MM-DD`) para `invoice_date` y `due_date`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Automatizacion de cuentas a pagar: el modelo recibe el texto de una factura de proveedor y devuelve los campos estructurados listos para insertar en un ERP o sistema contable, eliminando la introduccion manual de datos. Su tamano reducido permite ejecutarlo en servidores modestos o incluso en CPU.
- Extraccion documental en pipelines ETL: al devolver JSON con un esquema fijo, puede integrarse como paso de transformacion en un pipeline que procese lotes de facturas y valide los campos antes de persistirlos.
- Clasificacion y enrutamiento de facturas: los campos `supplier` y `currency` permiten enrutar automaticamente cada factura al departamento o flujo de aprobacion correspondiente.
- Conciliacion de pedidos: el campo `po_number` (con soporte de nulo) permite cruzar facturas con ordenes de compra existentes y detectar facturas sin pedido asociado.
- Validacion de fechas y vencimientos: los campos `invoice_date` y `due_date` en formato ISO facilitan el calculo de plazos de pago y alertas de vencimiento.
- Prototipado y pruebas de concepto: al requerir solo una GPU T4 o hardware inferior para entrenamiento e inferencia, es adecuado para validar rapidamente una solucion de extraccion documental antes de escalar a un modelo mayor.
- Procesamiento en entornos con restricciones de privacidad: al poder ejecutarse en local con hardware modesto, permite procesar facturas sin enviar datos a servicios en la nube.

## Benchmarks y rendimiento

La model card reporta metricas sobre el conjunto de validacion reservado de 40 ejemplos:

| Metrica | Valor |
|---|---|
| Exact match (los 9 campos) | 100,0% |
| Tasa de parseo JSON valido | 100,0% |
| Precision campo `supplier` | 100,0% |
| Precision campo `invoice_number` | 100,0% |
| Precision campo `invoice_date` | 100,0% |
| Precision campo `due_date` | 100,0% |
| Precision campo `po_number` | 100,0% |
| Precision campo `currency` | 100,0% |
| Precision campo `net_amount` | 100,0% |
| Precision campo `tax_amount` | 100,0% |
| Precision campo `total_amount` | 100,0% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores corresponden a un conjunto de validacion muy pequeno (40 ejemplos) y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 0,5B en fp16, el modelo base ocupa aproximadamente 1 GB de pesos, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA T4; para inferencia son suficientes GPUs de consumo como RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU con al menos 2 GB de VRAM en fp16.
- Opciones de despliegue: la model card proporciona un ejemplo con `transformers` y `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, su despliegue depende del soporte del framework para cargar adaptadores LoRA sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base `Qwen/Qwen2.5-0.5B-Instruct` es un modelo de 0,5B parametros con licencia Apache 2.0, pero no se han proporcionado metricas comparativas con otros adaptadores de extraccion de facturas ni con modelos de extraccion documental alternativos.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-supplier-invoices-lora | ~0,5B (base) + LoRA | No disponible (entrenado con 1024) | Extraccion de facturas | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El conjunto de validacion es muy pequeno (40 ejemplos), por lo que las metricas del 100% no garantizan un rendimiento equivalente en produccion con facturas reales y diversas.
- El modelo esta especializado exclusivamente en facturas de proveedor en ingles; no debe usarse para otras tareas de extraccion documental ni para otros idiomas.
- El esquema de salida esta fijado a nueve campos y cinco monedas (GBP, EUR, USD, SEK, CHF); facturas con otras monedas o campos adicionales no estan soportadas.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar valores plausibles pero incorrectos si el texto de entrada es ambiguo o incompleto; se recomienda validacion posterior de los campos extraidos.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base `Qwen/Qwen2.5-0.5B-Instruct`, cuya licencia tambien es Apache 2.0 segun la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; no hay evidencia externa de su calidad mas alla de la model card.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto mas alla de la longitud de entrenamiento de 1024 tokens.
- El modelo requiere cargar el modelo base por separado; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/Qwen2.5-0.5B-Instruct-supplier-invoices-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
