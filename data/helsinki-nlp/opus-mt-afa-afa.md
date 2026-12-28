# Helsinki-NLP/opus-mt-afa-afa

## Resumen

`Helsinki-NLP/opus-mt-afa-afa` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion en procesamiento del lenguaje natural de la Universidad de Helsinki. Se trata de un modelo transformer de tipo encoder-decoder entrenado para traducir entre lenguas pertenecientes a la familia afroasiatica, en cualquier direccion dentro del grupo afa-afa.

El modelo es multilingue tanto en el lado fuente como en el destino: cubre arabe (incluidas variedades como `apc`, `ara`, `arq`, `arz`), hebreo (`heb`), maltes (`mlt`), cabileño (`kab`), tigriña (`tir`), somali (`som`), amharico (`amh`), entre otros. Emplea un vocabulario SentencePiece de 32 000 unidades y requiere un token inicial de idioma destino con el formato `>>id<<` para indicar la lengua de salida.

Su relevancia actual radica en que ofrece traduccion neuronal abierta bajo licencia Apache 2.0 para un grupo de lenguas que raramente aparecen cubiertas en modelos comerciales o de gran tamano, con un repo de apenas 0,7 GB que puede ejecutarse en CPU o en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el formato original permite pesos en punt, fp16/fp32 y conversion a GGUF mediante herramientas externas) |
| Idiomas soportados | so, ti, am, he, mt, ar, afa (grupo afroasiatico; componentes fuente/destino: som, rif_Latn, tir, kab, arq, afb, amh, arz, heb, shy_Latn, apc, mlt, thv, ara, hau_Latn, acm, ary) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch original; soporta tambien TensorFlow (tags `pytorch`, `tf`) y exportacion a otros formatos |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder de traduccion automatica que el proyecto Helsinki-NLP usa de forma consistente en toda la familia OPUS-MT. El preprocesado combina normalizacion de texto con SentencePiece entrenado de forma independiente para fuente y destino (`spm32k,spm32k`). La inferencia requiere prefijar la frase con un token de idioma destino con la forma `>>id<<`, donde `id` debe ser un codigo valido de idioma del grupo `afa`.

El entrenamiento forma parte del Tatoeba-Challenge (OPUS-MT), con fecha de entrenamiento 2020-07-26 y pesos originales publicados en `opus-2020-07-26.zip`. Los datos provienen de los corpus paralelos de OPUS, que agregan fuentes como OpenSubtitles, Tatoeba, entre otras. La model card no detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de ajuste como RLHF o DPO; no hay datos disponibles sobre esas fases.

## Capacidades

- Traduccion automatica multilingue entre lenguas afroasiaticas en cualquier direccion (afa-afa), seleccionando el idioma destino mediante el prefijo `>>id<<`.
- Manejo de variedades y dialectos arabes codificados bajo ISO 639-3 (`apc`, `ara`, `arq`, `arz`, `afb`, `acm`, `ary`) junto a lenguas como hebreo, malte, cabileño, tigriña, amharico o somali.
- Generacion de texto tipo secuencia-a-secuencia con soporte nativo en `transformers` (pipeline `translation`) y compatibilidad con endpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; el modelo es exclusivamente de traduccion de texto.
- Soporte multilingue en fuente y destino simultaneamente (flag `src_multilingual` y `tgt_multilingual` en los metadatos).

## Casos de uso

