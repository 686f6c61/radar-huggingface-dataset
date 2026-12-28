# Helsinki-NLP/opus-mt-bcl-de

## Resumen

opus-mt-bcl-de es un modelo de traduccion automatica neuronal desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS-MT. Traduce del bcl (bicolano, una lengua filipina) al aleman y forma parte de la coleccion de modelos de traduccion entrenados sobre el corpus OPUS, disenados para cubrir combinaciones linguisticas con pocos recursos.

El modelo emplea una arquitectura transformer-align (seq2seq con atencion) implementada en la libreria Marian, con preprocesamiento basado en normalizacion y tokenizacion SentencePiece. Esta pensado como un sistema de traduccion especializado y ligero, no como un modelo generativo de proposito general: resuelve una unica direccion de traduccion (bcl a de) de forma directa.

Es relevante porque ofrece una combinacion de idiomas de bajos recursos bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados. El repositorio ocupa aproximadamente 0,9 GB y se publico en marzo de 2022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq con atencion), implementado en Marian |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bcl (origen) y de (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (libreria transformers); pesos originales en zip |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-align de Marian: un encoder-decoder con mecanismo de atencion entrenado especificamente para traduccion automatica. El preprocesamiento combina normalizacion de texto y segmentacion con SentencePiece, conforme al pipeline habitual de OPUS-MT.

El entrenamiento se realizo sobre el dataset OPUS, un agregado de corpus paralelos multilingues. La model card no detalla el numero exacto de tokens, la composicion del dataset, ni si hubo ajuste fino con RLHF o DPO; estos datos se indican como no disponibles. Los pesos originales publicados corresponden a la version opus-2020-01-20.

## Capacidades

- Traduccion de texto del bcl al aleman (direccion unica).
- Generacion de traducciones a partir de texto plano con preprocesamiento normalizado.
- Compatible con la libreria transformers (pipelines de text2text-generation y translation).
- Compatible con endpoints de inferencia de Hugging Face.
- No soporta tool calling, function calling ni comportamiento agente.
- No dispone de modo de razonamiento (etiquetas think), vision, audio ni capacidades multimodales.
- No hay indicacion de soporte multilingue mas alla del par bcl-de.

## Casos de uso

- Traduccion de documentacion comunitaria en bicolano al aleman: util para organizaciones que traducen material local de Filipinas a aleman con un modelo ligero y de licencia permisiva.
- Localizacion de contenido web: integracion en un pipeline que detecte textos en bcl y los traduzca a de antes de publicarlos.
- Procesamiento de corpus paralelos: generacion de traducciones automaticas para estudios linguisticos sobre lenguas filipinas de bajos recursos.
- Subtitulado y transcripcion de medios: traduccion de guiones o transcripciones en bcl a aleman como paso previo a la revision humana.
- Investigacion en traduccion de bajos recursos: uso como linea base o componente en experimentos de NMT con el corpus OPUS.
- Atencion al ciudadano en contextos bilingues: apoyo a servicios publicos o ONG que reciben textos en bcl y necesitan versiones en aleman.
- Piotaje en pipelines de datos: traduccion masiva de documentos en bcl a de mediante lotes con transformers.

## Benchmarks y rendimiento

La model card publica una unica evaluacion sobre el conjunto de test JW300.bcl.de:

| Testset | BLEU | chr-F |
|---|---|---|
| JW300.bcl.de | 30,3 | 0,510 |

No se han publicado resultados adicionales (por ejemplo, sacreBLEU o evaluaciones humanas) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repositorio (0,9 GB) el modelo es ligero y cabe en GPU de consumo.
- GPU recomendadas: al ser un modelo pequeno, es viable en GPUs de consumo (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problemas de memoria.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con unos pocos GB de VRAM.
- Opciones de despliegue: transformers (pipeline translation), servidores de inferencia compatibles con Marian, y exportacion a otros formatos no documentada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bcl-de | bcl -> de | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-bcl-en | bcl -> en | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-bcl-es | bcl -> es | Transformer-align | no disponible | Apache 2.0 | Hugging Face |
| Modelos NMT genericos multilingues (p. ej. NLLB) | multi | Transformer | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce en la direccion bcl -> de; no soporta la direccion inversa ni otros pares.
- El unico benchmark publicado es BLEU 30,3 sobre JW300.bcl.de; puede no representar el rendimiento en dominios distintos como texto tecnico o coloquial.
- Riesgo de alucinacion y errores de traduccion en nombres propios, terminologia especializada y expresiones idiomaticas propias del bicolano.
- Sesgos derivados del corpus OPUS, que puede estar desbalanceado hacia ciertos dominios (religioso, noticias, web).
- No se documentan limitaciones de longitud de contexto; el modelo es seq2seq y su ventana efectiva depende del encoder, sin detalle publicado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar la atribucion y las condiciones del corpus OPUS subyacente.
- No es un modelo conversacional ni de proposito general; no debe usarse para tareas generativas fuera de la traduccion.
- Se recomienda revision humana en produccion, dado el escaso numero de evaluaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bcl-de
- README OPUS-MT del par bcl-de: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/bcl-de/README.md
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/bcl-de/opus-2020-01-20.zip
- Traducciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bcl-de/opus-2020-01-20.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/OPUS-MT-models/bcl-de/opus-2020-01-20.eval.txt
- Articulo OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
