# Helsinki-NLP/opus-mt-tc-big-itc-bat

## Resumen

`Helsinki-NLP/opus-mt-tc-big-itc-bat` es un modelo neuronal de traducción automática desarrollado por el grupo de investigación de tecnología lingüística de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas itálicas (ca, es, fr, gl, it, pt) hacia lenguas bálticas (lt, lv), y forma parte de la generación "big" de modelos `tc` (translation collection) del proyecto, entrenados con Marian NMT y convertidos a PyTorch para su uso con la librería `transformers`.

El modelo es relevante para quienes necesitan traducción de alta calidad entre idiomas europeos, especialmente para pares con recursos limitados como español-letón, italiano-letón o portugués-letón, que no suelen estar bien cubiertos por modelos generalistas de traducción. Con un tamaño de repositorio de 2,2 GB y multilingüismo en origen, permite cubrir muchos pares lingüísticos con un único checkpoint desplegable.

Su valor práctico está en ofrecer una licencia permisiva (Apache 2.0 o CC-BY 4.0), disponibilidad abierta en Hugging Face y una arquitectura transformer estable y bien documentada, lo que facilita su integración en pipelines de traducción automática sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante `transformer-big` de Marian NMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ca, es, fr, gl, it, lt, lv, pt |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | PyTorch (convertidos desde Marian); repositorio de 2,2 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer propia de Marian NMT, una implementación en C++ optimizada para traducción neuronal, con la variante `big` de mayor capacidad que las versiones estándar del proyecto. La conversión a PyTorch mediante la librería `transformers` permite cargarlo como `MarianMTModel` dentro del ecosistema de Hugging Face, además de soportar `tf` según las etiquetas del repositorio.

Los datos de entrenamiento provienen del corpus OPUS y se procesaron con los pipelines de `OPUS-MT-train`. El modelo está diseñado como modelo multilingüe de many-to-many restringido: acepta como origen seis lenguas itálicas (catalán, español, francés, gallego, italiano, portugués) y produce como destino las dos lenguas bálticas (lituano, letón). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se publicó el 27 de julio de 2022 (fecha de creación del repositorio en Hugging Face: 12 de agosto de 2022).

## Capacidades

- Traducción automática neuronal de las lenguas itálicas (ca, es, fr, gl, it, pt) hacia las lenguas bálticas (lt, lv).
- Generación de texto orientada a traducción (`text2text-generation`), no a conversación ni razonamiento general.
- Uso con `transformers` mediante la tarea `translation`, con soporte también declarado para TensorFlow.
- Capacidad multilingüe en el lado origen (seis idiomas) y en el lado destino (dos idiomas), lo que reduce el número de checkpoints necesarios para cubrir la matriz de pares.
- Compatible con endpoints de inferencia (`endpoints_compatible` en las etiquetas del repositorio).
- No dispone de tool calling, function calling, modo de razonamiento explícito ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Traducción de documentación técnica hacia lituano o letón: el modelo cubre el par desde español, francés, italiano, portugués, catalán o gallego, lo que permite localizar manuales y guías para mercados bálticos desde un único checkpoint.
- Localización de contenidos web multilingües: se puede integrar en un pipeline que detecte el idioma de origen entre las seis lenguas itálicas y enrute la petición al modelo para generar la versión en lituano o letón.
- Traducción de atención al cliente: aunque no es un modelo conversacional, puede usarse dentro de un sistema mayor para traducir tickets o correos de usuarios en lenguas itálicas a lituano o letón antes de que los gestores los procesen.
- Generación de subtítulos y transcripciones: traducción de guiones o transcripciones de medios audiovisuales en español, francés o italiano hacia las lenguas bálticas, aprovechando la calidad de la variante `big` en textos cortos y medianos.
- Investigación en traducción automática de bajos recursos: el modelo sirve como línea base para experimentos sobre pares como español-letón o italiano-letón, donde los recursos paralelos son escasos.
- Sistemas de publicación editorial: integración en CMS para traducir artículos o fichas de producto desde un idioma itálico a lituano o letón de forma automatizada y con licencia permisiva que permite uso comercial.
- Traducción de documentación legal o administrativa en contextos donde se requiere control de licencia: al ser Apache 2.0 o CC-BY 4.0, se puede desplegar en infraestructura propia sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre `flores101-devtest` y `tatoeba-test-v2021-08-07`:

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| cat-lav | flores101-devtest | 21,9 | 0,52215 |
| cat-lit | flores101-devtest | 20,2 | 0,52380 |
| fra-lav | flores101-devtest | 23,0 | 0,53390 |
| fra-lit | flores101-devtest | 21,1 | 0,53595 |
| glg-lav | flores101-devtest | 20,7 | 0,51043 |
| glg-lit | flores101-devtest | 19,9 | 0,51854 |
| ita-lav | flores101-devtest | 19,6 | 0,51065 |
| ita-lit | flores101-devtest | 17,4 | 0,51309 |
| por-lav | flores101-devtest | 22,9 | 0,53493 |
| por-lit | flores101-devtest | 21,8 | 0,53821 |
| spa-lav | flores101-devtest | 17,4 | 0,49290 |
| spa-lit | flores101-devtest | 16,2 | 0,49836 |
| ita-lit | tatoeba-test-v2021-08-07 | 40,9 | 0,67640 |
| spa-lit | tatoeba-test-v2021-08-07 | 45,9 | 0,68805 |

No se han publicado otros resultados de benchmarks en la información disponible. Los valores anteriores corresponden a los declarados por el autor y no están verificados externamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con un repositorio de 2,2 GB, la inferencia en precisión completa (fp32) puede requerir del orden de 3-4 GB de VRAM, y en fp16 o 8 bits alrededor de 2 GB, aunque estas cifras son estimaciones orientativas basadas en el tamaño del repositorio y no datos del autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probablemente sí en GPUs con 6-8 GB de VRAM o más, dado el tamaño del repositorio, pero no se dispone de confirmación del autor.
- Opciones de despliegue: `transformers` (PyTorch) y TensorFlow según las etiquetas del repositorio; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-tc-big-itc-bat` | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos `opus-mt-tc-big-*` de Helsinki-NLP | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Modelos `MarianMT` estándar de Helsinki-NLP | no disponible | no disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada (por ejemplo, NLLB, M2M100 o modelos comerciales), por lo que no se puede elaborar una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Ámbito lingüístico restringido: solo traduce desde ca, es, fr, gl, it y pt hacia lt y lv. No cubre direcciones inversas ni otros pares de idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación y errores de traducción: como todo modelo NMT, puede producir traducciones fluentes pero incorrectas en nombres propios, terminología especializada o textos con estructura compleja.
- Calidad desigual según par: los resultados de BLEU en flores101 varían entre 16,2 (spa-lit) y 23,0 (fra-lav), lo que indica diferencias notables de calidad entre pares.
- Restricciones de licencia: la licencia es doble (Apache 2.0 o CC-BY 4.0); conviene revisar qué condiciones aplicar en uso comercial y cómo citar la fuente.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de documentos largos (probablemente textos de párrafo, dado el diseño de Marian NMT).
- No se confirma soporte para despliegue en motores como vLLM o llama.cpp en la información disponible.
- Los resultados de benchmarks son declarados por el autor y no están verificados por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-itc-bat
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Pipeline OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Dataset FLORES-101: no disponible como enlace en la información proporcionada
- Dataset Tatoeba: no disponible como enlace en la información proporcionada
