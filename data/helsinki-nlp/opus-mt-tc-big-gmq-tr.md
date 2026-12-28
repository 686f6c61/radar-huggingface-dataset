# Helsinki-NLP/opus-mt-tc-big-gmq-tr

## Resumen

opus-mt-tc-big-gmq-tr es un modelo de traduccion automatica neuronal (NMT) desarrollado por el grupo de investigacion de tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Su tarea es traducir desde lenguas nordicas (danes, noruego bokmal y sueco) hacia turco, cubriendo los pares dan-tur, nob-tur y swe-tur.

El modelo sigue la arquitectura transformer-big de Marian NMT, con 234.963.801 parametros, y fue entrenado sobre el corpus opusTCv20210807 procedente de OPUS. Forma parte de la familia opus-mt-tc, orientada a la traduccion multilingue de alta cobertura, y se distribuye en formato compatible con la libreria transformers de Hugging Face.

Su relevancia practica radica en que ofrece una solucion ligera y de codigo abierto (licencia Apache 2.0 o CC-BY 4.0) para un par de idiomas poco cubierto por los LLM generalistas, con resultados medidos en los conjuntos de evaluacion FLORES-101 y Tatoeba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, variante big) |
| Parametros totales | 234.963.801 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | danes (da), noruego bokmal (nb), sueco (sv) como origen; turco (tr) como destino |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch y TensorFlow (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo seq2seq desarrollado originalmente con Marian NMT, un framework de traduccion automatica escrito en C++, y convertido posteriormente a PyTorch para su uso con transformers. La variante corresponde a los modelos "big" de la familia OPUS-MT, con 234,9 millones de parametros, tokenizacion SentencePiece con vocabularios de 32.000 tokens (spm32k, spm32k) y una arquitectura pensada para traducir de forma simultanea varios idiomas de origen hacia un idioma destino.

El entrenamiento se realizo sobre el conjunto opusTCv20210807, derivado de los corpus paralelos de OPUS, siguiendo los procedimientos del repositorio OPUS-MT-train. No se dispone en la informacion proporcionada de detalles adicionales sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de ajuste como RLHF o DPO; en un modelo NMT de este tipo lo habitual es el entrenamiento supervisado puro sobre datos paralelos, pero ese dato no consta.

## Capacidades

- Traduccion automatica de danes, noruego bokmal y sueco hacia turco (pares dan-tur, nob-tur y swe-tur).
- Generacion de texto condicionada de tipo text2text-generation mediante la interfaz MarianMTModel de transformers.
- Integracion directa con la pipeline de traduccion de transformers.
- Soporte de procesamiento por lotes con padding, como se muestra en los ejemplos oficiales de la model card.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think); es un modelo estrictamente de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica nordica a turco: equipos que mantienen manuales en danes, noruego o sueco pueden traducirlos automaticamente a turco para mercados locales.
- Localizacion de sitios web y tiendas online: el modelo permite traducir catalogos y fichas de producto en lotes con la pipeline de transformers.
- Atencion al cliente multilingue: insercion en un flujo de soporte para traducir en tiempo real consultas recibidas en lenguas nordicas hacia turco.
- Subtitulado y contenido audiovisual: traduccion de guiones y subtitulos con BLEU de 43,0 en Tatoeba (dan-tur) segun los datos del autor.
- Procesamiento de datos para investigacion: normalizacion y traduccion de corpus paralelos nordicos al turco en estudios de linguistica o evaluacion de sistemas.
- Traduccion de comunicaciones internas de empresa: empresas escandinavas con filiales en Turquia pueden automatizar boletines y correos.
- Sistemas de busqueda y mineria de texto: traduccion previa al indexado para consultas en turco sobre contenido nordico.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados externamente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| dan-tur | flores101-devtest | BLEU | 23,4 |
| dan-tur | flores101-devtest | chr-F | 0,56363 |
| nob-tur | flores101-devtest | BLEU | 19,0 |
| nob-tur | flores101-devtest | chr-F | 0,52696 |
| swe-tur | flores101-devtest | BLEU | 22,2 |
| swe-tur | flores101-devtest | chr-F | 0,54996 |
| dan-tur | tatoeba-test-v2021-08-07 | BLEU | 43,0 |
| dan-tur | tatoeba-test-v2021-08-07 | chr-F | 0,67830 |
| swe-tur | tatoeba-test-v2021-08-07 | BLEU | 34,2 |
| swe-tur | tatoeba-test-v2021-08-07 | chr-F | 0,63653 |

