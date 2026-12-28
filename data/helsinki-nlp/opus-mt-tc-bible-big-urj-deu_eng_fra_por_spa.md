# Helsinki-NLP/opus-mt-tc-bible-big-urj-deu_eng_fra_por_spa

## Resumen

`opus-mt-tc-bible-big-urj-deu_eng_fra_por_spa` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde lenguas uralicas (familia `urj`: fines, estonio, hungaro, komi, udmurt, mari, saami, carelio, vepso, votico, livonio, moksha, erzya, entre otras) hacia cinco lenguas de destino: aleman, ingles, frances, portugues y espanol.

Se trata de un transformer "big" de Marian NMT (aproximadamente 237 millones de parametros) entrenado con datos de OPUS, en concreto el corpus `opusTCv20230926max50+bt+jhubc`, que combina el Tatoeba Translation Challenge, datos biblicos masivamente paralelos y datos bilingues de HPLT. El modelo emplea un token inicial de idioma de destino (`>>deu<<`, `>>eng<<`, etc.) para seleccionar la lengua de salida, lo que permite cubrir cinco direcciones de traduccion con un unico conjunto de pesos.

Su relevancia radica en cubrir combinaciones linguisticas de muy bajos recursos (lenguas uralicas minoritarias) hacia lenguas mayoritarias, un escenario donde los modelos multilingues genericos suelen tener un rendimiento pobre. La licencia Apache-2.0 facilita su uso comercial y su integracion en pipelines de traduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 237.207.526 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pytorch; cuantizacion no documentada por el autor) |
| Idiomas soportados | Origen (uralico): chm, est, fin, fkv, hun, izh, koi, kom, kpv, krl, liv, mdf, mrj, myv, sma, sme, smn, udm, vep, vot, vro. Destino: deu, eng, fra, por, spa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer encoder-decoder de Marian NMT, implementada originalmente en C++ y convertida a PyTorch para su uso con la libreria `transformers` (clases `MarianMTModel` y `MarianTokenizer`). La configuracion corresponde a la variante `transformer-big` del proyecto OPUS-MT. El preprocesamiento utiliza SentencePiece con vocabularios de 32k tokens (`spm32k,spm32k`).

Los datos de entrenamiento provienen del conjunto `opusTCv20230926max50+bt+jhubc`, que integra el Tatoeba Translation Challenge, el corpus biblico masivamente paralelo (A massively parallel Bible corpus) y datos bilingues de HPLT v1. El sufijo `bt` indica el uso de traduccion inversa (back-translation) para aumentar los datos, y `jhubc` hace referencia a la fuente de datos paralelos. El modelo se publico el 30 de mayo de 2024 y se subio al Hub el 8 de octubre de 2024. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni el uso de RLHF o DPO, que son tecnicas propias de modelos generativos y no se aplican habitualmente en NMT supervisado.

## Capacidades

- Traduccion automatica multilingue desde 21 lenguas uralicas hacia 5 lenguas de destino (aleman, ingles, frances, portugues y espanol).
- Seleccion de lengua de destino mediante token inicial (`>>deu<<`, `>>eng<<`, `>>fra<<`, `>>por<<`, `>>spa<<`), con etiqueta `>>xxx<<` adicional para casos no especificados.
- Generacion de texto a partir de texto (pipeline `text2text-generation`).
- Uso con la libreria `transformers` mediante `MarianMTModel` y `MarianTokenizer`.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al par origen-destino definido: no traduce entre las lenguas de destino ni desde las lenguas de destino hacia las uralicas.

## Casos de uso

