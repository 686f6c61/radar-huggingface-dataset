# flintglass/PrismParse-27B

## Resumen

PrismParse-27B es un modelo de lenguaje y vision (VLM) especializado en el parseo de documentos, tablas, recibos, facturas y OCR matematico, desarrollado por Flintglass Labs. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-27B, del cual hereda la arquitectura transformer multimodal y el tokenizador, y se distribuye bajo licencia Apache-2.0. El modelo forma parte de la suite Prism de seis capacidades del mismo autor (PrismParse, PrismAgent, PrismSQL, PrismCode, PrismGuard y PrismVerify).

El problema que aborda es la extraccion estructurada de informacion a partir de imagenes de documentos: convertir facturas, recibos, tablas y formulas matematicas en JSON estricto, HTML o LaTeX con alta fidelidad. Segun la model card, alcanza un 91,39% de media en cinco benchmarks de documentos estrictamente reservados (2.244 imagenes), lo que supone +34,72 puntos sobre el modelo base Qwen3.5-27B. Destaca especialmente en la validez del JSON generado (100% en facturas y recibos) y en la similitud LaTeX de formulas matematicas (96,74%).

Con 27.356.728.560 parametros (aproximadamente 27,4 mil millones) y un tamano de repositorio de 54,7 GB en safetensors, el modelo esta pensado para despliegues en servidor con GPUs de alta gama. La disponibilidad de cuantizaciones GGUF con proyector multimodal (mmproj) amplia su uso a llama.cpp, Ollama y LM Studio, aunque el peso del modelo sigue requiriendo hardware con VRAM considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivada de Qwen3.5; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 27.356.728.560 (aprox. 27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de vLLM usa `--max-model-len 16384`) |
| Tipos de cuantizacion | GGUF: `Q4_K_M`, `Q5_K_M`, `Q6_K`; proyector `mmproj-F16`; pesos originales en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el repositorio `PrismParse-27B-GGUF` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del VLM Qwen/Qwen3.5-27B, por lo que mantiene la arquitectura transformer multimodal del base: un codificador visual acoplado a un decodificador de lenguaje de 27,4 mil millones de parametros, con procesamiento de imagenes y texto a traves de `AutoProcessor` y generacion condicional mediante `Qwen3_5ForConditionalGeneration`. No se especifica en la informacion disponible si el modelo base emplea mezcla de expertos, atencion lineal u otras innovaciones concretas.

El entrenamiento se realizo sobre datos con procedencia comercial segura segun el autor: CORD (recibos), facturas, PubTabNet (tablas), CROHME/Im2LaTeX (matematicas manuscritas e impresas) y DocVQA. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realizo sobre 2.244 imagenes estrictamente reservadas (zero-leakage) en cinco benchmarks, lo que sugiere una separacion cuidadosa entre entrenamiento y evaluacion, aunque no se detalla la metodologia de particion.

## Capacidades

- Extraccion de campos estructurados en JSON estricto a partir de facturas y recibos, con validacion de JSON del 100% en los benchmarks reportados.
- Parseo de tablas a HTML con alta similitud estructural (1-NED de 94,30% en PubTabNet).
- Reconocimiento de formulas matematicas impresas y manuscritas, con salida en LaTeX (similitud del 96,74% global y 98,74% en matematicas manuscritas).
- Respuesta a preguntas sobre documentos (DocVQA) con ANLS del 95,70% y coincidencia exacta del 90,20%.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Conversacion multi-turno segun el tag `conversational` del repositorio.
- Compatibilidad con endpoints (`endpoints_compatible`) y despliegue en vLLM.
- Soporte de cuantizacion GGUF verificada con `llama-mtmd-cli` para llama.cpp, Ollama y LM Studio.
- No se documentan capacidades de tool calling, function calling, agentes, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Automatizacion de cuentas por pagar: extraer campos de facturas en JSON estricto (numero, fecha, proveedor, lineas, impuestos, total) para introducirlos en un ERP. El 100% de JSON valido y el 90,36% de F1 en campos lo hacen adecuado para pipelines con validacion posterior.
- Digitalizacion de recibos de gastos: procesar tickets de compra y generar JSON estructurado con el 88,03% de F1 en CORD, util para aplicaciones de gestion de gastos y reembolsos.
- Conversion de tablas de PDF e imagenes a HTML: reconstruir tablas complejas de informes financieros o cientificos con 1-NED del 94,30%, para su incorporacion a bases de datos o hojas de calculo.
- Digitalizacion de documentacion matematica: transcribir formulas de articulos, libros o apuntes manuscritos a LaTeX, con 92,65% de coincidencia exacta en matematicas manuscritas.
- Sistemas de preguntas y respuestas sobre documentos: responder consultas sobre contratos, polizas o informes escaneados con DocVQA, integrable en asistentes de busqueda documental.
- Extraccion de datos para RAG documental: convertir documentos escaneados en texto y estructuras JSON que alimenten un indice vectorial, aprovechando la salida estructurada del modelo.
- Procesamiento por lotes en servidor: desplegar con vLLM para ingestar grandes volumenes de documentos con bfloat16 y contexto de hasta 16.384 tokens en el ejemplo de la model card.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 2.244 imagenes reservadas:

