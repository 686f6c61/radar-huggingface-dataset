# flintglass/GPT-OSS-20B-PrismExtract

## Resumen

GPT-OSS-20B-PrismExtract es un ajuste fino del modelo abierto `openai/gpt-oss-20b` desarrollado por flintglass, orientado específicamente a la extracción de datos estructurados en JSON validables contra un esquema. Resuelve un problema muy concreto en entornos empresariales: convertir documentos no estructurados (facturas, contratos, correos) en objetos JSON que cumplan estrictamente un JSON Schema, incluyendo restricciones como `additionalProperties: false`, formatos ISO-8601, alineación de arrays anidados e invariantes aritméticos entre campos.

El modelo conserva la arquitectura original de GPT-OSS: un transformer de tipo Mixture of Experts con 20.914 millones de parámetros totales y aproximadamente 3.600 millones activos por token. El ajuste se realizó mediante GRPO on-policy con recompensas programáticas deterministas (RLVR), sin destilación de APIs propietarias, sobre el corpus sintético `flintglass/PrismExtract-Hard-Corpus`. La licencia es Apache-2.0 íntegra, lo que lo hace apto para uso comercial sin restricciones adicionales.

Su relevancia actual radica en que iguala o supera a modelos mucho mayores en la tarea de extracción estructurada: según la model card, alcanza un 96,14 % de Exact Match global y un 96,54 % en esquemas OOD no vistos, por encima de GPT-OSS-120B (96,00 %) y DeepSeek-V3.2 (90,43 %) en el benchmark PrismBench-Hard. Con solo 3.600 millones de parámetros activos, el coste de inferencia es contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), base `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (≈20,9B) |
| Parametros activos | ≈3,6B por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF `Q4_K_M` y `Q5_K_M` publicados en repo separado; bfloat16 en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo `flintglass/GPT-OSS-20B-PrismExtract-GGUF` |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer MoE con unos 20,9B de parámetros totales y unos 3,6B activos por token. El ajuste fino no modifica la arquitectura base: se aplica entrenamiento por refuerzo sobre la política del modelo para especializarla en generación de JSON válido contra esquema. La técnica empleada es GRPO on-policy con recompensas programáticas (RLVR), es decir, sin un modelo recompensador aprendido ni destilación de APIs propietarias.

Las recompensas son 100 % deterministas y verificables: validación estricta contra JSON Schema con `additionalProperties: false`, formato de fechas ISO-8601, alineación de arrays anidados, invariantes aritméticos entre campos y fidelidad estricta de `null` para evitar alucinaciones de valores ausentes. El corpus de entrenamiento es el dataset sintético Apache-2.0 `flintglass/PrismExtract-Hard-Corpus`. La model card advierte que el split de test comparte el mismo pipeline generador sintético que el de entrenamiento (esquemas disjuntos, pero no OOD humano independiente), lo que conviene tener en cuenta al interpretar los benchmarks.

## Capacidades

- Extracción de JSON estructurado validable contra un JSON Schema arbitrario, con soporte de tipos anidados, arrays y enums.
- Cumplimiento estricto de `additionalProperties: false`, formatos ISO-8601 y alineación de arrays anidados.
- Fidelidad de `null`: emite `null` ante campos ausentes en lugar de inventar valores.
- Invariantes aritméticos entre campos (por ejemplo, coherencia entre subtotal, impuestos y total).
- Generación de texto conversacional heredada del modelo base, aunque el ajuste está orientado a extracción.
- Capacidad de generalización a esquemas OOD no vistos durante el entrenamiento.
- No se documenta soporte específico de tool calling, function calling ni modo de razonamiento explícito en la información proporcionada.
- Capacidades multilingües limitadas al inglés según la metadata del modelo.

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo recibe el texto del documento y un esquema con campos como `vendor_name`, `invoice_number`, `po_number`, `total_amount` y `currency`, y devuelve un JSON conforme al esquema con `null` cuando un campo no aparece. Es adecuado por su fidelidad de `null` y sus invariantes aritméticos.
- Procesamiento de contratos y pólizas: extracción de partes, fechas, importes y cláusulas en estructuras anidadas, aprovechando la validación estricta de esquema para alimentar sistemas de gestión documental.
- Enriquecimiento de tickets de soporte: conversión de correos y formularios libres en registros estructurados (categoría, prioridad, producto, importe) que se insertan directamente en una base de datos sin post-procesado.
- Pipelines ETL sobre documentos no estructurados: integración en flujos de ingesta donde cada salida se valida contra el esquema antes de persistirse, reduciendo errores de parseo en producción.
- Automatización de back office financiero: extracción de líneas de detalle y totales de extractos y recibos con comprobación aritmética integrada, apta para conciliación automática.
- Generación de datasets estructurados a partir de corpus textuales: uso por lotes con decodificación greedy (`temperature=0.0`) para producir registros consistentes y reproducibles.
- Extracción en despliegues locales o en el borde: gracias a sus 3,6B parámetros activos y a las cuantizaciones GGUF `Q4_K_M` y `Q5_K_M`, puede ejecutarse con llama.cpp, Ollama o LM Studio en hardware modesto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismExtract-Hard-Corpus` (1.000 documentos reservados), decodificación greedy, validación estricta de esquema y Exact Match normalizado por campo:

