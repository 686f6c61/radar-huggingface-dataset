# esehe/Bletilla-v0.1-small

## Resumen

Bletilla-v0.1-small es un modelo de lenguaje publicado por el usuario esehe en Hugging Face, distribuido exclusivamente en formato ONNX cuantizado a int8 y orientado al idioma japones. No se trata de un transformer generativo al uso: la model card describe un artefacto compuesto por un manifiesto, un fichero ONNX, un vocabulario en formato TSV hexadecimal y unas tablas de frecuencias de caracteres y palabras empleadas para reordenar candidatos. Esta estructura sugiere un modelo de puntuacion o de generacion restringida a nivel de token/lectura, no un decoder autoregresivo convencional.

El modelo se ha entrenado desde cero ("初期値: なし", sin pesos iniciales) sobre un corpus japones compuesto por conjuntos de datos publicos como FineWeb-2 en japones, JetCopper-10B, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia en japones, J-ResearchCorpus, el corpus de noticias de livedoor, open2ch, ParallelFiction-Ja_En-100k, JESC y Aozora Bunko, entre otros. La model card indica que a cada texto se le anadio una lectura (pronunciacion) usando diccionarios de SudachiDict, UniDic y Mozc, lo que apunta a una tarea de prediccion o desambiguacion de lecturas japonesas.

Es relevante por su caracter especializado y su empaquetado ligero (0,1 GB de repositorio, ONNX int8), pensado para inferencia en entornos con recursos limitados y para integrarse en motores propios que lean el manifiesto. La informacion disponible es muy escasa en cuanto a arquitectura, parametros y rendimiento, por lo que muchos campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se distribuye como grafo ONNX; no se especifica si es transformer, n-grama o modelo estadistico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (unico formato publicado) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), vocabulario en TSV hexadecimal, tablas auxiliares en binario y TSV |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna. El repositorio contiene un manifiesto JSON que el motor de inferencia lee, el modelo en ONNX ya cuantizado a int8, un vocabulario en TSV hexadecimal y dos ficheros auxiliares (`pairs.bin` y `words.tsv`) que, segun el autor, se usan para reordenar candidatos a partir de las frecuencias de secuencias de caracteres y de palabras observadas en los datos de entrenamiento. Esta combinacion es mas propia de un modelo de puntuacion de candidatos (por ejemplo, para lectura de kanji o correccion) que de un generador autoregresivo libre.

El entrenamiento parte de cero, sin pesos iniciales, y utiliza exclusivamente datos japoneses con lecturas anotadas. Las fuentes incluyen corpus web y academicos (FineWeb-2, CC-100, HPLT 3.0, LLM-jp Corpus v4, J-ResearchCorpus), texto literario (Aozora Bunko, ParallelFiction-Ja_En-100k), noticias (livedoor), foros (open2ch), resenas (Amazon Reviews Multi) y pares de traduccion japones-ingles (JESC). Las lecturas se asignaron consultando los diccionarios de SudachiDict, UniDic y Mozc. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Procesamiento de texto japones con anotacion de lecturas (furigana/pronunciacion), segun se deduce de los datos de entrenamiento.
- Reordenacion de candidatos mediante tablas de frecuencia de caracteres y palabras (`pairs.bin`, `words.tsv`).
- Inferencia en formato ONNX int8, adecuada para despliegue ligero y en CPU.
- Generacion de texto libre: no confirmada; la model card no la menciona.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al japones segun la etiqueta de idioma.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Anotacion de lecturas en texto japones: el modelo puede emplearse para asignar pronunciaciones a kanji en pipelines de procesamiento linguistico, apoyandose en las tablas de frecuencia y en el vocabulario incluido.
- Preprocesamiento para sintesis de voz (TTS): generar lecturas correctas antes de enviar texto a un motor de voz en japones, usando la inferencia ONNX int8 en CPU.
- Correccion o desambiguacion de homografos: reordenar candidatos de lectura segun las frecuencias aprendidas del corpus, integrandolo como etapa de reranking en un pipeline mayor.
- Indexacion y busqueda en japones: normalizar y enriquecer documentos con lecturas para mejorar la recuperacion en motores de busqueda internos.
- Despliegue en entornos con recursos limitados: al ser un artefacto de 0,1 GB en ONNX int8, puede ejecutarse en dispositivos edge o contenedores pequenos sin GPU.
- Investigacion sobre modelos japoneses entrenados desde cero: sirve como referencia reproducible para estudiar el efecto de las tablas de frecuencia y la cuantizacion int8 en tareas de lectura.
- Filtrado o puntuacion de corpus: usar el modelo para puntuar la plausibilidad de secuencias japonesas durante la curaccion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,1 GB, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no se especifican; al ser ONNX int8 puede ejecutarse en CPU o en GPU consumer (RTX 3060, RTX 4090) mediante ONNX Runtime.
- Cabe en GPU consumer: si, dado el tamano reducido del artefacto, aunque no se documenta el consumo real.
- Opciones de despliegue: ONNX Runtime es la via natural; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta la arquitectura ni el numero de parametros, lo que dificulta evaluar su idoneidad para tareas generativas.
- Solo soporta japones; no hay evidencia de capacidades multilingues.
- Riesgo de sesgos derivado de las fuentes de entrenamiento (foros como open2ch, resenas de Amazon, corpus web), no evaluado por el autor.
- Riesgo de alucinacion no cuantificado; al no confirmarse generacion libre, el riesgo depende del uso concreto.
- La licencia Apache-2.0 permite uso comercial, pero las fuentes de datos tienen licencias diversas (ODC-BY, CC0, CC BY-SA, licencias de papers, etc.) que pueden imponer obligaciones adicionales.
- El formato ONNX int8 y el manifiesto propietario implican dependencia de un motor de inferencia concreto; no hay pesos en safetensors ni GGUF.
- Modelo con muy poca traccion (50 descargas, 0 likes) y sin validacion externa conocida; no recomendado para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/esehe/Bletilla-v0.1-small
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
