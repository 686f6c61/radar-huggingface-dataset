# MyselfSK048/hinglish-complaint-extractor-qwen3-0.6b-lora

## Resumen

El modelo `hinglish-complaint-extractor-qwen3-0.6b-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen3-0.6B` por el usuario MyselfSK048. Su funcion es la extraccion de informacion estructurada a partir de mensajes de reclamacion de clientes escritos en ingles o hinglish (mezcla de hindi e ingles). El modelo recibe un mensaje de entre 30 y 120 palabras y devuelve un objeto JSON con los campos `intent`, `sentiment`, `order_id`, `product_name`, `city` y `amount_inr`, usando `null` cuando el dato no aparece en el texto.

El adaptador es relevante porque demuestra que un modelo base de solo 0,6 mil millones de parametros, ajustado con LoRA de rango 16 sobre las proyecciones de atencion y MLP, puede alcanzar un 100% de validez de esquema y un F1 de campo de 0,885 en una tarea de extraccion con salida JSON estricta. Frente al modelo base, que logra un 20,4% de validez de esquema y un F1 de 0,507, el ajuste supone una mejora sustancial en una tarea acotada y de bajo coste computacional.

El modelo esta pensado para el dominio de reclamaciones de un comercio electronico (la etiqueta `saathi-mart` sugiere un proyecto concreto), con datos de entrenamiento sinteticos generados por plantillas. Es una pieza pequena, desplegable en GPU de consumo, orientada a pipelines de extraccion batch o en linea donde el coste por inferencia y la consistencia del formato de salida son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors fp16; el base admite las cuantizaciones habituales de Qwen3) |
| Idiomas soportados | en, hi (ingles e hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango r=16 y alpha=32 aplicado sobre las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down` del transformer decoder-only `Qwen/Qwen3-0.6B`. El entrenamiento se realizo en precision fp16 sobre una unica GPU T4. El adaptador se distribuye como pesos PEFT en safetensors y requiere cargar primero el modelo base y despues el adaptador con `PeftModel.from_pretrained`.

Los datos de entrenamiento consisten en 1.600 filas sinteticas generadas por plantillas (template-generated), segun indica el autor. No se ha utilizado datos reales de clientes. El conjunto de evaluacion es de 220 filas reservadas (held-out). La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la tarea es de extraccion supervisada con salida JSON, por lo que el ajuste se orienta a la consistencia de formato y a la identificacion de campos.

## Capacidades

- Extraccion de informacion estructurada: genera JSON con los campos `intent`, `sentiment`, `order_id`, `product_name`, `city` y `amount_inr`.
- Manejo de valores ausentes: devuelve `null` para los campos que no aparecen en el mensaje.
- Procesamiento de texto en ingles e hinglish (mezcla de hindi e ingles romanizado).
- Salida JSON valida en el 100% de los casos del conjunto de test segun la model card.
- Cumplimiento estricto del esquema (schema-valid) en el 100% de los casos del test.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada a en e hi; no se documentan otros idiomas.

## Casos de uso

- Clasificacion de reclamaciones en atencion al cliente: el modelo recibe el mensaje del cliente y devuelve `intent` y `sentiment`, lo que permite enrutar automaticamente la reclamacion al equipo adecuado y priorizar casos negativos.
- Extraccion de identificadores de pedido en sistemas de e-commerce: a partir de mensajes libres en hinglish, el modelo recupera `order_id` para vincular la reclamacion al pedido concreto sin intervencion manual.
- Normalizacion de importes: el campo `amount_inr` permite extraer la cantidad reclamada en rupias y alimentar sistemas de devolucion o conciliacion financiera.
- Geocodificacion de reclamaciones: el campo `city` permite agregar reclamaciones por region para detectar problemas logisticos o de reparto en zonas concretas.
- Enriquecimiento de tickets en un CRM: el JSON de salida se puede almacenar como metadatos estructurados en cada ticket, facilitando busquedas y analitica posterior.
- Preprocesamiento para analitica de producto: la extraccion de `product_name` permite agrupar reclamaciones por producto y detectar incidencias recurrentes.
- Procesamiento batch de bajo coste: al ser un adaptador sobre un modelo de 0,6B, se puede ejecutar sobre GPU de consumo en lotes grandes con latencia baja, adecuado para reprocesar historicos de mensajes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de 220 filas:

| Modelo | JSON valido | Esquema valido | F1 de campo | Exact match |
|---|---|---|---|---|
| Base (Qwen3-0.6B) | 100,0% | 20,4% | 0,507 | 0,4% |
| Finetuned (LoRA) | 100,0% | 100,0% | 0,885 | 66,4% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 0,6B ocupa aproximadamente 1,2 GB de pesos, mas el adaptador LoRA (rango 16, varios modulos) y el overhead de activaciones y KV cache; en la practica cabe en menos de 4 GB en fp16 y en torno a 1-2 GB con cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizo en una T4, que es suficiente para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF del modelo fusionado), Ollama y el propio pipeline de PEFT con `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, se puede comparar con el propio modelo base Qwen3-0.6B (misma licencia apache-2.0, mismo tamano y contexto), sobre el que este adaptador mejora la validez de esquema del 20,4% al 100% y el F1 de campo de 0,507 a 0,885. Frente a modelos de extraccion de mayor tamano (por ejemplo, variantes de 7B o superiores), este adaptador ofrece un coste de inferencia mucho menor a cambio de una especializacion estrecha en un dominio y un esquema fijos.

| Modelo | Parametros | Contexto | Esquema valido | F1 de campo | Licencia |
|---|---|---|---|---|---|
| Base Qwen3-0.6B | 0,6B | no disponible | 20,4% | 0,507 | apache-2.0 |
| Este adaptador (LoRA) | 0,6B + LoRA | no disponible | 100,0% | 0,885 | apache-2.0 |
| Alternativas de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con 1.600 filas sinteticas generadas por plantillas; no ha visto datos reales de clientes, por lo que el rendimiento en produccion puede degradarse ante variaciones de lenguaje, errores ortograficos o mensajes fuera de plantilla.
- Riesgo de alucinacion en campos como `order_id` o `amount_inr`: al ser un modelo pequeno y entrenado con datos sinteticos, puede inventar identificadores o importes que no aparecen en el mensaje; se recomienda validar los campos extraidos contra el texto original.
- El conjunto de evaluacion es pequeno (220 filas) y del mismo origen sintetico que el entrenamiento, por lo que las metricas reportadas pueden no ser representativas de datos reales.
- Cobertura linguistica limitada a ingles e hinglish; no se documenta soporte para hindi en escritura devanagari ni para otros idiomas.
- Esquema de salida fijo: el modelo esta especializado en seis campos concretos y no es un extractor generico; cambios en el esquema requieren reentrenamiento.
- Licencia apache-2.0: permite uso comercial, pero se debe verificar la licencia del modelo base Qwen3-0.6B (tambien apache-2.0 segun la informacion disponible) y citar adecuadamente.
- No se documentan sesgos especificos, pero al entrenarse con plantillas sinteticas puede reproducir los sesgos presentes en dichas plantillas.
- No se dispone de informacion sobre latencia, throughput ni comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/MyselfSK048/hinglish-complaint-extractor-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
