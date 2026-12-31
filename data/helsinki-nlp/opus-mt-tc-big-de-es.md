# Helsinki-NLP/opus-mt-tc-big-de-es

## Resumen

opus-mt-tc-big-de-es es un modelo de traduccion automatica neuronal especializado en el par aleman-espanol (deu-spa), desarrollado por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. Emplea una arquitectura transformer-big de Marian NMT y resuelve el problema de traduccion de texto aleman a espanol de forma directa y sin necesidad de prompts complejos, funcionando como sistema text2text-generation dedicado.

Con aproximadamente 234,6 millones de parametros y un repositorio de 3,1 GB, se situa en la categoria de modelos de traduccion de gran tamano para un par de idiomas concreto. Su relevancia actual radica en que sigue siendo una alternativa ligera y de licencia permisiva (Apache 2.0 o CC-BY 4.0) para pipelines de traduccion en produccion, con resultados publicados en multiples conjuntos de evaluacion WMT, Flores-101 y Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT), text2text-generation |
| Parametros totales | 234.625.551 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Aleman (deu) como origen; espanol (spa) como destino |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | Safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, un framework de traduccion automatica implementado en C++ puro y posteriormente convertido a PyTorch mediante la libreria transformers de Hugging Face. Pertenece a la serie opus-mt-tc (Tatoeba-Challenge) y fue entrenado con los procedimientos de OPUS-MT-train sobre datos paralelos extraidos del corpus OPUS.

La fecha de lanzamiento original es el 26 de julio de 2022, con publicacion en el Hub el 12 de agosto de 2022. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, dado que se trata de un modelo de traduccion supervisada, no de un modelo generativo con alineamiento por preferencias.

## Capacidades

- Traduccion automatica de aleman a espanol de texto plano.
- Generacion text2text orientada a tareas de traduccion.
- Procesamiento por lotes de varias frases simultaneamente (padding y generacion batch).
- Compatibilidad con el pipeline `translation` de transformers.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de capacidades de vision, audio ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Traduccion de documentacion tecnica alemana a espanol: el modelo puede procesar textos de manuales y guias mediante el pipeline de traduccion, siendo adecuado por su especializacion en el par deu-spa y su licencia permisiva.
- Localizacion de contenidos web: integracion en pipelines de CMS para traducir articulos o paginas alemanas a espanol de forma automatizada, aprovechando el procesamiento por lotes.
- Traduccion de correos y comunicaciones corporativas: uso en sistemas internos de empresa para convertir mensajes de aleman a espanol en tiempo real, con inferencia ligera en GPU de consumo.
- Subtitulado y traduccion de transcripciones: traduccion de transcripciones alemanas generadas por ASR a texto en espanol, como paso intermedio en pipelines de video.
- Generacion de corpus paralelos: creacion de datos de entrenamiento bilingues a partir de textos alemanes unilingues mediante traduccion automatica, aprovechando el modelo como traductor de referencia.
- Atencion al cliente multilingue: traduccion automatica de consultas de usuarios alemanes a espanol para que los agentes puedan responder, usando el modelo como capa de preprocesamiento ligera.
- Traduccion de documentacion legal o administrativa: procesamiento de textos formales alemanes a espanol cuando se requiere una solucion local sin dependencias de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Tarea | BLEU | chr-F |
|---|---|---|---|
| flores101-devtest | deu-spa | 24,9 | 0,53208 |
| news-test2008 | deu-spa | 26,6 | 0,54400 |
| tatoeba-test-v2021-08-07 | deu-spa | 50,8 | 0,69105 |
| newstest2009 | deu-spa | 25,9 | 0,53934 |
| newstest2010 | deu-spa | 33,8 | 0,60102 |
| newstest2011 | deu-spa | 31,3 | 0,57133 |
| newstest2012 | deu-spa | 32,6 | 0,58119 |
| newstest2013 | deu-spa | 32,4 | 0,57559 |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP32): aproximadamente 0,94 GB solo para pesos (234,6 M de parametros), mas overhead de activaciones y KV cache; estimacion practica de 2 a 3 GB.
- En FP16/BF16 los pesos ocupan alrededor de 0,47 GB, con un consumo total estimado de 1 a 2 GB.
- GPU recomendadas: el modelo cabe con holgura en cualquier GPU de consumo moderna, incluidas RTX 3060, RTX 4090 y superiores; tambien en GPUs de datacenter como A100 o H100, aunque estas estan sobredimensionadas para el modelo.
- Opciones de despliegue: transformers (PyTorch), Marian NMT original en C++, y potencialmente exportacion a formatos ligeros para inferencia en CPU.
- No se dispone de datos publicados de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| opus-mt-tc-big-de-es | 234,6 M | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| opus-mt-de-es (base) | No disponible | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-base-de-es | No disponible | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a modelos alternativos de otros autores para este par linguistico.

## Limitaciones y advertencias

- El modelo se entrena con datasets publicos que pueden contener contenido ofensivo, perturbador o estereotipos historicos y actuales, segun advierte el propio autor.
- Riesgo de alucinacion y errores de traduccion en dominios especializados, terminologia tecnica o textos ambiguos.
- Solo soporta el par aleman-espanol; no puede usarse para otros pares linguisticos ni como modelo generativo general.
- La licencia doble (Apache 2.0 o CC-BY 4.0) es permisiva para uso comercial, pero requiere atribucion en el caso de CC-BY 4.0.
- No se especifica la longitud maxima de contexto; textos muy largos pueden requerir segmentacion previa.
- No dispone de mecanismos de deteccion de toxicidad ni alineamiento por preferencias.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-de-es
- Modelo original: https://object.pouta.csc.fi/Tatoeba-MT-models/deu-spa/opusTCv20210807_transformer-big_2022-07-26.zip
- OPUS-MT-train GitHub: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba-Challenge README deu-spa: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/deu-spa/README.md
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- OPUS-MT project: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
