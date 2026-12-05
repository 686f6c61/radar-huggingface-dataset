# flintglass/GPT-OSS-20B-PrismExtract

## Resumen

GPT-OSS-20B-PrismExtract es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI, desarrollado por Flintglass Labs como la décima capacidad de su stack Prism de agentes y RAG. Está especializado en una única tarea: extraer objetos JSON que cumplan estrictamente un JSON Schema a partir de documentos en lenguaje natural. Se distribuye con licencia Apache-2.0 y pesos en safetensors (41,9 GB de repositorio), además de cuantizaciones GGUF publicadas en un repositorio aparte.

El modelo mantiene la arquitectura original de gpt-oss-20b: un transformer con mezcla de expertos (MoE) de 20.914.757.184 parámetros totales (aproximadamente 21B) y unos 3,6B parámetros activos por token. El ajuste se realizó mediante GRPO on-policy con recompensas programáticas deterministas (RLVR), sin destilación de APIs propietarias: validación estricta de JSON Schema con `additionalProperties: false`, formato de fechas ISO-8601, alineación de arrays anidados, invariantes aritméticos entre campos y fidelidad estricta de `null` para evitar alucinaciones.

Su relevancia actual radica en que iguala o supera en su tarea a modelos mucho mayores: según la model card, alcanza un 96,14 % de Exact Match en PrismExtract-Hard (700 documentos fuera de distribución), por encima de GPT-OSS-120B (96,00 %) y DeepSeek-V3.2 (90,43 %), con un 100 % de validez de esquema. Para equipos que necesitan extracción estructurada fiable en producción con hardware moderado, es una alternativa compacta y de licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), basado en gpt-oss-20b |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | aproximadamente 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M (repositorio aparte); pesos originales en bfloat16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer MoE con unos 21B parámetros totales y 3,6B activos. El ajuste fino se realizó con GRPO on-policy (Group Relative Policy Optimization) en modalidad RLVR (Reinforcement Learning with Verifiable Rewards), usando exclusivamente recompensas programáticas deterministas sobre el corpus flintglass/PrismExtract-Hard-Corpus. Entre los criterios de recompensa figuran la validación estricta contra JSON Schema con `additionalProperties: false`, el formateo de fechas ISO-8601, la alineación de arrays anidados, las invariantes aritméticas entre campos y la fidelidad estricta de `null` para evitar campos inventados.

La model card destaca que no se empleó destilación de APIs propietarias. El resultado es un modelo que generaliza a esquemas nunca vistos: en el split OOD (665 documentos con esquemas fuera de distribución) mejora al modelo base en +0,90 puntos de Exact Match, y en el conjunto de validación con cinco esquemas empresariales la mejora es de +2,66 puntos. La evaluación se realizó con decodificación greedy (`temperature=0.0`).

## Capacidades

- Extracción de JSON estructurado a partir de documentos en lenguaje natural, condicionada por un JSON Schema proporcionado en el prompt.
- Cumplimiento estricto de esquema: validación con `additionalProperties: false`, tipos, enums y campos requeridos.
- Formateo de fechas ISO-8601 y alineación de arrays anidados.
- Verificación de invariantes aritméticas entre campos (por ejemplo, coherencia de totales).
- Fidelidad de `null`: devuelve `null` cuando el dato no está en el documento, en lugar de inventarlo.
- Generalización a esquemas OOD no vistos durante el entrenamiento.
- Generación de texto conversacional heredada del modelo base (pipeline text-generation).
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión ni audio específicas de este ajuste.

## Casos de uso

- Extracción de facturas y albaranes: el modelo recibe el texto del documento y un esquema con campos como proveedor, número de factura, orden de compra, importe y divisa, y devuelve JSON validado con `null` cuando un campo no aparece, como en el ejemplo de la model card.
- Procesamiento de pedidos de compra en ERP: con esquemas de líneas de pedido anidadas y comprobación de invariantes aritméticas, se integra en pipelines de ingesta para poblar sistemas empresariales sin post-procesado manual.
- Onboarding de datos de proveedores: extracción de datos de contacto y fiscales desde correos y formularios hacia un esquema fijo, aprovechando la generalización a esquemas nuevos para incorporar tipos de documento sin reentrenar.
- Enriquecimiento de tickets de soporte: conversión de texto libre de incidencias en JSON estructurado (categoría, prioridad, producto, fechas) para alimentar sistemas de ticketing y analítica.
- Extracción en contratos y documentos legales: obtención de partes, fechas de vigencia e importes con formato ISO-8601 y fidelidad estricta de `null` para no inventar cláusulas ausentes.
- Despliegue en local o en el borde: las cuantizaciones GGUF Q4_K_M y Q5_K_M permiten ejecutar la extracción con llama.cpp, Ollama o LM Studio en hardware moderado, útil cuando los documentos no pueden salir de la infraestructura propia.
- Evaluación y validación de pipelines RAG: uso como extractor determinista de campos citados en fragmentos recuperados, con validación de esquema al 100 % según los benchmarks publicados.

