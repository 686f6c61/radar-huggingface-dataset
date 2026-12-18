# esehe/Primula-v1.0-small

## Resumen

Primula-v1.0-small es un modelo desarrollado por el usuario esehe, publicado en Hugging Face bajo licencia Apache-2.0 y orientado exclusivamente al idioma japones. A diferencia de un modelo generativo convencional, la model card describe un artefacto compuesto por un manifiesto propio de un motor externo, unos pesos de reranker en formato safetensors ya cuantizados y un fichero de vocabulario en hexadecimal, lo que indica que el modelo esta pensado para integrarse en un motor de recuperacion o busqueda propia mas que para generar texto libre.

El entrenamiento se apoya en una mezcla amplia de corpus japoneses (FineWeb-2, JetCopper-10B, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia, J-ResearchCorpus, entre otros) y en destilacion a partir de tres modelos docentes: sarashina2.2-3b, llm-jp-3-3.7b y Qwen3-4B-Base. La informacion publicada no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto.

Su relevancia es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, el tamano declarado es de 0.0 GB y la documentacion disponible es muy escasa, por lo que debe considerarse un artefacto experimental o de nicho dentro del ecosistema japones de recuperacion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card indica que es un reranker con implementacion propia del motor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ya cuantizados en el fichero safetensors (esquema concreto no disponible) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (reranker), manifest.json, vocab.hex.tsv |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura del modelo: no se indica si se trata de un transformer encoder, un cross-encoder de reranking ni el numero de capas o dimensiones. Lo unico que se deduce de los ficheros publicados es que el modelo funciona como reranker dentro de un motor propio, que consume un manifiesto (`Primula-v1.0-small.manifest.json`), unos pesos cuantizados (`Primula-v1.0-small.reranker.safetensors`) y un vocabulario en formato hexadecimal TSV (`Primula-v1.0-small.vocab.hex.tsv`).

El entrenamiento combina datos de multiples corpus japoneses con licencias permisivas y de atribucion: FineWeb-2 japones y fineweb-2-edu-japanese (ODC-BY 1.0), JetCopper-10B (Apache-2.0), CC-100 japones, HPLT 3.0 (CC0 1.0), mqa-ja (CC0 1.0), LLM-jp Corpus v4, Wikipedia japonesa (CC BY-SA 4.0), J-ResearchCorpus, libros blancos del gobierno japones, livedoor News Corpus, open2ch (Apache-2.0), ParallelFiction-Ja_En-100k (Apache-2.0), Amazon Reviews Multi japones, JESC y Aozora Bunko. Ademas, se emplea destilacion con tres modelos docentes: sarashina2.2-3b (MIT), llm-jp-3-3.7b (Apache-2.0) y Qwen3-4B-Base (Apache-2.0). Para la asignacion de lecturas (furigana) se referencian SudachiDict (Apache-2.0), UniDic y los diccionarios de Mozc (BSD-3-Clause). No se detallan el volumen total de tokens, la composicion porcentual del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Reranking de documentos o pasajes en japones dentro de un pipeline de recuperacion, segun se deduce del nombre del fichero de pesos (`reranker.safetensors`).
- Integracion con un motor propio mediante manifiesto y vocabulario hexadecimal, lo que sugiere un diseno cerrado acoplado a una implementacion concreta.
- Procesamiento de texto en japones exclusivamente; no se declaran otros idiomas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni uso como agente.
- No se menciona modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Reranking en motores de busqueda japoneses: el modelo puede reordenar los resultados candidatos de una primera fase de recuperacion (por ejemplo, BM25 o embeddings) para mejorar la precision en consultas en japones, que es el unico idioma declarado.
- Busqueda documental interna en organizaciones japonesas: al estar entrenado con corpus como libros blancos gubernamentales, Wikipedia y J-ResearchCorpus, encaja en escenarios de recuperacion sobre documentacion tecnica y administrativa en japones.
- Sistemas de preguntas y respuestas sobre corpus japoneses: el reranker puede puntuar pasajes recuperados antes de pasarlos a un modelo generador, reduciendo ruido en la respuesta final.
- Filtrado de articulos de noticias: el corpus de entrenamiento incluye livedoor News Corpus y open2ch, por lo que puede emplearse para priorizar noticias relevantes en agregadores japoneses.
- Analisis de resenas de productos: con Amazon Reviews Multi japones en el entrenamiento, el modelo puede ordenar resenas por relevancia respecto a una consulta concreta del usuario.
- Recuperacion en dominios literarios y academicos: la inclusion de Aozora Bunko, ParallelFiction-Ja_En-100k y J-ResearchCorpus permite su uso en busquedas sobre literatura japonesa y articulos de investigacion.
- Prototipado de investigacion en recuperacion de informacion en japones: al ser Apache-2.0 y tener un tamano de repositorio minimo, es adecuado para experimentos academicos que requieran un reranker ligero, siempre que se disponga del motor compatible con su manifiesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.0 GB y no se indican parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo es un reranker y, por su descripcion, el requisito depende del motor propietario que consuma el manifiesto.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El despliegue parece ligado a un motor propio que lee `Primula-v1.0-small.manifest.json`, `Primula-v1.0-small.reranker.safetensors` y `Primula-v1.0-small.vocab.hex.tsv`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Primula-v1.0-small, por lo que la comparativa se limita a aspectos declarados. Como alternativas de la misma categoria (modelos japoneses de menor tamano y licencia permisiva) pueden considerarse los propios modelos docentes citados en la model card:

