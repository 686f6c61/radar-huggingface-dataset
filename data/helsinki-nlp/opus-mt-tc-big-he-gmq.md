# Helsinki-NLP/opus-mt-tc-big-he-gmq

## Resumen

opus-mt-tc-big-he-gmq es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki dentro del proyecto OPUS-MT. Traduce desde hebreo (he) hacia cuatro lenguas nordicas: danes (da), noruego bokmal (nb), sueco (sv) e islandes (isl), aunque el islandes no aparece listado como idioma declarado en el Hub y si como etiqueta de destino valida en la model card. Forma parte del Tatoeba Translation Challenge (opusTCv20210807) y se publico originalmente el 23 de julio de 2022.

El modelo emplea la arquitectura transformer-big de Marian NMT, con 238.096.201 parametros y pesos convertidos a PyTorch para su uso con la libreria transformers. Es un modelo text2text-generation puro de proposito especifico: no es un modelo generativo generalista, sino un sistema de traduccion entrenado sobre corpus paralelos de OPUS con preprocesado SentencePiece de 32.000 unidades por lado.

Su relevancia practica radica en que cubre un par de idiomas poco frecuente (hebreo a lenguas nordicas) con una licencia permisiva dual (Apache 2.0 o CC-BY 4.0), lo que permite uso comercial y despliegue ligero en produccion sin necesidad de GPU de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian NMT, variante transformer-big) |
| Parametros totales | 238.096.201 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hebreo (origen); danes, noruego bokmal, sueco e islandes (destino, segun etiquetas validas) |
| Licencia | Apache 2.0 o CC-BY 4.0 (dual) |
| Formato de pesos | Safetensors, PyTorch y TensorFlow |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, una implementacion de traduccion automatica neuronal escrita en C++ puro y convertida posteriormente a PyTorch mediante la libreria transformers de Hugging Face. Se trata de un transformer encoder-decoder clasico con atencion completa, sin mecanismos de atencion lineal, decodificacion especulativa ni componentes SSM o hibridos.

El entrenamiento parte del conjunto de datos opusTCv20210807, extraido de los corpus paralelos de OPUS mediante los procedimientos de OPUS-MT-train del Tatoeba Translation Challenge. El preprocesado utiliza SentencePiece con vocabularios de 32.000 unidades tanto para el lado fuente como para el destino (spm32k, spm32k). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable por otra parte en un modelo NMT de proposito especifico.

La innovacion principal del sistema es operativa mas que arquitectonica: un unico modelo multilingue recibe una etiqueta de idioma destino al inicio de la frase (por ejemplo `>>dan<<` o `>>swe<<`) que condiciona la generacion hacia el idioma nordico correspondiente. Las etiquetas validas documentadas son `>>dan<<`, `>>fao<<`, `>>isl<<`, `>>jut<<`, `>>nno<<`, `>>nob<<`, `>>non<<`, `>>nrn<<`, `>>ovd<<`, `>>qer<<`, `>>rmg<<` y `>>swe<<`.

## Capacidades

- Traduccion de texto de hebreo a danes, noruego bokmal y sueco, con soporte adicional de islandes segun las etiquetas validas de la model card.
- Generacion de texto text2text a traves del pipeline `translation` de transformers.
- Seleccion explicita de idioma destino mediante token inicial `>>id<<`.
- Integracion directa con las clases `MarianMTModel` y `MarianTokenizer` de transformers.
- Uso como modelo multilingue con una sola instancia para varios pares de traduccion.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento: es un modelo de traduccion de proposito especifico.

## Casos de uso