No hay datos de benchmarks para nob-tur sobre Tatoeba en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1 GB de pesos (234,9 millones de parametros x 4 bytes) mas el overhead de activaciones, en torno a 1,5-2 GB.
- Precision reducida (fp16/bf16): aproximadamente 0,5 GB de pesos; cuantizacion a 8 bits alrededor de 0,25-0,3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, incluidas GTX 1650, RTX 2060, RTX 3060 o superiores; en entornos de servidor, T4, A10, A100 o H100.
- Cabe holgadamente en GPU de consumo: si, en practicamente cualquier GPU moderna de 4 GB o superior, e incluso en CPU con vectores AVX.
- Opciones de despliegue: transformers (MarianMTModel y pipeline), servidores de inferencia compatibles con transformers como TGI, y potencialmente ONNX Runtime; no se documenta soporte explicito de llama.cpp u Ollama al no tratarse de un modelo GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 235 millones de parametros, se espera baja latencia, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto | Notas |
|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-tc-big-gmq-tr | 234,9 M | dan, nb, sv a tr | Apache 2.0 / CC-BY 4.0 | no disponible | Datos de benchmarks en la model card |
| Otros modelos opus-mt-tc para pares nordicos | no disponible | no disponible | Apache 2.0 | no disponible | Misma familia; no se dispone de datos concretos en esta informacion |
| LLM generalistas multilingues (p. ej. modelos 7B+) | 7.000 M o mas | amplios | variables | amplios | No se dispone de resultados comparativos en la informacion proporcionada |

No se dispone de datos cuantitativos de otros modelos concretos de la misma tarea (nordico a turco) en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable.

## Limitaciones y advertencias

- Contenido sensible: el modelo se entreno con corpus publicos de OPUS que pueden contener contenido perturbador, ofensivo o estereotipos historicos y actuales, tal como advierte la propia model card.
- Sesgos: al ser un modelo NMT entrenado con datos web y paralelos, puede reproducir sesgos de genero, nacionalidad o cultura presentes en el corpus.
- Riesgo de alucinacion: aunque menor que en modelos generativos abiertos, la traduccion automatica puede producir omisiones, repeticiones o traducciones inventadas en segmentos ambiguos o de baja frecuencia.
- Cobertura idiomatica limitada: solo traduce de dan, nob y sv hacia turco; no es bidireccional y no cubre otras lenguas nordicas (como islandes o finlandes) salvo que se indique en la informacion (no disponible).
- Contexto: no se documenta la longitud maxima de contexto; en modelos Marian suele estar limitada a unas pocas centenas de tokens, por lo que textos largos deben dividirse en oraciones.
- Licencia: la doble licencia Apache 2.0 / CC-BY 4.0 debe revisarse antes de uso comercial; el uso de CC-BY exige atribucion.
- Produccion: los resultados de benchmarks son declarados por el autor y no estan verificados; conviene evaluar con datos propios antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-tr
- Proyecto OPUS-MT (GitHub): https://github.com/Helsinki-NLP/Opus-MT
- OPUS-MT-train (GitHub): https://github.com/Helsinki-NLP/OPUS-MT-train
- Documentacion de MarianNMT en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- README de modelos gmq-tur: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-tur/README.md
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-tur/opusTCv20210807_transformer-big_2022-07-26.zip
- OPUS (corpora): https://opus.nlpl.eu/
- Marian NMT: https://marian-nmt.github.io/
