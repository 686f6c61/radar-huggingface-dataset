# flintglass/PrismXPath-9B

## Resumen

PrismXPath-9B es un ajuste fino por LoRA SFT del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario flintglass, especializado en la generacion de expresiones XPath 1.0 para tareas de extraccion de datos sobre documentos HTML y XML. El modelo se entrena exclusivamente sobre el corpus sintetico PrismXPath-Hard-Corpus, que contiene tareas de extraccion verificadas mediante ejecucion real con lxml en 14 dominios HTML/XML de entrenamiento.

El problema que resuelve es concreto: los modelos generalistas de gran tamano suelen producir XPath sintacticamente validos pero semanticamente incorrectos, especialmente cuando el DOM incluye envoltorios promocionales, atributos reordenados o elementos opcionales ausentes. PrismXPath-9B aborda este escenario con un modelo de 8.953.803.264 parametros (aproximadamente 9B) en BF16, con licencia Apache-2.0, y con una mejora reportada de +40,60 puntos en Pass@1 frente al modelo base sin ajustar en la evaluacion PrismXPath-Hard.

Es relevante ahora porque demuestra que un ajuste fino pequeno y bien dirigido sobre un modelo de 9B puede superar a modelos frontier de 27B a 120B en una tarea estructurada y verificable como la generacion de XPath, reduciendo ademas el numero medio de tokens generados (49,3 frente a 64,6 del base y 216,0 de GPT-OSS-120B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (hereda la de Qwen/Qwen3.5-9B; tag de arquitectura qwen3_5_text) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repositorio principal; versiones GGUF publicadas en flintglass/PrismXPath-9B-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,9 GB); GGUF en repositorio separado |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA SFT |
| Dataset de entrenamiento | flintglass/PrismXPath-Hard-Corpus (100% sintetico) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-15 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Qwen/Qwen3.5-9B y se obtiene mediante un ajuste fino LoRA SFT sobre ese modelo base. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o lineal) ni sobre el regimen de entrenamiento (learning rate, pasos, tokens totales vistos), por lo que esos datos se consideran no disponibles.

El entrenamiento se realizo exclusivamente sobre flintglass/PrismXPath-Hard-Corpus, un corpus 100% sintetico construido con un pipeline dual-modelo (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) que actua como oraculo de ejecucion de XPath 1.0 con lxml. El corpus cubre 14 dominios HTML/XML de entrenamiento y separa estrictamente los dominios entre splits (entrenamiento, validacion y test), de modo que el conjunto de test contiene dominios no vistos. La seleccion del checkpoint se hizo estrictamente sobre validation.jsonl (300 tareas), eligiendo la epoca 2 con mejor Pass@1 en las tres ejecuciones DOM simultaneas (62,00% en validacion). No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de expresiones XPath 1.0 validas y ejecutables sobre documentos HTML y XML mediante lxml.
- Extraccion de datos estructurados en escenarios con ruido de DOM: envoltorios promocionales inyectados, atributos reordenados, insignias opcionales ausentes y elementos deshabilitados o archivados.
- Generalizacion a dominios HTML/XML no vistos durante el entrenamiento (evaluada sobre dos fixtures DOM ocultas en el conjunto de test).
- Generacion de texto conversacional y modo text-generation segun los metadatos del pipeline.
- Capacidad de seguir instrucciones de extraccion en ingles (unico idioma declarado).
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think no mencionadas en la model card).

## Casos de uso

- Scraping estructurado de catalogo de producto: el modelo genera selectores XPath para extraer precio, titulo y disponibilidad de fichas HTML con envoltorios promocionales y atributos desordenados, escenario directamente cubierto por el corpus de entrenamiento y por las fixtures ocultas de evaluacion.
- Monitorizacion de precios y stock en comercio electronico: integrado en un pipeline que ejecuta el XPath generado con lxml sobre paginas descargadas periodicamente, aprovechando la alta tasa de XPath valido (99,60%) para reducir reintentos y errores de parseo.
- Extraccion de datos de facturas o albaranes en XML: el modelo produce XPath 1.0 sobre esquemas XML con elementos opcionales ausentes, un caso presente en el corpus de 14 dominios.
- Enriquecimiento de pipelines ETL y RAG: generacion automatica de selectores para extraer campos concretos de paginas HTML antes de indexarlas, con coste de inferencia bajo gracias a la salida corta (49,3 tokens de media).
- Migracion de scrapers ante cambios de DOM: dado un HTML nuevo y una descripcion del campo a extraer, el modelo propone un XPath actualizado que puede validarse automaticamente con lxml antes de desplegarlo.
- Agente de navegacion web con verificacion por ejecucion: el XPath propuesto se ejecuta en el DOM real y se acepta o rechaza segun el resultado, usando el modelo como generador de candidatos de bajo coste frente a modelos frontier de mayor latencia.
- Clasificacion y filtrado de registros archivados o deshabilitados: el modelo puede construir predicados XPath que excluyan elementos con atributos de estado, un patron incluido en las fixtures de evaluacion.

