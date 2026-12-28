# Helsinki-NLP/opus-mt-bat-en

## Resumen

`Helsinki-NLP/opus-mt-bat-en` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion en tecnologias del lenguaje de la Universidad de Helsinki (Helsinki-NLP). Traduce desde el grupo de lenguas balticas —leton (`lav`), lituano (`lit`), latgaliano (`ltg`), prusiano antiguo (`prg_Latn`) y samogitiano (`sgs`)— hacia ingles (`eng`). La fuente es multilingue y el destino es monolingue.

El modelo es un transformer encoder-decoder de tipo Marian, entrenado dentro del Tatoeba Challenge con datos paralelos de OPUS y preprocesado con normalizacion mas SentencePiece de 32k vocabulario por lado. Se publico en 2022 bajo licencia Apache 2.0 y el repositorio pesa 1,2 GB. Es relevante para pipelines de traduccion lituano-ingles y leton-ingles en produccion con requisitos de licencia permisiva y despliegue ligero, dado que otros modelos multilingues de gran tamano no cubren estas lenguas con la misma facilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion via herramientas de terceros) |
| Idiomas soportados | fuente: lituano (`lt`), leton (`lv`), baltico (`bat`, incluye `ltg`, `prg_Latn`, `sgs`); destino: ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch y TensorFlow (`pytorch`, `tf`), pesos en safetensors/bin del repositorio Hugging Face |
| Libreria | transformers (pipeline `translation`) |
| Tamano del repo | 1,2 GB |
| Preprocesado | normalizacion + SentencePiece (spm32k, spm32k) |
| Fecha de entrenamiento original | 2020-07-31 |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de la familia Marian, la arquitectura empleada por Helsinki-NLP para sus modelos OPUS-MT. El tokenizador es SentencePiece con vocabulario de 32k por lado fuente y destino, aplicado tras un paso de normalizacion de texto. El modelo se entreno en el marco del Tatoeba Challenge con datos paralelos agregados del corpus OPUS, y los pesos originales corresponden al checkpoint `opus2m-2020-07-31` (2 millones de pares en el filtrado de entrenamiento).

No se dispone en la informacion proporcionada de detalles sobre numero exacto de tokens de entrenamiento, numero de parametros, procesos de RLHF/DPO (no aplicables tipicamente a MT de esta generacion) ni otras innovaciones tecnicas. La model card referencia los scripts y detalles del proyecto OPUS-MT en el repositorio de Tatoeba Challenge.

## Capacidades

- Traduccion automatica unidireccional de lenguas balticas (lituano, leton, latgaliano, prusiano antiguo, samogitiano) hacia ingles.
- Generacion de texto `text2text-generation` compatible con el pipeline `translation` de Hugging Face.
- Traduccion de frases cortas y parrafos en dominios web, noticias y dominio general (segun los datos de OPUS).
- Soporte en `transformers` (PyTorch y TensorFlow) y compatibilidad con `endpoints_compatible`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de articulos de noticias lituanos y letones al ingles: los resultados en newstest2019 (`30,2` BLEU lituano-ingles) y newstest2017 (`21,1` BLEU leton-ingles) lo posicionan como opcion razonable para dominio noticioso.
- Localizacion de contenido web y documentacin general del baltico al ingles: al entrenarse sobre datos OPUS, encaja en contenidos de dominio general y paginas web.
- Traduccion de frases cortas de usuario en aplicaciones (formularios, comentarios, mensajes): sus puntuaciones en Tatoeba-test (50-55 BLEU en lav y lit) indican buen rendimiento en frases cortas de dominio abierto.
- Preevaluacion de textos legales o administrativos en lituano y leton hacia ingles para analysts que no dominan la lengua.
- Traduccion de corpus de investigacion en linguistica: al ser un modelo Apache 2.0 y ligero, es adecuado para procesar grandes volumenes sin restricciones de licencia.
- Sistemas de soporte en e-commerce: normalizacion al ingles de consultas de usuarios en lituano o leton antes de pasarlas a un LLM o a un buscador.
- Normalizacion de metadatos y catalogos en ingles para bibliotecas digitales con registros en lenguas balticas.

