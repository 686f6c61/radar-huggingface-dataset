# flintglass/PrismXPath-4B

## Resumen

PrismXPath-4B es un ajuste fino por SFT con LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por flintglass y especializado en la generacion de expresiones XPath 1.0 para extraccion de datos estructurados en documentos HTML y XML. El modelo resuelve un problema muy concreto: dada una tarea de extraccion sobre un DOM, producir una expresion XPath valida que devuelva exactamente los nodos solicitados, una tarea en la que los modelos generalistas fallan con frecuencia.

Se distribuye en precision BF16 bajo licencia Apache-2.0 y cuenta con 4.205.751.296 parametros. Ha sido entrenado exclusivamente sobre un corpus sintetico propio, flintglass/PrismXPath-Hard-Corpus, con verificacion de ejecucion real mediante lxml en 14 dominios HTML/XML de entrenamiento. Su relevancia radica en que, con solo 4B de parametros, supera en su tarea especifica a modelos frontier de 27B a 120B en el benchmark PrismXPath-Hard, lo que lo hace atractivo para pipelines de scraping y extraccion de datos en produccion donde el coste por inferencia y la latencia importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en flintglass/PrismXPath-4B-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.205.751.296 parametros, y se ajusta mediante SFT con LoRA sobre el corpus flintglass/PrismXPath-Hard-Corpus. Ese corpus es 100% sintetico y fue generado con un pipeline dual-model con oraculo de ejecucion real de XPath 1.0 sobre lxml, usando google/gemma-4-26b-a4b-it y openai/gpt-oss-120b como modelos generadores. El entrenamiento cubre 14 dominios HTML/XML y verifica la ejecucion de las expresiones XPath en tres DOM (el documento visible y dos fixtures ocultos) con perturbaciones inyectadas: wrappers promocionales, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.

El checkpoint seleccionado es la epoca 3, elegida estrictamente sobre validation.jsonl (300 tareas, mejor val All-3-DOM Pass@1 de 60,00%). No se mencionan datos sobre numero total de tokens de entrenamiento, composicion detallada del dataset ni uso de RLHF o DPO. La innovacion tecnica principal es el propio esquema de evaluacion y entrenamiento con oraculo de ejecucion: en lugar de comparar cadenas, se ejecuta la XPath generada con lxml contra multiples DOM y se exige coincidencia exacta en los tres.

## Capacidades

- Generacion de expresiones XPath 1.0 para extraccion de datos sobre documentos HTML y XML.
- Extraccion verificada por ejecucion en lxml, con requisito de coincidencia exacta en el DOM visible y en dos DOM ocultos.
- Robustez frente a perturbaciones del DOM: wrappers promocionales inyectados, atributos reordenados, badges opcionales ausentes y elementos deshabilitados o archivados.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Salida compacta: promedio de 50,3 tokens por tarea, un 19,1% menos que el modelo base sin ajustar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles (en) segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Scraping de catalogos de comercio electronico: el modelo genera XPath 1.0 que localiza precios, titulos y disponibilidad en fichas de producto, resistiendo wrappers promocionales y atributos reordenados, gracias a su entrenamiento con perturbaciones de DOM.
- Extraccion de datos de portales inmobiliarios: dada una tarea de extraccion sobre listados HTML, produce la XPath que devuelve exactamente los nodos de interes en lxml, con una tasa de validez sintactica del 99,40% en el benchmark.
- Monitorizacion de cambios en paginas web: integrado en un pipeline que ejecuta la XPath generada contra el DOM actual y compara el resultado con la extraccion previa, el modelo permite reconstruir selectores cuando la estructura cambia.
- Enriquecimiento de pipelines ETL con fuentes HTML/XML: el modelo se usa como paso previo a la ejecucion de lxml para traducir especificaciones en lenguaje natural a expresiones XPath ejecutables, reduciendo el trabajo manual de mantenimiento de selectores.
- Procesamiento de feeds XML y documentos tecnicos: extraccion de campos concretos de respuestas XML de APIs o documentos tecnicos, aprovechando la verificacion por ejecucion en dos fixtures ocultos que exige el entrenamiento.
- Automatizacion de pruebas de selectores: el modelo puede generar XPath candidatas para tests de regresion de scraping, y su salida compacta (50,3 tokens de media) reduce el coste por llamada en pipelines de CI/CD.
- Extraccion de datos en entornos con recursos limitados: al ser un modelo de 4B en BF16 con versiones GGUF, puede desplegarse en una unica GPU consumer para tareas de extraccion de alto volumen donde un modelo frontier de 27B o 120B seria inviable por coste.

