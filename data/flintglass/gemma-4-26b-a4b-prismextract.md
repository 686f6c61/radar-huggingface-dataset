# flintglass/Gemma-4-26B-A4B-PrismExtract

## Resumen

Flintglass Gemma-4-26B-A4B-PrismExtract es un ajuste fino (fine-tuning) de `google/gemma-4-26b-a4b-it`, un modelo de arquitectura Mixture-of-Experts (MoE) con 25.805.933.872 parametros totales y aproximadamente 4B parametros activos por token. Lo desarrolla el usuario flintglass y esta especializado en una tarea muy concreta: la extraccion de datos estructurados en JSON a partir de documentos, respetando esquemas (JSON Schema) arbitrarios y manteniendo invariantes matematicos entre campos cruzados.

El modelo resuelve el problema de la extraccion fiable de informacion en entornos empresariales, donde la salida debe validar contra un esquema estricto y las cifras derivadas (totales, subtotales, impuestos) deben cuadrar entre si. Segun la model card, el ajuste eleva el exact match de validacion del 86,00 % al 96,00 % sobre el modelo base, y alcanza un 99,86 % de validez de esquema e invariantes matematicos, con un 100,0 % de JSON crudo parseable.

Es relevante porque demuestra que un MoE de 26B con solo 4B activos puede superar en extraccion estructurada a modelos mucho mayores como `gpt-oss-120b` o `DeepSeek-V3.2` en subconjuntos de esquemas no vistos, manteniendo licencia Apache-2.0 y pesos abiertos. La model card declara solo el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer, base `google/gemma-4-26b-a4b-it` |
| Parametros totales | 25.805.933.872 (aprox. 26B) |
| Parametros activos | aprox. 4B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (16 GB) y Q5_K_M (18 GB); bfloat16 en transformers |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 51,6 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un MoE multimodal (image-text-to-text) con 26B parametros totales y unos 4B activos por token. El ajuste fino se realizo exclusivamente sobre el dataset `flintglass/PrismExtract-Hard-Corpus`, de licencia Apache-2.0. Segun la model card, los expertos enrutados del MoE, asi como las capacidades de vision y audio, permanecen congelados durante el entrenamiento; el ajuste se orienta a la tarea de extraccion estructurada y no altera el resto de la red.

El corpus de entrenamiento y evaluacion fue sintetizado por una pipeline generador-verificador de pesos abiertos (`openai/gpt-oss-120b` y `qwen/qwen3.6-35b-a3b`). La evaluacion usa esquemas objetivo no vistos en entrenamiento pero generados por la misma pipeline, lo que el autor declara explicitamente como nota de transparencia. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Extraccion de JSON estructurado conforme a un JSON Schema proporcionado en el prompt, con salida de JSON crudo sin fences de markdown.
- Validacion de invariantes matematicos entre campos cruzados (totales, subtotales, impuestos) con un 99,86 % de validez declarada.
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Procesamiento image-text-to-text heredado de la base (capacidades de vision congeladas, segun la model card).
- Soporte de plantilla de chat con conmutador `enable_thinking` (etiquetas think) para activar o desactivar razonamiento explicito.
- Capacidades multilingues limitadas al ingles segun los metadatos de idioma.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto del documento y un esquema con campos como `invoice_id` y `total_usd`, y devuelve el objeto JSON validado; su entrenamiento en invariantes matematicos permite cuadrar importes y bases imponibles.
- Procesamiento de documentos financieros en lote: con 4B parametros activos y cuantizacion Q4_K_M de 16 GB, se puede desplegar en pipelines de extraccion masiva con coste de inferencia contenido.
- Normalizacion de datos hacia esquemas de destino: util para integrar fuentes heterogeneas en un almacen de datos comun, ya que el modelo acepta esquemas arbitrarios en el prompt y generaliza a esquemas no vistos (97,89 % de exact match en el subconjunto unseen-schema).
- Enriquecimiento de registros empresariales: extraccion de entidades y campos desde contratos, pedidos o albaranes hacia JSON estructurado para su carga en ERP o CRM.
- Validacion y reconciliacion contable: el modelo puede verificar que los campos derivados de un documento cuadran entre si antes de aceptar la extraccion, reduciendo errores en procesos de conciliacion.
- Extraccion multimodal de documentos escaneados: al heredar la entrada image-text-to-text de la base, puede procesar imagenes de documentos junto con el esquema objetivo, aunque las capacidades de vision estan congeladas.

## Benchmarks y rendimiento

Resultados declarados en la model card, tomados de `leaderboard.json` del espacio PrismBench-Leaderboard:

| Modelo | Activos / Totales | Val EM (300) | Hard Test EM (700) | Unseen-Schema EM (665) |
|---|---:|---:|---:|---:|
| `Qwen/Qwen3.6-35B-A3B` (base) | 3B / 35B | — | 99,00 % | 99,25 % |
| `Qwen/Qwen3.8-27B` (base) | 27B / 27B | — | 97,71 % | 98,35 % |
| `google/gemma-4-31b-it` (base) | 31B / 31B | — | 96,86 % | 97,59 % |
| `openai/gpt-oss-120b` (base) | 5,1B / 120B | — | 96,00 % | 96,24 % |
| `deepseek-ai/DeepSeek-V3.2` (base) | 37B / 671B | — | 90,43 % | 90,83 % |
| `flintglass/Gemma-4-E4B-PrismExtract` | E4B | 97,67 % | 97,43 % | 97,29 % |
| `google/gemma-4-26b-a4b-it` (base) | 4B / 26B | 86,00 % | 97,14 % | 97,59 % |
| `flintglass/Gemma-4-26B-A4B-PrismExtract` | 4B / 26B | 96,00 % | 97,57 % | 97,89 % |
| Delta vs base propia | — | +10,00 pts | +0,43 pts | +0,30 pts |

Ademas, la model card declara un 99,86 % de validez de esquema e invariantes matematicos y un 100,0 % de JSON crudo parseable. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 51,6 GB de pesos, por lo que se recomienda GPU con 80 GB (A100 80 GB, H100 80 GB) o reparto multi-GPU con `device_map="auto"`.
- Cuantizacion GGUF Q4_K_M: 16 GB, apta para GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen para contexto.
- Cuantizacion GGUF Q5_K_M: 18 GB, tambien viable en GPUs de 24 GB.
- Despliegue: `transformers` con `AutoModelForImageTextToText`; llama.cpp u Ollama para los GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Unseen-Schema EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismExtract | 4B / 26B (MoE) | no disponible | 97,89 % | Apache-2.0 | pesos abiertos |
| Qwen3.6-35B-A3B | 3B / 35B (MoE) | no disponible | 99,25 % | no disponible | pesos abiertos |
| Gemma-4-31B-IT | 31B denso | no disponible | 97,59 % | no disponible | pesos abiertos |
| GPT-OSS-120B | 5,1B / 120B (MoE) | no disponible | 96,24 % | no disponible | pesos abiertos |
| DeepSeek-V3.2 | 37B / 671B (MoE) | no disponible | 90,83 % | no disponible | pesos abiertos |

## Limitaciones y advertencias

- El modelo esta especializado en extraccion estructurada; su rendimiento en tareas generales de texto o razonamiento no se ha evaluado en la informacion disponible.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion en campos no presentes en el documento: aunque la validez de esquema es alta, el exact match no es del 100 % y puede rellenar campos con valores inferidos.
- La evaluacion se realizo sobre documentos sintetizados por la misma pipeline generador-verificador, lo que puede inflar los resultados frente a documentos reales; el autor lo advierte en la nota de transparencia.
- Las capacidades de vision y audio y los expertos enrutados estan congelados; el ajuste no mejora esas areas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos de la base `google/gemma-4-26b-a4b-it` y del dataset de entrenamiento.
- No se dispone de informacion sobre longitud de contexto, latencia ni throughput, lo que limita la planificacion de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismExtract-GGUF
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard/raw/main/leaderboard.json