| Modelo | Parametros | Contexto | Licencia | Uso declarado |
|---|---|---|---|---|
| Primula-v1.0-small | no disponible | no disponible | Apache-2.0 | Reranker en japones |
| sarashina2.2-3b | 3B (segun nombre) | no disponible | MIT | Modelo generativo japones |
| llm-jp-3-3.7b | 3.7B (segun nombre) | no disponible | Apache-2.0 | Modelo generativo japones |
| Qwen3-4B-Base | 4B (segun nombre) | no disponible | Apache-2.0 | Modelo generativo multilingue |

La comparativa de rendimiento no esta disponible porque no se han publicado metricas para Primula-v1.0-small.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero el entrenamiento con open2ch, resenas de Amazon y noticias introduce sesgos propios de foros y medios japoneses.
- Riesgo de alucinacion: no aplica directamente si el modelo se usa como reranker, pero no se documenta su comportamiento fuera de esa tarea.
- Limitacion de idioma: solo japones; no se declara soporte para otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen corpus con licencias de atribucion (ODC-BY 1.0, CC BY-SA 4.0) y J-ResearchCorpus con licencias variables por articulo, lo que puede requerir revision legal en despliegues comerciales.
- Dependencia de un motor propio: el modelo no se distribuye en formatos estandar como GGUF o safetensors de transformer convencional, sino con manifiesto y vocabulario hexadecimal, lo que dificulta su uso fuera del motor para el que fue disenado.
- Documentacion insuficiente: no se publican parametros, contexto, benchmarks ni instrucciones de uso, lo que impide evaluar su calidad frente a alternativas.
- Estado del repositorio: 0 descargas, 0 likes y actualizacion en 2026, lo que sugiere un artefacto sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/esehe/Primula-v1.0-small
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- JetCopper-10B: https://huggingface.co/datasets/sudy-super/JetCopper-10B
- CC-100 japones: https://huggingface.co/datasets/range3/cc100-ja
- HPLT 3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- LLM-jp Corpus v4: https://huggingface.co/datasets/llm-jp/llm-jp-corpus-v4
- J-ResearchCorpus: https://huggingface.co/datasets/kunishou/J-ResearchCorpus
- open2ch: https://huggingface.co/datasets/p1atdev/open2ch
- ParallelFiction-Ja_En-100k: https://huggingface.co/datasets/NilanE/ParallelFiction-Ja_En-100k
- JESC: https://huggingface.co/datasets/nntsuzu/JESC
- Aozora Bunko: https://www.aozora.gr.jp/
- sarashina2.2-3b: https://huggingface.co/sbintuitions/sarashina2.2-3b
- llm-jp-3-3.7b: https://huggingface.co/llm-jp/llm-jp-3-3.7b
- Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
