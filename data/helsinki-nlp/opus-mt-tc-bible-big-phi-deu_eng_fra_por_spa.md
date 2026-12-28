# Helsinki-NLP/opus-mt-tc-bible-big-phi-deu_eng_fra_por_spa

## Resumen

`opus-mt-tc-bible-big-phi-deu_eng_fra_por_spa` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde 24 lenguas de Filipinas hacia cinco idiomas de destino: aleman, ingles, frances, portugues y espanol, con un total de 29 idiomas implicados en el vocabulario.

Se trata de un transformer de tipo "big" entrenado originalmente con Marian NMT y convertido a PyTorch para la libreria `transformers`. Con 237.611.376 parametros, es un modelo compacto orientado exclusivamente a la tarea de traduccion, no a generacion abierta. Requiere una etiqueta de idioma destino al inicio del texto, del tipo `>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<` o `>>spa<<`.

Su relevancia radica en cubrir pares linguisticos de bajos recursos (lenguas regionales de Filipinas como aklanon, hiligaynon, ilocano, waray o pangasinan) hacia idiomas de gran uso, algo poco frecuente en modelos de traduccion abiertos. La licencia Apache 2.0 y la disponibilidad en safetensors facilitan su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 237.611.376 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 32 bits; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | 29: origen akl, bcl, bik, bto, ceb, cgc, fil, gor, hil, ify, ilo, krj, mbb, mbt, mog, mrw, msm, mta, obo, pag, pam, sxn, tbl, war; destino deu, eng, fra, por, spa |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch via `transformers`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder estandar de Marian NMT, en configuracion `transformer-big`, con tokenizacion SentencePiece de 32.000 unidades para entrada y salida (`spm32k,spm32k`). La comprobacion de salida rechaza etiquetas destino fuera del conjunto valido `>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<` y `>>xxx<<`.

Los datos de entrenamiento provienen del catalogo `opusTCv20230926max50+bt+jhubc`, dentro del Tatoeba Translation Challenge, que combina corpus paralelos de OPUS con datos biblicos (el sufijo "bible" del nombre alude al corpus biblico masivamente paralelo). El sufijo `bt` indica incorporacion de datos de retro-traduccion (back-translation) y `jhubc` referencia datos de la Universidad Johns Hopkins. No se publican en la ficha el numero exacto de tokens ni detalles de refinamiento tipo RLHF o DPO, que en un modelo NMT puro no suele aplicarse.

## Capacidades

- Traduccion automatica neuronal de 24 lenguas de Filipinas hacia aleman, ingles, frances, portugues y espanol, seleccionando el idioma destino mediante etiqueta `>>id<<`.
- Generacion de texto condicionada a la tarea de traduccion (text2text-generation).
- Manejo de entradas por lotes (`padding=True`) para procesamiento en paralelo.
- No dispone de tool calling, function calling ni modo de razonamiento explicito.
- No dispone de capacidades multimodales (sin vision ni audio).
- No dispone de soporte de agentes ni de razonamiento en multiples pasos.

## Casos de uso

- Localizacion de contenido para comunidades filipinas en Espana, Francia, Portugal, Alemania y paises angloparlantes: el modelo traduce automaticamente avisos, formularios o documentacion institucional desde ilocano, cebuano o tagalo hacia el idioma local del pais de acogida.
- Atencion al ciudadano multilingue: para administraciones que atienden a poblacion migrante de Filipinas, el modelo cubre 24 lenguas de origen con una sola instancia, evitando desplegar un modelo distinto por par linguistico.
- Traduccion de titulos y descripciones de catalogo de comercio electronico: el modelo admite procesamiento por lotes, por lo que permite traducir cientos de fichas de producto desde lenguas filipinas a espanol o ingles en una sola pasada.
- Procesamiento de contenidos comunitarios o religiosos: dado que el entrenamiento incluye corpus biblico y textos paralelos, el modelo es especialmente util en la traduccion de material devocional o editorial entre lenguas filipinas y los cinco idiomas destino.
- Anotacion y ampliacion de corpus: investigadores que trabajen en recursos linguisticos de bajos recursos pueden emplear el modelo para generar traducciones preliminares que luego revisan manualmente, acelerando la creacion de datos paralelos.
- Subtitulado y transcripcion de contenidos de video: integrado en pipelines de post-produccion, permite generar subtitulos desde entrevistas o reportajes en hiligaynon o waray hacia espanol o ingles antes de la revision humana final.
- Sistemas de comunicacion interna en ONG y proyectos de cooperacion: el modelo ofrece traduccion rapida de mensajes operativos entre personal local de distintas regiones filipinas y sedes europeas.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | BLEU | 22,4 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 | chr-F | 0,39255 |

