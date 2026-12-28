# Helsinki-NLP/opus-mt-tc-bible-big-urj-fra_ita_por_spa

## Resumen

`opus-mt-tc-bible-big-urj-fra_ita_por_spa` es un modelo de traduccion automatica neuronal desarrollado por el grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde trece lenguas uralicas (finlandes, estonio, hungaro, chm, fkv, krl, liv, mrj, myv, sme, udm, vep y vro) hacia cuatro lenguas romances de destino: frances, italiano, portugues y espanol. El idioma de destino se selecciona mediante un token inicial del tipo `>>spa<<`, `>>fra<<`, `>>ita<<` o `>>por<<`.

El modelo emplea una arquitectura transformer-big de tipo encoder-decoder con 237,6 millones de parametros, entrenada con el framework Marian NMT y convertida posteriormente a PyTorch para su uso con la libreria `transformers`. Se entrenado sobre el corpus `opusTCv20230926max50+bt+jhubc`, que combina datos paralelos de OPUS, el corpus biblico masivamente paralelo y datos de HPLT, con tokenizacion SentencePiece de 32.000 unidades.

Su relevancia radica en cubrir un par de traduccion poco habitual (lenguas uralicas de bajos recursos hacia lenguas romances) en un unico modelo multilingue, con licencia Apache-2.0 y un tamano lo suficientemente contenido como para desplegarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, variante transformer-big) |
| Parametros totales | 237.610.351 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion via herramientas externas como llama.cpp no aplica a Marian) |
| Idiomas soportados | Origen: chm, es, et, fi, fkv, fr, hu, it, krl, liv, mrj, myv, pt, se, udm, vep (uralicas: chm, est, fin, fkv, hun, krl, liv, mrj, myv, sme, udm, vep, vro). Destino: fra, ita, por, spa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch via transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un encoder-decoder con atencion completa, entrenado en C++ puro y convertido a PyTorch. La tokenizacion usa SentencePiece con vocabulario de 32.000 unidades (spm32k). El modelo es multilingue tanto en el lado fuente (trece lenguas uralicas) como en el lado destino (cuatro lenguas romances), lo que exige prefijar la frase con el token de idioma destino (`>>fra<<`, `>>ita<<`, `>>por<<`, `>>spa<<`).

Los datos de entrenamiento provienen del conjunto `opusTCv20230926max50+bt+jhubc`, que integra datos paralelos de OPUS, el corpus biblico masivamente paralelo y datos bilingues de HPLT v1, con tecnicas de back-translation (`bt`) y filtrado de ruido (`jhubc`). No se detalla el numero exacto de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; el modelo es un NMT supervisado clasico.

## Capacidades

- Traduccion automatica multilingue desde trece lenguas uralicas hacia frances, italiano, portugues y espanol.
- Seleccion de idioma destino mediante token prefijo (`>>fra<<`, `>>ita<<`, `>>por<<`, `>>spa<<`).
- Generacion de texto a texto (text2text-generation) en el pipeline de `transformers`.
- Soporte de procesamiento por lotes con padding.
- No dispone de tool calling, function calling, modo razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Traduccion de documentacion tecnica desde finlandes o estonio al espanol: el modelo permite traducir manuales y guias de producto de forma directa, aprovechando el par finlandes-espanol y estonio-espanol con un unico checkpoint.
- Localizacion de contenido editorial desde hungaro hacia portugues o italiano: util para medios y editoriales que publican en varias lenguas romances y necesitan un primer borrador de traduccion.
- Traduccion de subtitulos y transcripciones de lenguas uralicas minoritarias (sami, mari, udmurto, vepso) hacia espanol o frances: el modelo cubre lenguas de bajos recursos que rara vez tienen modelos dedicados.
- Procesamiento de corpus academicos y biblicos: dado que el entrenamiento incluye el corpus biblico masivamente paralelo, el modelo es adecuado para traducir textos religiosos o historicos entre estas lenguas.
- Integracion en pipelines de NLP con `transformers`: al ser un modelo Marian compatible con la libreria, puede insertarse en flujos de traduccion por lotes con `MarianMTModel` y `MarianTokenizer`.
- Traduccion de atencion al cliente desde finlandes o hungaro hacia espanol: el modelo puede gestionar frases cortas y conversaciones simples, aunque no mantiene contexto conversacional mas alla de la frase.
- Generacion de datos paralelos sinteticos: util para aumentar corpus de entrenamiento en pares de bajos recursos mediante back-translation.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (tarea Translation multi-multi, dataset `tatoeba-test-v2020-07-28-v2023-09-26`):

| Metrica | Valor |
|---|---|
| BLEU | 48.2 |
| chr-F | 0.67434 |

No se han publicado resultados adicionales de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1 GB para los pesos (237,6 M de parametros x 4 bytes), mas memoria para activaciones y batch.
- VRAM estimada en FP16: aproximadamente 0,5 GB para los pesos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer`; tambien es compatible con endpoints de Hugging Face (tag `endpoints_compatible`). No se recomienda `llama.cpp` ni `Ollama` porque no son formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `opus-mt-tc-bible-big-urj-fra_ita_por_spa` | 237,6 M | No disponible | BLEU 48.2, chr-F 0.674 (Tatoeba multi-multi) | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-fi-es` | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-hu-es` | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| `facebook/nllb-200-distilled-600M` | 600 M | No disponible | No disponible | CC-BY-NC-4.0 | Hugging Face |

La comparativa con modelos bilingues de OPUS-MT es cualitativa: este modelo cubre trece lenguas fuente y cuatro destino en un unico checkpoint, mientras que los modelos bilingues cubren un solo par. NLLB-200 ofrece cobertura mas amplia de lenguas pero con licencia no comercial, lo que limita su uso en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con datos publicos de OPUS, el corpus biblico y HPLT, que pueden contener contenido sesgado, estereotipos historicos y material ofensivo.
- Riesgo de alucinacion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas o fuera de dominio.
- Limitaciones de contexto: no se especifica la longitud maxima de contexto; los modelos Marian suelen estar limitados a unas pocas centenas de tokens por frase.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantia.
- Caveat de produccion: el pipeline `translation` fue eliminado en `transformers` 5; debe usarse `MarianMTModel` y `MarianTokenizer` directamente o instalar `transformers<5`.
- El token de idioma destino es obligatorio; omitirlo produce resultados incorrectos.
- No soporta tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-urj-fra_ita_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/urj-fra%2Bita%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-08-17
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- A massively parallel Bible corpus: https://aclanthology.org/L14-1215/
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-fra+ita+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.zip
- Traducciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-fra+ita+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.test.txt
- Puntuaciones del test set: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-fra+ita+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-08-17.eval.txt
