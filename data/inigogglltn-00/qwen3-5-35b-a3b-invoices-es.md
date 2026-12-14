# INIGOGGLLTN-00/qwen3.5-35b-a3b-invoices-es

## Resumen

Qwen3.5-35B-A3B invoices-es es un ajuste fino multimodal de Qwen3.5-35B-A3B especializado en la extracción estructurada de datos de facturas espanolas. Lo desarrolla el usuario INIGOGGLLTN-00 como participacion en la competicion White Circle Halo, pista ft-hf, y se entrena con la herramienta Halo 1.3.1. El modelo recibe la imagen de una factura, factura simplificada (ticket) o factura rectificativa y devuelve un unico objeto JSON conforme a un esquema propio (schema v2) que incluye tipo de documento, numero, fecha de emision, proveedor y cliente con NIF, divisa, lineas de detalle, desglose de IVA con recargo de equivalencia, retenciones y totales.

El problema que resuelve es concreto y de alto valor operativo: convertir documentos contables espanoles en datos estructurados listos para un ERP o un pipeline de contabilidad. Al tratarse de un modelo de vision-lenguaje de 35.107.181.936 parametros (35B totales, con arquitectura MoE y 3B activos segun el nombre del checkpoint base), combina lectura de imagen y generacion de JSON en una sola pasada, sin necesidad de un OCR intermedio seguido de un LLM de texto.

Es relevante porque demuestra que un ajuste fino LoRA sobre un modelo abierto de tamano medio puede superar de forma clara a su base en una tarea de extraccion documental: 98,5 % frente a 84,7 % de doc_exact en la evaluacion oficial sintetica, y 87,9 % frente a 75,7 % en un conjunto privado de documentos reales. La licencia Apache 2.0 y el formato safetensors en bf16 lo hacen desplegable sin fricciones legales ni de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (qwen3_5_moe) con proyecciones GatedDeltaNet; vision-lenguaje |
| Parametros totales | 35.107.181.936 |
| Parametros activos | 3B (segun el identificador del modelo base, A3B) |
| Longitud de contexto | 16.384 tokens (configuracion de servicio recomendada con `--max-model-len 16384`); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | Pesos publicados en bf16; no se documentan otras cuantizaciones en la model card |
| Idiomas soportados | Espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint completo multimodal en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-35B-A3B, un transformer multimodal con mezcla de expertos (MoE) que incorpora proyecciones GatedDeltaNet ademas de la atencion habitual. Sobre esa base se aplica un LoRA con r=32 y alpha=64 en las capas de atencion, en las proyecciones GatedDeltaNet y en los expertos MoE. El adaptador se fusiona en el modelo base al guardar, de modo que el repositorio contiene un checkpoint completo en bf16 y no un LoRA separado.

El entrenamiento se ejecuto con paralelismo de expertos EP8 sobre 8 GPU H200 en Modal, durante 1.000 pasos, con batch global de 32, learning rate de 1e-4 y un presupuesto de imagen de 3.211.264 pixeles (`max_pixels`). Los datos proceden del dataset sintetico INIGOGGLLTN-00/invoices-es-synthetic: 32.000 documentos generados proceduralmente por el propio autor, con renders digitales, escaneados y fotografiados de cuatro tipos de documento. La distribucion se ajusto unicamente con estadisticas agregadas de documentos reales privados; no se incluyo ningun documento real en el entrenamiento. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Extraccion estructurada de facturas espanolas a JSON con un esquema fijo (schema v2): tipo de documento, numero, fecha de emision, proveedor y cliente con NIF, divisa, lineas, desglose de IVA con recargo de equivalencia, retenciones y totales.
- Clasificacion de documentos: distingue factura, factura simplificada (ticket) y factura rectificativa, y etiqueta como `no_factura` los documentos que no lo son, devolviendo nulos en el resto de campos.
- Comprension de imagen en un unico turno: procesa la imagen y el prompt en el mismo mensaje de usuario, con presupuesto de 3,2 MP por imagen.
- Generacion de JSON en espanol conforme a un prompt de entrenamiento concreto (`prompt_v4.txt`).
- Modo thinking desactivable: el flujo recomendado es greedy y con thinking off, lo que reduce latencia y variabilidad.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, audio ni razonamiento multi-paso.

## Casos de uso

- Automatizacion de cuentas a pagar: el modelo recibe la foto o el escaneado de cada factura de proveedor y devuelve el JSON con NIF, numero, fecha y totales listo para conciliar contra el ERP, reduciendo la introduccion manual.
- Digitalizacion de tickets de gasto: al reconocer facturas simplificadas, encaja en aplicaciones de gestion de dietas y gastos donde el empleado fotografia el ticket y el sistema extrae base imponible, IVA y total.
- Gestion de facturas rectificativas: la clasificacion explicita del tipo de documento permite enrutar las rectificativas a un flujo contable distinto del de las facturas ordinarias.
- Triaje documental en bandejas de entrada: cualquier documento que llegue a un buzon contable se clasifica primero como factura o `no_factura`, descartando albaranes, contratos y correspondencia antes de pasarlos al extractor.
- Validacion de IVA y recargo de equivalencia: el desglose por tipo de IVA y el recargo de equivalencia permiten comprobaciones automaticas de coherencia fiscal antes del registro contable.
- Procesamiento por lotes en un pipeline interno: al servirse con vLLM y una ventana de 16.384 tokens con una sola imagen por peticion, el modelo se integra en un servicio HTTP compatible con la API de OpenAI para procesar colas de documentos.
- Prototipado de productos de contabilidad para el mercado espanol: la licencia Apache 2.0 permite incorporarlo a un producto comercial sin obligaciones de copyleft.

