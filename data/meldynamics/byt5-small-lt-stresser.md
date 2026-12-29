# meldynamics/byt5-small-lt-stresser

## Resumen

ByT5-small Lithuanian stresser es un modelo de generación de texto a texto derivado de `google/byt5-small` (un transformer encoder-decoder basado en bytes) y afinado por el usuario meldynamics para una tarea muy concreta: añadir marcas de acentuación (grave, aguda y tilde como caracteres combinantes) al texto lituano que ya está escrito en palabras. No lee números ni cifras: los dígitos se copian sin cambios y quedan sin acentuar, lo que limita su uso directo en textos con cifras a menos que se combinen con el modelo hermano `byt5-small-lt-stress-normalizer` o con un paso previo de expansión de números a palabras.

El modelo cuenta con 299.637.760 parámetros y un repositorio de 1,2 GB, y se publica bajo licencia CC-BY-SA-4.0. El autor lo describe explícitamente como un proyecto de sandbox y no como un sistema de producción, y advierte de que las puntuaciones de evaluación miden la concordancia con etiquetas de acentuación mayoritariamente automáticas y no una precisión verificada por personas.

Su relevancia actual es acotada pero clara para pipelines de texto a voz (TTS) en lituano: la acentuación correcta del lituano es necesaria para una síntesis de voz natural, y este modelo ofrece una alternativa pequeña (300 M de parámetros) frente a modelos de acentuación basados en BERT o léxicos curados, con un rendimiento competitivo en los test sets públicos del toolkit Kirtis según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, basado en bytes), derivado de `google/byt5-small` |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta aproximadamente 2.000 bytes UTF-8 por frase de entrada (límite práctico indicado por el autor); longitud máxima de secuencia del modelo base no especificada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Lituano (`lt`) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo (*full fine-tune*) de `google/byt5-small`, un transformer encoder-decoder que opera sobre bytes en lugar de tokens subword. El ajuste se realizó durante 3 épocas con AdamW (learning rate 3e-4, sin weight decay), 1.000 pasos de warmup seguidos de decaimiento lineal, autocast en bf16 y una única GPU RTX 4090. El checkpoint publicado corresponde al paso 28.000, seleccionado entre dos semillas (la elegida fue 20261018) por obtener más frases exactas en las dos particiones de validación; los resultados de test no se usaron para la selección.

Los datos de entrenamiento proceden del dataset `meldynamics/lt-stress-normalization-corpus` y suman 499.001 filas por época (se descartaron 12 filas de más de 2.048 bytes). La composición por época es: 355.360 pares del corpus, 93.866 palabras y nombres nuevos (los difíciles repetidos tres veces), 26.648 homógrafos (cuatro veces cada uno), 17.033 números, horas y precios sintéticos escritos en palabras y 6.106 pasajes reales con números escritos en palabras. Las filas de números usan su forma en palabras como entrada, y se excluyeron las filas del corpus cuya entrada contiene un número escrito. El autor advierte de que la mayoría de las frases de entrenamiento añadidas fuera del corpus no fueron revisadas por una persona, sino por un asistente LLM y en algunos casos solo por muestreo.

## Capacidades

- Acentuación de texto lituano ya escrito en palabras mediante marcas combinantes U+0300 (grave), U+0301 (aguda) y U+0303 (tilde); la normalización NFC de la salida fusiona algunas de ellas en letras precompuestas.
- Respeto de la acentuación ya presente en la entrada: si el texto de entrada ya trae marcas, el modelo las conserva.
- Procesamiento de mayúsculas: acentúa también textos en mayúsculas (por ejemplo, `LIETUVOS RESPUBLIKOS SEIMAS`).
- Aplicación a nivel de frase: espera una frase por entrada, de hasta unos 2.000 bytes UTF-8.
- Generación determinista recomendada (greedy, `num_beams=1`, `do_sample=False`) según el ejemplo de uso del autor.
- No lee números ni cifras: los dígitos se copian sin cambios y sin acentuar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni otras lenguas distintas del lituano.

