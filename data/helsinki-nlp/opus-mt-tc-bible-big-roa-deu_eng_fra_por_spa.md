# Helsinki-NLP/opus-mt-tc-bible-big-roa-deu_eng_fra_por_spa

## Resumen

`opus-mt-tc-bible-big-roa-deu_eng_fra_por_spa` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde cualquier lengua romance (o variedad romance) incluida en su conjunto de origen hacia cinco lenguas destino: aleman, ingles, frances, portugues y espanol. La direccion de traduccion se controla mediante un token inicial de idioma destino (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`).

El modelo pertenece a la familia Tatoeba-Challenge (variante `tc-bible-big`) y fue entrenado con Marian NMT en configuracion transformer-big, con datos procedentes de OPUS y del corpus paralelo de la Biblia. Cuenta con 222,7 millones de parametros y un tokenizador SentencePiece de 32 000 subpalabras. Su relevancia radica en que concentra en un unico checkpoint la traduccion de decenas de lenguas y variedades romances (catalan, gallego, italiano, occitano, sardo, rumano, asturiano, aragones, etc.) hacia las cinco lenguas europeas de mayor uso, lo que simplifica el despliegue multilingue.

La licencia Apache-2.0 permite uso comercial sin restricciones de atribucion mas alla de las habituales, y el modelo esta disponible en formato safetensors compatible con la libreria `transformers` (clase `MarianMTModel`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 222 733 501 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en fp32 en safetensors; no se publican variantes GGUF/INT8) |
| Idiomas soportados | 47 codigos ISO en el campo `language`; origen: acf, an, arg, ast, ca, cbk, co, crs, egl, es, ext, fr, frm, fro, frp, fur, gcf, gl, ht, it, kea, lad, lij, lld, lmo, lou, mfe, mo, mwl, nap, oc, osp, pap, pcd, pms, pt, rm, ro, rup, sc, scn, vec, wa; destino: de, en, fr, pt, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (bin) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT en configuracion transformer-big, con tokenizacion SentencePiece compartida de 32 000 subpalabras (spm32k, spm32k). Se entreno sobre el conjunto de datos `opusTCv20230926max50+bt+jhubc`, que combina datos paralelos de OPUS, el corpus paralelo de la Biblia (de ahi el sufijo `bible`), back-translation (`bt`) y datos de HPLT bilingual v1. El sufijo `jhubc` indica la inclusion del corpus de la Universidad Johns Hopkins.

Se trata de un modelo multi-multi con etiquetas de idioma destino como prefijos (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`, `>>xxx<<`). El entrenamiento se realizo con los scripts de OPUS-MT-train y el checkpoint original de Marian se convirtio posteriormente a PyTorch para su uso con `transformers`. No se documentan en la model card tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Traduccion automatica multilingue desde 40+ lenguas y variedades romances hacia aleman, ingles, frances, portugues y espanol.
- Seleccion explicita del idioma destino mediante prefijos (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`).
- Generacion de texto condicionada a la tarea de traduccion (text2text-generation).
- Procesamiento por lotes con padding mediante `MarianTokenizer` y `MarianMTModel`.
- Cobertura de variedades romances minoritarias: aragones, asturiano, occitano, sardo, friulano, ladino, napolitano, siciliano, veneciano, valon, romanche, entre otras.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo traduce contenido en catalan, gallego o italiano hacia espanol, frances o ingles en un unico checkpoint, lo que reduce el numero de modelos a mantener en un pipeline de localizacion.
- Localizacion de sitios web y aplicaciones para el mercado europeo: con una sola inferencia por segmento y prefijo de idioma destino, se pueden generar versiones en aleman, ingles, frances, portugues y espanol a partir de un texto fuente romance.
- Traduccion de contenido historico o literario en variedades romances minoritarias (occitano, sardo, friulano, ladino) hacia lenguas mayoritarias, aprovechando la inclusion del corpus biblico paralelo.
- Atencion al cliente multilingue en entornos europeos: traduccion de tickets y conversaciones desde lenguas romances hacia las cinco lenguas destino para su clasificacion posterior o respuesta automatizada.
- Traduccion de subtitulos y transcripciones: el modelo procesa frases cortas con Marian NMT de forma eficiente, adecuado para pipelines de subtitulado en tiempo casi real en CPU o GPU modesta.
- Normalizacion de datos para entrenamiento de modelos mayores: traduccion de corpus romances heterogeneos a ingles o espanol para construir datasets alineados y homogeneos.
- Traduccion de documentacion legal o administrativa entre lenguas romances y las cinco lenguas destino, con la advertencia de revision humana por el riesgo de errores en terminologia especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (tatoeba_mt, multi-multi) | BLEU | 55.6 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (tatoeba_mt, multi-multi) | chr-F | 0.73367 |

No se han publicado en la informacion disponible resultados desglosados por par de idiomas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (222,7 M de parametros), mas overhead de activaciones; en la practica cabe en GPUs de 4 GB o superiores.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer y tambien en CPU: al ser un modelo de 222 M de parametros, la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (recomendado; el pipeline `translation` se elimino en transformers 5), servidores de inferencia compatibles con `transformers` como TGI, y exportacion a ONNX. No se publican variantes GGUF para llama.cpp ni formato Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-bible-big-roa-deu_eng_fra_por_spa | 222,7 M | no disponible | Apache-2.0 | Multi-multi romance -> de/en/fr/pt/es |
| Helsinki-NLP/opus-mt-roa-en | no disponible | no disponible | Apache-2.0 | Romance -> ingles (modelo dedicado) |
| Helsinki-NLP/opus-mt-en-ROMANCE | no disponible | no disponible | Apache-2.0 | Ingles -> lenguas romances |
| NLLB-200 (Meta) | hasta 54,5 B (3,3 B en distilled-600M) | no disponible | CC-BY-NC 4.0 (no comercial) | 200 lenguas, many-to-many |

La ventaja de este checkpoint frente a modelos dedicados por par es la cobertura simultanea de 40+ lenguas origen y 5 destino en un unico modelo con licencia Apache-2.0, mientras que NLLB-200 ofrece mayor cobertura pero con licencia no comercial en sus versiones publicadas.

## Limitaciones y advertencias

- Sesgos: el modelo se entreno con datos publicos de OPUS y de la Biblia, que pueden contener contenido ofensivo, estereotipos historicos y sesgos de genero o culturales; la model card incluye un aviso explicito al respecto.
- Riesgo de alucinacion y errores de traduccion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas, especialmente en terminologia especializada, nombres propios y textos largos.
- Cobertura limitada de destino: solo traduce hacia aleman, ingles, frances, portugues y espanol; no soporta el resto de lenguas romances como destino.
- Requiere prefijo de idioma destino (`>>deu<<`, `>>eng<<`, etc.); sin el, el comportamiento no esta garantizado.
- Longitud de contexto no documentada: no se especifica el maximo de tokens por segmento, por lo que conviene segmentar textos largos en frases.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso de contenido y los sesgos de los datos de entrenamiento siguen aplicando.
- Caveat de produccion: la model card advierte de que el pipeline `translation` de `transformers` se elimino en la version 5; es necesario usar `MarianMTModel` directamente o fijar `transformers<5`.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-roa-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/roa-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- Corpus paralelo de la Biblia: https://aclanthology.org/L14-1215/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original Marian: https://object.pouta.csc.fi/Tatoeba-MT-models/roa-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