- Traduccion de documentacion tecnica desde fines, estonio o hungaro hacia ingles o espanol: el modelo permite integrar en un pipeline de `transformers` la traduccion de manuales y guias para equipos que trabajan con lenguas uralicas, aprovechando que la salida en ingles o espanol es directamente consumible por el resto del flujo.
- Localizacion de contenido hacia cinco mercados de destino: con un unico modelo se pueden generar versiones en aleman, ingles, frances, portugues y espanol de un mismo texto fuente en una lengua uralica, seleccionando el idioma de salida mediante el token `>>id<<`.
- Traduccion de corpus linguisticos y de investigacion: el modelo es adecuado para proyectos de linguistica computacional que necesitan traducir corpus en lenguas uralicas minoritarias (komi, udmurt, mari, saami, vepso, votico) hacia lenguas mayoritarias para su analisis o anotacion.
- Procesamiento de contenido historico o religioso: dado que parte del entrenamiento proviene del corpus biblico paralelo, el modelo rinde especialmente bien en registros formales y textos con estructuras repetitivas o paralelas, como textos religiosos o administrativos.
- Traduccion de subtitulos o contenido audiovisual de lenguas nordicas y baltofinnicas: para fines, estonio o carelio, el modelo puede integrarse en un pipeline de post-edicion para generar subtitulos en ingles o espanol antes de la revision humana.
- Normalizacion de datos multilingues en pipelines de datos: en la construccion de datasets para entrenamiento de modelos, el modelo puede traducir muestras en lenguas uralicas a ingles para su inclusion en corpus de proposito general, con la ventaja de una licencia Apache-2.0 que permite uso comercial.
- Traduccion asistida en atencion al ciudadano: en administraciones o servicios publicos que atienden a comunidades hablantes de lenguas uralicas (por ejemplo, saami o fines en contextos nordicos), el modelo puede generar borradores de traduccion en ingles o espanol para revision posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (tatoeba_mt) | BLEU | 46.1 |
| Translation multi-multi | tatoeba-test-v2020-07-28-v2023-09-26 (tatoeba_mt) | chr-F | 0.6484 |

No se han publicado en la informacion disponible resultados desglosados por par de idiomas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 237 millones de parametros, en precision completa (fp32) se requieren aproximadamente 1 GB de pesos; en fp16/bf16, alrededor de 0,5 GB. La memoria total depende de la longitud de las secuencias y del tamano de lote.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y tambien en GPU de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (con `MarianMTModel` y `MarianTokenizer`), servidores de inferencia compatibles con `transformers` como TGI o vLLM (si bien Marian no es el caso de uso tipico de vLLM), y exportacion a ONNX para despliegue en produccion. No se documenta soporte nativo en llama.cpp ni en Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al tratarse de un modelo de 237M de parametros, la latencia por frase es baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-bible-big-urj-deu_eng_fra_por_spa | 237M | no disponible | BLEU 46.1 / chr-F 0.6484 (multi-multi, Tatoeba) | Apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT (pares individuales, p. ej. fin-deu) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Modelos NLLB de Meta (p. ej. NLLB-200) | 600M-54B segun variante | no disponible | no disponible en esta ficha | CC-BY-NC (variantes abiertas) | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos verificados frente a alternativas concretas; la comparativa se limita a senalar la existencia de otros modelos OPUS-MT de pares individuales y de la familia NLLB, sin cifras de rendimiento comparables.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena con conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales; la model card incluye una advertencia explicita al respecto.
- Riesgo de alucinacion: como todo modelo NMT, puede producir traducciones fluidas pero incorrectas, especialmente en frases largas o dominios alejados de los datos de entrenamiento.
- Limitaciones de contexto e idioma: no se documenta la longitud maxima de contexto; el modelo solo traduce desde las lenguas uralicas listadas hacia las cinco lenguas de destino, y no en sentido inverso ni entre lenguas de destino.
- Requisito de token de idioma: es obligatorio prefijar la frase con `>>id<<` para seleccionar la lengua de destino; omitirlo produce salidas incorrectas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el contenido generado puede heredar sesgos de los datos de entrenamiento.
- Caveat de produccion: la model card advierte de que el pipeline `translation` de `transformers` fue eliminado en la version 5; en versiones recientes debe usarse directamente `MarianMTModel` y `MarianTokenizer`, o instalar `transformers<5`.
- Cobertura desigual: al tratarse de un modelo multilingue con lenguas de muy bajos recursos, la calidad variara notablemente entre pares; no se aportan metricas desglosadas por idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-bible-big-urj-deu_eng_fra_por_spa
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Dashboard OPUS-MT: https://opus.nlpl.eu/dashboard/index.php?pkg=opusmt&test=all&scoreslang=all&chart=standard&model=Tatoeba-MT-models/urj-deu%2Beng%2Bfra%2Bpor%2Bspa/opusTCv20230926max50%2Bbt%2Bjhubc_transformer-big_2024-05-30
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- HPLT bilingual data v1: https://hplt-project.org/datasets/v1
- A massively parallel Bible corpus: https://aclanthology.org/L14-1215/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-30.zip
- Traducciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.test.txt
- Puntuaciones del conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/urj-deu+eng+fra+por+spa/opusTCv20230926max50+bt+jhubc_transformer-big_2024-05-29.eval.txt
