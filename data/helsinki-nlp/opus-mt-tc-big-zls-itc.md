# Helsinki-NLP/opus-mt-tc-big-zls-itc

## Resumen

opus-mt-tc-big-zls-itc es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion Helsinki-NLP (Universidad de Helsinki). Pertenece a la familia OPUS-MT y sigue el paradigma de modelos "tc-big" (translation-centric, gran tamano), entrenados para traducir entre un grupo linguistico (zls, lenguas eslavas meridionales) y el grupo itc (lenguas italicas), cubriendo búlgaro, croata, macedonio, esloveno, serbio/serbo-croata como lenguas de origen y frances, italiano, portugues, rumano y espanol como lenguas de destino, entre otras combinaciones del bloque.

El modelo resuelve la traduccion entre pares de lenguas de mediano y bajo recursos que no suelen estar bien cubiertos por los sistemas comerciales, con una arquitectura Marian estandar de tipo encoder-decoder con 237 millones de parametros y pesos publicados en formato safetensors, PyTorch y TensorFlow. Es relevante para desarrolladores que necesitan un modelo de traduccion compacto, desplegable en infraestructura modesta, con licencia permisiva Apache 2.0 / CC-BY-4.0 y compatible con los endpoints de Hugging Face.

Su valor practico reside en que concentra en un unico checkpoint docenas de direcciones de traduccion del bloque eslavo meridional hacia las lenguas italicas, evitando mantener un modelo separado por par de idiomas y reduciendo el coste de inferencia en pipelines multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT) |
| Parametros totales | 237.255.701 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (los modelos Marian suelen limitarse a secuencias de aproximadamente 512 tokens; dato no confirmado en la documentacion disponible) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye pesos completos; puede cuantizarse a FP16/int8 con herramientas como CTranslate2) |
| Idiomas soportados | bg, es, fr, hr, it, mk, pt, ro, sh, sl, sr (serbio en alfabetos Cyryl y Latin) y variantes BCP47 sr_Cyrl, sr_Latn |
| Licencia | apache-2.0 y cc-by-4.0 (declaradas ambas en la model card) |
| Formato de pesos | safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder estandar de la libreria de Helsinki-NLP, con 237.255.701 parametros totales, sin mochila de mixtura de expertos. Es un modelo "tc-big" de OPUS-MT, entrenado de forma translation-centric sobre grandes volumentes de pares paralelos agregados del proyecto OPUS, con la particularidad de cubrir en un solo checkpoint el eje eslavo meridional (zls) hacia las lenguas italicas (itc).

No consta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Los modelos OPUS-MT se entrenan tipicamente con datos de OPUS y evaluacion sobre FLORES-101; el modelo declara resultados de FLORES-101 mediante el model-index de la model card. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Traduccion automatica neuronal entre combinaciones del bloque zls (bg, hr, mk, sl, sr/sh) e itc (fr, it, pt, ro, es).
- Generacion de texto condicionada a texto (pipeline text2text-generation), solo tarea de traduccion; no es un modelo de proposito general.
- Soporta los alfabetos cirilico y latin para el serbio (sr_Cyrl y sr_Latn).
- No dispone de tool calling, function calling ni modo agente.
- No es un modelo multimodal (sin vision ni audio).
- No dispone de modo de razonamiento explicito ni etiquetas think.
- Permite integracion en pipelines de traduccion end-to-end con los preprocesados propios de Marian.

## Casos de uso

- Localizacion de contenidos para la region de los Balcanes: el modelo traduce textos de búlgaro, croata, macedonio, esloveno o serbio hacia frances, italiano, portugues, rumano y espanol, lo que permite cubrir mercados de Europa del Este sin mantener un checkpoint por idioma.
- Traduccion de documentacion tecnica y manuales multilingues en pipelines de CI/CD: al ser un modelo de 237 M de parametros en safetensors, puede integrarse en un servicio de inferencia ligero que traduzca ficheros Markdown o reStructuredText por lotes.
- Atencion al cliente multilingue en el sector turistico de los Balcanes: permite procesar mensajes de usuario en lenguas meridionales y devolver una traduccion a la lengua del operador (italiano, espanol, portugues...), con latencia baja en hardware de una sola GPU.
- Traduccion de noticias y contenido periodistico: adecuado porque su evaluacion publicada sobre FLORES-101 (subconjunto devtest, dominio generico de noticias y articulos) muestra BLEU entre 21,5 y 35,2 segun el par.
- Procesado de subtitulos y transcripciones en flujos de moderacion: al ser un modelo ligero, puede ejecutarse en CPU para lotes grandes donde no se requiere tiempo real.
- Investigacion en traduccion de bajo recursos: sirve como linea base reproducible frente a modelos comerciales para pares zls-itc, con metricas publicadas y licencia permisiva.
- Normalizacion de datos multilingues en tareas de mineria de datos: traduccion sistematica de corpus en lenguas eslavas meridionales hacia espanol o italiano para indexar y clasificar contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card, evaluados sobre FLORES-101 devtest (metricas BLEU y chr-F). No estan verificados por terceros (verified: false).

