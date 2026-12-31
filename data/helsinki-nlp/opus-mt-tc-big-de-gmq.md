# Helsinki-NLP/opus-mt-tc-big-de-gmq

## Resumen

opus-mt-tc-big-de-gmq es un modelo de traduccion automatica neuronal desarrollado por el grupo de Tecnologia del Lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde aleman (deu) hacia lenguas nordicas septentrionales (gmq): danes, islandes, noruego bokmal y sueco, con etiquetas de idioma adicionales validas para feroes, nynorsk, noruego antiguo y otras variantes.

Se trata de un modelo Marian de tipo transformer-big con 234,5 millones de parametros, entrenado sobre corpus paralelos extraidos de OPUS y publicado en version original el 25 de julio de 2022 y convertido a PyTorch para la libreria transformers de Hugging Face. Su relevancia actual reside en que cubre un par de lenguas de bajos recursos como el islandes con un modelo unico multilingue de destino, bajo licencia permisiva (Apache 2.0 o CC-BY 4.0), y con resultados BLEU publicados sobre FLORES-101 y Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 234.503.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; pesos en fp32/bf16 segun el checkpoint convertido a PyTorch |
| Idiomas soportados | Origen: aleman (deu). Destino: danes (dan), islandes (isl), noruego bokmal (nob), sueco (swe); etiquetas adicionales validas: feroes (fao), nynorsk (nno), noruego antiguo (non), jutlandes (jut), norn (nrn), ovd, qer, rmg |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow; convertido desde el checkpoint original Marian |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian NMT, una implementacion en C++ de un transformer encoder-decoder, en su variante transformer-big. Es un modelo de traduccion multilingue con un unico idioma de origen (aleman) y multiples idiomas de destino, que se selecciona mediante un token inicial de idioma con la forma `>>id<<` (por ejemplo, `>>dan<<` o `>>swe<<`).

Los datos de entrenamiento proceden del repositorio OPUS y las canalizaciones de entrenamiento siguen los procedimientos de OPUS-MT-train. El checkpoint original es `opusTCv20210807_transformer-big_2022-07-25.zip`. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; en modelos Marian de este tipo el entrenamiento es supervisado sobre corpus paralelos.

## Capacidades

- Traduccion automatica de aleman a danes, islandes, noruego bokmal y sueco, con seleccion de idioma destino mediante token inicial.
- Generacion de texto a texto (text2text-generation) en el contexto de tareas de traduccion.
- Soporte multilingue de destino con un solo modelo: permite cubrir varios idiomas nordicos sin desplegar un checkpoint por par.
- Etiquetas de destino adicionales para variantes minoritarias (feroes, nynorsk, noruego antiguo, etc.), aunque el autor solo valida explicitamente los pares deu-dan, deu-isl, deu-nob y deu-swe.
- No dispone de tool calling, modo de razonamiento, vision, audio ni capacidades de agente; es un modelo puramente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica del aleman a lenguas nordicas: el modelo permite generar versiones en danes, sueco, noruego bokmal e islandes de manuales y articulos, reutilizando un unico despliegue para varios mercados.
- Localizacion de sitios web y productos para el mercado nordico: integrado en un pipeline de preprocesado que envia cada segmento con el token `>>id<<` correspondiente al idioma destino.
- Atencion al cliente multilingue en comercio electronico: traduccion de tickets y correos de clientes germanoparlantes a los idiomas del equipo de soporte nordico.
- Traduccion de contenidos editoriales y cientificos: util para corpus de investigacion que necesitan versiones en islandes o noruego, donde existen menos alternativas de codigo abierto.
- Construccion de corpus paralelos sinteticos: generacion masiva de pares aleman-nordico para entrenar o evaluar otros modelos de traduccion o sistemas de recuperacion multilingue.
- Subtitulado y transcripcion de contenidos audiovisuales: traduccion por segmentos de guiones o transcripciones en aleman hacia danes o sueco antes de la revision humana.
- Normalizacion de datos en pipelines de analitica multilingue: conversion de reseñas o formularios en aleman a un idioma comun del equipo analitico.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados externamente).

