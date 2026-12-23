# Helsinki-NLP/faroese-mt-marian-is-fo

## Resumen

`faroese-mt-marian-is-fo` es un modelo de traduccion automatica neural islandes-faroes desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki). Se trata de un transformer seq2seq de tipo Marian, entrenado desde cero con 6 capas de encoder y 6 de decoder (d=512) y un vocabulario conjunto de 8.000 unidades SentencePiece. Con 48,7 millones de parametros, es una alternativa ligera al ajuste fino sobre NLLB-1.3B del mismo grupo (`faroese-mt-nllb-1.3b-is-fo`).

El modelo resuelve la traduccion directa entre islandes y faroes, un par de lenguas nordicas con recursos limitados. Su relevancia radica en que ofrece un rendimiento competitivo (BLEU 17,84 y chrF++ 43,05 en FLORES+ devtest) con una huella de 0,4 GB, lo que permite desplegarlo en CPU o en GPUs de consumo, a diferencia de las alternativas basadas en NLLB de 1.300 millones de parametros.

La arquitectura es un transformer-base con post-normalizacion y embeddings atados, entrenado con datos paralelos de Sprotin, OPUS, MMG-2026 y el conjunto danes-faroes de NLLB. La licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (6 capas encoder, 6 capas decoder, d=512, post-normalizacion, embeddings atados) |
| Parametros totales | 48.767.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (traduccion oracion por oracion; se recomienda dividir textos largos en oraciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a 8/4 bits no documentada por el autor) |
| Idiomas soportados | islandes (is), faroes (fo) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (Hugging Face transformers) y modelo Marian original en el subdirectorio `marian/` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian transformer-base: 6 capas de encoder y 6 de decoder con dimension oculta 512, normalizacion posterior a cada subcapa, embeddings atados entre entrada y salida, dropout de 0,1 y label smoothing de 0,1. El vocabulario conjunto de 8.000 unidades SentencePiece cubre ambos idiomas. El entrenamiento uso Adam con tasa de aprendizaje 3e-4, parada temprana por entropia cruzada en dev y seleccion del checkpoint con mejor chrF++ en FLORES+ dev.

Los datos de entrenamiento combinan: Sprotin_parallel (traducciones humanas, con el lado ingles traducido al islandes mediante el modelo Firefox Translations en-is), wikimedia y translatewiki filtrados de OPUS (tambien traducidos al islandes), 196 pares directos islandes-faroes de OPUS, 2,3 millones de oraciones de MMG-2026 (faroes original con islandes sintetico generado por retro-traduccion con `Helsinki-NLP/faroese-mt-nllb-1.3b-fo-is`) y el conjunto de entrenamiento danes-faroes de `Helsinki-NLP/faroese-mt-nllb-1.3b-da-fo` con las oraciones fuente marcadas con `<da>`. Gran parte del texto no faroes es traduccion automatica, por lo que los errores pueden propagarse al modelo. Los pares que solapaban con FLORES+ se eliminaron del entrenamiento.

## Capacidades

- Traduccion de texto islandes a faroes (direccion is-fo) a nivel de oracion.
- Generacion de texto seq2seq mediante `AutoModelForSeq2SeqLM` de transformers o el decoder nativo de Marian.
- Procesamiento por lotes con padding y `batch_decode`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a los dos idiomas del par (is, fo); el conjunto danes-faroes se uso solo como datos auxiliares con marca `<da>`.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Traduccion de documentacion oficial y textos administrativos entre islandes y faroes: el modelo procesa oraciones de forma independiente, por lo que se puede integrar en un pipeline que divida parrafos en oraciones y las traduzca en lote con `tok(..., padding=True)`.
- Localizacion de contenido web o aplicaciones para la comunidad faroes: con 0,4 GB de pesos y 48,7 M de parametros, se puede servir en una CPU con latencia baja para traducciones bajo demanda.
- Generacion de subtitulos y transcripciones: al traducir oracion por oracion encaja de forma natural con segmentos de subtitulado, y el chrF++ de 43,05 indica una calidad razonable a nivel de caracter para textos cortos.
- Traduccion de correos y comunicaciones internas en entornos bilingues islandes-faroes: el modelo es lo bastante pequeno para ejecutarse en un portatil o en un contenedor sin GPU.
- Prototipado y evaluacion de sistemas de MT para lenguas nordicas de bajos recursos: sirve como linea base ligera frente a NLLB-1.3B para comparar coste y calidad en experimentos academicos.
- Traduccion de contenido de archivo o corpus historicos digitalizados: el bajo coste de inferencia permite procesar grandes volumenes de oraciones sin infraestructura GPU dedicada.
- Integracion en pipelines de investigacion sobre traduccion automatica de lenguas minoritarias: el codigo y las configuraciones estan publicados en el repositorio `Helsinki-NLP/FaroeseMT`, lo que facilita reproducir el entrenamiento y adaptarlo a otros pares.

