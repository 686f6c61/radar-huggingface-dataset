# meldynamics/byt5-small-lt-stresser

## Resumen

byt5-small-lt-stresser es un modelo de generacion de texto especializado en una unica tarea: anadir marcas de acentuacion (grave, aguda y tilde como caracteres combinantes U+0300, U+0301 y U+0303) a texto en lituano que ya esta escrito en palabras. Lo desarrolla meldynamics como un experimento ("sandbox project") para medir hasta donde puede llegar un modelo pequeno y dedicado frente a modelos de proposito general o sistemas basados en lexico.

Se trata de un ajuste fino completo de google/byt5-small, un transformer encoder-decoder byte-level de 299.637.760 parametros, con una longitud de contexto de hasta aproximadamente 2.000 bytes UTF-8 por oracion. No lee numeros: los digitos se copian sin cambios y sin accento, por lo que funciona solo con texto ya normalizado a palabras.

Su relevancia practica esta en la sintesis de voz (TTS) en lituano: la acentuacion correcta es necesaria para una pronunciacion adecuada, y el modelo permite anadirla de forma automatica sobre corpus existentes con una tasa declarada de coincidencia exacta de oracion del 95,36% en el split de test del corpus de evaluacion. Es un modelo de специальная tarea, con licencia CC BY-SA 4.0 y distribucion en formato safetensors dentro del ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5, T5ForConditionalGeneration) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta aproximadamente 2.000 bytes UTF-8 por oracion (1 oracion por entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, un T5 en el que las entradas y salidas son tokens byte-level, lo que permite procesar lituano con todos sus caracteres diacriticos sin depender de un vocabulario subword especifico. El ajuste es completo (full fine-tune) durante 3 epocas con AdamW (learning rate 3e-4, sin weight decay), 1.000 pasos de warmup seguidos de decaimiento lineal, autocast bf16 y una unica RTX 4090. El checkpoint seleccionado es el del paso 28.000, elegido de entre dos semillas (20261018 y otra no publicada) por un mayor numero de oraciones exactas en los dos conjuntos de validacion combinados; las puntuaciones de test no se usaron para la seleccion.

Los datos de entrenamiento son 499.001 filas por epoca del dataset meldynamics/lt-stress-normalization-corpus (se descartaron 12 filas de mas de 2.048 bytes). La composicion es: 355.360 pares de corpus, 93.866 palabras y nombres nuevos (las palabras dificiles triplicadas), 26.648 homografos (cuadruplicados), 17.033 numeros, horas y precios sinteticos ya en palabras y 6.106 pasajes reales con numeros tambien escritos en palabras. Las filas de numeros usan su texto en palabras como entrada y se excluyen las filas de corpus cuya entrada contiene un numero escrito en digitos. La model card indica que la mayoria de las oraciones anadidas fuera del corpus no fueron revisadas por una persona, sino por un asistente LLM, en algunos casos solo por muestreo.

## Capacidades

- Acentuacion automatica de texto lituano en palabras: inserta marcas combinantes de grave, aguda y tilde (U+0300, U+0301, U+0303).
- Respeta el acento ya presente en la entrada cuando se le suministra texto parcialmente acentuado.
- Preserva mayusculas: el ejemplo "LIETUVOS RESPUBLIKOS SEIMAS" se devuelve acentuado en mayusculas.
- Tarea de generacion condicionada (text-to-text): entrada de una oracion, salida de la misma oracion acentuada.
- No realiza normalizacion de numeros: los digitos se copian tal cual y sin acento.
- No se documentan capacidades de codigo, matematicas, vision, tool calling, agentes ni razonamiento multiturno.
- Soporte linguistico limitado al lituano (etiqueta de idioma lt).

## Casos de uso

- Preparacion de corpus para TTS en lituano: el modelo acentua cada oracion antes de entregarla a un motor de sintesis, lo que permite obtener pronunciacion correcta en corpus existentes sin anotacion manual. Es adecuado porque su tarea es exactamente esa y procesa oraciones de forma independiente en lotes.
- Enriquecimiento de transcripciones de habla (LIEPA): la model card reporta un 96,63% de palabras con acento correcto sobre 21.253 palabras de transcripciones de LIEPA, por lo que encaja en pipelines de transcripcion donde hay que recuperar la acentuacion perdida en el texto plano.
- Desambiguacion de homografos en edicion de texto: el modelo acierta el 98,24% de 5.448 homografos de un conjunto separado, util para resaltadores, correctores o diccionarios que necesitan distinguir formas escritas igual pero acentuadas de forma distinta.
- Generacion de material didactico de lituano: permite acentuar listas de vocabulario, frases de ejemplo y ejercicios de pronunciacion de forma masiva antes de su revision humana.
- Limpieza previa de texto para busqueda o indexacion linguistica: al normalizar el acento se pueden generar variantes acentuadas para indexar frente a consultas escritas con o sin diacriticos.
- Integracion como paso previo a un sistema mixto con agente LLM: combinado con la skill lt-text-normalizer (que escribe numeros y abreviaturas con letras), se puede acentuar texto que originalmente contiene digitos. La model card recomienda esa combinacion o, alternativamente, el modelo byt5-small-lt-stress-normalizer, que hace las dos cosas en un solo paso.
- Evaluacion comparativa de modelos de acentuacion lituana: sirve como referencia reproducible para medir modelos de acento en los mismos conjuntos de test publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card. La propia model card advierte de que las etiquetas son en su mayoria automaticas y no verificadas por una persona, por lo que las cifras miden coincidencia con etiquetas, no exactitud verificada.

| Test | Metrica | Resultado |
|---|---|---:|
| Corpus test split (21.225 oraciones) | Coincidencia exacta de oracion, % | 95,36 |
| Corpus test split | Palabras con acento y ortografia correctos, % | 99,6 |
| Nueve conjuntos candidatos, entrada con numeros en palabras (1.850 oraciones) | Oraciones con todos los acentos correctos, ignorando mayusculas, % | 96,54 |

Resultados adicionales reportados en el texto de la model card:

| Test | Resultado |
|---|---:|
| Split de validacion (21.249 filas), oracion exacta sensible a mayusculas | 93,67% |
| Split de test (21.225 filas), oracion exacta sensible a mayusculas | 95,36% |
| Split de validacion, oraciones con numeros en palabras | 343 de 403 |
| Split de test, oraciones con numeros en palabras | 341 de 374 |
| Transcripciones de habla LIEPA, palabras | 96,63% de 21.253 |
| Homografos, conjunto separado | 98,24% de 5.448 |
| Palabras nuevas dificiles, sin palabra relacionada en entrenamiento | 176 de 330 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 299.637.760 parametros en bf16 los pesos ocupan aproximadamente 600 MB, y en fp32 aproximadamente 1,2 GB (estimacion por tamano de parametros; el dato no lo da el autor).
- GPU recomendada: el autor entreno el modelo en una RTX 4090, por lo que es un modelo que cabe holgadamente en GPU consumer.
- GPU consumer: por tamano de pesos, cabe en cualquier GPU con 4 GB o mas de VRAM, aunque el dato de VRAM exacta no esta publicado.
- Opciones de despliegue: transformers (T5ForConditionalGeneration con AutoTokenizer), text-generation-inference y endpoints compatibles segun las etiquetas del repositorio. No se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.
- Tamano del repositorio: 1,2 GB.

## Comparativa con modelos similares

La model card menciona una comparacion con modelos publicos de acento lituano, pero la informacion disponible esta truncada en el momento de redactar esta ficha. Los datos explicitos que aparecen son: frente a modelos publicos de acento esta "a la par" en homografos, por delante en transcripciones de LIEPA y palabras nuevas, y por detras de Banano v2 con su lexico en el test del corpus de origen. No se dispone de la tabla completa.

| Modelo | Tarea | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| meldynamics/byt5-small-lt-stresser | Acentuacion de lituano en palabras | 299.637.760 | aproximadamente 2.000 bytes UTF-8 | cc-by-sa-4.0 | No normaliza numeros |
| meldynamics/byt5-small-lt-stress-normalizer | Acentuacion y normalizacion de numeros | no disponible | no disponible | no disponible | A la par en texto ya en palabras; mejor en oraciones con numeros |
| Banano v2 con su lexico | Acentuacion de lituano | no disponible | no disponible | no disponible | Por delante de este modelo en el test del corpus de origen |

## Limitaciones y advertencias

- No lee numeros: los digitos se copian sin cambios y quedan sin acento. Para texto con digitos hay que usar el modelo combinado byt5-small-lt-stress-normalizer o normalizar los numeros a palabras antes.
- Las etiquetas de evaluacion son en su mayoria automaticas y no verificadas por una persona; las cifras de 95,36% y 99,6% indican coincidencia con etiquetas, no exactitud certificada.
- El propio autor lo califica como proyecto sandbox, no como sistema de produccion, y advierte de que la mayoria de las oraciones de entrenamiento anadidas fuera del corpus no fueron revisadas por humanos, sino por un asistente LLM, algunas solo por muestreo.
- En palabras nuevas dificiles sin palabra relacionada en entrenamiento, el resultado es de 176 aciertos de 330 casos, es decir, un margen de error apreciable en vocabulario no visto.
- El modelo espera una sola oracion por entrada, de hasta unos 2.000 bytes UTF-8; no esta pensado para documentos largos.
- Las marcas de acento se emiten como caracteres combinantes; la normalizacion NFC de la salida fusiona algunas en letras precompuestas, lo que puede requerir controles de normalizacion en el pipeline.
- La licencia CC BY-SA 4.0 es copyleft: las obras derivadas deben mantener la misma licencia y requiere atribucion; conviene revisar el cumplimiento legal antes de uso comercial.
- No se documentan sesgos conocidos, latencias, cuantizaciones probadas ni comportamientos en otros idiomas distintos del lituano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stresser
- Modelo combinado: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Dataset de entrenamiento: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Dataset de corpus acentuado: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Skill de normalizacion para agentes: https://github.com/MELDYNAMICS/lt-text-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
- Referencia arXiv etiquetada en el repositorio: arxiv:2105.13626
