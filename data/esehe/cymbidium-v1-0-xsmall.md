# esehe/Cymbidium-v1.0-xsmall

## Resumen

Cymbidium-v1.0-xsmall es un modelo de lenguaje de pequeno tamano especializado en japones, publicado por el usuario esehe en Hugging Face bajo licencia Apache-2.0. Se distribuye exclusivamente en formato ONNX cuantizado, acompanado de un fichero de manifiesto que consume un motor propio y de un vocabulario en formato TSV con codificacion hexadecimal. No se trata de un modelo pensado para inferencia generica con transformers, sino de un artefacto empaquetado para un runtime especifico definido por el autor.

El modelo deriva de un modelo previo del mismo autor, Bletilla-v0.1-small, del que se extrajeron los pesos iniciales. El entrenamiento se realizo sobre un corpus japones compuesto por fuentes diversas: FineWeb-2, JetCopper-10B, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia en japones, J-ResearchCorpus, libros de Aozora Bunko, resenas de Amazon y el corpus de noticias de livedoor, entre otros. Un detalle destacable es que los textos de entrenamiento fueron anotados con lecturas (furigana) usando diccionarios como SudachiDict, UniDic y Mozc.

La relevancia de este modelo es limitada y muy acotada: se trata de un experimento de nicho orientado al procesamiento de japones con informacion fonetica, no de un modelo de proposito general. El repositorio tiene un tamano de 0.0 GB segun los metadatos de Hugging Face, lo que sugiere que los ficheros pueden no estar materializados o que el peso real es minimo. No hay pipeline declarado ni resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos derivan de Bletilla-v0.1-small; no se especifica la arquitectura) |
| Parametros totales | no disponible (la variante se denomina "xsmall"; no se indica cifra) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion ya aplicada en el fichero ONNX; no se detalla el esquema (int8, int4, etc.) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado), con manifiesto JSON y vocabulario TSV hexadecimal |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que los pesos iniciales proceden de Bletilla-v0.1-small, otro modelo del mismo autor, y que el resultado se exporta a ONNX cuantizado para ser consumido por un motor propio que lee un fichero de manifiesto. El vocabulario se entrega como TSV codificado en hexadecimal, lo que apunta a un tokenizador o sistema de simbolos disenado a medida.

El corpus de entrenamiento es exclusivamente japones y combina datos web (FineWeb-2, CC-100, HPLT 3.0), datos educativos (fineweb-2-edu-japanese), corpus academicos (LLM-jp Corpus v4, J-ResearchCorpus), literatura (Aozora Bunko), noticias (livedoor), resenas (Amazon Reviews Multi) y foros (open2ch). La particularidad tecnica mas relevante es la anotacion de lecturas en cada texto mediante SudachiDict, UniDic y Mozc, lo que sugiere que el modelo fue entrenado para manejar informacion de pronunciacion japonesa. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en japones, segun el unico idioma declarado en la model card.
- Procesamiento de texto con anotaciones de lectura (furigana), dada la naturaleza del corpus de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue fuera del japones.
- No se documenta vision, audio, modo thinking ni capacidades multimodales.
- La inferencia requiere un motor especifico que interprete el manifiesto JSON, no se garantiza compatibilidad con runtimes estandar.

## Casos de uso

- Procesamiento de texto japones con lectura fonetica: el modelo se entreno sobre textos anotados con lecturas, por lo que puede emplearse en tareas de conversion de kanji a furigana o normalizacion de pronunciacion en pipelines de TTS.
- Analisis de corpus japoneses especializados: su entrenamiento incluye J-ResearchCorpus y libros de Aozora Bunko, lo que lo hace adecuado para experimentos de procesamiento de literatura y texto academico en japones.
- Prototipado de bajo coste en entornos ONNX: al distribuirse ya cuantizado en ONNX, puede integrarse en aplicaciones que ya usen el runtime ONNX sin necesidad de infraestructura GPU dedicada.
- Investigacion sobre tokenizacion y vocabularios a medida: el vocabulario en TSV hexadecimal y el manifiesto propio permiten estudiar esquemas de tokenizacion alternativos.
- Clasificacion o etiquetado de texto japones en dominios concretos (noticias, resenas, foros) dado el corpus de entrenamiento.
- Experimentos academicos sobre modelos pequenos en japones: sirve como linea base para comparar con modelos mayores en tareas de comprension lectora o generacion corta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Al ser una variante "xsmall" cuantizada en ONNX, es probable que quepa en CPU, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX cuantizado sugiere que podria ejecutarse en hardware modesto, pero no se especifica.
- Opciones de despliegue: runtime ONNX con el manifiesto propio del autor. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria, tamano o tarea con datos verificables.

## Limitaciones y advertencias

- Solo soporta japones; no hay evidencia de capacidades en otros idiomas.
- No se han publicado evaluaciones, benchmarks ni datos de calidad, por lo que el rendimiento real es desconocido.
- El repositorio figura con 0.0 GB de tamano, lo que genera dudas sobre la disponibilidad efectiva de los ficheros de pesos.
- La inferencia depende de un motor propio no documentado publicamente en la model card; la integracion con herramientas estandar no esta garantizada.
- Riesgo de alucinacion no evaluado.
- Sesgos desconocidos; el corpus incluye foros (open2ch) y resenas, fuentes con sesgos potenciales.
- Aunque la licencia es Apache-2.0, algunas fuentes de datos tienen licencias propias (ODC-BY, CC BY-SA, CC0, licencias de papers individuales) que pueden imponer obligaciones adicionales.
- No apto para produccion sin una evaluacion previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esehe/Cymbidium-v1.0-xsmall
- Modelo base: https://huggingface.co/esehe/Bletilla-v0.1-small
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