- Localizacion de contenidos hacia lenguas nordicas: el modelo permite traducir documentacion, articulos o material web en hebreo a danes, noruego bokmal o sueco usando la etiqueta `>>dan<<`, `>>nob<<` o `>>swe<<`. Con 238 millones de parametros es viable para lotes de traduccion offline en pipelines de localizacion.
- Traduccion de correspondencia institucional: organismos publicos o ONG que reciben comunicaciones en hebreo y necesitan versiones en danes o sueco pueden desplegar el modelo como un servicio HTTP de bajo coste en CPU o GPU pequenas.
- Subtitulado y traduccion de transcripciones: el formato sentence-level permite alimentar segmentos de subtitulos o transcripciones automaticas en hebreo y obtener traduccion a sueco o noruego para post-edicion humana.
- Investigacion en traduccion automatica de pares de bajos recursos: el modelo sirve como linea base en estudios comparativos sobre hebreo a lenguas germanicas septentrionales, con metricas BLEU y chr-F publicadas sobre FLORES-101.
- Indexacion y busqueda multilingue: traduccion de consultas o documentos hebreos a danes, sueco o noruego para alimentar indices de busqueda o sistemas de recuperacion de informacion en esas lenguas.
- Preprocesado de conjuntos de datos paralelos: generacion de pseudo-traducciones en un lado del par para entrenar o evaluar otros sistemas NMT de recursos escasos.
- Traduccion de correos o tickets de soporte: como primer paso automatico en un flujo de atencion al cliente donde el mensaje original este en hebreo y el equipo trabaje en una lengua nordica, seguido de revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test FLORES-101 devtest, sin verificacion independiente:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traduccion hebreo-danes (heb-dan) | flores101-devtest | 31.4 | 0.58023 |
| Traduccion hebreo-islandes (heb-isl) | flores101-devtest | 14.0 | 0.41998 |
| Traduccion hebreo-noruego bokmal (heb-nob) | flores101-devtest | 23.7 | 0.53086 |
| Traduccion hebreo-sueco (heb-swe) | flores101-devtest | 29.6 | 0.56881 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 238.096.201 parametros en precision fp32 el peso ronda 1 GB, y el repositorio ocupa 2.5 GB porque incluye pesos en varios formatos (safetensors, PyTorch y TensorFlow). En fp16 el peso se situa aproximadamente en 0.5 GB, y en int8 en torno a 0.25 GB, siempre como estimacion a partir del numero de parametros y no de datos publicados.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el modelo funciona sin problemas en tarjetas consumer de gama media y baja.
- Cabe en GPU consumer (GTX, RTX, incluso integradas con suficiente memoria) y se ejecuta bien en CPU, dado su tamano de 238 millones de parametros.
- Opciones de despliegue: transformers en Python (clases `MarianMTModel` y pipeline `translation`), endpoints de Hugging Face; el modelo original Marian NMT puede ejecutarse con el runtime de Marian. No se documenta soporte de vLLM, Ollama, llama.cpp ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles; no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|
| opus-mt-tc-big-he-gmq | 238.096.201 | he a da, nb, sv, isl | Apache 2.0 o CC-BY 4.0 | Objeto de esta ficha; datos BLEU y chr-F sobre FLORES-101 |
| Otros modelos de la familia OPUS-MT | No disponible | Pares diversos | Apache 2.0 o CC-BY 4.0 | Misma arquitectura Marian NMT; datos especificos no disponibles |
| Alternativas generativas multilingues de gran tamano | No disponible | Multiples | Variables | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de una comparativa cuantitativa con modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena sobre conjuntos de datos publicos que pueden contener contenido perturbador, ofensivo o estereotipos historicos y actuales. La model card incluye una advertencia explicita al respecto.
- Riesgo de alucinacion y errores de traduccion: como todo sistema NMT, puede producir traducciones fluidas pero incorrectas en frases ambiguas o poco representadas, especialmente en el par hebreo-islandes, donde el BLEU es de 14.0.
- Cobertura desigual: el islandes no figura como idioma declarado en el repositorio del Hub aunque si como etiqueta valida; el rendimiento es claramente inferior al de danes y sueco.
- Longitud de contexto: no documentada, lo que obliga a traducir a nivel de frase o segmentos cortos y limita el uso en documentos largos sin segmentacion previa.
- Licencia dual: Apache 2.0 o CC-BY 4.0. El uso comercial es posible, pero en caso de aplicar CC-BY 4.0 deben respetarse las condiciones de atribucion.
- Restricciones de produccion: es un modelo de traduccion puro; no acepta instrucciones complejas, no dispone de system prompt ni de controles de estilo, y requiere segmentacion previa y post-edicion humana en aplicaciones sensibles.
- No se documenta soporte de cuantizacion ni de runtimes optimizados (vLLM, TGI, llama.cpp, Ollama), por lo que el despliegue recomendado es transformers y Marian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-gmq
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Marian NMT: https://marian-nmt.github.io/
- OPUS: https://opus.nlpl.eu/
- OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- README de pares he-gmq en Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/heb-gmq/README.md
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge/
- Modelo original Marian NMT: https://object.pouta.csc.fi/Tatoeba-MT-models/heb-gmq/opusTCv20210807_transformer-big_2022-07-23.zip
