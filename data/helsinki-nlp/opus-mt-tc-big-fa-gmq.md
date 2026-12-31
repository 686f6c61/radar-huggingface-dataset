# Helsinki-NLP/opus-mt-tc-big-fa-gmq

## Resumen

`opus-mt-tc-big-fa-gmq` es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion de tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce de persa (fas) a lenguas nordicas o escandinavas (codigo gmq), con el danes (dan) como idioma destino validado en la model card.

El modelo emplea una arquitectura transformer de tipo encoder-decoder en configuracion "big" (la variante grande de Marian NMT) y cuenta con 236.580.226 parametros. Se entrena sobre el corpus opusTCv20210807 y forma parte del reto Tatoeba Translation Challenge, una iniciativa orientada a cubrir pares de lenguas de recursos limitados.

Su relevancia actual reside en que ofrece una traduccion persa-danes de calidad razonable publicada con licencia permisiva (Apache 2.0 o CC-BY 4.0), lo que permite integrarla en productos sin las restricciones de los sistemas propietarios. El modelo esta orientado a inferencia de texto a texto y no incorpora capacidades generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (transformer-big de Marian NMT), convertido a PyTorch con transformers |
| Parametros totales | 236.580.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Persa (fas) como origen; danes (dan) como destino validado |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

Se trata de un transformer estandar de tipo encoder-decoder en configuracion "big", entrenado originalmente con Marian NMT (implementacion en C++) y posteriormente convertido al formato de la libreria transformers de Hugging Face. El modelo esta disenado para tareas de texto a texto con un token inicial de idioma destino cuando se manejan multiples destinos.

El entrenamiento utiliza datos del corpus opusTCv20210807, extraidos de OPUS y procesados con SentencePiece con vocabulario de 32.000 unidades en origen y destino (spm32k, spm32k). El modelo se publico el 23 de julio de 2022 (fecha de liberacion) y se subio a Hugging Face el 12 de agosto de 2022.

## Capacidades

- Traduccion automatica de texto persa a danes.
- Generacion de texto a texto de tipo seq2seq, limitada al par de idiomas entrenado.
- Uso de token inicial de idioma destino para seleccionar el idioma de salida cuando corresponde.
- No dispone de razonamiento general, generacion de codigo, matematicas ni vision.
- No dispone de tool calling ni capacidades de agente verificadas.

## Casos de uso

- Traduccion de contenido editorial persa a danes: el modelo permite traducir articulos y textos de modo automatizado dentro de una tuberia de edicion.
- Catalogacion multilingue de documentos: soporta la indexacion de textos en persa y su consulta posterior en danes.
- Atencion al cliente en entornos con usuarios persoparlantes: permite traducir consultas a danes para su tratamiento por un sistema o agente humano.
- Traduccion de avisos y comunicaciones institucionales: ideal para documentos breves y de estructura estable.
- Investigacion academica en traduccion de lenguas de recursos limitados: el modelo sirve como linea base reproducible en estudios comparativos.
- Procesamiento batch de grandes volúmenes textuales: al ser un modelo seq2seq de 236 millones de parametros, se puede ejecutar en CPU en entornos con throughput moderado.

## Benchmarks y rendimiento

| Par de idiomas | Dataset | BLEU | chr-F | Frases | Palabras |
|---|---|---|---|---|---|
| fas-dan | flores101-devtest | 22,7 | 0,50857 | 1012 | 24638 |

Estos resultados figuran en el model-index y en la model card del autor. No hay disponibles datos comparativos con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision FP16 (236 millones de parametros x 2 bytes), mas el espacio para el tokenizador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en GPUs de datacenter (A100, H100) si se comparten recursos.
- Cabe en GPU consumer: si, de forma holgada.
- Opciones de despliegue: transformers, Marian NMT, y la mayoria de servidores de inferencia basados en transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion comparativa con modelos comparables en los datos proporcionados. Como referencia, los modelos de la familia OPUS-MT comparten arquitectura y licencia, pero no se dispone de cifras de esos modelos en este contexto.

| Modelo | Parametros | Contexto | BLEU (FLORES) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-fa-gmq | 236.580.226 | No disponible | 22,7 | Apache 2.0 / CC-BY 4.0 | Hugging Face |
| Otros modelos OPUS-MT fa-* | No disponible | No disponible | No disponible | Apache 2.0 / CC-BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos: el entrenamiento sobre datos publicos puede incorporar estereotipos y contenidos problematicos.
- Riesgo de alucinacion: presente en todos los sistemas de traduccion neuronal, especialmente con entradas ambiguas.
- Limitaciones de contexto: no se dispone de informacion sobre longitud maxima; el modelo esta optimizado para frases, no para documentos largos.
- Restricciones de licencia: es necesario citar el trabajo original al usar el modelo.
- Caveat de produccion: la tuberia `translation` recomendada en versiones anteriores fue eliminada en transformers 5; es preciso usar `MarianMTModel` y `MarianTokenizer` directamente o instalar `transformers<5`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fa-gmq
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/fas-gmq/opusTCv20210807_transformer-big_2022-07-23.zip
- Documentacion Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Paper OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Paper Tatoeba Translation Challenge: https://aclanthology.org/2020.wmt-1.139/
- Corpus OPUS: https://opus.nlpl.eu/