## Benchmarks y rendimiento

La metrica principal es `doc_exact`: proporcion de documentos en los que coinciden todos los campos criticos (NIF del proveedor, numero, fecha de emision, divisa, total y desglose de IVA); un documento no factura cuenta como acierto si se tipifica como `no_factura`. Todas las ejecuciones son greedy, con thinking off, presupuesto de imagen de 3,2 MP y vLLM 0.32.0.

| Conjunto de evaluacion | Modelo | doc_exact (%) |
|---|---|---|
| Oficial sintetico (300 documentos, 10 familias de plantilla fuera de entrenamiento, prompt_v4, media de 3 semillas) | Qwen3.5-35B-A3B (base) | 84,7 |
| Oficial sintetico (idem) | Este modelo | 98,5 |
| realtest2 (137 documentos reales espanoles privados, bajo NDA, prompt_v4) | Qwen3.5-35B-A3B (base) | 75,7 |
| realtest2 (idem) | Este modelo | 87,9 |
| Dev test (140 documentos reales privados, bajo NDA) | Qwen3.5-35B-A3B (base, prompt_v3) | 73,1 |
| Dev test (idem) | Este modelo | 83,4 |
| Dev test (idem) | Qwen3.5-9B LoRA (INIGOGGLLTN-00) | 79,8 |
| Dev test (idem) | Mistral OCR + Mistral Large 4 | 79,8 |
| Sintetico s201 (300 documentos, familias fuera de entrenamiento) | Qwen3.5-35B-A3B (base, prompt_v3) | 86,3 |
| Sintetico s201 (idem) | Este modelo | 98,2 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en bf16 ocupa aproximadamente 70,2 GB en disco (tamano del repositorio), por lo que la inferencia en bf16 requiere del orden de 70 GB o mas de memoria de GPU, mas el espacio de cache KV.
- GPU recomendadas: una sola H200 es suficiente para servir el modelo en bf16, que es como lo desplego el autor. En GPU de 80 GB (A100 80 GB, H100 80 GB) hay que anadir `--tensor-parallel-size 2`.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, etc.) en bf16; no se documentan cuantizaciones alternativas en la model card.
- Opciones de despliegue: vLLM 0.32.0, con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.1` usada por el autor. La configuracion de referencia es `--max-model-len 16384`, `--limit-mm-per-prompt '{"image": 1}'` y `--mm-processor-kwargs '{"max_pixels": 3211264}'`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | doc_exact en dev test (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5-35B-A3B invoices-es) | 35B totales, 3B activos | 16.384 tokens (servicio) | 83,4 | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.5-35B-A3B (base) | 35B totales, 3B activos | No disponible | 73,1 (prompt_v3) | Apache 2.0 | Pesos abiertos en Hugging Face |
| Qwen3.5-9B LoRA (INIGOGGLLTN-00) | 9B | No disponible | 79,8 | No disponible | Pesos abiertos en Hugging Face |
| Mistral OCR + Mistral Large 4 | No disponible | No disponible | 79,8 | No disponible | Servicio comercial |

La comparacion se limita a la tarea de extraccion de facturas espanolas y a los conjuntos de evaluacion publicados por el autor; no hay datos de benchmarks generales que permitan comparar el modelo en otras tareas.

## Limitaciones y advertencias

- Solo procesa documentos en espanol y una unica imagen (una pagina) por peticion; las facturas multipagina no estan soportadas.
- El entrenamiento se hizo exclusivamente con documentos sinteticos. Los conjuntos de prueba reales son pequenos (140 y 137 documentos) y privados bajo NDA, por lo que sus cifras no son reproducibles por terceros; la evaluacion oficial publica es la sintetica.
- La salida se limita a los campos del schema v2; no extrae condiciones de pago, direcciones ni IBAN, entre otros.
- El JSON no esta restringido por esquema salvo que se pase `response_format`; conviene validarlo antes de usarlo en produccion.
- Riesgo de alucinacion en campos ausentes o ilegibles del documento: el modelo puede rellenar valores plausibles en lugar de dejarlos nulos, por lo que se recomienda validacion automatica contra el esquema y reglas de negocio.
- No sustituye la revision contable ni fiscal.
- No se documentan en la informacion disponible sesgos especificos mas alla de la limitacion al dominio y al idioma.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las caracteristicas del base Qwen3.5-35B-A3B, cuyos terminos conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/INIGOGGLLTN-00/qwen3.5-35b-a3b-invoices-es
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/INIGOGGLLTN-00/invoices-es-synthetic
- Dataset de evaluacion oficial: https://huggingface.co/datasets/INIGOGGLLTN-00/invoices-es-synthetic-eval
- Writeup del autor: https://huggingface.co/spaces/INIGOGGLLTN-00/invoices-es-halo
- Modelo alternativo del mismo autor (Qwen3.5-9B LoRA): https://huggingface.co/INIGOGGLLTN-00/qwen3.5-9b-invoices-es-lora
