# esehe/Cymbidium-v1.3-xsmall

## Resumen

Cymbidium-v1.3-xsmall es un modelo de lenguaje japonés publicado por el usuario esehe en Hugging Face bajo licencia Apache-2.0. Se distribuye como un paquete de tres ficheros (un manifiesto JSON, un encoder en safetensors con pesos cuantizados y un vocabulario en TSV codificado en hexadecimal) pensado para ser consumido por un motor de inferencia propio del autor, no por librerías estándar como `transformers`. El modelo se presenta como una versión reducida ("xsmall") de la familia Cymbidium y declara únicamente japonés (`ja`) como idioma soportado.

El interés de esta ficha es limitado pero relevante para quien evalúe modelos: se trata de un experimento de entrenamiento en japonés con datos de lectura (furigana) anotados sobre corpus abiertos (FineWeb-2, CC-100, HPLT 3.0, LLM-jp Corpus v4, Wikipedia japonesa, entre otros), inicializado a partir de pesos extraídos de Bletilla-v0.1-small. La model card no documenta arquitectura, número de parámetros, longitud de contexto ni resultados de benchmarks, y el repositorio ocupa 0.0 GB en el momento de la consulta, lo que sugiere que los pesos no están publicados o son de tamaño despreciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (la model card solo indica que hay un "encoder" con pesos cuantizados) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ya cuantizados en el fichero `encoder.safetensors`; el esquema concreto no se especifica |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (encoder) + `manifest.json` + `vocab.hex.tsv`; no se publica GGUF ni formato estándar de `transformers` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no se indica si es un transformer decoder-only, un modelo híbrido ni el número de capas, dimensiones o cabezas de atención. Lo único que se explicita es que los pesos se distribuyen como un "encoder" cuantizado que lee el motor del propio autor mediante un manifiesto JSON, y que el vocabulario se entrega en un TSV con tokens en hexadecimal. Los pesos iniciales provienen de Bletilla-v0.1-small, del mismo autor, de los que se "cortaron" (切り出した) para construir esta variante xsmall.

El entrenamiento se realizó sobre texto japonés con anotación de lectura (読み, es decir, furigana) añadida a cada texto. Las fuentes citadas incluyen FineWeb-2 japonés y fineweb-2-edu-japanese (ODC-BY 1.0), JetCopper-10B (Apache-2.0), CC-100 japonés, HPLT 3.0 japonés (CC0 1.0), mqa-ja (CC0 1.0), parte de LLM-jp Corpus v4, Wikipedia japonesa (CC BY-SA 4.0), J-ResearchCorpus, libros blancos del gobierno japonés, livedoor news corpus, open2ch (Apache-2.0), ParallelFiction-Ja_En-100k (Apache-2.0), Amazon Reviews Multi japonés, JESC y Aozora Bunko. Las lecturas se asignaron consultando los diccionarios SudachiDict (Apache-2.0), UniDic y Mozc (BSD-3-Clause). No se indica el número de tokens de entrenamiento, la composición porcentual del dataset ni si hubo fases de ajuste fino supervisado, RLHF o DPO.

## Capacidades

- Generación de texto en japonés, presumiblemente con soporte implícito de lecturas (furigana) por el formato del corpus de entrenamiento, aunque la model card no documenta ninguna capacidad de salida concreta.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente japonés declarado; no hay evidencia de transferencia a otros idiomas.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito ni etiquetas think.
- No se documenta ninguna API de chat ni plantilla de prompt.

## Casos de uso

- Procesamiento de texto japonés con anotación de lectura: el modelo se entrenó sobre corpus con furigana añadida, por lo que el escenario natural es la generación o enriquecimiento de texto japonés con lecturas, útil en pipelines de accesibilidad y en la preparación de material didáctico de japonés.
- Experimentación con motores de inferencia propios: al distribuirse como manifiesto más encoder más vocabulario, encaja en proyectos que desarrollen su propio runtime y necesiten un modelo japonés pequeño para pruebas de integración.
- Investigación sobre tokenización y vocabularios japoneses: el fichero `vocab.hex.tsv` permite analizar el vocabulario elegido y compararlo con tokenizadores estándar como SentencePiece o tiktoken.
- Reproducción de experimentos de entrenamiento en japonés: las fuentes de datos están listadas con sus licencias, lo que facilita reconstruir el corpus para estudios de ablación sobre datos japoneses.
- Prototipado de bajo coste en entornos con recursos limitados: la variante "xsmall" y los pesos cuantizados apuntan a un despliegue ligero, aunque no se publican requisitos de hardware.
- Evaluación comparativa de modelos japoneses pequeños: sirve como punto de referencia en estudios que comparen modelos entrenados desde cero en japonés frente a modelos multilingües.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se indica el número de parámetros ni el esquema de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se soporta vLLM, llama.cpp, Ollama ni TGI de forma documentada; el modelo requiere el motor propio del autor que lee `manifest.json` y `encoder.safetensors`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cymbidium-v1.3-xsmall | No disponible | No disponible | Sin benchmarks | Apache-2.0 | Pesos en safetensors con manifiesto propio; repo de 0.0 GB |
| Bletilla-v0.1-small (mismo autor) | No disponible | No disponible | Sin benchmarks | No disponible | Origen de los pesos iniciales |
| Modelos japoneses pequeños de código abierto (p. ej. familia LLM-jp) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card no documenta arquitectura, tamaño, contexto ni proceso de entrenamiento, lo que impide evaluar el modelo con rigor.
- El repositorio ocupa 0.0 GB y no se listan pesos utilizables en el momento de la consulta; la disponibilidad efectiva del modelo es dudosa.
- El formato de distribución (manifiesto y encoder propietarios) impide usarlo con herramientas estándar de inferencia.
- Solo se declara japonés; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación desconocido: no hay evaluaciones publicadas.
- Sesgos desconocidos: el corpus incluye foros (open2ch), reseñas de Amazon y noticias, fuentes con sesgos propios que no se han filtrado de forma documentada.
- Licencias de los datos de entrenamiento heterogéneas (CC BY-SA 4.0 para Wikipedia, licencias por artículo en J-ResearchCorpus, gobierno japonés); aunque el modelo se libera como Apache-2.0, conviene revisar obligaciones de atribución y share-alike en usos derivados.
- No se documenta ninguna restricción de uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esehe/Cymbidium-v1.3-xsmall
- Modelo de origen de los pesos: https://huggingface.co/esehe/Bletilla-v0.1-small
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- fineweb-2-edu-japanese: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- JetCopper-10B: https://huggingface.co/datasets/sudy-super/JetCopper-10B
- CC-100 japonés: https://huggingface.co/datasets/range3/cc100-ja
- HPLT 3.0: https://huggingface.co/datasets/HPLT/HPLT3.0
- mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- LLM-jp Corpus v4: https://huggingface.co/datasets/llm-jp/llm-jp-corpus-v4
- J-ResearchCorpus: https://huggingface.co/datasets/kunishou/J-ResearchCorpus
- open2ch: https://huggingface.co/datasets/p1atdev/open2ch
- ParallelFiction-Ja_En-100k: https://huggingface.co/datasets/NilanE/ParallelFiction-Ja_En-100k
- JESC: https://huggingface.co/datasets/nntsuzu/JESC
- Aozora Bunko: https://www.aozora.gr.jp/
