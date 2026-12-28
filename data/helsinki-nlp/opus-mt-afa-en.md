# Helsinki-NLP/opus-mt-afa-en

## Resumen

`Helsinki-NLP/opus-mt-afa-en` es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion en tecnologias del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde un conjunto de lenguas afroasiaticas hacia el ingles: somali, tigrina, amharico, hebreo, maltes, arabe (varias variedades), hausa, kabyle, tarifit, tachelhit y otras variedades recogidas bajo la etiqueta generica `afa`. El modelo se publico en 2022 a partir de pesos entrenados en 2020 dentro del Tatoeba Challenge y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de la traduccion multilingue de origen hacia una unica lengua destino (ingleis) para lenguas de recursos limitados o muy limitados, donde no siempre existen sistemas dedicados por par de idiomas. Utiliza una arquitectura transformer encoder-decoder de Marian con preprocesamiento de normalizacion y tokenizacion SentencePiece compartida (`spm32k`).

Su relevancia actual radica en que ofrece una linea base ligera, de codigo abierto y sin restricciones comerciales, para tareas de traduccion de bajo y medio recurso, facil de desplegar con la libreria `transformers` o en formato convertido para inferencia en CPU. Es un modelo de traduccion pura: no incorpora razonamiento, generacion abierta ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible (el repositorio ocupa 1,2 GB; la model card no declara el conteo exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card (Marian usa habitualmente secuencias cortas de entrada por segmento) |
| Tipos de cuantizacion | no declarados por el autor; al ser un modelo transformer de pesos en punto flotante puede cuantizarse a int8/FP16 en despliegues propios |
| Idiomas soportados | origen: `so` (somali), `ti` (tigrina), `am` (amharico), `he` (hebreo), `mt` (maltes), `ar` (arabe), `afa` (grupo afroasiatico, incluye acm, afb, amh, apc, ara, arq, ary, arz, hau_Latn, heb, kab, mlt, rif_Latn, shy_Latn, som, tir); destino: `en` (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors/PyTorch en Hugging Face; pesos originales en el paquete `opus2m-2020-07-31.zip` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar transformer encoder-decoder de Marian, la misma familia empleada en el resto de modelos OPUS-MT. El preprocesamiento consiste en normalizacion del texto seguida de tokenizacion con SentencePiece de vocabulario compartido de 32.000 piezas (`spm32k,spm32k`), tanto para el origen como para el destino.

Se entreno sobre corpus paralelos del ecosistema OPUS, agrupando multiples lenguas afroasiaticas en la parte del codificador y el ingles como unica lengua de salida del decodificador. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo ajuste por RLHF o DPO; en esta familia de modelos OPUS-MT el entrenamiento es supervisado sobre pares paralelos, sin ajuste por preferencias. La fecha de entrenamiento declarada es el 31 de julio de 2020 y el commit de referencia de Helsinki-NLP es `480fcbe0ee1bf4774bcbe6226ad9f58e63f6c535`.

## Capacidades

- Traduccion automatica multilingue de origen a ingles para lenguas afroasiaticas (somali, tigrina, amharico, hebreo, maltes, arabe, hausa, kabyle, tarifit, tachelhit y variedades arabes dialectales).
- Generacion de texto condicionada a la tarea `text2text-generation` mediante el pipeline `translation` de `transformers`.
- Compatible con el servidor `endpoints_compatible` de Hugging Face.
- No dispone de tool calling, function calling, capacidad de agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo conversacional: no mantiene dialogo multiturno ni genera texto libre, solo traduce.
- No dispone de capacidad de traduccion inversa (ingles a afroasiatico) en este modelo.

## Casos de uso

- Traduccion de documentacion humanitaria y de cooperacion al desarrollo: el modelo permite trasladar informes, formularios y material de campo desde somali, amharico o tigrina al ingles, que suele ser la lengua puente en organismos internacionales.
- Atencion al ciudadano en contextos migratorios: traduccion de solicitudes y comunicaciones en hebreo, arabe o somali hacia ingles para personal que solo maneja esta ultima lengua en centros de acogida.
- Procesamiento de contenido web multilingue: normalizacion de titulares, comentarios y articulos provenientes de medios en arabigo maltes o amharico hacia un corpus comun en ingles para analisis posterior.
- Investigacion en linguistica computacional: uso como linea base para evaluar mejoras en traduccion de lenguas de bajos recursos, con particiones de evaluacion publicadas en el test set de Tatoeba.
- Etiquetado de datos para minería de textos: traduccion automatica de grandes lotes de oraciones y posterior enriquecimiento o clasificacion en ingles dentro de pipelines de anotacion.
- Traduccion de subtitulos y transcripciones en proyectos de preservacion cultural: conversion de material audiovisual transcribido en lengua origen a ingles para archivo y difusion.
- Integracion como preprocesado en búsqueda multilingue: cuando se dispone de una interfaz de busqueda en ingles, este modelo traduce las consultas o el indice de origen para habilitar recuperacion en lenguas sin soporte propio.

## Benchmarks y rendimiento

Resultados declarados por el autor en `Tatoeba-test` (BLEU y chr-F):

| Test set | BLEU | chr-F |
|---|---|---|
| amh-eng | 35,9 | 0,550 |
| ara-eng | 36,6 | 0,543 |
| hau-eng | 11,9 | 0,327 |
| heb-eng | 42,7 | 0,591 |
| kab-eng | 4,3 | 0,213 |
| mlt-eng | 44,3 | 0,618 |
| multi-eng (agregado) | 27,1 | 0,464 |
| rif-eng | 3,5 | 0,141 |
| shy-eng | 0,6 | 0,125 |
| som-eng | 23,6 | 0,472 |
| tir-eng | 13,1 | 0,328 |

No hay tabla comparativa con otros modelos en la model card. Los resultados muestran una calidad muy desigual segun la lengua: alto rendimiento en maltes y hebreo, medio en somali, amharico, arabe y tigrina, y bajo o muy bajo en cabile, tarifit, tachelhit y hausa.

## Requisitos de hardware

- Las cifras exactas de VRAM no las declara el autor; el repositorio ocupa 1,2 GB, por lo que se espera un consumo de memoria en inferencia en el orden de 1 a 2 GB en FP16 y la mitad en int8.
- Cabe en cualquier GPU consumer moderna (RTX 3060 o superiores, e incluso tarjetas con 4 GB de VRAM) y es viable en CPU para lotes pequeños.
- Despliegues posibles: `transformers` con el pipeline `translation`, conversión a CTranslate2 para inferencia eficiente en CPU/GPU, y exportación a ONNX. No hay GGUF publicado por el autor.
- No dispone de servidor de alto rendimiento como vLLM o TGI con soporte especifico declarado para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Idiomas origen |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-afa-en | no disponible | no disponible | BLEU 27,1 agregado en Tatoeba (multi-eng) | Apache 2.0 | afroasiatico a ingles |
| Helsinki-NLP/opus-mt-ar-en | no disponible en esta ficha | no disponible | no consultado | Apache 2.0 | arabe a ingles |
| Helsinki-NLP/opus-mt-afa-afa | no disponible | no disponible | no consultado | Apache 2.0 | dentro del grupo afroasiatico |
| NLLB-200 (Meta, distilado) | 600M–54B segun version | 512 tokens | no disponible en esta ficha | CC-BY-NC 4.0 (no comercial en la mayoria de versiones) | 200 lenguas |

La alternativa mas directa es la familia OPUS-MT de modelos dedicados por par de idioma, que suele obtener BLEU superior en el par concreto que cubre. NLLB-200 ofrece cobertura mas amplia y traduccion bidireccional, pero con licencia no comercial en la mayoria de sus versiones publicadas, frente a Apache 2.0 en este modelo.

## Limitaciones y advertencias

- Los resultados BLEU son muy bajos en beberapa lenguas (cabyle 4,3; tarifit 3,5; tachelhit 0,6), lo que advierte de que el modelo puede producir traducciones deficientes o incoherentes en esos pares.
- El modelo solo traduce a ingles y no a la inversa.
- Las lenguas de origen con pocos datos pueden presentar sesgos derivados de los corpus OPUS (dominio publico, wikipedia, subtitulos, noticias), sesgando el registro y el vocabulario.
- Riesgo de alucinacion y de omisiones en frases largas o fuera de dominio, comportamiento tipico en modelos de traduccion neuronales.
- El modelo esta pensado para segmentos cortos; la longitud de contexto efectiva no esta documentada en la model card.
- Al ser Apache 2.0, no hay restricciones de uso comercial derivadas de la licencia del modelo; sin embargo, los corpus de entrenamiento subyacentes pueden tener restricciones propias que conviene revisar antes de un uso comercial intensivo.
- La model card no documenta evaluaciones fuera de Tatoeba ni protocolos de seguridad; no debe usarse en aplicaciones de alta criticidad (traduccion juridica, medica o de asilo) sin revision humana.
- El modelo asume texto con codificacion y tokenizacion SentencePiece; entradas muy ruidosas o con mezcla de scripts pueden degradar la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-afa-en
- README de la tarea Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/afa-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-eng/opus2m-2020-07-31.zip
- Set de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-eng/opus2m-2020-07-31.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/afa-eng/opus2m-2020-07-31.eval.txt
- Articulo de OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