| Par | Dataset | BLEU | chr-F |
|---|---|---|---|
| deu-dan | flores101-devtest | 35.6 | 0.62363 |
| deu-isl | flores101-devtest | 20.6 | 0.48691 |
| deu-nob | flores101-devtest | 25.3 | 0.55765 |
| deu-swe | flores101-devtest | 34.7 | 0.62323 |
| deu-dan | tatoeba-test-v2021-08-07 | 58.7 | 0.74306 |
| deu-isl | tatoeba-test-v2021-08-07 | 47.1 | 0.65180 |
| deu-nob | tatoeba-test-v2021-08-07 | 52.5 | 0.71062 |
| deu-swe | tatoeba-test-v2021-08-07 | 58.3 | 0.72658 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones oficiales con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1 GB para los 234,5 millones de parametros, mas el espacio de activaciones y la cache de atencion segun la longitud de secuencia (estimacion basada en el tamano del modelo, no declarada por el autor).
- En fp16 o bf16 la huella de pesos se reduce aproximadamente a la mitad, alrededor de 470 MB.
- Cabe en cualquier GPU consumer moderna con 4 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para cargas por lotes moderadas.
- GPU recomendadas para produccion de alto rendimiento: A100, H100, L4 o A10, aunque el modelo es lo suficientemente pequeno para no requerir aceleradores de gran memoria.
- Opciones de despliegue: transformers con MarianMTModel y MarianTokenizer, servidores de inferencia basados en transformers (TGI), exportacion a ONNX para runtime optimizado. La compatibilidad con llama.cpp u Ollama no esta documentada en la informacion disponible, ya que el modelo no es de arquitectura tipo decoder autoregresivo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-de-gmq | 234,5 M | no disponible | deu a dan, isl, nob, swe y variantes | Apache 2.0 o CC-BY 4.0 | Hugging Face (Helsinki-NLP) |
| Otros modelos OPUS-MT de pares individuales (p. ej. deu-dan) | no disponible | no disponible | par unico | Apache 2.0 o CC-BY 4.0 | Hugging Face (Helsinki-NLP) |
| Modelos NMT genericos multilingues de gran escala | no disponible | no disponible | cientos de idiomas | variable | Hugging Face / APIs comerciales |

No se dispone en la informacion proporcionada de datos concretos de modelos comparables alternativos con parametros, contexto y rendimiento verificables; la comparativa se limita a senalar que opus-mt-tc-big-de-gmq agrupa varios destinos nordicos en un unico checkpoint frente a los modelos OPUS-MT de par individual.

## Limitaciones y advertencias

- El modelo se entrena con conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales; el autor incluye un aviso explicito al respecto.
- Riesgo de alucinacion y de traducciones incorrectas en terminologia especializada, nombres propios y textos muy tecnicos.
- El islandes obtiene resultados notablemente inferiores al resto de destinos (BLEU 20,6 en FLORES frente a 35,6 en danes), lo que refleja menores recursos de entrenamiento.
- Es obligatorio anteponer el token de idioma destino (`>>dan<<`, `>>isl<<`, `>>nob<<`, `>>swe<<`, etc.); sin el, la salida no es fiable.
- La longitud de contexto no esta documentada en la informacion proporcionada; textos largos deben segmentarse en frases.
- No esta validado para otros pares distintos de deu-dan, deu-isl, deu-nob y deu-swe, aunque existan etiquetas para variantes adicionales.
- La licencia doble (Apache 2.0 o CC-BY 4.0) permite uso comercial, pero conviene verificar la atribucion requerida en el caso de CC-BY 4.0 y las condiciones del corpus OPUS subyacente.
- Uso previsto exclusivamente de traduccion; no es apto para generacion abierta, razonamiento ni tareas de agente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-de-gmq
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- Repositorio OPUS: https://opus.nlpl.eu/
- OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README de modelos deu-gmq del Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/deu-gmq/README.md
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Checkpoint original: https://object.pouta.csc.fi/Tatoeba-MT-models/deu-gmq/opusTCv20210807_transformer-big_2022-07-25.zip
