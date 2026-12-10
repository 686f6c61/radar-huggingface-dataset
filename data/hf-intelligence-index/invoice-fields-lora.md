# hf-intelligence-index/invoice-fields-lora

## Resumen

invoice-fields-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario hf-intelligence-index sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su proposito es muy concreto: recibir el texto de una factura de proveedor y devolver un unico objeto JSON con los campos estructurados de la misma (proveedor, numero de factura, fechas de emision y vencimiento en formato YYYY-MM-DD, numero de pedido o null, codigo de divisa y los importes neto, de impuestos y total como valores numericos).

El modelo pertenece a la familia Qwen2.5 en su variante mas pequena (0,5 mil millones de parametros), lo que lo situa en la gama de modelos ligeros aptos para inferencia en CPU o GPU de consumo. El adaptador se ha entrenado sobre el dataset hf-intelligence-index/supplier-invoices, compuesto por 500 facturas, segun indica la model card.

La relevancia de esta ficha es acotada: se trata de un adaptador de nicho, sin descargas ni interacciones en el momento de la consulta, y con informacion tecnica muy limitada. No obstante, ilustra un patron habitual en el ecosistema open source: especializar un modelo pequeno mediante PEFT para una tarea de extraccion de informacion estructurada en lugar de recurrir a un modelo grande de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Qwen2.5-0.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 0,5 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5, no confirmada) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 16, segun la model card, y se aplica sobre Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizo sobre el dataset hf-intelligence-index/supplier-invoices, que contiene 500 facturas de proveedor. La model card indica "0 steps", un dato que resulta inconsistente con un entrenamiento efectivo y que conviene tratar con cautela: o bien es un error de documentacion, o bien el adaptador no ha completado un ciclo de entrenamiento real.

No se documentan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). La tarea esta formulada como generacion de texto condicionada por el chat template del modelo base, con una unica respuesta en formato JSON.

## Capacidades

- Extraccion de campos estructurados de facturas de proveedor: proveedor, numero de factura, fecha de emision, fecha de vencimiento, numero de pedido, divisa, importe neto, impuestos y total.
- Salida en un unico objeto JSON, lo que facilita su integracion en pipelines de procesamiento documental.
- Normalizacion de fechas al formato YYYY-MM-DD y de importes a valores numericos.
- Manejo del valor null para el numero de pedido cuando no aparece en la factura.
- Uso mediante chat template del modelo base Qwen2.5-0.5B-Instruct.
- Capacidades generales heredadas del modelo base (generacion de texto, razonamiento basico, codigo) no estan validadas para este adaptador y no deben asumirse.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Automatizacion de cuentas por pagar: el adaptador convierte el texto de una factura en un JSON con los campos contables necesarios, reduciendo la introduccion manual de datos en el ERP.
- Digitalizacion de facturas en papel o PDF: tras aplicar OCR, el texto resultante se envia como unico mensaje de usuario y el modelo devuelve los campos estructurados listos para validacion.
- Conciliacion de pedidos y facturas: el campo de numero de pedido (o null) permite cruzar facturas con ordenes de compra en un flujo automatizado.
- Validacion de importes y divisas: al devolver neto, impuestos y total como numeros y la divisa como codigo, se pueden aplicar comprobaciones aritmeticas y de coherencia en un paso posterior.
- Procesamiento por lotes de facturas de proveedores: al tratarse de un modelo de 0,5 mil millones de parametros, es viable ejecutarlo en lotes sobre CPU o GPU de consumo para volumenes moderados.
- Prototipado rapido de pipelines de extraccion documental: sirve como base para evaluar la viabilidad de un sistema de extraccion antes de invertir en modelos mayores o en servicios gestionados.
- Integracion en flujos de contabilidad automatizada: el JSON de salida puede alimentar directamente un sistema de registro contable o un almacen de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al tratarse de un adaptador sobre un modelo de 0,5 mil millones de parametros, la huella es reducida (del orden de 1-2 GB en precision completa y menos en cuantizacion de 8 o 4 bits, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, cabria en GPU de consumo como RTX 3060, RTX 4060 o superiores, y en CPU para inferencia por lotes pequenos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo base, aunque no se documenta oficialmente.
- Opciones de despliegue: la model card muestra el uso con transformers y peft; no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI, y la conversion del adaptador a GGUF requeriria pasos adicionales no descritos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| invoice-fields-lora (este) | Adaptador sobre 0,5B | no disponible | Extraccion de campos de facturas via LoRA | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible en esta ficha | Generacion de texto general | apache-2.0 | Hugging Face |
| Alternativas de extraccion documental especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y otras soluciones de extraccion de campos de facturas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica "0 steps" de entrenamiento, lo que genera dudas sobre si el adaptador ha sido entrenado de forma efectiva; debe validarse antes de cualquier uso en produccion.
- El modelo solo declara soporte de ingles; no se garantiza su funcionamiento con facturas en castellano u otros idiomas.
- Entrenado sobre un dataset de 500 facturas, un volumen reducido que limita la diversidad de formatos, proveedores y divisas cubiertos.
- Riesgo de alucinacion en campos numericos o fechas: al ser un modelo de 0,5 mil millones de parametros, la fidelidad de la extraccion puede degradarse con facturas atipicas o texto OCR ruidoso.
- No se documentan sesgos conocidos, pero al derivar de un modelo base generalista puede heredar sesgos de este.
- La licencia apache-2.0 permite uso comercial, pero el usuario debe verificar tambien las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- El adaptador no incluye mecanismos de validacion de esquema JSON; la salida debe validarse en el pipeline posterior.
- No se documenta comportamiento ante entradas largas ni limites de contexto especificos del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/hf-intelligence-index/invoice-fields-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hf-intelligence-index/supplier-invoices
- Libreria PEFT: https://github.com/huggingface/peft