Los valores anteriores son los declarados por el autor en el model-index. No se han publicado en la informacion disponible resultados desglosados por par de idiomas ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 1,5-2 GB para el modelo y margen adicional para tokenizacion y lotes.
- VRAM en FP16/BF16 (si se convierte): aproximadamente 1 GB, holgado en cualquier GPU consumer.
- GPU recomendadas: funciona sin problemas en RTX 3060, RTX 4090 o incluso CPU moderna; en entornos de servidor, A100 y H100 son sobredimensionadas para un modelo de este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM, y tambien en CPU con latencia aceptable.
- Opciones de despliegue: `transformers` (referencia), Hugging Face Inference Endpoints (el modelo esta etiquetado como endpoints_compatible), Marian NMT original (fichero `.zip` de Marian), y servidores de inferencia basados en PyTorch. No se documentan versiones GGUF ni soporte en Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un modelo de 237 millones de parametros, en GPU consumer es esperable una latencia por decenas de milisegundos y varios cientos de frases por segundo en lote, si bien no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento declarado |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-phi-deu_eng_fra_por_spa | 237,6 M | No disponible | Apache 2.0 | 29 (24 origen, 5 destino) | BLEU 22,4 en Tatoeba multi-multi |
| Otros modelos `opus-mt-tc-bible-big-*` de Helsinki-NLP (misma familia) | No disponible | No disponible | Apache 2.0 | Varios pares segun variante | No disponible |
| Modelos NLLB-200 de Meta | 600 M a 54 B | 512 tokens (segun variante) | CC-BY-NC 4.0 | Hasta 200 idiomas | No disponible en la fuente |
| M2M-100 de Meta | 418 M y 1,2 B | No disponible | MIT | Hasta 100 idiomas | No disponible en la fuente |

No se han publicado en la informacion disponible comparaciones directas del modelo frente a NLLB-200 o M2M-100; la tabla recoge solo caracteristicas estructurales conocidas de alternativas de la misma categoria, no comparativas de rendimiento verificadas.

## Limitaciones y advertencias

- Riesgo de contenido sesgado o estereotipado: el autor advierte que el modelo se entreno con corpus publicos que pueden contener contenido ofensivo o perpetuar estereotipos historicos y actuales.
- Alucinacion y errores de traduccion: como todo modelo NMT, puede omitir, duplicar o inventar fragmentos, especialmente en frases largas o con terminologia especializada.
- Cobertura de idiomas asimetrica: las 24 lenguas de origen tienen recursos muy desiguales; los resultados por par pueden variar notablemente respecto al promedio BLEU 22,4.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero no garantiza rendimiento ni adecuacion a casos criticos.
- Dependencia de la etiqueta de idioma destino: el modelo requiere prefijos `>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<` o `>>spa<<`; una etiqueta erronea produce salida degradada.
- Cambios de la libreria: la ficha advierte que el pipeline `translation` se retiro en `transformers` 5.0; es necesario usar `MarianMTModel` directamente o fijar `transformers<5`.
- No apto para traduccion jurada ni contenido legal sin revision humana, dada la ausencia de verificacion de benchmarks por par de idiomas.
- El contexto maximo por segmento no esta documentado; conviene fragmentar textos largos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-phi-deu_eng_fra_por_spa
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de MarianMNT en `transformers`: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Dashboard de resultados OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/phi-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Modelo original Marian MNT (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/phi-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/phi-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/phi-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.eval.txt
- Corpus OPUS: https://opus.nlpl.eu/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- A massively parallel Bible corpus: https://aclanthology.org/L14-1215/