- Traduccion de contenido web multilingue: integrar el modelo en un pipeline de traduccion de articulos o fichas entre arabe, hebreo, malte u otras lenguas afroasiaticas, usando el prefijo `>>id<<` para controlar el idioma destino.
- Atencion al cliente en mercados de Oriente Medio y norte de Africa: traducir mensajes de usuarios entre dialectos arabes (`apc`, `arq`, `arz`) y hebreo o malte para triage previo a un agente humano.
- Normalizacion de corpus de investigacion: preprocesar dataset paralelos multilingues para estudios de linguistica comparada en la familia afroasiatica, aprovechando el vocabulario spm32k compartido.
- Traduccion de documentacion tecnica en ONG y proyectos humanitarios: en contextos con amharico, tigriña y somali, donde la cobertura comercial es escasa y el modelo Apache 2.0 puede desplegarse en hardware modesto.
- Subtitulado y localizacion de medios: traducir subtitulos entre pares como arabe-hebreo (donde el modelo obtiene 31,9 BLEU) o maltes-arabe (29,1 BLEU) dentro de un pipeline de post-procesado de OPUS/OpenSubtitles.
- Servicio de traduccion en el borde (edge) o entornos sin GPU: ejecutarlo en CPU con `transformers` o convertir a GGUF para inferencia local en aplicaciones con baja concurrencia y requisitos de privacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluacion Tatoeba-test (BLEU y chr-F):

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.ara-ara | 4,3 | 0,148 |
| Tatoeba-test.ara-heb | 31,9 | 0,525 |
| Tatoeba-test.ara-kab | 0,3 | 0,120 |
| Tatoeba-test.ara-mlt | 14,0 | 0,428 |
| Tatoeba-test.ara-shy | 1,3 | 0,050 |
| Tatoeba-test.heb-ara | 17,0 | 0,464 |
| Tatoeba-test.heb-kab | 1,9 | 0,104 |
| Tatoeba-test.kab-ara | 0,3 | 0,044 |
| Tatoeba-test.kab-heb | 5,1 | 0,099 |
| Tatoeba-test.kab-shy | 2,2 | 0,009 |
| Tatoeba-test.kab-tmh | 10,7 | 0,007 |
| Tatoeba-test.mlt-ara | 29,1 | 0,498 |
| Tatoeba-test.multi.multi (agregado) | 20,8 | 0,434 |
| Tatoeba-test.shy-ara | 1,2 | 0,053 |
| Tatoeba-test.shy-kab | 2,0 | 0,134 |
| Tatoeba-test.tmh-kab | 0,0 | 0,047 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K u otras tareas fuera de la traduccion.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,7 GB, lo que corresponde a un modelo de la familia Marian de aproximadamente 70-80 M de parametros en fp32; en fp16 la huella ronda los 150-200 MB y en int8 o int4 es inferior a 100 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1650, RTX 3060 o superiores; en A100 o H100 se ejecuta sin aprovechar apenas el paralelismo salvo por lotes muy grandes.
- Cabe en GPU de consumo y tambien en CPU, por lo que es adecuado para entornos sin acelerador.
- Opciones de despliegue: `transformers` con `pipeline("translation")`, TGI, vLLM (con soporte de modelos encoder-decoder), inferencia en CPU con llama.cpp mediante exportacion a GGUF y servidores tipo Marian NMT (`marian-decoder`).
- Latencia y throughput: no disponibles en la model card; a titulo orientativo, un modelo de este tamano suele alcanzar decenas de frases por segundo en GPU moderna y un puñado por segundo en CPU, pero estos datos no estan verificados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-afa-afa | no disponible (repo ~0,7 GB) | no disponible | BLEU 20,8 y chr-F 0,434 en Tatoeba-test.multi | Apache 2.0 | Hugging Face, OPUS-MT |
| Helsinki-NLP/opus-mt-ar-he (u otros pares OPUS-MT arabe-hebreo) | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-mul-en (modelo OPUS-MT muchos-a-uno) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| NLLB-200 (Meta, modelos de 600M a 54B) | 600 M a 54 B | no disponible en la informacion | no disponible | CC-BY-NC 4.0 (uso no comercial en la mayoria de variantes) | Hugging Face |

Los modelos comparables concretos pertenecen todos al linaje OPUS-MT y no hay en la informacion proporcionada cifras que permitan contrastar su rendimiento de forma directa; NLLB-200 se incluye como referencia de la categoria, pero su licencia restrictiva limita el uso comercial frente al Apache 2.0 de este modelo.

## Limitaciones y advertencias

- Los resultados BLEU son muy bajos para varios pares, como arabe-cabileño (0,3) o tmh-kab (0,0), lo que indica que practicamente no hay datos suficientes para esas combinaciones.
- Riesgo elevado de alucinacion y de traducciones degradadas en textos fuera del dominio de entrenamiento (Tatoeba y OPUS, muy centrado en frases cortas y subtitulos).
- Requiere obligatoriamente el token `>>id<<` con un codigo de idioma valido; sin el, la salida puede ser incoherente.
- Ventana de contexto no documentada; el modelo es encoder-decoder y esta pensado para frases u oraciones, no para documentos largos de una sola pasada.
- La variante `shy_Latn` (cabileño en latino) y `tmh` (tamazight) aparecen con rendimientos muy pobres, por lo que no son fiables en produccion.
- Multilingue de muchas a muchas sin un control fino por par; puede degradar la calidad si se usa con pares poco representados aunque esten en la lista.
- No incluye filtros de contenido ni garantias sobre sesgos; las traducciones de genero, dialecto o terminologia tecnica pueden reflejar sesgos del corpus OPUS.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el paper de OPUS-MT y revisar los terminos de los corpus subyacentes (OpenSubtitles, Tatoeba) si el uso es sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-afa-afa
- README OPUS de la pareja afa-afa: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/afa-afa/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-afa/opus-2020-07-26.zip
- Test set de traducciones: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-afa/opus-2020-07-26.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-afa/opus-2020-07-26.eval.txt
- Paper OPUS-MT (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
