# esehe/Cymbidium-v1.2-xsmall

## Resumen

Cymbidium-v1.2-xsmall es un modelo de lenguaje de la familia Cymbidium, desarrollado por el usuario esehe y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de una variante de tamano "xsmall" orientada especificamente al idioma japones, tal y como declara su model card (campo `language: ja`). El modelo deriva de un checkpoint previo de la misma familia, Bletilla-v0.1-small, del que se extrajeron los pesos iniciales.

El modelo se distribuye en un formato no convencional: no incluye pesos en safetensors estandar para transformers, sino un manifiesto en JSON, un fichero de pesos cuantizado (`encoder.safetensors`) pensado para el motor de inferencia propio del autor y un vocabulario en formato TSV con codificacion hexadecimal. Esto implica que no es directamente cargable con `transformers`, vLLM o llama.cpp sin adaptaciones.

La relevancia de esta ficha es limitada por la escasez de informacion publica: la model card no detalla arquitectura, numero de parametros, longitud de contexto ni resultados de evaluacion. El modelo cuenta con 166 descargas y ningun "like" en el momento de la consulta, y el repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, lo que sugiere un peso muy reducido o un fallo de reporte del tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos ya cuantizados en el fichero `encoder.safetensors` (esquema no especificado) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | manifiesto JSON + `encoder.safetensors` (cuantizado, para motor propio) + vocabulario `vocab.hex.tsv` |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del modelo (transformer, MoE, SSM u otra). Lo que si indica es que los pesos iniciales provienen de un recorte ("切り出した重み") del modelo Bletilla-v0.1-small, y que el entrenamiento se realizo sobre textos japoneses a los que se anadio lectura fonetica ("読み") a cada texto. Esta anotacion de lecturas se apoyo en los diccionarios SudachiDict (Apache-2.0), UniDic y Mozc (BSD-3-Clause).

El corpus de entrenamiento es exclusivamente japones y combina fuentes diversas: FineWeb-2 japones y su variante educativa fineweb-2-edu-japanese (ODC-BY 1.0), JetCopper-10B (Apache-2.0), CC-100 japones, HPLT 3.0 japones (CC0 1.0), mqa-ja (CC0 1.0), parte del LLM-jp Corpus v4, Wikipedia en japones (CC BY-SA 4.0), J-ResearchCorpus, libros blancos del gobierno japones, el corpus de noticias livedoor, open2ch (Apache-2.0), ParallelFiction-Ja_En-100k (Apache-2.0), Amazon Reviews Multi en japones, JESC y Aozora Bunko. No se indica el numero de tokens de entrenamiento, la composicion porcentual del dataset ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto en japones: el modelo esta entrenado exclusivamente con corpus japoneses, por lo que su uso previsto es la generacion y el procesamiento de texto en ese idioma.
- Procesamiento fonetico: la anotacion de lecturas (furigana/reading) en los datos de entrenamiento sugiere capacidad para tareas relacionadas con la lectura de kanji, aunque la model card no lo confirma explicitamente.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones segun el campo `language` de la model card.
- Vision, audio o modo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de texto japones en pipelines propios: el modelo se distribuye con un manifiesto y un motor de inferencia especifico del autor, por lo que su uso mas directo es integrarlo en ese motor para tareas de generacion de texto en japones.
- Anotacion de lecturas foneticas: dado que el entrenamiento incluyo textos con lectura anadida mediante SudachiDict, UniDic y Mozc, el modelo podria emplearse en tareas de asignacion de lecturas a texto japones, siempre que se valide empiricamente.
- Experimentacion e investigacion: por su tamano reducido (variante "xsmall") y licencia Apache-2.0, es adecuado para experimentos academicos con corpus japoneses sin restricciones de uso comercial.
- Generacion de texto divulgativo en japones: el corpus incluye Wikipedia, libros blancos y Aozora Bunko, lo que orienta el modelo hacia texto formal y literario en japones.
- Prototipado de asistentes conversacionales en japones: como base para pruebas de concepto en las que se requiera un modelo ligero y de licencia permisiva, asumiendo las limitaciones de contexto y calidad no documentadas.
- Fine-tuning sobre dominios japoneses especificos: la licencia Apache-2.0 permite ajustar el modelo sobre datos propios (por ejemplo, atencion al cliente o documentacion tecnica en japones), partiendo de los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio reporta 0.0 GB de tamano, lo que impide estimar el consumo real; la variante "xsmall" sugiere un modelo pequeno, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el calificativo "xsmall" y los pesos ya cuantizados, pero no confirmado por el autor.
- Opciones de despliegue: el modelo no sigue el formato estandar de transformers; requiere el motor propio del autor que lee el manifiesto JSON. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cymbidium-v1.2-xsmall | no disponible | no disponible | japones | Apache-2.0 | manifiesto + safetensors cuantizado propio |
| Bletilla-v0.1-small (modelo origen) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros modelos japoneses ligeros (p. ej. familia llm-jp) | no disponible en esta ficha | no disponible | japones | variable | safetensors estandar |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: la model card no documenta arquitectura, parametros, contexto ni evaluacion, lo que dificulta evaluar su idoneidad para produccion.
- Formato no estandar: los pesos requieren el motor de inferencia propio del autor; no es cargable directamente con `transformers`, vLLM o llama.cpp.
- Monolingue: solo japones, segun el campo `language` de la model card.
- Riesgo de alucinacion: no evaluado ni documentado por el autor.
- Sesgos: el corpus incluye foros (open2ch), resenas de Amazon y noticias, fuentes con sesgos propios que no han sido auditados.
- Licencias del corpus: aunque el modelo es Apache-2.0, los datos de entrenamiento incluyen fuentes con licencias variadas (CC BY-SA 4.0, ODC-BY 1.0, CC0 1.0, licencias de papers individuales); el autor no documenta un analisis de riesgo de contaminacion de licencias.
- Uso comercial: permitido por Apache-2.0, pero sin garantias del autor sobre el rendimiento ni sobre la procedencia licita de todos los datos.
- Repositorio con 0.0 GB reportados y 166 descargas: posiblemente un artefacto en fase temprana o experimental.

## Enlaces

- Hugging Face: https://huggingface.co/esehe/Cymbidium-v1.2-xsmall
- Modelo origen: https://huggingface.co/esehe/Bletilla-v0.1-small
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
