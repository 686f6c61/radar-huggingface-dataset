# flintglass/Gemma-4-26B-A4B-PrismExtract

## Resumen

Flintglass Gemma-4-26B-A4B-PrismExtract es un ajuste fino especializado del modelo multimodal google/gemma-4-26b-a4b-it, desarrollado por el usuario flintglass. Su proposito es la extraccion estructurada de datos: convertir documentos no estructurados en objetos JSON que cumplan estrictamente un esquema proporcionado por el usuario, incluyendo la validacion de invariantes matematicos y campos cruzados. Se distribuye con licencia Apache-2.0, lo que lo hace apto para uso comercial sin las restricciones habituales de la familia Gemma.

El modelo conserva la arquitectura MoE del base: 25.805.933.872 parametros totales con aproximadamente 4B activos por token. El entrenamiento se realizo exclusivamente sobre el corpus flintglass/PrismExtract-Hard-Corpus (tambien Apache-2.0) y, segun el autor, congela los expertos enrutados, la vision y el audio del modelo original, de modo que solo se modifica el comportamiento de generacion de texto orientado a extraccion.

Es relevante porque demuestra que un modelo de 4B parametros activos puede superar en tareas de extraccion estricta a modelos mucho mayores, incluidos GPT-OSS-120B, DeepSeek-V3.2 y el Gemma-4-31B denso, segun las cifras reportadas por el propio autor. Esta orientado a pipelines empresariales de RAG y agentes donde la salida debe ser JSON valido y verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (base Gemma-4), vision y audio congelados |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | ~4B (segun nomenclatura A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (~16 GB) y Q5_K_M (~18 GB) publicados por el autor; bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26b-a4b-it, un transformer con mezcla de expertos (MoE) de 26B parametros totales y unos 4B activos por token, con capacidades multimodales de imagen-texto y audio. El ajuste fino se realizo sobre flintglass/PrismExtract-Hard-Corpus, un dataset propio del autor distribuido bajo Apache-2.0 y orientado a extraccion JSON con esquemas dificiles, campos cruzados e invariantes matematicos.

Segun la model card, el entrenamiento congela los expertos enrutados y las torres de vision y audio, preservando la fidelidad multimodal y el enrutamiento originales. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se evalua con decodificacion greedy (temperature=0.0) y thinking desactivado mediante la opcion enable_thinking=False, lo que sugiere que el base incorpora etiquetas think que el ajuste desactiva por defecto para extraccion.

## Capacidades

- Generacion de JSON estricto que cumple un esquema proporcionado, sin vallas markdown ni preambulo (100% raw JSON segun el autor).
- Extraccion de campos cruzados y validacion de invariantes matematicos (99,86% de esquemas y matematicas validas).
- Generalizacion a esquemas no vistos (OOD): 97,89% de exact match en 665 documentos con esquemas estrictamente no vistos.
- Entrada imagen-texto: hereda la capacidad multimodal del base Gemma-4, aunque el ajuste no la entrena.
- Conversacional y text-generation mediante transformers.
- Soporte de plantilla de chat (apply_chat_template) con control de thinking.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso mas alla de la extraccion.

## Casos de uso

- Extraccion de facturas y albaranes: dado un PDF o imagen de factura y un JSON Schema de factura, el modelo devuelve el objeto JSON con identificadores, importes y totales validados, gracias a su capacidad de campos cruzados e invariantes matematicos.
- Procesamiento de contratos y polizas: extraer partes, fechas, clausulas y condiciones en un esquema fijo para alimentar un sistema de gestion documental, aprovechando el 97,89% de exact match en esquemas OOD.
- Pipelines RAG con salida estructurada: integrar el modelo como extractor final que convierte fragmentos recuperados en registros JSON validables antes de insertarlos en una base de datos.
- Enriquecimiento de CRM: transformar correos y notas libres en campos estructurados (cliente, producto, importe, estado) con salida JSON limpia lista para API.
- Automatizacion de back-office financiero: conciliacion de recibos y extractos donde los importes deben cuadrar entre campos; el modelo valida invariantes matematicos en la propia generacion.
- Extraccion de datos de formularios e imagenes escaneadas: al conservar la torre de vision del base, puede procesar documentos con componente visual y devolver el esquema solicitado.
- Generacion de datasets sinteticos etiquetados: usar el modelo para pre-etiquetar grandes volumenes de documentos con esquemas nuevos y revision humana posterior.

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificacion greedy (temperature=0.0, thinking desactivado):

| Modelo | Activos / Totales | Val EM (300) | Hard Test EM (700) | OOD Schema EM (665) | Raw JSON |
|---|---|---:|---:|---:|---:|
| google/gemma-4-31b-it (base) | 31B / 31B | no disponible | 94,00% | 93,67% | 100% |
| deepseek-ai/DeepSeek-V3.2 | 37B / 671B | no disponible | 94,86% | 94,71% | 100% |
| openai/gpt-oss-120b | 5,1B / 120B | no disponible | 96,00% | 96,00% | 100% |
| flintglass/Gemma-4-E4B-PrismExtract | E4B | 97,67% | 97,43% | 97,29% | 100% |
| google/gemma-4-26b-a4b-it (base) | 4B / 26B | 86,00% | 97,14% | 97,59% | 100% |
| flintglass/Gemma-4-26B-A4B-PrismExtract | 4B / 26B | 96,00% | 97,57% | 97,89% | 100% |

Delta frente al base: +10,00 puntos en validacion, +0,43 en Hard Test y +0,30 en OOD. El autor reporta ademas 99,86% de esquemas y matematicas de campos cruzados validas y 100% de JSON crudo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16: el repo pesa 51,6 GB, por lo que requiere aproximadamente 52 GB de VRAM o descarga en CPU; encaja en A100 80GB, H100 80GB o dos GPU de 24-32 GB con sharding.
- Cuantizacion GGUF Q4_K_M (~16 GB): cabe en una RTX 4090 (24 GB), RTX 3090 (24 GB) o incluso GPU de 16 GB con margen limitado.
- Cuantizacion GGUF Q5_K_M (~18 GB): cabe en RTX 4090, RTX 3090 y A100 40GB.
- Despliegue: transformers con device_map="auto" para bfloat16; llama.cpp u Ollama para los GGUF; vLLM o TGI si se confirma soporte de la arquitectura Gemma-4 MoE en esas herramientas (no verificado en la informacion disponible).
- Latencia y throughput: no disponibles. Al tener solo ~4B parametros activos, el coste por token es inferior al de un denso de 26B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD Schema EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismExtract | 4B activos / 26B totales | no disponible | 97,89% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Gemma-4-E4B-PrismExtract | E4B | no disponible | 97,29% | Apache-2.0 (presumible) | Hugging Face |
| GPT-OSS-120B | 5,1B activos / 120B totales | no disponible | 96,00% | no disponible | Hugging Face |
| DeepSeek-V3.2 | 37B activos / 671B totales | no disponible | 94,71% | no disponible | Hugging Face |
| Gemma-4-31B-IT (denso) | 31B | no disponible | 93,67% | no disponible | Hugging Face |

La ventaja principal del modelo es la relacion entre parametros activos y precision en extraccion estricta: supera a modelos con 5x a 30x mas parametros activos en el benchmark del autor, con licencia Apache-2.0 y versiones GGUF para hardware de consumo.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta evaluado.
- Es un ajuste muy especializado: fuera de la extraccion JSON con esquema puede degradar el comportamiento conversacional general del base.
- Los benchmarks proceden exclusivamente del autor y de su propio dataset; no hay validacion independiente.
- Riesgo de alucinacion en campos ausentes del documento: el modelo puede rellenar valores plausibles en lugar de omitirlos si el esquema no lo contempla.
- La longitud de contexto no se documenta; no se debe asumir la ventana del base sin verificacion.
- Aunque congela vision y audio, el ajuste no entrena esas modalidades; el rendimiento multimodal en extraccion no esta medido.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Gemma-4 y del dataset utilizado.
- Para produccion, es recomendable validar la salida contra el JSON Schema con un validador externo y aplicar reintentos ante fallos.
- El modelo se publico en diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni comunidad que lo respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