| Benchmark (imagenes) | Base Qwen3.5-27B | PrismParse-8B | PrismParse-27B | Delta vs base 27B |
|---|---:|---:|---:|---:|
| Media 5 benchmarks (2.244) | 56,67% | 90,56% | 91,39% | +34,72 pts |
| CORD recibos JSON F1 (100) | 7,54% (93,0% JSON) | 90,19% | 88,03% (100,0% JSON) | +80,49 pts |
| Facturas JSON F1 (76) | 5,55% (84,2% JSON) | 90,70% | 90,36% (100,0% JSON) | +84,81 pts |
| PubTabNet celda F1 (500) | 81,07% (75,3% 1-NED) | 85,37% (93,1% 1-NED) | 86,14% (94,30% 1-NED) | +5,07 pts (+19,04 1-NED) |
| LaTeX Math similitud (568) | 93,70% (53,2% exact) | 94,95% (56,5% exact) | 96,74% (71,13% exact) | +3,04 pts (+17,96 exact) |
| Matematicas manuscritas (68) | 95,61% (79,4% exact) | no disponible | 98,74% (92,65% exact) | +3,13 pts (+13,24 exact) |
| Matematicas impresas (500) | 93,44% (49,6% exact) | no disponible | 96,47% (68,20% exact) | +3,03 pts (+18,60 exact) |
| DocVQA ANLS (1.000) | 95,51% (88,7% exact) | 91,60% | 95,70% (90,20% exact) | +0,19 pts (+1,50 exact) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 80 GB o mas.
- GPUs recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con `device_map="auto"`.
- Cuantizaciones GGUF `Q4_K_M`, `Q5_K_M` y `Q6_K` reducen el peso a rangos aproximados de 15-22 GB, lo que permite su uso en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con contexto limitado; no se especifican cifras exactas de VRAM por cuantizacion en la informacion disponible.
- Opciones de despliegue: transformers, vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 16384`), llama.cpp (`llama-mtmd-cli`), Ollama y LM Studio mediante los GGUF con `mmproj-F16`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 5 benchmarks | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismParse-27B | 27,4 B | no disponible | 91,39% | Apache-2.0 | HF (safetensors + GGUF) |
| PrismParse-8B | no disponible | no disponible | 90,56% | no disponible en la ficha | HF (safetensors + GGUF) |
| Qwen3.5-27B (base) | 27,4 B | no disponible | 56,67% | no disponible en la ficha | HF |
| PrismParse-9B / 4B / 2B | no disponible | no disponible | no disponible | no disponible en la ficha | HF (safetensors + GGUF) |

La comparativa se limita a los modelos de la propia familia Prism y al base Qwen3.5-27B, unicos con datos en la informacion disponible. No se dispone de resultados de otros VLMs de OCR documental (por ejemplo, de otras familias) para una comparacion cruzada.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en documentos en castellano u otros idiomas no esta documentado.
- Los benchmarks se centran en dominios concretos (recibos, facturas, tablas, matematicas, DocVQA); el rendimiento en otros tipos de documentos (contratos, formularios medicos, manuscritos no matematicos) no esta evaluado.
- Riesgo de alucinacion en la extraccion de campos: aunque el JSON sea valido en el 100% de los casos, la exactitud de los valores extraidos es del 88-90% en F1, por lo que se recomienda validacion y reconciliacion posterior en produccion.
- La longitud de contexto no se especifica en la model card; el ejemplo de vLLM usa 16.384 tokens, lo que limita el procesamiento de documentos muy extensos o de multiples paginas en una sola pasada.
- El modelo es un fine-tuning de Qwen3.5-27B y hereda los sesgos y limitaciones del base, no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor afirma procedencia de datos comercialmente segura sin aportar la documentacion detallada de las licencias de cada dataset; conviene verificar la procedencia antes de un uso comercial critico.
- El repositorio tiene 15 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion independiente por parte de la comunidad.
- El modelo base Qwen3.5-27B y la fecha de creacion del repositorio (2026-12-05) corresponden a la informacion proporcionada; no se dispone de verificacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismParse-27B-GGUF
- Coleccion de la suite Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- PrismParse-8B: https://huggingface.co/flintglass/PrismParse-8B
- PrismParse-8B GGUF: https://huggingface.co/flintglass/PrismParse-8B-GGUF
- PrismParse-9B: https://huggingface.co/flintglass/PrismParse-9B
- PrismParse-9B GGUF: https://huggingface.co/flintglass/PrismParse-9B-GGUF
- PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
- PrismParse-4B GGUF: https://huggingface.co/flintglass/PrismParse-4B-GGUF
- PrismParse-2B: https://huggingface.co/flintglass/PrismParse-2B
- PrismParse-2B GGUF: https://huggingface.co/flintglass/PrismParse-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
