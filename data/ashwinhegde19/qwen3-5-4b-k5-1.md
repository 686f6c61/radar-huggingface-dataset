# ashwinhegde19/qwen3.5-4b-k5.1

## Resumen

K5.1 es un ajuste fino del modelo Qwen3.5-4B, publicado por el usuario ashwinhegde19, especializado en la extraccion de JSON estructurado a partir de documentos de negocio en ingles. El modelo parte del checkpoint base Qwen/Qwen3.5-4B y se distribuye como un merge en BF16 del adaptador LoRA K5.1 sobre el modelo previo K4, que a su vez se entreno con datos del Structured Output Benchmark (SOB). El resultado es un checkpoint de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) con licencia Apache 2.0.

El modelo resuelve un problema muy concreto: dado el texto de un documento (por ejemplo, una factura, un contrato o una transcripcion), una pregunta de extraccion y un esquema JSON, devuelve los valores estructurados solicitados. Esta pensado para funcionar con decodificacion restringida por esquema (schema-constrained decoding) y con el modo de razonamiento desactivado, lo que lo hace adecuado para pipelines de extraccion documental donde la salida debe ser valida y parseable.

Su relevancia actual es limitada pero clara: es un modelo pequeno (4B) que cabe en hardware modesto, esta optimizado para una tarea de produccion concreta y se publica con pesos, tokenizer, plantilla de chat y hashes de ficheros. El autor reporta un 87,57 % de precision en valores sobre un conjunto local de practica de 130 registros y un 86,70 % sobre un conjunto sellado de 64 registros, mediciones locales que deben interpretarse con cautela porque los conjuntos ya habian sido examinados previamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint publicado es BF16; no se documentan otras variantes) |
| Idiomas soportados | no disponible (la model card indica documentos de negocio en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

K5.1 es un ajuste fino por merge de un adaptador LoRA sobre el modelo K4, que a su vez deriva de Qwen3.5-4B. El checkpoint final se publica en BF16 e incluye el tokenizer, la plantilla de chat y los hashes de los ficheros. La arquitectura subyacente es la de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5 con el tipo de modelo `qwen3_5_text`; no se dispone de detalles adicionales sobre atencion, capas o configuracion interna en la informacion proporcionada.

La linea de entrenamiento de K4 incluyo datos del Structured Output Benchmark (SOB), mientras que la mezcla de ajuste fino de K5.1 no contuvo registros de SOB, segun indica el autor. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion original se realizo con decodificacion greedy restringida por esquema y con el modo de razonamiento (etiquetas think) desactivado, lo que sugiere que el modelo esta calibrado para producir salidas JSON directamente sin cadena de pensamiento.

## Capacidades

- Extraccion de JSON estructurado a partir de texto de documentos de negocio en ingles.
- Generacion de texto conversacional (pipeline `text-generation`).
- Salida compatible con decodificacion restringida por esquema (structured output).
- Integracion con vLLM (etiqueta `vllm` en el repositorio).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Procesamiento de texto proveniente de OCR o transcripciones de audio, segun indica el autor.
- No se documentan capacidades de vision, audio nativo, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de campos de facturas: se suministra el texto OCR de la factura, una pregunta de extraccion y un esquema JSON con campos como numero, fecha, importe y proveedor; el modelo devuelve los valores estructurados listos para validacion.
- Procesamiento de contratos: dado el texto de un contrato y un esquema con clausulas, partes y fechas, el modelo extrae los valores para alimentar un sistema de gestion documental.
- Digitalizacion de formularios y documentos administrativos: conversion de texto plano a JSON para su carga en bases de datos o CRM.
- Enriquecimiento de transcripciones de reuniones: a partir de una transcripcion, extraer acuerdos, responsables y fechas segun un esquema predefinido (el autor advierte que las transcripciones largas siguen siendo dificiles).
- Pipelines de ingestion de datos: el modelo actua como paso de normalizacion entre documentos no estructurados y un esquema fijo, con decodificacion restringida para garantizar JSON valido.
- Automatizacion de back office: extraccion de datos de partes y condiciones en documentos comerciales para su validacion posterior por un humano, dado el caracter critico de los calculos financieros.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | Resultado |
|---|---|---|
| Conjunto local de practica (130 registros) | Precision en valores | 87,57 % |
| Conjunto sellado (64 registros) | Precision en valores | 86,70 % |

Estas mediciones son locales, realizadas con decodificacion greedy restringida por esquema, modo de razonamiento desactivado y los pesos de modalidad fijos del proyecto. El autor advierte que los conjuntos ya habian sido examinados previamente. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para inferencia comoda.
- Cuantizacion a 8 bits: alrededor de 4,2 GB de pesos; a 4 bits, alrededor de 2,1 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) para desarrollo y pruebas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en BF16, y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: transformers, vLLM (etiqueta oficial del repositorio) y, presumiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documentan conversiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| K5.1 (este modelo) | 4,2 B | no disponible | Extraccion JSON de documentos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas de extraccion estructurada de 3-8 B | no disponible | no disponible | Extraccion JSON | variable | no disponible |

No se dispone de datos de rendimiento comparables de otros modelos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El modelo esta orientado a documentos de negocio en ingles; no se documenta soporte multilingue.
- El autor advierte que los calculos financieros exactos y las transcripciones largas de reuniones siguen siendo dificiles.
- Las metricas reportadas (87,57 % y 86,70 %) provienen de conjuntos de evaluacion examinados previamente y de mediciones locales, por lo que pueden no generalizar.
- Riesgo de alucinacion en valores extraidos: el autor recomienda revisar de forma independiente los valores importantes.
- Requiere texto de entrada (OCR o transcripcion); no procesa imagenes ni audio de forma nativa.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero se hereda del modelo base Qwen3.5-4B y conviene verificar las condiciones de este.
- No se documentan limitaciones de contexto ni regimen de cuantizacion; el checkpoint publicado es BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-k5.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion disponible enlaces adicionales a papers, blogs, repositorios o demos.
