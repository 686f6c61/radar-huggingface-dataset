# Beling86/granite-docling-v2-2b-W8A8-INT8

## Resumen

`Beling86/granite-docling-v2-2b-W8A8-INT8` es una cuantizacion W8A8 INT8 del modelo `ibm-granite/granite-docling-v2-2b` de IBM, orientado a conversion de imagenes de documentos a texto estructurado (OCR y parsing de documentos). La cuantizacion se ha realizado con `compressed-tensors` y combina pesos y activaciones en INT8 para las capas del ViT y del modelo de lenguaje, dejando en BF16 los modulos sensibles (connector Deepstack, embeddings, `lm_head` y los pesos MTP).

El modelo resuelve el problema de extraer contenido y estructura de documentos (texto, tablas en formato OTSL, layout, DocLang) con un modelo de 2.683.522.544 parametros, pensado para despliegue en produccion sobre hardware Ampere (sm80). Su relevancia actual radica en que reduce el tamano a 3,26 GB (3,5 GB de repo) manteniendo una fidelidad alta frente al modelo original en BF16, con soporte de decodificacion especulativa mediante MTP (multi-token prediction) en vLLM.

La licencia es Apache 2.0 y el modelo base tambien es Apache 2.0, lo que facilita el uso comercial. No se especifican idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer de 27 capas + modelo de texto Granite de 24 capas, con connector Deepstack y cabezas MTP |
| Parametros totales | 2.683.522.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun la configuracion de vLLM de la model card) |
| Tipos de cuantizacion | W8A8 INT8 (SmoothQuant/GPTQ mediante compressed-tensors); MTP, embed, lm_head y connector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,5 GB; tamano total declarado 3,26 GB) |

## Arquitectura y entrenamiento

El modelo es un `image-text-to-text` multimodal compuesto por un ViT de 27 capas que procesa la imagen del documento y un modelo de lenguaje Granite de 24 capas que genera la secuencia de salida. Entre ambos hay un connector Deepstack. La cuantizacion W8A8 INT8 se aplica a las capas lineales del ViT y del modelo de texto, mientras que el connector, los embeddings, el `lm_head` y los pesos MTP se mantienen en BF16 para preservar la fidelidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo cuantizado menciona soporte de MTP (multi-token prediction), que permite decodificacion especulativa en vLLM con `num_speculative_tokens: 3`, y esta optimizado para hardware Ampere sm80.

## Capacidades

- Conversion de imagenes de documentos a texto (OCR) con salida en DocLang.
- Extraccion de estructura de tablas en formato OTSL.
- Parsing de layout de documentos (DocLayNet y dominios similares).
- Procesamiento de formularios escaneados (CORD).
- Procesamiento de documentos financieros (ViDoRe Finance, Sujet Finance, FinTabNet).
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Compatibilidad con vLLM, `transformers` y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de facturas y documentos financieros: el modelo procesa imagenes de documentos y devuelve texto y estructura en DocLang, con una fidelidad de 99,29% (1 - NED) en ViDoRe Finance y 99,83% en FinTabNet OTSL, lo que lo hace adecuado para pipelines de extraccion contable.
- Extraccion de tablas en informes tecnicos y cientificos: la salida en formato OTSL permite reconstruir tablas complejas; en PubTabNet alcanza 99,95% (1 - NED) en contenido y 99,97% en DocLang.
- Procesamiento de formularios escaneados: con 90,59% en contenido y 93,10% en DocLang sobre CORD, es util para digitalizar formularios con campos manuscritos o impresos.
- Analisis de layout documental: la fidelidad de 96,30% en contenido y 99,14% en DocLang sobre DocLayNet permite segmentar y clasificar regiones de documentos para sistemas de gestion documental.
- Servicio de OCR en produccion con vLLM: la configuracion de la model card (contexto de 32.768 tokens, prefix caching, chunked prefill, speculative decoding con MTP y 8 servidores API) esta pensada para servir peticiones concurrentes de imagen a texto.
- Despliegue en hardware Ampere: al estar cuantizado a W8A8 INT8 y ocupar 3,26 GB, puede ejecutarse en GPUs Ampere de gama media para tareas de OCR en lote o en tiempo casi real.
- Integracion en pipelines de ingestion de conocimiento: el modelo alimenta bases vectoriales o repositorios documentales convirtiendo PDFs e imagenes en texto estructurado con marcas de layout y tablas.

## Benchmarks y rendimiento

Los datos de fidelidad publicados en la model card comparan la salida del modelo cuantizado con la del modelo original (1 - NED, cuanto mas alto mejor):

| Dominio | Contenido 1 - NED | DocLang 1 - NED |
|---|---|---|
| Global | 97,83% (mediana 100,00%) | 97,86% |
| OTSL tabla (global) | 97,63% | no disponible |
| PubTabNet OTSL | 99,95% | 99,97% |
| FinTabNet OTSL | 99,91% | 99,83% |
| ViDoRe Finance | 99,69% | 99,29% |
| OmniDocBench | 98,55% | 97,42% |
| Sujet Finance | 96,42% | 92,61% |
| DocLayNet | 96,30% | 99,14% |
| CORD Scanned Forms | 90,59% | 93,10% |

La model card indica tambien 64/64 paradas limpias. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3,26 GB; con KV cache en FP8 y contexto de 32.768 tokens, la configuracion de la model card reserva 32.212.254.720 bytes (aproximadamente 30 GB) de memoria para KV cache, orientada a alta concurrencia.
- GPU recomendadas: hardware Ampere sm80 (A100, A10G, RTX 3090/4090) segun la model card; el modelo esta disenado para funcionar bien en sm80.
- Cabe en GPU de consumo: si, en GPUs con al menos 8-12 GB de VRAM para una unica peticion con contexto reducido; para el contexto completo de 32.768 tokens y alta concurrencia se necesita una GPU de datacenter.
- Opciones de despliegue: vLLM (configuracion recomendada en la model card, con `--model-impl transformers`, `--dtype bfloat16`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`), `transformers` y endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Beling86/granite-docling-v2-2b-W8A8-INT8 | 2.683.522.544 | 32.768 | Apache 2.0 | safetensors INT8 | Cuantizacion W8A8 INT8 del modelo base, optimizada para Ampere sm80 |
| ibm-granite/granite-docling-v2-2b | no disponible en la informacion | no disponible | Apache 2.0 | safetensors BF16 | Modelo base original de IBM |
| Otros modelos de OCR/parsing de documentos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Al ser una cuantizacion W8A8 INT8, puede existir una ligera perdida de fidelidad frente al modelo base en BF16; los datos publicados muestran 1 - NED entre 90,59% y 99,97% segun dominio, con el peor resultado en formularios escaneados (CORD).
- No se documentan sesgos conocidos ni riesgos especificos de alucinacion en la informacion disponible; al ser un modelo de OCR y parsing, los errores se manifiestan como transcripciones o estructuras incorrectas.
- No se especifican los idiomas soportados; la cobertura multilingue no esta garantizada.
- La licencia Apache 2.0 permite uso comercial, siempre que se mantenga la atribucion al modelo base de IBM.
- La configuracion de vLLM de la model card reserva aproximadamente 30 GB de KV cache, lo que implica requisitos de memoria elevados para despliegues de alta concurrencia.
- El modelo esta optimizado para Ampere sm80; el rendimiento en otras arquitecturas (Hopper, Ada) no esta documentado.
- No se documenta soporte de tool calling, agentes ni capacidades de razonamiento general; el modelo esta especializado en documentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beling86/granite-docling-v2-2b-W8A8-INT8
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