## Benchmarks y rendimiento

Resultados de la model card sobre PrismExtract-Hard-Corpus (1.000 documentos reservados), decodificación greedy y Exact Match normalizado campo a campo:

| Split (documentos) | Base gpt-oss-20b | GPT-OSS-20B-PrismExtract | Delta | Esquema válido | Invariantes | JSON bruto |
|---|---:|---:|---:|---:|---:|---:|
| hard_test global (700) | 95,57 % | 96,14 % | +0,57 pts | 100,0 % | 100,0 % | 100,0 % |
| hard_test OOD (665) | 95,64 % | 96,54 % | +0,90 pts | 100,0 % | 100,0 % | 100,0 % |
| validation, 5 esquemas (300) | 91,67 % | 94,33 % | +2,66 pts | 100,0 % | 100,0 % | 100,0 % |

Comparativa con modelos de referencia en PrismExtract-Hard (700 documentos OOD):

| Modelo | Activos / totales | Exact Match | OOD EM | Esquema válido |
|---|---|---:|---:|---:|
| GPT-OSS-20B-PrismExtract | 3,6B / 21B | 96,14 % | 96,54 % | 100,00 % |
| GPT-OSS-120B | 5,1B / 117B | 96,00 % | 96,24 % | 100,00 % |
| GPT-OSS-20B (base) | 3,6B / 21B | 95,57 % | 95,64 % | 100,00 % |
| DeepSeek-V4.1-Flash | MoE | 95,14 % | 95,79 % | 98,57 % |
| Qwen3.5-9B (base) | 9B / 9B | 92,29 % | 92,03 % | 100,00 % |
| DeepSeek-V3.2 | 37B / 685B | 90,43 % | 90,83 % | 100,00 % |
| Mistral-Small-2603 | 24B / 24B | 90,43 % | 90,68 % | 98,29 % |
| Llama-3.3-70B-Instruct | 70B / 70B | 87,71 % | 88,12 % | 96,43 % |

No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 42 GB de pesos, por lo que se necesitan GPUs de 48 GB o más (A100 80 GB, H100, L40S 48 GB) o reparto multi-GPU con `device_map="auto"`.
- Cuantizaciones GGUF Q4_K_M y Q5_K_M: permiten ejecución en GPUs de consumo; Q4_K_M de un modelo de 21B suele ocupar del orden de 12-13 GB, apto para RTX 4090 (24 GB) y, con menos margen, RTX 4080/3090.
- Despliegue: transformers (bfloat16), vLLM (mencionado en la model card), llama.cpp, Ollama y LM Studio mediante los GGUF; la model card indica que las cuantizaciones están verificadas con `llama-cli`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en PrismExtract-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismExtract | 3,6B activos / 21B totales | no disponible | 96,14 % EM; 100 % esquema válido | Apache-2.0 | safetensors y GGUF |
| GPT-OSS-120B | 5,1B activos / 117B totales | no disponible | 96,00 % EM; 100 % esquema válido | no disponible en la información | no disponible en la información |
| Qwen3.5-9B (base) | 9B densos | no disponible | 92,29 % EM; 100 % esquema válido | no disponible en la información | no disponible en la información |
| DeepSeek-V3.2 | 37B activos / 685B totales | no disponible | 90,43 % EM; 100 % esquema válido | no disponible en la información | no disponible en la información |

Frente a modelos densos de 9B a 70B, el ajuste logra mayor Exact Match en extracción estructurada con solo 3,6B parámetros activos, a costa de estar especializado en una única tarea y de soportar únicamente inglés.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado exclusivamente para extracción de JSON condicionada por esquema; su rendimiento en tareas generales de conversación o razonamiento no está documentado y puede degradarse respecto al modelo base.
- Idioma: solo se declara inglés; el rendimiento con documentos en castellano u otros idiomas no está evaluado.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el modelo base, puede arrastrar sesgos de sus datos de preentrenamiento.
- Alucinación: aunque el entrenamiento refuerza la fidelidad de `null`, no hay garantía formal de que no invente valores en documentos ambiguos o mal formateados; se recomienda validar siempre la salida contra el esquema en producción.
- Longitud de contexto: no disponible; los documentos largos pueden requerir troceado previo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base openai/gpt-oss-20b, de las que el autor indica compatibilidad Apache-2.0.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y los benchmarks proceden del propio autor; no hay validación independiente disponible.
- Fechas de creación y actualización del repositorio (diciembre de 2026) y algunos modelos comparados de la model card deben tomarse como datos aportados por el autor, sin verificación externa en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Leaderboard interactivo: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección del stack Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelos hermanos del suite: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent, https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL, https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode, https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard, https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify
