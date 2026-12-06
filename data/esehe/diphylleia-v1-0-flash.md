# esehe/Diphylleia-v1.0-flash

## Resumen

Diphylleia-v1.0-flash es un modelo de lenguaje para japones publicado por el usuario esehe en Hugging Face bajo licencia Apache-2.0. Se distribuye como un paquete de pesos cuantizados acompanado de un manifiesto de motor propietario (`manifest.json`), lo que indica que no es un checkpoint estandar de transformer cargable directamente en librerias como `transformers`, sino un artefacto pensado para un motor de inferencia propio del autor. El repositorio ocupa solo 0,1 GB, lo que sugiere un modelo de muy reducido tamano o una representacion altamente comprimida.

La model card describe una arquitectura encoder + decodificador autorregresivo (AR Decoder) con un vocabulario almacenado en un fichero TSV codificado en hexadecimal. El entrenamiento se realizo sobre corpus japoneses publicos (FineWeb-2, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia JA, entre otros) con anotacion de lecturas (furigana/reading) generada a partir de diccionarios SudachiDict, UniDic y Mozc. Esta orientacion a la lectura del japones sugiere un enfoque especializado en procesamiento morfologico y fonetico del idioma.

El modelo es relevante por su caracter experimental y su licencia permisiva, pero la ausencia de especificaciones de parametros, contexto y benchmarks limita seriamente su evaluacion. No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el rendimiento en tareas estandar. Es, por tanto, un artefacto de nicho que requiere el motor del autor para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + AR Decoder (decodificador autorregresivo), segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ya cuantizados en los ficheros `.safetensors` (esquema exacto no disponible) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (encoder y AR step) + manifiesto JSON + vocabulario TSV hex |

## Arquitectura y entrenamiento

La model card describe dos componentes de pesos: un encoder (`Diphylleia-v1.0-flash.encoder.safetensors`) y un decodificador autorregresivo (`Diphylleia-v1.0-flash.ar_step.safetensors`), ambos ya cuantizados y destinados a la implementacion propia del motor del autor. El vocabulario se entrega como TSV con codificacion hexadecimal. No se especifica el tipo de transformer, el numero de capas, la dimension oculta ni el mecanismo de atencion. El manifiesto JSON es el punto de entrada que el motor lee para cargar el modelo, lo que confirma que no es un checkpoint interoperable con `transformers`.

El entrenamiento se realizo sobre un conjunto de corpus japoneses publicos: FineWeb-2 (subconjunto japones, ODC-BY 1.0), fineweb-2-edu-japanese, JetCopper-10B (Apache-2.0), CC-100 JA, HPLT 3.0 JA (CC0 1.0), mqa-ja (CC0 1.0), parte de LLM-jp Corpus v4, Wikipedia JA (CC BY-SA 4.0), J-ResearchCorpus, libros blancos del gobierno japones, livedoor News Corpus, open2ch (Apache-2.0), ParallelFiction-Ja_En-100k (Apache-2.0), Amazon Reviews Multi JA, JESC y Aozora Bunko. La anotacion de lecturas (reading/furigana) se genero consultando SudachiDict (Apache-2.0), UniDic y los diccionarios de Mozc (BSD-3-Clause), y se usaron marcas de SudachiDict para indicar posiciones donde se puede elegir el tipo de caracter. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF, DPO o ajuste por instrucciones.

## Capacidades

- Generacion de texto en japones, presumiblemente con soporte de lecturas (furigana) dado el enfasis del corpus en anotacion de lectura.
- Procesamiento morfologico y fonetico del japones, derivado del uso de SudachiDict, UniDic y Mozc durante el entrenamiento.
- Modelado de lenguaje autorregresivo mediante el decodificador AR.
- Codificacion de contexto mediante el componente encoder.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones (unico idioma declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Anotacion de lecturas en japones: el modelo, entrenado con textos anotados con lecturas, podria emplearse para generar furigana o lecturas sobre texto japones, util en editoriales, diccionarios y herramientas de aprendizaje del idioma.
- Preprocesamiento linguistico para pipelines de NLP en japones: dado su enfoque morfologico, podria integrarse como paso de normalizacion o etiquetado en flujos que requieran analisis de la escritura japonesa.
- Generacion de texto japones de dominio general: como modelo autorregresivo, puede producir texto en japones para tareas de redaccion asistida, siempre que se use el motor del autor.
- Experimentacion academica: su licencia Apache-2.0 y su naturaleza de artefacto abierto permiten estudiar tecnicas de cuantizacion y arquitecturas encoder-decoder en japones.
- Prototipado en entornos con recursos limitados: el tamano del repositorio (0,1 GB) sugiere un despliegue ligero, adecuado para pruebas en maquinas modestas.
- Filtrado o clasificacion de texto japones: el encoder podria reutilizarse para tareas de representacion y clasificacion, aunque no se documenta ninguna cabeza de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,1 GB, lo que sugiere un modelo muy pequeno que cabria en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano del repositorio, pero sin datos oficiales.
- Opciones de despliegue: requiere el motor propio del autor descrito en la model card; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de informacion sobre modelos comparables de la misma categoria (encoder-decoder japones de codigo abierto con motor propio) ni de datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se especifican parametros, contexto ni arquitectura detallada, lo que impide evaluar su idoneidad para produccion.
- El modelo no es un checkpoint estandar: requiere el motor de inferencia propio del autor, lo que limita la portabilidad y la integracion con herramientas habituales.
- Solo soporta japones; no se declara ningun otro idioma.
- No hay benchmarks publicados, por lo que no se puede verificar su calidad ni compararla con alternativas.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de evaluacion publicada.
- Sesgos potenciales derivados de los corpus de entrenamiento (Wikipedia, livedoor News, open2ch, Aozora Bunko), que pueden reflejar sesgos de esas fuentes.
- Aunque la licencia es Apache-2.0, las fuentes de datos tienen licencias diversas (ODC-BY, CC0, CC BY-SA, gobiernos, etc.); conviene revisar la compatibilidad para usos comerciales concretos.
- La fecha de creacion indicada (2026-11-19) y el escaso numero de descargas (74) y likes (0) sugieren un proyecto muy reciente o poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esehe/Diphylleia-v1.0-flash
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- JetCopper-10B: https://huggingface.co/datasets/sudy-super/JetCopper-10B
- CC-100 JA: https://huggingface.co/datasets/range3/cc100-ja
- HPLT 3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- LLM-jp Corpus v4: https://huggingface.co/datasets/llm-jp/llm-jp-corpus-v4
- J-ResearchCorpus: https://huggingface.co/datasets/kunishou/J-ResearchCorpus
- open2ch: https://huggingface.co/datasets/p1atdev/open2ch
- ParallelFiction-Ja_En-100k: https://huggingface.co/datasets/NilanE/ParallelFiction-Ja_En-100k
- JESC: https://huggingface.co/datasets/nntsuzu/JESC
- Aozora Bunko: https://www.aozora.gr.jp/
