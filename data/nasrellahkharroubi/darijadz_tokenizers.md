# nasrellahkharroubi/DarijaDz_Tokenizers

## Resumen

DarijaDz Tokenizers es un conjunto de tokenizadores subword entrenados sobre el corpus DarijaDZ, una coleccion de comentarios de YouTube en darija argelina (codigo de idioma `arq`), desarrollado por el usuario de Hugging Face nasrellahkharroubi. No es un modelo de lenguaje, sino un artefacto de tokenizacion pensado para reutilizar en tareas de NLP y preentrenamiento de modelos de lenguaje en darija argelina, un idioma de bajos recursos que mezcla escritura arabe, arabizi (transliteracion latina) y frances dentro de un mismo documento.

El repositorio publica tres familias de algoritmos (SentencePiece Unigram, WordPiece y BPE byte-level) en cinco tamanos de vocabulario cada una (1K, 5K, 10K, 20K y 30K), lo que permite comparar el comportamiento de cada esquema de segmentacion sobre el mismo corpus. La variante Unigram admite regularizacion de subwords (Subword Regularization, Kudo 2018) mediante muestreo en tiempo de codificacion.

Su relevancia actual reside en que la darija argelina carece de tokenizadores especificos bien evaluados, y este paquete incluye una evaluacion reproducible sobre un conjunto de 1.926 documentos reservados con metricas de factor de compresion, fertilidad y errores de ida y vuelta. El repositorio es de licencia MIT y su tamano es practicamente nulo (0,0 GB), por lo que se distribuye como ficheros de configuracion y vocabulario, no como pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizadores subword: SentencePiece Unigram, WordPiece (estilo BERT con prefijo `##`) y BPE byte-level (estilo GPT-2/RoBERTa) |
| Parametros totales | No aplica (no es un modelo neuronal; no disponible como conteo de parametros) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | `arq` (darija argelina) y `ar` (arabe) |
| Licencia | MIT |
| Formato de pesos | Ficheros de tokenizador: `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `vocab.json`, `merges.txt` y, para Unigram, `unigram_N.model` y `unigram_N.vocab` |

## Arquitectura y entrenamiento

Se ofrecen tres algoritmos de segmentacion distintos, todos entrenados sobre el corpus completo DarijaDZ (comentarios de YouTube en darija argelina) en cinco tamanos de vocabulario: 1.000, 5.000, 10.000, 20.000 y 30.000 piezas. SentencePiece Unigram es agnostico al sistema de escritura, tiene byte-fallback activado y no asume una pre-tokenizacion por espacios, algo relevante porque en un mismo documento coexisten arabe, arabizi y frances. La variante Unigram + Subword Regularization no es un artefacto entrenado por separado: es el mismo modelo Unigram muestreado en tiempo de codificacion (Kudo 2018, seccion 4) en lugar de decodificado de forma determinista con Viterbi.

WordPiece sigue el esquema de BERT con piezas de continuacion `##` y se implementa con la libreria `tokenizers` de Hugging Face, no con el modo WordPiece de SentencePiece. El BPE byte-level sigue el esquema de GPT-2/RoBERTa y no produce OOV por construccion. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de regularizacion adicionales; esa informacion no esta disponible.

## Capacidades

- Segmentacion de texto en subwords para darija argelina y arabe, con manejo de mezcla de escrituras arabe, arabizi y frances en un mismo documento.
- Codificacion y decodificacion determinista mediante `AutoTokenizer.from_pretrained(...)` en las tres familias y los cinco tamanos de vocabulario.
- Regularizacion de subwords en la variante Unigram mediante `enable_sampling=True`, `alpha` y `nbest_size` con la API nativa de `sentencepiece` (no disponible a traves del port en Rust de `tokenizers`/`AutoTokenizer`).
- BPE byte-level sin tokens fuera de vocabulario (OOV) por construccion.
- WordPiece con token especial `[NEWLINE]` ya registrado en todos los vocabularios para mitigar la perdida de saltos de linea.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni modo de razonamiento: no es un modelo generativo.

