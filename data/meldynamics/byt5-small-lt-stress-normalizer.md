# meldynamics/byt5-small-lt-stress-normalizer

## Resumen

`meldynamics/byt5-small-lt-stress-normalizer` es un modelo de normalización y acentuación del lituano desarrollado por meldynamics, un ajuste fino de `google/byt5-small` (299.637.760 parámetros) orientado a la generación de texto acentuado a partir de texto escrito lituano. El modelo añade marcas de acento (grave, agudo y tilde como caracteres combinados) y expande números a palabras con la flexión de caso y género correcta, pensando en pipelines de síntesis de voz (TTS) en lituano.

La relevancia del proyecto es acotada y el propio autor la delimita: se presenta explícitamente como un proyecto de sandbox y no como un normalizador listo para producción. La razón es estructural: la normalización de texto requiere interpretar contexto (si `2` se lee como `du`, `dvi`, `dviem` o `antras`; si `5 val.` es una hora o una duración; cómo expandir abreviaturas, fechas o códigos), tarea propia de modelos de lenguaje grandes. El enfoque del autor es delegar esa interpretación a un agente LLM y usar este modelo únicamente para la asignación de acentos.

El modelo es byte-level (hereda el tokenizador de ByT5), espera una frase por entrada de hasta unos 2.000 bytes UTF-8 y conserva los acentos ya presentes en la entrada. Los datos de entrenamiento provienen de `meldynamics/lt-stress-normalization-corpus` y `meldynamics/lt-stressed-corpus`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), tokenización byte-level (ByT5) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el autor indica que espera una frase por entrada de hasta ~2.000 bytes UTF-8 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `google/byt5-small`, un T5 encoder-decoder que opera sobre bytes UTF-8 en lugar de tokens subword, lo que elimina el vocabulario fijo y permite manejar cualquier secuencia de bytes, incluidos los caracteres combinados de acentuación. El ajuste fino se realizó sobre el corpus `meldynamics/lt-stress-normalization-corpus`, con el corpus fuente `meldynamics/lt-stressed-corpus`.

El autor advierte de que las puntuaciones publicadas son "agreement with automatic corpus stress, not verified accuracy": es decir, coincidencia con el estrés anotado automáticamente en el corpus, no precisión verificada por humanos. Además, los mapeos numéricos del corpus de entrenamiento no han pasado una auditoría humana completa de publicación, y esta versión se entrenó con cinco conjuntos candidatos revisados de pasajes reales, dos de los cuales fueron revisados solo por un asistente LLM y no por una persona. No se indican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Normalización de texto escrito lituano a texto hablado acentuado: inserción de marcas de acento (grave, agudo, tilde) como caracteres combinados (U+0300, U+0301, U+0303).
- Expansión de números a palabras con flexión de caso y género (por ejemplo, `6 pagrindines` → `šešiàs pagrindinès`; `2-ą dieną` → `añtrą diẽną`).
- Expansión de numerales grandes y formatos con separador de miles (`8507` → `aštuonì tū́kstančiai penkì šimtaĩ septynì`; `49 979` → `kẽturiasdešimt devýnis tū́kstančius devýnis šimtùs septýniasdešimt devýnerius`).
- Expansión de porcentajes y abreviaturas simples (`5 proc.` → `penkì pròcentus`).
- Conservación del estrés ya presente en la entrada; si la entrada ya es texto hablado, solo añade acentos.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades multimodales: es un modelo text2text de un solo paso.
- No es un modelo de agentes ni de razonamiento multi-paso; el autor propone explícitamente una arquitectura de agente (skill `lt-text-normalizer`) que delega la interpretación contextual a un LLM y usa este modelo solo para acentuar.

## Casos de uso

