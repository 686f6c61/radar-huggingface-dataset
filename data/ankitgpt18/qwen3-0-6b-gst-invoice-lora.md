# ankitgpt18/qwen3-0.6b-gst-invoice-lora

## Resumen

El modelo `ankitgpt18/qwen3-0.6b-gst-invoice-lora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3-0.6B` de Alibaba, publicado por el usuario ankitgpt18. Su proposito es muy concreto: extraer seis campos estructurados en formato JSON (`doc_type`, `payment_mode`, `vendor_name`, `gstin`, `invoice_date`, `total_inr`) a partir de cabeceras de facturas indias con GST (impuesto sobre bienes y servicios) escaneadas y ruidosas, de entre 80 y 200 palabras, en hindi e ingles.

El adaptador se entrena con rango LoRA `r=16`, `alpha=32`, base cuantizada en 4-bit NF4 y computo en `fp16`. El repo ocupa unos 0,1 GB, lo que refleja que solo contiene los pesos del adaptador, no el modelo base completo. La licencia es Apache 2.0 tanto del adaptador como del modelo base.

La relevancia de esta ficha es acotada: no es un modelo generalista, sino un artefacto de extraccion de informacion (IE) para un dominio fiscal muy especifico (facturacion india). Su interes tecnico esta en el salto de rendimiento reportado por el autor frente al modelo base: F1 de campo de 0,5639 a 0,9991 y exact match de 0,0250 a 0,9900 sobre 200 filas de test reservadas, manteniendo un 100 % de JSON valido en ambos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen3-0.6B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | Base en 4-bit NF4 (QLoRA); computo en fp16; el adaptador se distribuye en safetensors |
| Idiomas soportados | Hindi e ingles (segun la model card, entradas en hindi/ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | r=16 / alpha=32 |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Modelo base | Qwen/Qwen3-0.6B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. El entrenamiento emplea QLoRA: el modelo base se cuantiza en 4-bit NF4 y el computo se realiza en fp16, mientras que solo se actualizan los pesos del adaptador LoRA con `r=16` y `alpha=32`. La tarea es de extraccion de informacion estructurada: dado un texto de cabecera de factura (80-200 palabras, con ruido propio de escaneo), el modelo debe emitir un JSON de seis campos.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO. Lo que si se documenta es la evaluacion sobre 200 filas de test reservadas, con metricas de proporcion de JSON valido, F1 de campo y exact match. No se mencionan innovaciones de decodificacion (decodificacion especulativa, atencion lineal, etc.); el interes esta en el ajuste fino de bajo rango sobre un modelo muy pequeno para una tarea de salida estructurada.

## Capacidades

- Extraccion de informacion estructurada: genera un JSON de seis campos (`doc_type`, `payment_mode`, `vendor_name`, `gstin`, `invoice_date`, `total_inr`) a partir de cabeceras de facturas.
- Salida en formato JSON valido: la evaluacion reporta una proporcion de JSON valido de 1,0000, tanto en el modelo base como en el ajustado.
- Procesamiento bilingue hindi/ingles en el dominio de facturacion india.
- Robustez ante texto ruidoso de escaneo (entradas de 80-200 palabras).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta un modo de razonamiento explicito (thinking mode) ni el uso de etiquetas think.

## Casos de uso

- Digitalizacion de facturas en pymes indias: el adaptador convierte cabeceras escaneadas en JSON estructurado con los seis campos fiscales, lo que permite poblar bases de datos contables sin transcripcion manual.
- Automatizacion de la cumplimentacion de GST: extraer `gstin`, `invoice_date` y `total_inr` de forma fiable (exact match de 0,9900 en el test reportado) facilita la conciliacion y la presentacion de impuestos.
- Enriquecimiento de pipelines de OCR: tras un motor de OCR, el adaptador normaliza el texto ruidoso a un esquema JSON fijo que puede consumir un ERP o un sistema de gestion de gastos.
- Clasificacion documental: el campo `doc_type` permite enrutar facturas frente a otros documentos dentro de un flujo de gestion documental.
- Extraccion de datos de proveedores: el campo `vendor_name` y `gstin` alimentan directorios de proveedores y validaciones de identificacion fiscal.
- Procesamiento por lotes en entornos con recursos limitados: al ser un adaptador sobre un modelo de 0,6 mil millones de parametros, se puede ejecutar en CPU o en GPU de consumo para lotes de facturas, segun el script `predict.py` documentado.
- Prototipado rapido de IE fiscal: sirve como linea base reproducible para comparar tecnicas de extraccion estructurada en dominios regulatorios similares.

## Benchmarks y rendimiento

Evaluacion reportada por el autor sobre 200 filas de test reservadas:

| Modelo | JSON valido | F1 de campo | Exact match |
|---|---|---|---|
| Base Qwen/Qwen3-0.6B | 1,0000 | 0,5639 | 0,0250 |
| QLoRA ajustado (este adaptador) | 1,0000 | 0,9991 | 0,9900 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al tratarse de un adaptador sobre un modelo de 0,6 mil millones de parametros, la huella es reducida; con base en 4-bit NF4 y computo fp16 el consumo es bajo, aunque el autor no publica cifras.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo base, es plausible su ejecucion en GPU de consumo, pero no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado por el autor; el tamano del modelo base (0,6 mil millones) sugiere que si, pero no se aporta dato verificado.
- Opciones de despliegue: la model card documenta un script `predict.py` (`python predict.py --model-dir ... --input ... --output ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con otros adaptadores de extraccion de facturas GST en la informacion proporcionada. La unica comparacion documentada es contra el modelo base:

| Modelo | Parametros | Contexto | F1 de campo | Exact match | Licencia |
|---|---|---|---|---|---|
| Este adaptador (QLoRA sobre Qwen3-0.6B) | 0,6 mil millones (base) | No disponible | 0,9991 | 0,9900 | Apache 2.0 |
| Qwen/Qwen3-0.6B (base) | 0,6 mil millones | No disponible | 0,5639 | 0,0250 | Apache 2.0 |

Alternativas de la misma categoria (adaptadores LoRA de IE fiscal): no disponible.

## Limitaciones y advertencias

- Dominio muy estrecho: solo se ha evaluado en cabeceras de facturas indias con GST de 80-200 palabras en hindi/ingles; el rendimiento fuera de ese dominio no esta documentado.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre facturacion india, puede fallar con formatos de otros paises o con terminologia fiscal distinta.
- Riesgo de alucinacion: el autor no lo cuantifica; aunque el JSON valido es del 100 %, un JSON bien formado puede contener valores incorrectos en campos no cubiertos por el test.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; los idiomas soportados se limitan a hindi e ingles segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-0.6B (tambien Apache 2.0 segun los tags).
- Caveat de produccion: el adaptador requiere cargar el modelo base Qwen3-0.6B ademas de los pesos LoRA; el repo de 0,1 GB no es autosuficiente.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-11), por lo que no hay validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ankitgpt18/qwen3-0.6b-gst-invoice-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