## Benchmarks y rendimiento

Evaluacion sobre PrismXPath-Hard (hard_test, n = 500 tareas, 1.500 ejecuciones DOM en HTML y XML, 4 dominios no vistos), con temperature=0.0, max_tokens=256 y ejecucion real de XPath 1.0 con lxml sobre el documento de muestra visible y dos fixtures DOM ocultas.

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | Valid XPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismXPath-9B (entrenado, ep. 2) | 65,60% | 81,60% | 67,80% | 99,60% | 49,3 |
| Qwen/Qwen3.5-9B (base sin ajustar) | 25,00% | 35,40% | 26,00% | 71,20% | 64,6 |
| Gemma-4-31B-IT | 52,80% | 69,00% | 55,20% | 94,40% | 68,1 |
| DeepSeek-V3.2 | 48,40% | 68,00% | 50,60% | 91,00% | 80,3 |
| Qwen3.8-27B | 44,60% | 59,80% | 46,00% | 81,80% | 66,7 |
| Qwen3.6-35B-A3B | 33,80% | 46,20% | 35,60% | 78,60% | 62,9 |
| GPT-OSS-120B | 21,20% | 28,00% | 21,60% | 36,40% | 216,0 |

Nota del autor: todos los splits usan dominios HTML/XML estrictamente disjuntos sintetizados por el mismo pipeline oraculo Apache-2.0 de lxml XPath 1.0 (google/gemma-4-26b-a4b-it + openai/gpt-oss-120b). Los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (8.953.803.264 parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para BF16 con contexto moderado.
- VRAM estimada con cuantizacion GGUF: no disponible el detalle de tipos publicados; como referencia general, una cuantizacion de 8 bits rondaria los 9-10 GB y una de 4 bits los 5-6 GB, aunque estos valores son estimaciones y no datos del autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16; GPUs consumer de 8-12 GB solo con cuantizacion GGUF agresiva.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16; en GPUs de 8-12 GB requiere cuantizacion GGUF.
- Opciones de despliegue: vLLM o TGI para servido en BF16; llama.cpp u Ollama usando el repositorio GGUF flintglass/PrismXPath-9B-GGUF para entornos consumer; el pipeline text-generation de transformers tambien es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia indirecta, la salida media es de 49,3 tokens por tarea, lo que reduce el coste de decodificacion frente a baselines de mayor longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-DOM Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismXPath-9B | ~8,95B | no disponible | 65,60% | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 25,00% | no disponible en la informacion | Hugging Face |
| Gemma-4-31B-IT | 31B (segun nombre) | no disponible | 52,80% | no disponible en la informacion | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 48,40% | no disponible en la informacion | Hugging Face / API |
| GPT-OSS-120B | 120B (segun nombre) | no disponible | 21,20% | no disponible en la informacion | Hugging Face |

La comparativa se limita a los datos de la evaluacion PrismXPath-Hard publicada por el autor; no se dispone de contexto, licencia ni disponibilidad detallada de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente sobre un corpus 100% sintetico generado por un pipeline dual-modelo; el rendimiento en HTML/XML real de produccion con estructuras no representadas en el corpus puede diferir del reportado.
- Solo declara soporte de ingles; no hay evidencia de rendimiento en instrucciones o documentos en castellano u otros idiomas.
- La evaluacion se realizo con temperature=0.0 y max_tokens=256; no se reportan resultados con muestreo estocastico ni con contextos largos.
- No se dispone de informacion sobre la longitud de contexto efectiva, por lo que documentos HTML/XML muy grandes pueden requerir truncado o troceado previo.
- La generacion de XPath debe validarse siempre mediante ejecucion real (lxml) antes de usarse en produccion, ya que el 0,40% de XPath invalidos reportado implica un riesgo residual de fallo.
- Riesgo de alucinacion en atributos o etiquetas inexistentes cuando el DOM de entrada no contiene el campo solicitado; conviene acompanar la salida con una comprobacion de existencia del nodo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion y avisos de licencia; no se declaran restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismXPath-9B
- Version GGUF: https://huggingface.co/flintglass/PrismXPath-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Corpus relacionado PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Corpus relacionado PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
- Corpus relacionado PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
