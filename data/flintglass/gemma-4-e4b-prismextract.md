# flintglass/Gemma-4-E4B-PrismExtract

## Resumen

Gemma-4-E4B-PrismExtract es un ajuste fino de `google/gemma-4-e4b-it` desarrollado por flintglass, orientado especificamente a la extraccion de datos estructurados en formato JSON Schema a partir de documentos. El modelo hereda la arquitectura multimodal image-text-to-text de la familia Gemma 4 (variante E4B, con aproximadamente 7.940 millones de parametros segun los pesos safetensors) y ha sido entrenado exclusivamente sobre el corpus `flintglass/PrismExtract-Hard-Corpus`, un dataset sintetico generado y verificado por pipelines de modelos abiertos.

El problema que aborda es concreto: convertir documentos no estructurados (facturas, formularios, contratos) en objetos JSON que cumplan un esquema dado, manteniendo invariantes matematicas entre campos e integridad del esquema. Frente a su modelo base, el ajuste mejora el exact match en validacion del 89,67 % al 97,67 % y reduce el consumo de tokens en un 12,5-18 % segun el conjunto, lo que resulta relevante para despliegues en produccion donde el coste por documento y la fiabilidad del esquema son criticos.

Su interes actual reside en que demuestra que un modelo de tamano "edge" (familia E4B) puede igualar o superar en extraccion estructurada a modelos mucho mayores como DeepSeek-V3.2 (671B totales) en el subconjunto de esquemas no vistos, manteniendo licencia Apache-2.0 y pesos disponibles en safetensors y GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Gemma 4, variante E4B); encoders de vision y audio congelados durante el ajuste |
| Parametros totales | 7.941.100.832 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,0 GB), Q5_K_M (5,4 GB), Q8_0 (7,5 GB); pesos originales en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it`, un transformer multimodal de la familia Gemma 4 en su variante E4B, que procesa entradas de imagen y texto y genera texto. Durante el ajuste fino se mantuvieron congelados los encoders de vision y audio, de modo que la especializacion se concentra en la cabeza generativa y en el comportamiento de extraccion estructurada. El modelo se carga mediante `AutoModelForImageTextToText` y `AutoTokenizer` de transformers.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismExtract-Hard-Corpus`, un corpus sintetico de documentos con esquemas objetivo, generado y verificado por un pipeline que combina `openai/gpt-oss-120b` y `qwen/qwen3.6-35b-a3b`. El objetivo declarado es doble: producir JSON crudo valido contra el esquema (100 % de validez reportada) y preservar invariantes matematicas entre campos (100 % reportado). El modelo soporta un modo de generacion con `enable_thinking=False` en la plantilla de chat, lo que permite desactivar las etiquetas think para obtener salida JSON directa. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Extraccion de JSON estructurado a partir de documentos de texto, con salida de JSON crudo sin fences de markdown ni comentarios.
- Cumplimiento estricto de JSON Schema, incluyendo campos requeridos, tipos union (por ejemplo `["string", "null"]`) y `additionalProperties: false`.
- Preservacion de invariantes matematicas entre campos (por ejemplo, coherencia entre totales, subtotales e impuestos).
- Generacion de texto conversacional y modo chat mediante plantilla de chat de transformers.
- Procesamiento multimodal de entrada image-text-to-text (capacidad heredada del modelo base; los encoders de vision y audio permanecen congelados).
- Control del modo de razonamiento mediante `enable_thinking` (etiquetas think desactivables para salida directa).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Extraccion de facturas a JSON: el modelo recibe el texto de una factura y un esquema con campos como `invoice_id`, `due_date` y `total_usd`, y devuelve el objeto JSON validado, incluyendo valores nulos cuando el dato no aparece, como se muestra en el ejemplo de la model card.
- Procesamiento de formularios empresariales a escala: al reducir el consumo de tokens en un 12,5 % frente al base y mantener el 100 % de validez de esquema, disminuye el coste por documento en pipelines de digitalizacion masiva.
- Validacion de invariantes contables: la garantia del 100 % en invariantes matematicas cruzadas lo hace adecuado para extraer totales, subtotales e impuestos de documentos financieros donde la coherencia numerica es obligatoria.
- Despliegue en edge o en hardware limitado: las cuantizaciones GGUF de 5,0 GB (Q4_K_M) permiten ejecutar el modelo en equipos con recursos moderados, util para procesamiento local de documentos sensibles sin enviar datos a la nube.
- Normalizacion de documentos con esquemas no vistos: el 97,29 % de exact match en el subconjunto de esquemas no vistos indica que puede emplearse con nuevos esquemas sin reentrenamiento, util en integraciones donde cada cliente define su propio formato de salida.
- Extraccion sobre documentos escaneados con componente visual: al heredar la entrada image-text-to-text del modelo base, puede recibir imagenes de documentos ademas de texto, aunque la especializacion del ajuste se centra en la salida estructurada.
- Generacion de datos sinteticos etiquetados: la salida JSON cruda y determinista (con `do_sample=False`) facilita la creacion de conjuntos de datos estructurados a partir de corpus documentales.