## Benchmarks y rendimiento

Evaluacion en FLORES+ devtest (1.012 oraciones), sacreBLEU con beam size 6, segun el model-index del autor:

| Modelo | BLEU | chrF++ |
|---|---|---|
| faroese-mt-marian-is-fo | 17,84 | 43,05 |
| faroese-mt-nllb-1.3b-is-fo | 20,07 | 44,88 |
| facebook/nllb-200-distilled-1.3B (sin ajuste fino) | 16,15 | 39,66 |

Las puntuaciones son automaticas y no hubo evaluacion humana. El checkpoint se selecciono con FLORES+ dev y se eliminaron del entrenamiento los pares que solapaban con FLORES+.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (48,7 M de parametros en fp32 ocupan aproximadamente 195 MB; el repositorio completo pesa 0,4 GB).
- GPU recomendadas: cualquier GPU consumer, incluidas GTX 1060, RTX 3060 o RTX 4090; tambien es viable en CPU.
- Cabe en cualquier GPU consumer y en Raspberry Pi o portatiles sin GPU dedicada.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), Marian (`marian-decoder` con soporte SentencePiece) y, previsiblemente, servidores de inferencia compatibles con transformers como TGI; no hay pesos GGUF publicados para llama.cpp u Ollama.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES+ devtest) | chrF++ | Licencia | Formato |
|---|---|---|---|---|---|---|
| faroese-mt-marian-is-fo | 48,7 M | no disponible | 17,84 | 43,05 | CC BY 4.0 | safetensors, Marian |
| faroese-mt-nllb-1.3b-is-fo | 1,3 B (aproximado, segun nombre) | no disponible | 20,07 | 44,88 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| facebook/nllb-200-distilled-1.3B (sin ajuste fino) | 1,3 B | no disponible | 16,15 | 39,66 | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

El modelo Marian sacrifica aproximadamente 2,2 puntos de BLEU frente al ajuste fino de NLLB-1.3B, pero reduce el tamano en mas de un orden de magnitud y supera claramente a NLLB-200-distilled-1.3B sin ajustar. No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos, pero el modelo se entreno con datos mayoritariamente traducidos de forma automatica (Sprotin, OPUS, MMG-2026), lo que puede introducir sesgos y errores heredados de los sistemas de traduccion previos.
- Riesgo de alucinacion: como todo modelo seq2seq de traduccion, puede generar traducciones fluidas pero incorrectas en oraciones ambiguas o fuera de dominio; no se ha evaluado con metrica humana.
- Limitaciones de contexto: traduce oracion por oracion; no se debe pasar un texto largo sin segmentar previamente en oraciones, ya que no hay documentacion sobre longitud maxima de contexto.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero parte de los datos de entrenamiento se tradujeron con modelos NLLB y MMG-2026 tiene su propia licencia por corpus, lo que puede afectar a la redistribucion de los datos derivados.
- Caveat importante: el split de test de Sprotin forma parte de los datos de entrenamiento, por lo que no debe usarse para evaluar el modelo. Las puntuaciones publicadas son solo automaticas y no verificadas (`verified: false` en el model-index).
- El modelo solo cubre la direccion islandes a faroes; no se documenta la direccion inversa en esta ficha.
- La cuantizacion no esta documentada por el autor; no hay pesos GGUF ni versiones cuantizadas publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/faroese-mt-marian-is-fo
- Modelo NLLB comparable: https://huggingface.co/Helsinki-NLP/faroese-mt-nllb-1.3b-is-fo
- Dataset FLORES+: https://huggingface.co/datasets/openlanguagedata/flores_plus
- Dataset Sprotin_parallel: https://huggingface.co/datasets/barbaroo/Sprotin_parallel
- Dataset MMG-2026: https://huggingface.co/datasets/Setur/MMG-2026
- OPUS: https://opus.nlpl.eu
- Codigo y configuraciones de entrenamiento: https://github.com/Helsinki-NLP/FaroeseMT
- Marian NMT: https://marian-nmt.github.io