## Casos de uso

- Preprocesado de pipelines de NLP en darija argelina: tokenizar comentarios y texto informal de redes sociales antes de entrenar clasificadores de sentimiento o topicos, con la opcion de elegir el tamano de vocabulario que mejor equilibre compresion y numero de piezas.
- Preentrenamiento de modelos de lenguaje en darija: usar el tokenizador Unigram o BPE de 20K o 30K como capa de entrada de un LM desde cero, aprovechando que el corpus incluye mezcla de arabe, arabizi y frances.
- Comparacion experimental de esquemas de tokenizacion: el repositorio permite reproducir con un mismo conjunto de 1.926 documentos reservados las metricas de factor de compresion, fertilidad y errores de ida y vuelta entre Unigram, WordPiece y BPE.
- Aumento de datos mediante Subword Regularization: en tareas de clasificacion o traduccion con pocos datos, muestrear segmentaciones alternativas del mismo texto con `enable_sampling=True` actua como regularizacion del tokenizador.
- Normalizacion y medicion de vocabulario en corpus de baja recursos: calcular la fertilidad (tokens por palabra separada por espacios) para decidir el tamano de vocabulario adecuado antes de fijar el presupuesto de secuencia de un modelo.
- Integracion en herramientas de analisis de YouTube o redes sociales: tokenizar comentarios multilingues de forma rapida con `AutoTokenizer` y ficheros `tokenizer.json` autocontenidos, sin dependencias de modelos pesados.
- Base para tokenizadores de dominio en variedades del arabe magrebi: reutilizar los vocabularios de 10K o 20K como punto de partida para ajustar sobre un corpus propio de darija, marroqui u otras variedades.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto reservado de 1.926 documentos (excluidos del entrenamiento), identico para todos los tokenizadores. CF (factor de compresion): menor es mejor. Fertilidad: tokens por palabra separada por espacios, menor es mejor. Errores de ida y vuelta: casos en que `decode(encode(texto)) != texto` sobre los 1.926 documentos.

| Tokenizador | Vocab | CF | Fertilidad | Errores ida y vuelta |
|---|---:|---:|---:|---:|
| Unigram | 1.000 | 0,5595 | 2,8753 | 0 |
| Unigram + SR | 1.000 | 0,7374 | 3,8230 | 0 |
| WordPiece | 1.000 | 0,8105 | 4,2118 | 78 |
| BPE | 1.000 | 0,5278 | 2,7390 | 0 |
| Unigram | 5.000 | 0,3594 | 1,9198 | 0 |
| Unigram + SR | 5.000 | 0,6086 | 3,1821 | 0 |
| WordPiece | 5.000 | 0,8105 | 4,2118 | 78 |
| BPE | 5.000 | 0,4089 | 2,1727 | 0 |
| Unigram | 10.000 | 0,3181 | 1,7127 | 0 |
| Unigram + SR | 10.000 | 0,5730 | 3,0289 | 0 |
| WordPiece | 10.000 | 0,8105 | 4,2118 | 78 |
| BPE | 10.000 | 0,3736 | 2,0046 | 0 |
| Unigram | 20.000 | 0,2868 | 1,5417 | 0 |
| Unigram + SR | 20.000 | 0,5477 | 2,8894 | 0 |
| WordPiece | 20.000 | 0,3125 | 1,6637 | 78 |
| BPE | 20.000 | 0,3429 | 1,8552 | 0 |
| Unigram | 30.000 | 0,2715 | 1,4633 | 0 |
| Unigram + SR | 30.000 | 0,5365 | 2,8125 | 0 |
| WordPiece | 30.000 | 0,2784 | 1,4805 | 78 |
| BPE | 30.000 | 0,3244 | 1,7677 | 0 |

