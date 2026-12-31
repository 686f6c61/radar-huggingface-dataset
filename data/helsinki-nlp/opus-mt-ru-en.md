# Helsinki-NLP/opus-mt-ru-en

## Resumen

`opus-mt-ru-en` es un modelo de traduccion automatica neuronal del proyecto OPUS-MT, desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki. Traduce texto de ruso a ingles y se distribuye como un modelo seq2seq de tipo transformer-align dentro del ecosistema Hugging Face `transformers`.

El modelo resuelve la traduccion unidireccional ruso-ingles, un par linguistico de interes para procesar contenido en cirilico y llevarlo a un idioma puente con mayor cobertura de recursos. Su relevancia practica radica en que es un modelo compacto, con licencia permisiva (Apache 2.0 o CC-BY 4.0) y disponible en multiples formatos de ejecucion (PyTorch, TensorFlow, Rust), lo que permite desplegarlo en infraestructura modesta. El repositorio ocupa 2,8 GB e incluye pesos y artefactos auxiliares; el numero exacto de parametros no consta en la informacion disponible. La model card no indica una longitud de contexto explicita, aunque su uso previsto es la traduccion oracion a oracion con segmentacion SentencePiece.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-align (seq2seq, familia Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (origen) a ingles (destino) |
| Licencia | Apache 2.0 o CC-BY 4.0 (SPDX: Apache-2.0 OR CC-BY-4.0) |
| Formato de pesos | pesos PyTorch, TensorFlow y Rust en el repositorio; artefactos SentencePiece |

## Arquitectura y entrenamiento

Se trata de un modelo de traduccion automatica neuronal de tipo transformer-align, la arquitectura de la familia Marian empleada por el proyecto OPUS-MT. El pipeline es seq2seq con codificador y decodificador, orientado especificamente a la transcodificacion entre dos idiomas y no a generacion abierta. El preprocesado combina normalizacion del texto con segmentacion mediante SentencePiece, y el modelo cubre exclusivamente la direccion ruso a ingles.

El entrenamiento se realizo sobre datos paralelos del proyecto OPUS, que agrega corpus publicos de multiples fuentes. Los pesos originales corresponden a la version `opus-2020-02-26.zip` y estan disponibles publicamente. La model card no detalla el numero de tokens vistos, la composicion del dataset ni si se aplicaron tecnicas de alineamiento de preferencias como RLHF o DPO; para ello remite al README del par `ru-en` en el repositorio OPUS-MT-train. El proyecto OPUS-MT se documenta en el articulo de Tiedemann y colaboradores (2024) sobre democratizacion de la traduccion automatica neuronal.

## Capacidades

- Traduccion de texto de ruso a ingles, tarea principal del modelo.
- Generacion de texto a partir de la traduccion (pipeline text2text).
- Integracion directa con `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatibilidad con endpoints de Inference API (`endpoints_compatible` en los tags del modelo).
- Ejecucion en PyTorch, TensorFlow y Rust, segun los tags del repositorio.
- No soporta tool calling, razonamiento multi-paso ni agentes: es un traductor especializado, no un modelo conversacional.
- No dispone de modo de razonamiento, vision, audio ni capacidades multimodales.

## Casos de uso

- Traduccion de noticias y prensa rusa: el modelo esta evaluado en los conjuntos `newstest` de WMT 2012 a 2019 en la direccion ruso-ingles, con BLEU de 34,8 en newstest2012, por lo que es adecuado para volcar articulos y cable de agencia al ingles con calidad de traduccion automatica general.
- Subtitulado y localizacion de contenido audiovisual: se puede integrar en un pipeline que transcriba ruso y traduzca fragmentos oracion a oracion al ingles antes de revisar por un editor humano.
- Procesamiento de documentacion tecnica en cirilico: foros, manuales y tickets de soporte escritos en ruso pueden traducirse de forma por lotes para clasificacion posterior o busqueda semantica sobre el texto en ingles.
- Extraccion de informacion en investigacion academica: abstracts y articulos en ruso traducidos con el modelo sirven como paso previo para indexar y filtrar por palabras clave en ingles.
- Moderacion de contenido: el modelo puede usarse como componente de entrada en sistemas que normalizan mensajes en ruso a ingles antes de aplicar clasificadores de toxicidad entrenados en ingles.
- Generacion de datasets paralelos: dado que el modelo es pequeno y desplegable en CPU, se puede usar para pre- etiquetado masivo de corpus o como baseline en evaluacion de sistemas de traduccion.

## Benchmarks y rendimiento

Resultados publicados en la model card para la direccion ruso a ingles. BLEU y chr-F (chrF):

| Conjunto de test | BLEU | chr-F |
|---|---:|---:|
| newstest2012.ru.en | 34,8 | 0,603 |
| newstest2013.ru.en | 27,9 | 0,545 |
| newstest2014-ruen.ru.en | 31,9 | 0,591 |
| newstest2015-enru.ru.en | 30,4 | 0,568 |
| newstest2016-enru.ru.en | 30,1 | 0,565 |
| newstest2017-enru.ru.en | 33,4 | 0,593 |
| newstest2018-enru.ru.en | 29,6 | 0,565 |
| newstest2019-ruen.ru.en | 31,4 | 0,576 |
| Tatoeba.ru.en | 61,1 | 0,736 |

No figuran en la informacion disponible comparativas con otros modelos en la misma tabla, ni resultados de MMLU, HumanEval o GSM8K (no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 2,8 GB, lo que orienta el espacio de almacenamiento mas que el consumo en memoria.
- GPU recomendadas: no disponible. Por el tipo de modelo (traductor seq2seq de la familia Marian) es esperable que funcione bien en GPUs consumer, si bien la model card no especifica modelos concretos.
- Cabe en GPU consumer: previsiblemente si, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: `transformers` con PyTorch o TensorFlow, ejecucion en Rust segun los tags del repositorio, y exposicion mediante Inference API. No se mencionan runtimes como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo traduce unicamente de ruso a ingles; no cubre la direccion inversa ni otros pares linguisticos.
- La model card advierte explicitamente de que los datos de entrenamiento pueden contener contenido perturbador, ofensivo y estereotipos historicos y actuales, riesgo comun en modelos entrenados sobre texto de la web.
- No se documenta un mecanismo de control de alucinacion ni de salida fiel; los errores de traduccion son posibles y no se han publicado metricas de fidelidad fuera de los benchmarks BLEU y chr-F.
- La model card no detalla la longitud de contexto ni la longitud maxima de secuencia procesable.
- Licencia permisiva: Apache 2.0 tiene prioridad y CC-BY 4.0 sigue disponible como alternativa, por lo que el uso comercial es posible. La version CC-BY 4.0 exige atribucion.
- La informacion disponible no incluye los parametros exactos del modelo, el tamano de los datos de entrenamiento ni la fecha de ultimo entrenamiento; conviene consultar el repositorio OPUS-MT-train para detalles reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-ru-en
- Repositorio OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- README del par ru-en en OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train/blob/master/models/ru-en/README.md
- Dataset OPUS: https://github.com/Helsinki-NLP/Opus-MT
- Pesos originales: https://object.pouta.csc.fi/OPUS-MT-models/ru-en/opus-2020-02-26.zip
- Traducciones del test set: https://object.pouta.csc.fi/OPUS-MT-models/ru-en/opus-2020-02-26.test.txt
- Resultados de evaluacion: https://object.pouta.csc.fi/OPUS-MT-models/ru-en/opus-2020-02-26.eval.txt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Articulo OPUS-MT (Tiedemann et al., 2024): https://doi.org/10.1007/s10579-023-09704-w
- Referencia sobre sesgos en modelos de lenguaje (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre riesgos en modelos de lenguaje (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