## Benchmarks y rendimiento

Evaluacion en PrismXPath-Hard (hard_test, n = 500 tareas / 1.500 ejecuciones de DOM HTML y XML, 4 dominios no vistos), con temperature=0.0, max_tokens=256 y ejecucion real de XPath 1.0 en lxml sobre el documento visible y dos fixtures ocultos. El checkpoint (epoca 3) se selecciono sobre validation.jsonl (300 tareas, mejor val All-3-DOM Pass@1 de 60,00%).

| Modelo | All-3-DOM Pass@1 | Sample Exact | Hidden-2 Exact | Valid XPath | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismXPath-4B (entrenado, Ep 3) | 65,80% | 81,60% | 67,60% | 99,40% | 50,3 |
| Qwen/Qwen3.5-4B (base sin ajustar) | 15,60% | 25,40% | 16,20% | 68,60% | 62,2 |
| Gemma-4-31B-IT | 52,80% | 69,00% | 55,20% | 94,40% | 68,1 |
| DeepSeek-V3.2 | 48,40% | 68,00% | 50,60% | 91,00% | 80,3 |
| Qwen3.8-27B | 44,60% | 59,80% | 46,00% | 81,80% | 66,7 |
| Qwen3.6-35B-A3B | 33,80% | 46,20% | 35,60% | 78,60% | 62,9 |
| GPT-OSS-120B | 21,20% | 28,00% | 21,60% | 36,40% | 216,0 |

Nota del autor: los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus. El modelo entrenado mejora al base en +50,20 puntos de All-3-DOM Pass@1 y reduce el promedio de tokens en un 19,1%.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en BF16 (pesos de 4.205.751.296 parametros a 2 bytes por parametro, mas overhead de activaciones y KV cache). En cuantizacion GGUF de 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; en consumer, RTX 4090 o RTX 3090 (24 GB) ejecutan la version BF16 con holgura.
- Cabe en GPU consumer: si, en tarjetas de 12-16 GB o superiores en BF16; en cuantizacion GGUF de 4 bits puede ejecutarse en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp u Ollama con los GGUF de flintglass/PrismXPath-4B-GGUF; vLLM o TGI para el repo safetensors en BF16; transformers como alternativa.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. La salida media de 50,3 tokens por tarea sugiere latencias bajas en GPUs consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3-DOM Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismXPath-4B | 4,21B | no disponible | 65,80% | apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,21B | no disponible | 15,60% | no disponible | Hugging Face |
| Gemma-4-31B-IT | no disponible | no disponible | 52,80% | no disponible | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 48,40% | no disponible | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 44,60% | no disponible | Hugging Face |
| GPT-OSS-120B | no disponible | no disponible | 21,20% | no disponible | Hugging Face |

La comparativa se limita a la tarea de generacion de XPath evaluada en PrismXPath-Hard; no se dispone de datos de contexto, parametros ni licencias de los baselines en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en XPath 1.0 sobre HTML y XML; su rendimiento en tareas generales de generacion, codigo o razonamiento no esta documentado y probablemente sea inferior al del Qwen/Qwen3.5-4B base.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: el benchmark reporta un 0,60% de XPath invalidas (99,40% de validez sintactica), por lo que conviene validar la expresion generada con lxml antes de usarla en produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta publicada.
- Restricciones de licencia: Apache-2.0, uso comercial permitido con atribucion y sin restricciones copyleft.
- Caveat importante para produccion: el corpus de entrenamiento es 100% sintetico y generado por un pipeline dual-model con oraculo de ejecucion; el rendimiento en dominios HTML/XML reales muy alejados de los 14 dominios de entrenamiento no esta verificado. Los splits usan dominios HTML/XML estrictamente disjuntos, pero comparten el mismo pipeline generador.
- Los baselines frontier se evaluaron zero-shot sin ajuste fino sobre este corpus, lo que favorece al modelo entrenado en la comparativa; no es una comparacion de capacidades generales.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismXPath-4B
- GGUF: https://huggingface.co/flintglass/PrismXPath-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Suite Flintglass Structured Query & Extraction:
  - PrismJQ: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
  - PrismRegex: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
  - PrismJSONSchema: https://huggingface.co/datasets/flintglass/PrismJSONSchema-Hard-Corpus
  - PrismXPath: https://huggingface.co/datasets/flintglass/PrismXPath-Hard-Corpus
