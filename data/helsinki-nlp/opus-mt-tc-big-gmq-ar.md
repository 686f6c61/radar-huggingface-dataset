# Helsinki-NLP/opus-mt-tc-big-gmq-ar

## Resumen

opus-mt-tc-big-gmq-ar es un modelo de traduccion automatica neuronal desarrollado por el Grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas nordicas (danés y sueco, con el codigo de familia gmq) hacia arabe (ar), y forma parte de los modelos "big" del Tatoeba Translation Challenge.

El modelo emplea una arquitectura transformer-big entrenada originalmente con Marian NMT y convertida despues a PyTorch para su uso con la libreria transformers de Hugging Face. Cuenta con aproximadamente 238,4 millones de parametros y un tamano de repositorio de 3,1 GB, lo que lo situa en la gama alta de los modelos opus-mt-tc.

Su relevancia actual radica en que ofrece traduccion multilingue de acceso abierto (licencia Apache 2.0 o CC-BY 4.0) para un par de lenguas con menos recursos como es el danés y el sueco hacia arabe, con soporte para etiquetas de lengua destino adicionales (>>apc<<, >>ara<<, >>arq<<, >>arz<<).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (seq2seq, Marian NMT) |
| Parametros totales | 238.407.801 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | Origen: danés (dan), sueco (swe); destino: arabe (ara) y etiquetas de destino validas >>apc<<, >>ara<<, >>arq<<, >>arz<<. Idiomas declarados en el Hub: ar, da, sv |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementacion eficiente de traduccion automatica neuronal escrita en C++ puro. Se trata de un modelo seq2seq de tipo text2text-generation, con tokenizacion SentencePiece (spm32k, spm32k) tanto en origen como en destino.

Los datos de entrenamiento proceden del conjunto opusTCv20210807, generado por el Tatoeba Translation Challenge a partir del corpus OPUS. Los scripts de entrenamiento estan disponibles en el repositorio OPUS-MT-train de Helsinki-NLP. El modelo se publico originalmente el 27 de julio de 2022 (fecha de lanzamiento indicada en la model card; el registro en el Hub data del 12 de agosto de 2022). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en este tipo de modelos NMT no es lo habitual, pero no se confirma explicitamente).

Una innovacion practica es su caracter multilingue en el lado destino: permite seleccionar la variante de arabe de salida mediante etiquetas de lengua (>>apc<<, >>ara<<, >>arq<<, >>arz<<). El modelo tambien esta disponible como modelo Marian original en un archivo comprimido del servidor de CSC.

## Capacidades

- Traduccion de texto de danés a arabe y de sueco a arabe.
- Traduccion multilingue con seleccion de variante de arabe de destino mediante etiquetas de lengua (>>apc<<, >>ara<<, >>arq<<, >>arz<<).
- Generacion de texto text2text-generation dentro del pipeline de traduccion de transformers.
- Uso mediante la clase MarianMTModel y MarianTokenizer o el pipeline "translation".
- Compatible con endpoints de inferencia de Hugging Face (endpoints_compatible).
- Soporte en PyTorch y TensorFlow.
- No dispone de capacidades de razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo dedicado exclusivamente a traduccion neuronal.

## Casos de uso

- Traduccion de documentacion tecnica de sueco o danés a arabe: el modelo traduce textos largos divididos en oraciones, gestionando de forma consistente la terminologia cuando se le proporciona contexto adecuado en el prompt.
- Localizacion de contenidos web y aplicaciones: puede integrarse en un pipeline de preproduccion que traduce cadenas y textos de marca de las lenguas nordicas al arabe antes de la revision humana.
- Atencion al cliente multilingue: sirve como capa de traduccion para mensajes de usuarios escritos en danés o sueco hacia agentes o clientes arabofonos, con postprocesado y control de calidad.
- Traduccion de noticias y contenidos editoriales: adecuado para medios que publiquen versiones en arabe a partir de fuentes nordicas, con un paso de revision editorial por tratarse de una calidad BLEU de ~17-20 en FLORES-101.
- Procesamiento de corpus para investigacion: util para crear corpus paralelos danés-arabe y sueco-arabe, o para anotar datasets multilingues en proyectos de linguistica computacional.
- Traduccion en entornos con recursos limitados: al ser un modelo de ~238 millones de parametros con pesos disponibles en varios formatos, puede desplegarse en infraestructura modesta para traducciones por lotes.
- Subtitulado y transcripcion traducida: combinado con un sistema de ASR, puede traducir transcripciones en danés o sueco a arabe para generar subtitulos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto flores101-devtest, tarea de traduccion):

