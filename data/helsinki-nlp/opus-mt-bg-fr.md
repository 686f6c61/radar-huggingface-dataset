# Helsinki-NLP/opus-mt-bg-fr

## Resumen

`Helsinki-NLP/opus-mt-bg-fr` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Traduce texto de bulgaro (`bg`) a frances (`fr`) mediante una arquitectura transformer seq2seq de tipo Marian, entrenada con datos paralelos del corpus OPUS y ajustada en el marco del Tatoeba Challenge.

El modelo se publica como un checkpoint especializado y pequeno (el repositorio ocupa 0,9 GB), pensado para traduccion directa en un solo par de idiomas, sin capacidades generativas generales. Su relevancia practica esta en que ofrece una alternativa ligera, con licencia Apache 2.0 y ejecutable con la libreria `transformers`, para integrar traduccion bulgaro-frances en pipelines propios sin depender de APIs externas.

En el conjunto de prueba Tatoeba (`Tatoeba-test.bul.fra`) reporta un BLEU de 53,7 y un chrF2 de 0,693, con una penalizacion por brevedad de 0,977 sobre una longitud de referencia de 3669 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bulgaro (origen), frances (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de `transformers` (PyTorch y TensorFlow); el empaquetado original se distribuye como `opus-2020-07-03.zip` |

## Arquitectura y entrenamiento

Arquitectura transformer encoder-decoder de tipo Marian, implementada en `transformers` con soporte para PyTorch y TensorFlow. El preprocesado combina normalizacion del texto y tokenizacion SentencePiece con un vocabulario de 32k (spm32k,spm32k) tanto para la lengua origen como para la destino. El modelo es mono-par (source language: `bul`; target language: `fra`) y no es multilingue ni en origen ni en destino.

La fecha de entrenamiento indicada en la model card es 2020-07-03 y el port a `transformers` se realizo el 2020-08-21. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo NMT de este tipo no se reporta).

## Capacidades

- Traduccion de texto de bulgaro a frances, en modo texto a texto.
- Normalizacion de entrada y segmentacion subpalabra con SentencePiece (spm32k).
- Integracion directa en la libreria `transformers` mediante la tarea `translation` / `text2text-generation`.
- Compatibilidad con `endpoints_compatible` (etiqueta declarada en el repositorio).
- Soporte de `bul` y `bul_Latn` como variantes de origen segun los constituyentes declarados.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica bilingue: convertir manuales o guias escritas en bulgaro al frances para equipos francoparlantes, usando el modelo en inferencia local con `transformers`.
- Localizacion de fichas de producto y catalogos: procesar lotes de descripciones cortas de comercio electronico con un modelo pequeno y de licencia permisiva.
- Pipelines de traduccion en servidores sin acceso a APIs externas: el peso del repositorio (0,9 GB) permite desplegar el traductor en infraestructura propia con coste de GPU reducido.
- Preprocesado de corpus para investigacion: generar traducciones de referencia aproximadas de textos bulgaros hacia frances para tareas de alineacion o clasificacion.
- Traduccion de contenido editorial y articulos breves: parrafos de longitud moderada en blogs o boletines, revisando posteriormente la salida automatica.
- Integracion en flujos de soporte multilingue: traducir mensajes de usuarios bulgaros al frances antes de pasarlos a un sistema de gestion de tickets atendido por personal francoparlante.

## Benchmarks y rendimiento

| Testset | BLEU | chrF2 |
|---|---|---|
| Tatoeba-test.bul.fra | 53,7 | 0,693 |

Datos adicionales de la model card: penalizacion por brevedad de 0,977 y longitud de referencia de 3669,0 tokens. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se dispone de estimaciones oficiales de VRAM en la informacion proporcionada.
- El repositorio ocupa 0,9 GB, lo que sugiere un modelo pequeno apto para inferencia en GPU de consumo, aunque el numero exacto de parametros no esta disponible.
- GPU recomendadas: no disponible. Por el tamano del checkpoint es razonable esperar ejecucion en GPUs consumer, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: inferencia con `transformers` (PyTorch o TensorFlow). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia del mismo proyecto, los modelos OPUS-MT de Helsinki-NLP cubren otros pares de idiomas con la misma arquitectura Marian y licencia Apache 2.0, pero no se incluyen metricas comparativas en esta ficha.

| Modelo | Parametros | Contexto | BLEU (Tatoeba) | Licencia |
|---|---|---|---|---|
| `Helsinki-NLP/opus-mt-bg-fr` | no disponible | no disponible | 53,7 | Apache 2.0 |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en un unico par de idiomas (bulgaro a frances); no traduce en sentido inverso ni a otras lenguas.
- No hay informacion sobre sesgos del modelo ni sobre su comportamiento en dominios especificos (legal, medico, tecnico especializado).
- Riesgo de alucinacion en traduccion neuronal: el modelo puede producir salidas fluidas pero incorrectas en textos ambiguos o con terminologia especializada; se recomienda revision humana en contextos criticos.
- La longitud de contexto y el comportamiento en entradas largas no estan documentados; en modelos Marian el entrenamiento suele limitarse a secuencias de longitud moderada, por lo que conviene segmentar textos largos.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene conservar el aviso de licencia.
- El modelo fue entrenado en 2020; puede presentar menor calidad que modelos NMT posteriores o que sistemas neuronales de mayor tamano.
- No dispone de mecanismos de moderacion ni de filtrado de contenido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-fr
- README OPUS del par bul-fra: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-fra/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-fra/opus-2020-07-03.zip
- Traducciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-fra/opus-2020-07-03.test.txt
- Puntuaciones del conjunto de prueba: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-fra/opus-2020-07-03.eval.txt
- Articulo de referencia OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
