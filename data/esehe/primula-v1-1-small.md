# esehe/Primula-v1.1-small

## Resumen

Primula-v1.1-small es un modelo publicado por el usuario esehe en Hugging Face bajo licencia Apache-2.0 y orientado exclusivamente al idioma japones. A diferencia de un modelo generativo convencional, el repositorio distribuye un componente de tipo reranker (reordenador) junto con un manifiesto de motor y un vocabulario en formato hexadecimal, lo que indica que el artefacto esta pensado para ejecutarse dentro de un motor propio del autor y no como un checkpoint estandar de transformers.

La model card documenta de forma detallada las fuentes de datos de entrenamiento (corpus japoneses como FineWeb-2, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia en japones, J-ResearchCorpus, Aozora Bunko, entre otros) y tres modelos profesores empleados para destilacion: sarashina2.2-3b, llm-jp-3-3.7b y Qwen3-4B-Base. Esto sugiere un proceso de destilacion sobre datos japoneses de gran volumen.

El modelo es relevante por su enfoque especializado en japones y por su caracter de reranker destilado, aunque la informacion publica es muy limitada: no se declaran parametros, longitud de contexto ni resultados de benchmarks, y el repositorio aparece con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reranker (reordenador); arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ya cuantizados en el fichero `.reranker.safetensors`; esquema de cuantizacion no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos del reranker), manifest.json (manifiesto del motor), vocab.hex.tsv (vocabulario) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (no se especifica si es un transformer encoder, un cross-encoder o una variante derivada de los modelos profesores). El repositorio contiene tres ficheros: un manifiesto JSON que lee el motor, los pesos del reranker en safetensors ya cuantizados y un vocabulario en TSV con codificacion hexadecimal, lo que apunta a una implementacion de inferencia propia del autor en lugar de una integracion estandar con librerias como transformers o llama.cpp.

El entrenamiento se apoya en un conjunto amplio de corpus en japones: FineWeb-2 (subconjunto japones, ODC-BY 1.0), fineweb-2-edu-japanese (ODC-BY 1.0), JetCopper-10B (Apache-2.0), CC-100 japones, HPLT 3.0 japones (CC0 1.0), mqa-ja (CC0 1.0), parte de LLM-jp Corpus v4, Wikipedia en japones (CC BY-SA 4.0), J-ResearchCorpus, libros blancos del gobierno japones, livedoor news corpus, open2ch (Apache-2.0), ParallelFiction-Ja_En-100k (Apache-2.0), Amazon Reviews Multi japones, JESC y Aozora Bunko. Para la destilacion se citan como profesores sarashina2.2-3b (MIT), llm-jp-3-3.7b (Apache-2.0) y Qwen3-4B-Base (Apache-2.0). El procesamiento de lecturas (furigana) referencia SudachiDict (Apache-2.0), UniDic y diccionarios de Mozc (BSD-3-Clause). No se detalla el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Reordenacion de candidatos (reranking): el artefacto principal es un reranker, por lo que su funcion esperada es puntuar y reordenar un conjunto de documentos o pasajes para una consulta dada.
- Procesamiento de texto en japones: el modelo esta entrenado y orientado exclusivamente al idioma japones.
- Posible uso en pipelines de recuperacion (RAG): al ser un reranker, encaja como segunda etapa tras un recuperador inicial.
- Generacion de texto: no disponible; no hay evidencia en la informacion proporcionada de que el modelo sea generativo.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones segun la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Reranking en sistemas RAG en japones: el modelo puede colocarse como segunda etapa de un pipeline de recuperacion para reordenar los pasajes recuperados por un buscador vectorial o BM25, mejorando la precision de los documentos que se pasan al modelo generador.
- Busqueda documental corporativa: en entornos con documentacion interna en japones (manuales, actas, informes), el reranker permite priorizar los fragmentos mas relevantes para cada consulta antes de mostrarlos al usuario.
- Atencion al cliente en japones: integrado en un sistema de FAQ o base de conocimiento, puede reordenar las respuestas candidatas para que el agente o el usuario reciba primero la mas adecuada.
- Sistemas de preguntas y respuestas sobre corpus cientificos: dado que el entrenamiento incluye J-ResearchCorpus y libros blancos, el modelo puede emplearse para reordenar fragmentos de articulos o informes tecnicos en japones.
- Filtrado de resultados en motores de busqueda especializados: en buscadores de nicho (literatura, noticias, foros), el reranker puede refinar el orden de los resultados devueltos por el indice.
- Evaluacion y seleccion de respuestas en pipelines de generacion aumentada: el modelo puede puntuar varias respuestas candidatas generadas por un LLM y seleccionar la mejor antes de devolverla al usuario.
- Procesamiento de texto con lecturas (furigana): las referencias a SudachiDict, UniDic y Mozc sugieren que el pipeline de datos maneja anotacion de lecturas, util en aplicaciones educativas o de accesibilidad en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y no se declaran parametros, por lo que no puede estimarse con rigor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye un manifiesto propio (`Primula-v1.1-small.manifest.json`) que sugiere un motor especifico del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Primula-v1.1-small | Reranker en japones | no disponible | no disponible | Apache-2.0 | Hugging Face (esehe) |
| sarashina2.2-3b | LLM japones (profesor citado) | 3B (aproximado, segun nombre) | no disponible | MIT | Hugging Face (sbintuitions) |
| llm-jp-3-3.7b | LLM japones (profesor citado) | 3.7B (segun nombre) | no disponible | Apache-2.0 | Hugging Face (llm-jp) |
| Qwen3-4B-Base | LLM multilingue (profesor citado) | 4B (segun nombre) | no disponible | Apache-2.0 | Hugging Face (Qwen) |

Los tres modelos de la comparativa son los profesores citados en la model card y son modelos generativos, no rerankers, por lo que la comparacion es solo referencial en cuanto a origen de la destilacion. No se dispone de datos de rendimiento de Primula-v1.1-small para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no disponible; al tratarse de un reranker, el riesgo de alucinacion no aplica de la misma forma que en modelos generativos, pero no se aportan datos.
- Limitaciones de contexto o idioma: el modelo esta orientado exclusivamente al japones; no se declara soporte para otros idiomas ni longitud maxima de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las fuentes de datos incluyen componentes con licencias distintas (Wikipedia CC BY-SA 4.0, ODC-BY 1.0, CC0 1.0, MIT, BSD-3-Clause, licencias de articulos individuales en J-ResearchCorpus), lo que puede imponer obligaciones de atribucion o compartir-al-igual sobre los datos derivados.
- Caveat para produccion: el repositorio no sigue un formato estandar de checkpoint (no hay config.json, tokenizer.json ni pesos en formato habitual de transformers); la integracion requiere el motor propio del autor o una adaptacion, lo que incrementa el coste de adopcion.
- Ausencia de datos de rendimiento: sin benchmarks publicados ni parametros declarados, no es posible validar el modelo frente a alternativas antes de desplegarlo.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/esehe/Primula-v1.1-small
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