| Par de traduccion | Dataset | BLEU | chr-F |
|---|---|---|---|
| dan-ara | flores101-devtest | 19,9 | 0,52841 |
| nob-ara | flores101-devtest | 16,8 | 0,49670 |
| swe-ara | flores101-devtest | 19,3 | 0,51882 |

Nota: los resultados declarados para nob-ara corresponden a noruego bokmal, que aparece en la model card aunque no figura entre los idiomas declarados en los metadatos del Hub. Ninguno de los valores esta marcado como verificado.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB para los ~238 millones de parametros, mas memoria de activaciones dependiente de la longitud del texto.
- En fp16 o bf16 la huella de pesos se reduce a unos 0,5 GB, por lo que el modelo cabe comodamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para procesamiento por lotes.
- GPU recomendadas: no es un modelo que requiera A100 o H100; una GPU consumer de gama media es suficiente. Para alto throughput en produccion se recomienda una GPU con buena memoria como RTX 4090 o A10/A30.
- Opciones de despliegue: transformers (MarianMTModel / pipeline), servidores de inferencia compatibles con modelos Marian/seq2seq, y conversion a otros formatos segun herramientas de la comunidad (el detalle de cuantizaciones disponibles no se especifica en la informacion proporcionada).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- El repositorio ocupa 3,1 GB, lo que incluye los pesos en varios formatos (safetensors, PyTorch, TensorFlow).

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Contexto/seq | Licencia | Observaciones |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-ar (este) | ~238,4 M | dan/swe -> ara | no disponible | Apache 2.0 / CC-BY 4.0 | BLEU 19,9 (dan), 19,3 (swe), 16,8 (nob) en FLORES-101 |
| Otros modelos opus-mt-tc-big del proyecto Helsinki-NLP | varia | multiples pares | no disponible | Apache 2.0 / CC-BY 4.0 | Misma metodologia (Marian transformer-big), distintas familias de lenguas |
| Modelos NMT de tamaño similar (p. ej., transformer-base de OPUS) | menores (~70-80 M) | mismos pares | no disponible | Apache 2.0 | La variante "big" ofrece mas calidad a costa de mayor tamano |
| Modelos multilingues genericos (LLM) para traduccion | miles de millones | muchas direcciones | varios miles de tokens | variable | Mayor tamano y coste; no disponibles datos de comparacion directa en la informacion proporcionada |

Los datos concretos de los modelos comparables no se detallan en la informacion proporcionada; la tabla refleja lo que si esta disponible sobre el proyecto OPUS-MT.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con conjuntos de datos publicos de OPUS que pueden contener contenido perturbador, ofensivo y estereotipos historicos o actuales; la model card incluye un aviso explicito al respecto.
- Riesgo de alucinacion: propio de los modelos NMT; puede generar traducciones fluidas pero inexactas, omitir contenido o inventar informacion en entradas ambiguas o fuera de dominio.
- Limitaciones de contexto o idioma: es un modelo de traduccion oracional; la longitud de contexto no se documenta en la informacion proporcionada y los textos largos suelen requerir segmentacion previa. Solo cubre danés y sueco como origen (segun los idiomas declarados), y el arabe como destino con variantes etiquetadas.
- Restricciones de licencia: doble licencia Apache 2.0 o CC-BY 4.0; en uso comercial debe verificarse cual de las dos se aplica a los pesos y respetar los terminos de atribucion de CC-BY en su caso.
- Caveats para produccion: la calidad depende del dominio (los BLEU de ~17-20 en FLORES-101 indican calidad moderada en texto generico); se recomienda revision humana o postprocesado. La etiqueta de lengua destino (>>ara<<) debe incluirse al inicio de cada oracion fuente. No dispone de capacidades adicionales de razonamiento ni de tool calling. No se ofrecen datos de cuantizacion ni de latencia, por lo que el rendimiento real debe medirse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-ar
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par gmq-ara: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-ara/README.md
- Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original Marian NMT: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-ara/opusTCv20210807_transformer-big_2022-07-27.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-ara/opusTCv20210807_transformer-big_2022-07-27.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-ara/opusTCv20210807_transformer-big_2022-07-27.eval.txt