Observaciones derivadas de la tabla: Unigram obtiene el mejor CF en todos los tamanos excepto en 1.000 y 5.000, donde BPE byte-level es ligeramente mejor; WordPiece muestra valores identicos en 1K, 5K y 10K (CF 0,8105, fertilidad 4,2118), lo que sugiere que su vocabulario efectivo no cambia en ese rango. Los 78 errores de ida y vuelta de WordPiece corresponden a documentos con un espacio adyacente a un salto de linea.

## Requisitos de hardware

- No requiere GPU: son ficheros de tokenizador de tamano practicamente nulo (0,0 GB en el repositorio).
- Funciona en CPU, incluso en entornos con poca memoria, al ser procesamiento de cadenas y tablas de vocabulario.
- No requiere cuantizacion ni formatos de pesos especiales; los ficheros `tokenizer.json` son autocontenidos para WordPiece y BPE.
- Despliegue posible con la libreria `tokenizers` de Hugging Face, `transformers` (`AutoTokenizer`), `sentencepiece` (necesaria para la variante con Subword Regularization y para leer los ficheros `.model`/`.vocab` sin conversion) y cualquier framework que consuma `tokenizer.json`.
- No aplican opciones como vLLM, llama.cpp, Ollama o TGI, porque no hay pesos de modelo que servir.
- Latencia y throughput: no disponibles de forma explicita; el coste dominante es el de codificacion/decodificacion de cadenas en CPU, sin datos medidos publicados.

## Comparativa con modelos similares

No se han publicado comparaciones frente a otros tokenizadores de darija en la informacion disponible. La comparativa interna entre los propios tokenizadores del repositorio es la siguiente:

| Criterio | Unigram (SentencePiece) | WordPiece (HF tokenizers) | BPE byte-level |
|---|---|---|---|
| Manejo de escritura mixta | Agnostico al script, con byte-fallback y sin asuncion de espacios | Pre-tokenizador `WhitespaceSplit` | Byte-level, sin OOV |
| Regularizacion de subwords | Si, con muestreo (requiere API `sentencepiece`) | No | No |
| Ida y vuelta con saltos de linea | Sin errores | 78 errores en 1.926 documentos (requiere envoltorio con `[NEWLINE]`) | Sin errores |
| Mejor CF a 30K | 0,2715 | 0,2784 | 0,3244 |
| Mejor CF a 1K | 0,5595 | 0,8105 | 0,5278 |
| Licencia | MIT | MIT | MIT |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene ventana de contexto; cualquier expectativa de inferencia generativa es incorrecta.
- WordPiece colapsa los saltos de linea en espacios al decodificar, porque `WhitespaceSplit` trata `\n` como espacio. Requiere el envoltorio con el token especial `[NEWLINE]` descrito en la model card para textos multilinea.
- Incluso con ese envoltorio, un espacio real inmediatamente adyacente a un salto de linea puede perderse en la ida y vuelta; la solucion completa exigiria un esquema byte-level.
- La regularizacion de subwords de Unigram no esta disponible a traves de `AutoTokenizer` ni del port en Rust de `tokenizers`: hay que usar la API nativa de `sentencepiece` con los ficheros `.model`.
- El corpus de entrenamiento son comentarios de YouTube, por lo que el vocabulario refleja el registro informal de esa fuente y puede no cubrir texto formal, administrativo o tecnico en darija.
- Los valores de WordPiece son identicos en 1K, 5K y 10K, lo que indica que el vocabulario efectivo no crece en ese rango; conviene verificar el comportamiento antes de usarlo en produccion con vocabularios pequenos.
- La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de limpieza; esa informacion no esta disponible.
- Licencia MIT: permite uso comercial y modificacion, pero no se ofrece ninguna garantia sobre el rendimiento en dominios distintos al de los comentarios de YouTube.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia externa de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nasrellahkharroubi/DarijaDz_Tokenizers
- Dataset asociado: https://huggingface.co/datasets/nasrellahkharroubi/DarijaDz
- Paper de referencia de Subword Regularization (Kudo 2018), citado en la model card: no disponible como enlace directo en la informacion proporcionada