## Benchmarks y rendimiento

Datos publicados en la model card:

| Testset | BLEU | chr-F |
|---|---|---|
| newsdev2017-enlv-laveng.lav.eng | 27,5 | 0,566 |
| newsdev2019-enlt-liteng.lit.eng | 27,8 | 0,557 |
| newstest2017-enlv-laveng.lav.eng | 21,1 | 0,512 |
| newstest2019-lten-liteng.lit.eng | 30,2 | 0,592 |
| Tatoeba-test.lav-eng.lav.eng | 51,5 | 0,687 |
| Tatoeba-test.lit-eng.lit.eng | 55,1 | 0,703 |
| Tatoeba-test.multi.eng | 50,6 | 0,662 |
| Tatoeba-test.prg-eng.prg.eng | 1,0 | 0,159 |
| Tatoeba-test.sgs-eng.sgs.eng | 16,5 | 0,265 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano del repositorio (1,2 GB), cabe con holgura en tarjetas consumer de 8 GB o menos tras cuantizacion.
- GPU recomendadas: no disponible en la fuente; para un modelo Marian de este tamano, cualquier GPU con >= 4 GB de VRAM es suficiente en la practica.
- Cabe en GPU consumer: si, en GPUs tipo RTX 3060/4060 o inferiores; tambien en CPU con latencias mayores.
- Opciones de despliegue: `transformers` (PyTorch, TensorFlow), servidores compatibles con `endpoints_compatible`, y conversion a ONNX/CTranslate2 mediante herramientas de terceros (no disponible en la fuente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas fuente | Licencia | Contexto | BLEU noticias | Disponibilidad |
|---|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bat-en | Marian transformer | `lt`, `lv`, `bat` (multi) | Apache 2.0 | no disponible | `30,2` (lit-eng newstest2019), `21,1` (lav-eng newstest2017) | Hugging Face |
| Helsinki-NLP/opus-mt-lt-en | Marian transformer | `lt` (mono) | Apache 2.0 | no disponible | no disponible | Hugging Face |
| Helsinki-NLP/opus-mt-lv-en | Marian transformer | `lv` (mono) | Apache 2.0 | no disponible | no disponible | Hugging Face |
| Modelos NLLB (Meta) | Transformer multilingue | multilingue | CC-BY-NC 4.0 | no disponible | no disponible en la fuente | Hugging Face |

No se han publicado resultados comparativos detallados con modelos similares en la informacion disponible.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce del baltico al ingles, no en sentido inverso.
- Traduccion de lenguas de muy baja representacion como prusiano antiguo (`prg`) o samogitiano (`sgs`) con calidad baja (BLEU 1,0 y 16,5 en Tatoeba-test, respectivamente); no apto para produccion en esos pares.
- No es un modelo de chat ni soporta instrucciones: es estrictamente un modelo de traduccion `text2text`.
- Longitud de contexto no documentada en la model card; textos muy largos pueden requerir segmentacion.
- Riesgo de alucinacion en traducciones de textos muy largos o fuera de dominio: como en cualquier NMT, puede omitir o inventar fragmentos.
- Sesgos del corpus OPUS: el modelo hereda los sesgos de los datos paralelos empleados (dominio web, noticias y corpus comunitarios).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia de los datos de entrenamiento del proyecto OPUS si el uso es sensible.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bat-en
- OPUS readme del par bat-eng: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bat-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bat-eng/opus2m-2020-07-31.zip
- Test set: https://object.pouta.csc.fi/Tatoeba-MT-models/bat-eng/opus2m-2020-07-31.test.txt
- Scores: https://object.pouta.csc.fi/Tatoeba-MT-models/bat-eng/opus2m-2020-07-31.eval.txt
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