- Acentuación de texto para TTS en lituano: el modelo recibe frases escritas y devuelve la misma frase con marcas de acento, que pueden alimentar directamente un motor de síntesis de voz que requiera estrés léxico. Es el caso de uso principal declarado por el autor.
- Expansión de números en guiones o textos narrados: en la preparación de locuciones (noticias, audiolibros, avisos), el modelo convierte cifras como `940`, `49 979` o `7 %` en palabras flexionadas, evitando que el TTS lea dígitos de forma incorrecta.
- Preprocesado de textos administrativos o legales para lectura asistida: frases con fechas, porcentajes y numerales pueden normalizarse antes de pasar a un lector de pantalla o a un sistema de voz.
- Integración en pipelines de datos para entrenamiento de TTS: el modelo puede etiquetar automáticamente corpus lituanos con estrés léxico, aunque con la advertencia de que las etiquetas no están auditadas por humanos.
- Evaluación comparativa de modelos pequeños en tareas de normalización: sirve como referencia para medir hasta dónde llega un modelo dedicado de 300M parámetros frente a un LLM general en una tarea de interpretación contextual.
- Componente de un flujo agente: combinado con la skill `lt-text-normalizer` (un LLM normaliza la interpretación de cifras y abreviaturas y este modelo añade el estrés), se puede construir un normalizador completo para lituano.
- Pruebas de robustez de tokenización byte-level: al operar sobre bytes, es útil para experimentos sobre manejo de caracteres combinados y normalización Unicode (el autor desaconseja NFC en texto acentuado porque fusiona marcas en letras precompuestas raras en los datos de entrenamiento).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye una tabla cualitativa de ejemplos en el conjunto de test reservado comparando salida del modelo con la referencia del corpus, con casos que coinciden y casos que difieren (por ejemplo, `septynių̃ pròcentų` frente a `septynì pròcentai`, o `ketverì` frente a `keturì`). No hay métricas agregadas (BLEU, exact match, accuracy) publicadas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 299.637.760 parámetros, en fp32 serían aproximadamente 1,2 GB de pesos; en fp16/bf16, unos 0,6 GB, más el overhead de activaciones y del tokenizador byte-level (las secuencias son más largas que con tokenización subword).
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en cualquier GPU consumer con al menos 4 GB de VRAM en fp16, aunque no hay datos oficiales de latencia.
- Cabe en GPU consumer: sí, por el tamaño de parámetros (299M), siempre que se disponga de memoria suficiente para las secuencias byte-level; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` (ejemplo de uso con `AutoTokenizer` y `T5ForConditionalGeneration` en la model card), `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en los metadatos del Hub). No se mencionan vLLM, llama.cpp, Ollama ni TGI con configuración específica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meldynamics/byt5-small-lt-stress-normalizer | 299.637.760 | no disponible (~2.000 bytes por frase según el autor) | Normalización y acentuación de lituano | cc-by-sa-4.0 | Hugging Face |
| google/byt5-small (modelo base) | ~300M | no disponible | Text2text multilingüe genérico | Apache 2.0 (según el modelo base) | Hugging Face |
| LLM general con skill `lt-text-normalizer` | no disponible | no disponible | Normalización contextual de lituano | no disponible | GitHub / skills.sh |

La comparación con el modelo base es directa: este ajuste hereda la arquitectura y el tamaño de `google/byt5-small` y especializa su salida en lituano acentuado. Frente a un LLM general, el autor señala que la interpretación contextual (casos de numerales, abreviaturas, fechas) queda fuera del alcance estructural de un modelo estrecho de 300M parámetros, por lo que la comparativa de rendimiento no es favorable en esos casos. No se dispone de datos de benchmarks para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Proyecto de sandbox declarado por el autor: no es un normalizador de producción y sus límites son estructurales.
- Las puntuaciones son coincidencia con el estrés automático del corpus, no precisión verificada por humanos.
- Los mapeos numéricos del corpus de entrenamiento no han pasado una auditoría humana completa de publicación.
- Dos de los cinco conjuntos candidatos revisados de pasajes reales fueron revisados solo por un asistente LLM, no por una persona.
- Errores documentados en los ejemplos: selección incorrecta de caso (`septynì pròcentai` frente a `septynių̃ pròcentų`), uso de numeral cardinal en lugar de colectivo (`keturì` frente a `ketverì`) y caso dativo incorrecto en numerales (`devýnis šimtùs kẽturiasdešimt` frente a `devyníems šimtáms kẽturiasdešimčiai`).
- Solo cubre lituano; no hay soporte multilingüe.
- Espera una frase por entrada, hasta unos 2.000 bytes UTF-8; entradas más largas o con varias frases no están contempladas.
- El estrés en la entrada debe expresarse como caracteres combinados (U+0300, U+0301, U+0303); no se recomienda normalización NFC del texto acentuado porque fusiona marcas en letras precompuestas raras en los datos de entrenamiento.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y obliga a compartir derivados bajo la misma licencia; conviene revisar las implicaciones de la cláusula share-alike en productos propietarios.
- Riesgo de alucinación en la expansión de numerales y abreviaturas cuando el contexto no está representado en los datos de entrenamiento; el autor recomienda delegar esa interpretación a un LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Corpus fuente: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Skill de agente `lt-text-normalizer`: https://github.com/MELDYNAMICS/lt-text-normalizer
- Ficha en skills.sh: https://skills.sh/MELDYNAMICS/lt-text-normalizer/lt-text-normalizer
- Ficha en Skills Directory: https://www.skillsdirectory.com/skills/meldynamics-lt-text-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