| Split (documentos) | Base `openai/gpt-oss-20b` | `GPT-OSS-20B-PrismExtract` | Delta | Esquema valido | Invariantes | JSON crudo |
|---|---:|---:|---:|---:|---:|---:|
| `hard_test` global (700) | 95,57 % | 96,14 % | +0,57 pts | 100,0 % | 100,0 % | 100,0 % |
| `hard_test` OOD no visto (665) | 95,64 % | 96,54 % | +0,90 pts | 100,0 % | 100,0 % | 100,0 % |
| `validation` 5 esquemas (300) | 91,67 % | 94,33 % | +2,66 pts | 100,0 % | 100,0 % | 100,0 % |

Comparativa frente a modelos abiertos en `PrismExtract-Hard` (700 documentos OOD):

| Modelo | Activos / Totales | Exact Match | OOD no visto | Esquema valido |
|---|---|---:|---:|---:|
| `GPT-OSS-20B-PrismExtract` | 3,6B / 21B | 96,14 % | 96,54 % | 100,00 % |
| `GPT-OSS-120B` | 5,1B / 117B | 96,00 % | 96,24 % | 100,00 % |
| `GPT-OSS-20B` (base) | 3,6B / 21B | 95,57 % | 95,64 % | 100,00 % |
| `DeepSeek-V4.1-Flash` | MoE | 95,14 % | 95,79 % | 98,57 % |
| `Qwen3.5-9B` (base) | 9B / 9B | 92,29 % | 92,03 % | 100,00 % |
| `DeepSeek-V3.2` | 37B / 685B | 90,43 % | 90,83 % | 100,00 % |
| `Mistral-Small-2603` | 24B / 24B | 90,43 % | 90,68 % | 98,29 % |
| `Llama-3.3-70B-Instruct` | 70B / 70B | 87,71 % | 88,12 % | 96,43 % |

La model card menciona además baselines en `leaderboard.json` (Qwen3.6-35B-A3B, Qwen3.8-27B, Gemma-4-31B-IT) con resultados superiores en ese conjunto concreto; se recomienda consultar el leaderboard en vivo para verificar.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 42 GB para los pesos completos (el repo ocupa 41,9 GB), más overhead de activaciones y caché KV.
- Cuantización GGUF `Q4_K_M`: aproximadamente 12–14 GB de VRAM, viable en GPUs consumer de gama alta.
- Cuantización GGUF `Q5_K_M`: aproximadamente 15–17 GB de VRAM.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, H200, o múltiples RTX 4090/A6000 en paralelo.
- GPUs consumer: cabe en RTX 4090 (24 GB) con `Q4_K_M` o `Q5_K_M`; en RTX 3090/4080 de 16–24 GB con `Q4_K_M` ajustando contexto.
- Despliegue: transformers (bfloat16), vLLM, llama.cpp, Ollama y LM Studio (estos tres vía GGUF). La model card indica verificación con `llama-cli`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser MoE con 3,6B activos, el coste por token es notablemente inferior al de un modelo denso de 21B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exact Match (PrismExtract-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GPT-OSS-20B-PrismExtract` | 3,6B activos / 21B totales | no disponible | 96,14 % | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `GPT-OSS-120B` | 5,1B activos / 117B totales | no disponible | 96,00 % | Apache-2.0 | Hugging Face |
| `DeepSeek-V3.2` | 37B activos / 685B totales | no disponible | 90,43 % | licencia propia de DeepSeek | Hugging Face |
| `Qwen3.5-9B` (base) | 9B densos | no disponible | 92,29 % | Apache-2.0 | Hugging Face |

Frente a GPT-OSS-120B, PrismExtract ofrece un rendimiento ligeramente superior en la tarea concreta con un coste de inferencia mucho menor (3,6B activos frente a 5,1B y un total de 21B frente a 117B). Frente a modelos densos de 9B como Qwen3.5, la ventaja es de más de tres puntos en Exact Match.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza calidad en otros idiomas.
- El ajuste está orientado a extracción JSON contra esquema; su rendimiento en tareas generales de conversación o razonamiento puede degradarse respecto al modelo base.
- Los benchmarks se obtuvieron sobre un corpus sintético generado por el mismo pipeline que el entrenamiento (esquemas disjuntos, no OOD humano independiente), lo que puede sobreestimar el rendimiento en documentos reales.
- Aunque la fidelidad de `null` está entrenada, persiste el riesgo de alucinación en campos ambiguos o documentos mal transcritos; conviene validar siempre la salida contra el esquema y, si es posible, con reglas de negocio adicionales.
- Los modelos comparados en la model card incluyen versiones no verificables de forma independiente (Qwen3.6, Qwen3.8, Gemma-4, DeepSeek-V4.1-Flash, Mistral-Small-2603); conviene contrastar con el leaderboard en vivo.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero se recomienda revisar las obligaciones de atribución del modelo base `openai/gpt-oss-20b`.
- La longitud de contexto no se especifica en la ficha del modelo; verificar en la documentación del modelo base antes de usarlo con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Leaderboard interactivo: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Colección Flintglass Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
