# Helsinki-NLP/opus-mt-bnt-en

## Resumen

Helsinki-NLP/opus-mt-bnt-en es un modelo de traduccion automatica neuronal desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde un grupo de lenguas bantu (suaheli, zulu, shona, kinyarwanda, xhosa, lingala, nyanda, luganda, tsonga, kirundi y otras) hacia el ingles, en un unico modelo multilingue de origen y monodireccional.

Se trata de un transformer encoder-decoder entrenado con pesos del paquete opus2m-2020-07-31 y preprocesado con normalizacion y SentencePiece de 32k tokens compartido. Con solo 234 descargas y 1 like en el momento de la consulta, es una pieza de infraestructura mas que un modelo de proposito general: sirve para cubrir pares linguisticos de bajos recursos que los grandes modelos multilingues suelen descuidar.

Su relevancia radica en la licencia Apache 2.0, su reducido tamano (repositorio de 0,9 GB en pesos originales) y su integracion directa con la libreria transformers (y potencialmente con TF via marian), lo que facilita el despliegue en entornos con recursos limitados para aplicaciones humanitarias, periodisticas o de investigacion linguistica en Africa subsahariana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Origen: sn, zu, rw, lg, ts, ln, ny, xh, rn, bnt (y constituyentes kin, lin, lug, nya, run, sna, swh, toi_Latn, tso, umb, xho, zul); destino: en |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible de forma explicita (repo de 0,9 GB; original en opus2m-2020-07-31.zip); integrable con transformers (PyTorch/TF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar Marian de traduccion neuronal, un transformer encoder-decoder con atencion completa. El preprocesado combina normalizacion de texto y tokenizacion SentencePiece con vocabularios de 32k (spm32k, spm32k). Los pesos originales provienen del paquete opus2m-2020-07-31, entrenado el 31 de julio de 2020 dentro del marco del Tatoeba Challenge de Helsinki-NLP.

No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de la fuente OPUS/Tatoeba, ni si se aplico RLHF o DPO. El modelo es unidireccional (bnt a en); no dispone de variante inversa en este repositorio. El identificador opus2m sugiere un presupuesto de entrenamiento de aproximadamente 2 millones de actualizaciones, aunque este dato no se explicita literalmente en la tarjeta del modelo.

## Capacidades

- Traduccion automatica multilingue desde lenguas bantu hacia ingles.
- Procesamiento de texto plano con normalizacion previa y tokenizacion SentencePiece.
- Compatible con el pipeline `translation` de transformers y con endpoints compatibles (tag `endpoints_compatible`).
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- La cobertura linguistica depende del grupo bantu; el rendimiento varia drasticamente entre lenguas (ver benchmarks).

## Casos de uso

- Traduccion de contenidos periodisticos y humanitarios: articulos, comunicados y noticias en suaheli, zulu o xhosa hacia ingles para su redistribucion en medios internacionales, aprovechando la licencia Apache 2.0 y su bajo coste de despliegue.
- Atencion al ciudadano en administraciones y ONG: conversion automatica de consultas recibidas en lenguas bantu a ingles para triaje por personal que no domina la lengua; el modelo puede ejecutarse localmente en CPU.
- Investigacion linguistica comparada: generacion de corpus paralelos bantu-ingles para estudios tipologicos o entrenamiento de modelos derivados, gracias a su integracion con transformers.
- Etiquetado y enriquecimiento de datos: traduccion a ingles de comentarios y formularios para aplicar posteriormente modelos de analisis de sentimiento o clasificacion entrenados en ingles.
- Despliegue en dispositivos con recursos limitados: el modelo cabe en un repositorio de 0,9 GB y puede ejecutarse en CPU o en GPUs consumer modestas para traduccion offline en zonas con conectividad limitada.
- Pipelines de datos multilingues: preprocesado de datasets OPUS o Tatoeba con traduccion automatica para aumentar la cobertura de pares linguisticos escasos en entrenamientos posteriores.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto Tatoeba-test (pares lengua-engles):

| Test set | BLEU | chr-F |
|---|---|---|
| kin-eng | 31,7 | 0,481 |
| lin-eng | 8,3 | 0,271 |
| lug-eng | 5,3 | 0,128 |
| multi-eng | 23,1 | 0,394 |
| nya-eng | 38,3 | 0,527 |
| run-eng | 26,6 | 0,431 |
| sna-eng | 27,5 | 0,440 |
| swa-eng | 4,6 | 0,195 |
| toi-eng | 16,2 | 0,342 |
| tso-eng | 100,0 | 1,000 |
| umb-eng | 8,4 | 0,231 |
| xho-eng | 37,2 | 0,554 |
| zul-eng | 40,9 | 0,576 |

Nota: el resultado tso-eng de 100,0 BLEU corresponde a un conjunto de test muy reducido y debe interpretarse con cautela. El resultado agregado multi-eng es 23,1 BLEU / 0,394 chrF.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por el tamano del repositorio (0,9 GB) y las caracteristicas de modelos Marian opus2m, la inferencia en fp32 requiere del orden de unos pocos GB de VRAM, aunque el dato exacto no esta publicado.
- GPU recomendadas: no hay recomendaciones publicadas; modelos de esta categoria suelen funcionar en cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 o H100, sin que el modelo las aproveche especialmente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer con unos pocos GB de VRAM, aunque no se especifica el dato exacto.
- Opciones de despliegue: transformers (PyTorch y TensorFlow segun los tags), pipeline `translation`, y potencialmente llama.cpp, Ollama o vLLM no estan verificados como soportados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento BLEU | Disponibilidad |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bnt-en | no disponible | no disponible | Apache 2.0 | 23,1 multi-eng | Hugging Face |
| Helsinki-NLP/opus-mt-sw-en | no disponible | no disponible | Apache 2.0 | no disponible | Hugging Face (modelo especifico para suaheli) |
| NLLB-200 (Meta) | 600M (variante distilled) | no disponible | CC-BY-NC 4.0 | no disponible en esta ficha | Hugging Face |
| M2M-100 (Meta) | 418M / 1,2B | no disponible | MIT | no disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos cuantitativos adicionales en la informacion proporcionada. La diferencia clave es la licencia: OPUS-MT usa Apache 2.0 (permisiva para uso comercial), mientras que NLLB-200 restringe el uso comercial con CC-BY-NC.

## Limitaciones y advertencias

- Rendimiento muy desigual entre lenguas: BLEU de 40,9 en zulu frente a 4,6 en suaheli o 5,3 en luganda, lo que hace al modelo inadecuado para algunas de las lenguas listadas sin evaluacion previa.
- El resultado de 100,0 BLEU en tsonga se basa en un conjunto de test muy pequeno y no es representativo.
- Riesgo de alucinacion y errores de traduccion en nombres propios, terminologia tecnica y contenidos culturalmente especificos, especialmente en lenguas de bajos recursos.
- Longitud de contexto no publicada; probablemente limitada y sin mecanismos de atencion eficiente, lo que puede degradar la calidad en textos largos.
- Modelo unidireccional (bnt a en): no traduce de ingles hacia lenguas bantu.
- Sesgos potenciales derivados de los datos OPUS/Tatoeba, que pueden estar sesgados hacia dominios concretos (textos biblicos, subtitulos, contenido web).
- Modelo entrenado en 2020: no incorpora mejoras recientes en traduccion automatica neuronal.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el origen de los datos de entrenamiento si necesita garantias adicionales.
- En produccion, se recomienda validar manualmente las traducciones en las lenguas de interes y, si es necesario, entrenar variantes especificas por par linguistico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bnt-en
- README del proyecto Tatoeba Challenge (bnt-eng): https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bnt-eng/README.md
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bnt-eng/opus2m-2020-07-31.zip
- Conjunto de test: https://object.pouta.csc.fi/Tatoeba-MT-models/bnt-eng/opus2m-2020-07-31.test.txt
- Puntuaciones de test: https://object.pouta.csc.fi/Tatoeba-MT-models/bnt-eng/opus2m-2020-07-31.eval.txt
- Articulo de referencia OPUS-MT: https://doi.org/10.1007/s10579-023-09704-w
- Repositorio OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT
