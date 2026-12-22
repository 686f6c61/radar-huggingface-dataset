# esehe/Diphylleia-v1.1-flash

## Resumen

Diphylleia-v1.1-flash es un modelo de lenguaje en japones publicado por el usuario esehe en Hugging Face, distribuido bajo licencia Apache-2.0 y orientado exclusivamente al idioma japones (etiqueta `ja`). El repositorio no contiene pesos en formato estandar de transformer (safetensors unico o GGUF), sino un conjunto de ficheros propios de un motor de inferencia: un manifiesto JSON, un encoder cuantizado, un decoder autorregresivo cuantizado y un vocabulario en formato TSV hexadecimal.

La model card indica que el modelo se entrena con datos de texto japones anotados con lecturas (furigana), y que emplea destilacion a partir de tres modelos profesores: sarashina2.2-3b (MIT), llm-jp-3-3.7b (Apache-2.0) y Qwen3-4B-Base (Apache-2.0). Esto sugiere un modelo de menor tamano que los profesores, aunque el numero exacto de parametros no se declara en la informacion disponible.

Es relevante por su enfoque poco habitual: un modelo japones con anotacion de lecturas y un formato de despliegue propietario, lo que lo hace interesante para investigacion en procesamiento de japones (kanji, homofonos, lectura) mas que para despliegue generico en produccion. El repositorio tiene 16 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que indica que los pesos no estan subidos o son de tamano despreciable en el momento de la medicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + decoder autorregresivo (AR Decoder), segun los ficheros del repo; arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos ya cuantizados en el repo (encoder y AR decoder); tipo de cuantizacion no especificado |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (encoder y AR decoder) + `.manifest.json` + `.vocab.hex.tsv` |

## Arquitectura y entrenamiento

El modelo se compone de un encoder y un decoder autorregresivo (AR Decoder), ambos con pesos cuantizados y empaquetados en ficheros `.safetensors` separados, acompanados de un manifiesto JSON que lee el motor de inferencia del autor y de un vocabulario en TSV con codificacion hexadecimal. No se especifica si la arquitectura es transformer estandar, hibrida o de otro tipo, ni el numero de capas, dimensiones o cabezas de atencion.

El entrenamiento utiliza datos japoneses anotados con lecturas (furigana). Las fuentes declaradas incluyen FineWeb-2 japones, fineweb-2-edu-japanese, JetCopper-10B, CC-100 japones, HPLT 3.0 japones, mqa-ja, LLM-jp Corpus v4, Wikipedia japonesa, J-ResearchCorpus, libros blancos del gobierno japones, livedoor news corpus, open2ch, ParallelFiction-Ja_En-100k, Amazon Reviews Multi japones, JESC y Aozora Bunko. La anotacion de lecturas se realiza con diccionarios SudachiDict (Apache-2.0), UniDic y Mozc (BSD-3-Clause), y los pares de homofonos se extraen del diccionario de Mozc. El modelo se destila a partir de sarashina2.2-3b, llm-jp-3-3.7b y Qwen3-4B-Base, con aprendizaje adicional en los profesores. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en japones, con enfasis en la anotacion de lecturas (furigana) y el tratamiento de homofonos.
- Procesamiento de texto japones con kanji, dado el entrenamiento con lecturas anotadas.
- Destilacion de conocimiento de modelos profesores de 3B a 4B parametros, lo que sugiere capacidad de generacion y comprension de texto general en japones.
- Capacidad de encoder + decoder, lo que permite tareas de codificacion y decodificacion de secuencias.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: limitadas al japones segun la etiqueta de idioma.

## Casos de uso

- Anotacion de lecturas (furigana) en textos japoneses: el modelo se entrena con textos anotados con lecturas y usa diccionarios de lectura (SudachiDict, UniDic, Mozc), por lo que es adecuado para generar furigana automatica en articulos, libros o interfaces.
- Desambiguacion de homofonos en japones: los pares de homofonos extraidos del diccionario de Mozc forman parte del entrenamiento, lo que lo hace util para tareas de conversion de texto a lectura y viceversa.
- Procesamiento de corpus japoneses para investigacion: el modelo puede usarse como componente en pipelines de analisis linguistico sobre corpus japoneses (Wikipedia, Aozora Bunko, noticias), aprovechando su entrenamiento en esas fuentes.
- Generacion de texto japones en entornos con licencia permisiva: al estar bajo Apache-2.0, puede integrarse en productos comerciales que requieran licencia permisiva, siempre que se respeten las licencias de los datos de entrenamiento (ODC-BY, CC BY-SA, etc.).
- Destilacion o ajuste fino sobre japones: al ser un modelo pequeno destilado de profesores de 3B-4B, puede servir como base para ajuste fino en tareas especificas de japones con requisitos de computo reducidos.
- Educacion e investigacion en modelos de japones: el formato de pesos propio y el manifiesto JSON permiten estudiar el diseno de motores de inferencia y la cuantizacion de encoder/decoder en japones.
- Procesamiento de texto con requisitos de lectura: para aplicaciones de accesibilidad (lectura en voz alta, transcripcion de kanji a kana) donde la anotacion de lecturas es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano de parametros no se declara y el repo mide 0.0 GB en el momento de la consulta, por lo que no se puede estimar con fiabilidad.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible, al no conocerse el tamano del modelo.
- Opciones de despliegue: el modelo requiere el motor de inferencia propio del autor, que lee el manifiesto JSON y los ficheros `.safetensors` cuantizados. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Diphylleia-v1.1-flash | no disponible | no disponible | Apache-2.0 | Hugging Face (esehe) | Japones, encoder + AR decoder, formato propio |
| sarashina2.2-3b | 3B | no disponible | MIT | Hugging Face (sbintuitions) | Profesor de destilacion, japones |
| llm-jp-3-3.7b | 3.7B | no disponible | Apache-2.0 | Hugging Face (llm-jp) | Profesor de destilacion, japones |
| Qwen3-4B-Base | 4B | no disponible | Apache-2.0 | Hugging Face (Qwen) | Profesor de destilacion, multilingue |

Los tres modelos profesores son comparables en tamano (3B-4B) y se usan como fuente de destilacion para Diphylleia-v1.1-flash. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo solo soporta japones segun la etiqueta de idioma; no se declara soporte multilingue.
- No se declara la longitud de contexto, lo que impide planificar su uso en tareas que requieran ventanas largas.
- El formato de pesos es propio del autor (manifiesto JSON + safetensors cuantizados + vocabulario TSV hexadecimal), por lo que no es directamente compatible con herramientas estandar como vLLM, llama.cpp, Ollama o TGI.
- El repositorio mide 0.0 GB y tiene 16 descargas y 0 likes en el momento de la consulta, lo que sugiere que los pesos pueden no estar subidos o que el modelo tiene muy poca traccion; conviene verificar la integridad de los ficheros antes de usarlo.
- La licencia Apache-2.0 del modelo no exime de respetar las licencias de los datos de entrenamiento, que incluyen ODC-BY 1.0, CC BY-SA 4.0, CC0 1.0, BSD-3-Clause y licencias especificas de cada articulo en J-ResearchCorpus.
- No se declaran datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad.
- Al ser un modelo destilado de profesores de 3B-4B, su capacidad puede ser inferior a la de los profesores, aunque no se aportan datos que lo cuantifiquen.
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/esehe/Diphylleia-v1.1-flash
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