| Par | BLEU | chr-F |
|---|---|---|
| bul-fra | 34,4 | 0,60640 |
| bul-ita | 24,0 | 0,54135 |
| bul-por | 32,4 | 0,59322 |
| bul-ron | 27,1 | 0,55558 |
| bul-spa | 22,4 | 0,50962 |
| hrv-fra | 33,1 | 0,59349 |
| hrv-ita | 23,5 | 0,52980 |
| hrv-por | 30,2 | 0,57402 |
| hrv-ron | 25,9 | 0,53650 |
| hrv-spa | 21,5 | 0,50161 |
| mkd-fra | 35,2 | 0,60801 |
| mkd-ita | 23,9 | 0,53543 |
| mkd-por | 33,9 | 0,59648 |
| mkd-ron | 28,0 | 0,54998 |
| mkd-spa | 22,8 | 0,51079 |
| slv-fra | 31,5 | 0,58233 |
| slv-ita | 22,4 | 0,52390 |
| slv-por | 29,0 | 0,56436 |

La lista de resultados publicados en la model card se encuentra truncada en la informacion disponible; las traducciones slv-ron, slv-spa y las direcciones desde el serbio (srp) no se recogen en el extracto facilitado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 950 MB de memoria de pesos (237 M x 4 bytes), mas overhead de activaciones y cache de secuencia; en la practica, alrededor de 1,5-2 GB de VRAM para lotes pequenos.
- VRAM en FP16/BF16: aproximadamente 475 MB de pesos mas activaciones; cabe holgadamente en cualquier GPU consumer de 4 GB o superior.
- En int8 con CTranslate2: los pesos pueden reducirse por debajo de 300 MB, permitiendo ejecucion en CPU con throughput razonable.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o profesionales (A10, L4, A100, H100) resultan sobredimensionadas para el modelo.
- Cabe en GPU consumer y tambien en CPU para lotes moderados.
- Opciones de despliegue: transformers (PyTorch/TF), CTranslate2 (conversion habitual en modelos Marian para produccion), ONNX Runtime, y servidores de inferencia compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En general, los modelos Marian de este tamano son aptos para decenas o cientos de frases por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas foco | Licencia | Resultados disponibles |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-zls-itc | 237 M | no disponible | zls (bg, hr, mk, sl, sr) -> itc (fr, it, pt, ro, es) | apache-2.0 / cc-by-4.0 | BLEU 21,5-35,2 en FLORES-101 segun par |
| Helsinki-NLP/opus-mt-tc-big-itc-zls | no disponible | no disponible | direccion inversa itc -> zls | apache-2.0 / cc-by-4.0 | no disponible en la informacion |
| Helsinki-NLP/opus-mt-tc-big-zls-de | no disponible | no disponible | zls -> aleman | apache-2.0 / cc-by-4.0 | no disponible en la informacion |
| Helsinki-NLP/opus-mt-bg-it (modelo base pequeño) | no disponible | no disponible | búlgaro -> italiano | apache-2.0 / cc-by-4.0 | no disponible en la informacion |

La informacion proporcionada no contiene datos suficientes para una comparativa cuantitativa con otros modelos; las filas se basan en la existencia habitual de checkpoints hermanos de la familia OPUS-MT descritos en la documentacion del proyecto, sin cifras verificadas.

## Limitaciones y advertencias

- Modelo purely extractivo de traduccion: no acepta instrucciones abiertas ni preguntas; la salida es siempre texto traducido.
- Sesgos: al entrenarse con corpus OPUS, puede heredar sesgos de dominio y de representacion de las lenguas de origen; no hay evaluacion de sesgos publicada en la informacion disponible.
- Riesgo de alucinacion en traduccion: propio de los modelos NMT (omisiones o inserciones inesperadas). Conviene validar salidas en produccion.
- Cobertura limitada de direcciones: la model card no documenta todas las combinaciones posibles entre los idiomas declarados; es necesario verificar que el par deseado este soportado, porque no todas las combinaciones entre zls e itc estan igualmente cubiertas en los resultados.
- Longitud de contexto no documentada: los modelos Marian suelen tener un limite de ~512 tokens; textos largos deben segmentarse.
- Licencia: la model card declara apache-2.0 y cc-by-4.0 simultaneamente; para uso comercial conviene confirmar que la licencia aplicable es la Apache 2.0 y revisar las condiciones de los datos de origen OPUS.
- El modelo se publico en 2022 y no se ha actualizado de forma sustancial en el repo (actualizado el 2026-12-28 segun metadatos del Hub), por lo que puede estar por detras de sistemas NMT actuales.
- No ofrece garantia de calidad en pares de muy bajo recursos (p. ej., esloveno a rumano o serbio a espanol) donde la cobertura en FLORES-101 puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-zls-itc
- Organizacion Helsinki-NLP en Hugging Face: https://huggingface.co/Helsinki-NLP
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT
- Proyecto OPUS: https://opus.nlpl.eu/
- FLORES-101 (conjunto de evaluacion): https://github.com/facebookresearch/flores
