# meldynamics/byt5-small-lt-stress-normalizer

## Resumen

byt5-small-lt-stress-normalizer es un modelo de normalizacion de texto en lituano desarrollado por meldynamics, derivado mediante fine-tuning de google/byt5-small. Su funcion es convertir texto escrito estandar en lituano a una forma "hablada" con marcas de acento (grave, aguda y tilde como caracteres combinantes) y con los numerales escritos en palabras, respetando caso y genero. Es, por tanto, un normalizador de texto inverso (ITN) orientado a la generacion de entradas para sintesis de voz (TTS).

El modelo resuelve un problema especifico del lituano: la ortografia estandar no marca el acento lexico, y los sistemas TTS necesitan esa informacion para pronunciar correctamente. Ademas, los numeros y expresiones abreviadas deben expandirse a palabras con la flexion adecuada. El modelo realiza ambas tareas en una sola pasada de seq2seq.

Con 299.637.760 parametros (aproximadamente 300 millones), arquitectura T5 byte-level (ByT5) y licencia CC-BY-SA-4.0, el modelo esta pensado para integrarse en pipelines de TTS en lituano y en tareas de normalizacion de texto previas a la sintesis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (ByT5, tokenizacion a nivel de byte) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, una variante de T5 que opera sobre bytes UTF-8 en lugar de tokens subword, lo que elimina el vocabulario fijo y permite procesar cualquier caracter Unicode, incluidos los caracteres combinantes usados para las marcas de acento. Sobre esa base se ha realizado un fine-tuning supervisado para la tarea de normalizacion de acento y expansion de numeros en lituano.

Los datos de entrenamiento provienen de los datasets meldynamics/lt-stress-normalization-corpus y meldynamics/lt-stressed-corpus. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se empleo decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto seq2seq para normalizacion de texto en lituano.
- Insercion de marcas de acento (grave, aguda, tilde) sobre las vocales lituanas.
- Expansion de numerales escritos en cifras a palabras con la flexion correcta de caso y genero.
- Normalizacion inversa de texto (inverse text normalization, ITN) orientada a TTS.
- Procesamiento byte-level que soporta caracteres combinantes y Unicode arbitrario.
- Uso como paso previo en pipelines de sintesis de voz en lituano.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Sintesis de voz en lituano: el modelo genera la entrada acentuada y con numeros expandidos que necesita un motor TTS para pronunciar correctamente, eliminando la necesidad de un modulo de acentuacion y normalizacion separado.
- Normalizacion de textos legales y administrativos: la evaluacion en el subconjunto de pares legales alcanza un 94,25 % de coincidencia exacta, lo que lo hace adecuado para preprocesar documentos con cifras y fechas antes de su lectura automatizada.
- Lectura automatizada de documentos medicos: el subconjunto de numeros medicos obtiene un 96,95 % de coincidencia exacta, util para convertir informes con dosis y valores numericos a texto hablado.
- Preprocesado de contenidos con importes y precios: el subconjunto de precios de reloj obtiene un 92,37 % de coincidencia exacta, aplicable a la generacion de avisos de voz en comercio electronico.
- Normalizacion de fechas parlamentarias y documentos institucionales: el subconjunto de fechas parlamentarias alcanza un 75,0 % de coincidencia exacta, lo que permite su uso en lectura de actas con revision humana.
- Procesado de pasajes con apellidos y nombres propios: el subconjunto de pasajes con apellidos obtiene un 94,67 % de coincidencia exacta, adecuado para lectura de listados y registros.
- Expansion de numeros en corpus CC0: el subconjunto de frases CC0 alcanza un 85,49 % de coincidencia exacta, util para normalizar textos de dominio publico antes de su sintesis.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor del modelo en el model-index de la model card. Las etiquetas no estan verificadas completamente por una persona y las metricas de precision de palabras se basan en etiquetas automaticas.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Acento lituano | Corpus test split (config default) | Exact sentence match (%) | 95,42 |
| Acento lituano | Corpus test split (config default) | Words with right stress and spelling (%) | 99,61 |
| Lectura de numeros y acento | Written numbers (config itn_eval) | Exact sentence match (%) | 78,65 |
| Lectura de numeros y acento | Written numbers (config itn_eval) | Words with right stress and spelling (%) | 98,67 |
| Lectura de numeros y acento | Real sentences: apie amounts (14 filas) | Exact sentence match (%) | 92,86 |
| Lectura de numeros y acento | Real sentences: cc0 sentences (193 filas) | Exact sentence match (%) | 85,49 |
| Lectura de numeros y acento | Real sentences: clock price (511 filas) | Exact sentence match (%) | 92,37 |
| Lectura de numeros y acento | Real sentences: legal pairs (174 filas) | Exact sentence match (%) | 94,25 |
| Lectura de numeros y acento | Real sentences: large quantity (274 filas) | Exact sentence match (%) | 80,29 |
| Lectura de numeros y acento | Real sentences: liepa numbers (197 filas) | Exact sentence match (%) | 93,4 |
| Lectura de numeros y acento | Real sentences: medical numbers (197 filas) | Exact sentence match (%) | 96,95 |
| Lectura de numeros y acento | Real sentences: parliament dates (140 filas) | Exact sentence match (%) | 75,0 |
| Lectura de numeros y acento | Real sentences: surname passages (150 filas) | Exact sentence match (%) | 94,67 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB para los 299,6 millones de parametros, mas el overhead de activaciones y del tokenizador byte-level.
- En fp16 o bf16: aproximadamente 600 MB de pesos, mas overhead, lo que permite ejecucion en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para lotes grandes o despliegue en produccion, A10, L4 o A100 ofrecen mayor margen.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: transformers (pipeline text2text-generation), text-generation-inference (el modelo esta marcado como endpoints_compatible) y servidores compatibles con la API de transformers. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de normalizacion de acento lituano con los que establecer una comparativa cuantitativa. La comparativa con alternativas como otros modelos ByT5 ajustados o modelos TTS especificos de lituano queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| byt5-small-lt-stress-normalizer | 299.637.760 | no disponible | cc-by-sa-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas declaradas por el autor no estan verificadas completamente por personas: las etiquetas de exact sentence match no han sido revisadas manualmente y las de precision de palabras se basan en etiquetas automaticas.
- El rendimiento cae en subconjuntos especificos: 75,0 % de coincidencia exacta en fechas parlamentarias y 80,29 % en grandes cantidades, lo que indica mayor riesgo de error en esos dominios.
- El modelo solo soporta lituano; no hay evidencia de generalizacion a otros idiomas.
- Riesgo de alucinacion en la expansion de numeros y en la asignacion de acentos en palabras ambiguas o poco frecuentes.
- La licencia CC-BY-SA-4.0 es compartir igual: el uso comercial esta permitido, pero las obras derivadas deben distribuirse bajo la misma licencia y con atribucion.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- El tamaño del repositorio (3,6 GB) es considerablemente mayor que el de los pesos (aproximadamente 1,2 GB en fp32), lo que sugiere la presencia de artefactos adicionales en el repositorio.
- Para produccion en TTS se recomienda revision humana o validacion automatica en dominios con numeros y fechas.

## Enlaces

- Hugging Face: https://huggingface.co/meldynamics/byt5-small-lt-stress-normalizer
- Modelo base: https://huggingface.co/google/byt5-small
- Dataset de normalizacion: https://huggingface.co/datasets/meldynamics/lt-stress-normalization-corpus
- Dataset de texto acentuado: https://huggingface.co/datasets/meldynamics/lt-stressed-corpus
- Paper de referencia (arxiv:2105.13626): https://arxiv.org/abs/2105.13626