## Casos de uso

- Preparación de texto para TTS en lituano: el modelo inserta las marcas de acentuación que un sintetizador de voz necesita para pronunciar correctamente palabras ambiguas y homógrafos; al ser un modelo de 300 M de parámetros, puede ejecutarse junto al pipeline de TTS sin requerir infraestructura GPU grande.
- Normalización previa de guiones y subtítulos: para textos ya en palabras (guiones, transcripciones, subtítulos), el modelo añade la acentuación en una sola pasada por frase, con un límite práctico de 2.000 bytes por entrada.
- Etiquetado de corpus lituanos: puede usarse para preanotar automáticamente la acentuación de textos nuevos antes de una revisión humana, aprovechando su salida en formato de caracteres combinantes.
- Evaluación comparativa de acentuadores: el autor publica evaluaciones frente a los modelos públicos Kirtis v1/v2, Banano y LitLat sobre los mismos conjuntos, por lo que sirve como referencia reproducible en experimentos de acentuación lituana.
- Integración en un agente LLM con la skill `lt-text-normalizer`: cuando el texto contiene cifras o abreviaturas, un agente expande primero los números a palabras y después este modelo añade la acentuación; el autor documenta esta combinación como el flujo previsto para textos con números.
- Investigación sobre modelos basados en bytes: al derivar de ByT5, es un caso de estudio para evaluar hasta dónde llega un ajuste completo de un modelo byte-level pequeño en una tarea morfológica y ortográfica concreta del lituano.
- Procesamiento por lotes de frases cortas: el ejemplo de uso del autor emplea `batch_decode` sobre un lote de frases, adecuado para preprocesar grandes volúmenes de frases independientes en una GPU consumer.

## Benchmarks y rendimiento

Los datos de evaluación provienen del autor y miden la concordancia con etiquetas de acentuación mayoritariamente automáticas, no precisión verificada por personas. La métrica de las particiones propias es frase completa exacta, sensible a mayúsculas y minúsculas.

Particiones propias retenidas (ninguna frase o documento evaluado se usó en entrenamiento):

| Particion | Filas | Este modelo | Otra semilla (no publicada) |
|---|---:|---:|---:|
| Validación | 21.249 | 93,67 % | 93,48 % |
| Test | 21.225 | 95,36 % | 95,01 % |
| Validación, frases con números en palabras | 403 | 343 | 348 |
| Test, frases con números en palabras | 374 | 341 | 333 |

Comparativa con modelos públicos de acentuación (medida el 29 de diciembre de 2026; misma entrada sin acentuar en palabras; solo se puntúa la acentuación, ignorando mayúsculas):

| Test | Elementos | Stress-only ByT5 | Combined ByT5 | Kirtis v2 | Kirtis v1 | Banano v2 + léxico | Banano v2 | Banano v1 | LitLat |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Corpus Kirtis test, palabras (a) | 80.222 | 99,89 % | 99,90 % | 99,61 % | 99,61 % | 99,91 % | 98,01 % | 73,20 % | 92,19 % |
| Frases curadas Kirtis, palabras | 203 | 199 | 200 | 200 | 200 | 200 | 202 | 154 | 199 |
| Frases complejas Kirtis, palabras | 50 | 49 | 49 | 49 | 49 | 49 | 49 | 39 | 46 |
| Palabras difíciles Kirtis, palabras | 61 | 57 | 57 | 57 | 57 | 57 | 58 | 41 | 52 |
| Pares mínimos Kirtis | 42 | 38 | 36 | 38 | 38 | 35 | 38 | 4 | 23 |

La tabla de test propios del proyecto aparece truncada en la información disponible y no puede reproducirse completa. Según el autor, sobre texto ya en palabras este modelo y el combinado están aproximadamente a la par, y este solo va por delante en frases con números escritos en palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 299.637.760 parámetros y el repositorio ocupa 1,2 GB, por lo que en pesos fp32 serían unos 1,2 GB y en bf16/fp16 aproximadamente la mitad, pero el autor no publica medidas de VRAM.
- GPU empleada en el entrenamiento: una única RTX 4090 (según la receta del autor).
- GPU recomendadas: no disponibles explícitamente; por tamaño, el modelo es apto para GPUs consumer de gama media-alta y superiores, aunque el autor no lo documenta.
- Cabe en GPU consumer: sí, según el tamaño del modelo y la receta de entrenamiento en una RTX 4090; no se detallan otras GPU concretas.
- Opciones de despliegue: transformers (ejemplo incluido con `AutoTokenizer` y `T5ForConditionalGeneration`), text-generation-inference según las etiquetas del Hub, y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acentuacion lituana (corpus Kirtis test, palabras) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| byt5-small-lt-stresser (este) | 299.637.760 | hasta ~2.000 bytes por frase | 99,89 % | CC-BY-SA-4.0 | Hugging Face |
| byt5-small-lt-stress-normalizer | no disponible | hasta ~2.000 bytes por frase | 99,90 % | no disponible en la información | Hugging Face |
| Algimantas/kirtis-v2 | no disponible | no disponible | 99,61 % | no disponible en la información | Hugging Face |
| Algimantas/kirtis-v1 | no disponible | no disponible | 99,61 % | no disponible en la información | Hugging Face |
| kristijonas/banano-kirtis-v2 | no disponible | no disponible | 98,01 % (99,91 % con léxico) | no disponible en la información | Hugging Face |
| kristijonas/banano-kirtis (v1) | no disponible | no disponible | 73,20 % | no disponible en la información | Hugging Face |
| alexbalandi/litlat-bert-lithuanian-accentuator | no disponible | no disponible | 92,19 % | no disponible en la información | Hugging Face |

Los datos de contexto, parámetros y licencia de los modelos comparados no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de sandbox: el propio autor lo describe como un experimento y no como un sistema de producción.
- Etiquetas no verificadas: las puntuaciones miden concordancia con etiquetas de acentuación mayoritariamente automáticas, no precisión verificada por personas; la mayoría de las frases añadidas fuera del corpus no fueron revisadas humanamente (un asistente LLM las revisó, algunas solo por muestreo).
- No lee números: los dígitos se copian sin cambios y quedan sin acentuar; para textos con cifras hace falta el modelo combinado o un paso previo de expansión a palabras.
- Límite de longitud: espera una frase por entrada, de hasta unos 2.000 bytes UTF-8; no se documenta comportamiento en documentos largos.
- Formato de salida: las marcas de acentuación son caracteres combinantes (U+0300, U+0301, U+0303) y la normalización NFC de la salida fusiona algunas en letras precompuestas, lo que puede afectar a comparaciones exactas si no se normaliza.
- Solo lituano: no se documenta soporte de otras lenguas.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribución y con obligación de compartir igual (share-alike) las obras derivadas; esto puede condicionar la integración en productos propietarios.
- Sin datos de cuantización, latencia, throughput ni VRAM publicados, lo que dificulta planificar el despliegue en producción.
- Riesgo de alucinación en acentuación de palabras poco frecuentes o nombres propios, dado que el entrenamiento incluye palabras y nombres nuevos con solo revisión automática en su mayoría.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta y fue actualizado el 29 de diciembre de 2026; la validación comunitaria es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stresser
- Modelo combinado hermano: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Skill de agente `lt-text-normalizer`: https://github.com/MELDYNAMICS/lt-text-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Modelo base: https://huggingface.co/google/byt5-small
- Modelos comparados: https://huggingface.co/Algimantas/kirtis-v2, https://huggingface.co/Algimantas/kirtis-v1, https://huggingface.co/kristijonas/banano-kirtis-v2, https://huggingface.co/kristijonas/banano-kirtis, https://huggingface.co/alexbalandi/litlat-bert-lithuanian-accentuator