## Benchmarks y rendimiento

Resultados reportados en la model card, con ground truth de `PrismBench-Leaderboard/leaderboard.json`:

| Modelo | Parametros | Val EM (300) | Hard Test EM (700) | Unseen-Schema EM (665) | Schema / Math validos | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6-35B-A3B (base) | 3B / 35B | — | 99,00 % | 99,25 % | 100 % / 100 % | — |
| Qwen3.8-27B (base) | 27B | — | 97,71 % | 98,35 % | 100 % / 100 % | — |
| gemma-4-31b-it (base) | 31B | — | 96,86 % | 97,59 % | 100 % / 100 % | — |
| gpt-oss-120b (base) | 5,1B / 120B | — | 96,00 % | 96,24 % | 100 % / 100 % | — |
| DeepSeek-V3.2 (base) | 37B / 671B | — | 90,43 % | 90,83 % | 100 % / 100 % | — |
| gemma-4-e4b-it (base) | E4B | 89,67 % | 95,43 % | 95,49 % | 100 % / 100 % | 267,8 |
| Gemma-4-E4B-PrismExtract | E4B | 97,67 % | 97,43 % | 97,29 % | 100 % / 100 % | 234,4 |
| Delta vs base propio | — | +8,00 pts | +2,00 pts | +1,80 pts | — | -12,5 % |

Nota de transparencia de la model card: los documentos de test de `PrismExtract-Hard` usan esquemas objetivo no vistos, disjuntos de los de entrenamiento, pero fueron sintetizados por el mismo pipeline generador/verificador (`openai/gpt-oss-120b` y `qwen/qwen3.6-35b-a3b`). En el subconjunto de esquemas no vistos, el modelo supera a DeepSeek-V3.2 (90,83 %) y a gpt-oss-120b (96,24 %), y queda por debajo de gemma-4-31b-it (97,59 %), Qwen3.8-27B (98,35 %) y Qwen3.6-35B-A3B (99,25 %).

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16 GB solo para pesos (7,94B parametros), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion: Q4_K_M ~5,0 GB, Q5_K_M ~5,4 GB, Q8_0 ~7,5 GB.
- GPU recomendadas para bfloat16: A100 40 GB, H100, L40S o RTX 4090 24 GB con margen limitado.
- Cabe en GPU de consumo: si, con cuantizaciones GGUF en GPUs de 8 GB o mas (Q4_K_M en RTX 3060/4060 de 8 GB con contexto moderado); Q8_0 requiere 10-12 GB.
- Opciones de despliegue: transformers (referencia oficial), llama.cpp y Ollama mediante los GGUF publicados en `flintglass/Gemma-4-E4B-PrismExtract-GGUF`; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles; la model card solo reporta reduccion de tokens generados (234,4 frente a 267,8), lo que implica menor tiempo de decodificacion a igualdad de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Unseen-Schema EM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismExtract | 7,94B | no disponible | 97,29 % | Apache-2.0 | HF (safetensors + GGUF) |
| gemma-4-e4b-it (base) | E4B | no disponible | 95,49 % | Apache-2.0 | HF |
| gemma-4-31b-it | 31B | no disponible | 97,59 % | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 98,35 % | no disponible | HF |
| DeepSeek-V3.2 | 37B / 671B | no disponible | 90,83 % | no disponible | HF |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre contexto, licencias de los modelos alternativos ni de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea degradado.
- Especializado en extraccion JSON Schema: su uso como modelo generativo general puede estar por debajo del modelo base.
- Riesgo de alucinacion en campos ausentes del documento: aunque el ejemplo muestra el uso de `null`, no hay garantia formal de que no invente valores en documentos ambiguos.
- Los benchmarks proceden de un corpus sintetico generado por el mismo pipeline de modelos que aparece en la tabla comparativa, lo que introduce un sesgo de dominio; los resultados en documentos reales pueden diferir.
- El exact match en esquemas no vistos (97,29 %) queda por debajo de varios modelos mayores, por lo que en tareas de maxima precision podria ser preferible un modelo mas grande.
- Licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base `google/gemma-4-e4b-it` y de los datos de entrenamiento.
- Los encoders de vision y audio estan congelados: la calidad multimodal no mejora respecto al base y no esta evaluada para extraccion desde imagenes.
- No se documentan soporte de tool calling ni comportamiento agente; no debe asumirse en produccion sin validacion.
- El modelo tiene 288 descargas y 0 likes en el momento de la consulta, lo que indica validacion externa limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismExtract-GGUF
- Leaderboard PrismBench: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard
- Ground truth del leaderboard: https://huggingface.co/spaces/flintglass/PrismBench-Leaderboard/raw/main/leaderboard.json
