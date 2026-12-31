# Helsinki-NLP/opus-mt-tc-big-he-gmq

## Resumen

opus-mt-tc-big-he-gmq es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (Helsinki-NLP), dentro del proyecto OPUS-MT. Traduce desde hebreo (`heb`) hacia lenguas nordicas (`gmq`): danes, noruego bokmal, sueco y otras variantes etiquetadas como islandes, feroes, nynorsk, noruego antiguo y bokmal. Forma parte de la Tatoeba Translation Challenge y fue publicado originalmente el 23 de julio de 2022.

Se trata de un transformer de tipo "big" de Marian NMT, la implementacion en C++ de traduccion automatica de la Universidad de Helsinki, convertido posteriormente a PyTorch mediante la libreria `transformers`. El checkpoint contiene 238.096.201 parametros y el repositorio ocupa 2,5 GB. No es un modelo generativo de proposito general: es un sistema encoder-decoder especializado en traduccion que reutiliza el vocabulario compartido y las etiquetas de idioma destino.

Su relevancia practica radica en cubrir un par linguistico poco atendido (hebreo a lenguas nordicas, incluido el islandes) con un modelo abierto de licencia permisiva (Apache 2.0 o CC-BY 4.0), integrable en `transformers`, y con resultados publicados en FLORES-101 que permiten evaluar si sirve para un caso de uso concreto antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian NMT, variante transformer-big) |
| Parametros totales | 238.096.201 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales) |
| Idiomas soportados | origen: hebreo (`heb`); destino: danes, noruego bokmal, sueco, islandes, feroes, nynorsk, noruego antiguo, jutlandes y otras etiquetas `gmq` |
| Licencia | Apache 2.0 o CC-BY 4.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder con configuracion `transformer-big` de Marian NMT, la implementacion eficiente en C++ que da soporte al ecosistema OPUS-MT. El checkpoint lleva 238.096.201 parametros y dispone de pesos en varios formatos: safetensors, PyTorch y TensorFlow. La preprocesacion usa SentencePiece con vocabulario de 32.000 tokenos por lado (`spm32k,spm32k`), y la traduccion se controla con una etiqueta de idioma destino antepuesta a la frase de entrada (`>>dan<<`, `>>swe<<`, `>>nob<<`, `>>isl<<`, etc.).

El entrenamiento emplea el corpus `opusTCv20210807` (Tatoeba Translation Challenge) sobre datos extraidos de OPUS, con el pipeline publico de OPUS-MT-train. Es un modelo multilingue en el destino: un unico conjunto de pesos se comparte entre varios idiomas nordicos, lo que reduce coste y hace necesario indicar explicitamente la lengua objetivo. El modelo original de Marian se publica como `opusTCv20210807_transformer-big_2022-07-23.zip` y la conversion a `transformers` corre a cargo de Helsinki-NLP.

## Capacidades

- Traduccion de texto de hebreo a lenguas nordicas: danes, noruego bokmal, sueco, islandes y otras variantes `gmq` (feroes, nynorsk, noruego antiguo, jutlandes, entre otras).
- Seleccion de idioma destino mediante etiquetas del tipo `>>dan<<` o `>>swe<<` al inicio de la secuencia.
- Generacion de texto a texto (`text2text-generation`) en el ecosistema `transformers` con `MarianMTModel` y `MarianTokenizer`.
- Traduccion por lotes con `padding=True` y decodificacion conjunta de multiples frases.
- Compatibilidad con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un traductor puro.

## Casos de uso

- Traduccion de documentacion y articulos de hebreo a danes o sueco: con BLEU de 31,4 y 29,6 en FLORES-101, el modelo es adecuado para contenido informativo con revision humana posterior, alineado con la calidad esperada en un par de bajo recurso con un modelo abierto.
- Localizacion de interfaces y cadenas cortas a sueco y noruego bokmal: las etiquetas `>>swe<<` y `>>nob<<` permiten enrutar segmentos por idioma dentro de un mismo pipeline, reduciendo el numero de servicios desplegados.
- Traduccion de contenido sobre el Holocausto y textos historicos hebreos a danes y sueco, como ilustra el propio ejemplo de la model card: util para instituciones de archivo y memoria historica que digitalizan fondos en hebreo y necesitan versiones en lenguas nordicas.
- Sistemas de atencion al cliente o soporte en noruego bokmal para comunidades hebreoparlantes en Escandinavia: el modelo puede acelerar la primera pasada de traduccion de tickets y correos, dejando la revision a un hablante nativo cuando el BLEU de 23,7 en `heb-nob` no baste para produccion.
- Investigacion en traduccion automatica de bajo recurso: reproduce el baseline de la Tatoeba Translation Challenge para pares `heb-gmq`, con numeros publicados y scripts de entrenamiento disponibles en OPUS-MT-train.
- Enriquecimiento de corpus paralelos: generar traducciones preliminares de fuentes hebreas a islandes o sueco para alimentar pipelines de filtrado y minado de datos, aceptando el BLEU de 14,0 en `heb-isl` como senal de que el islandes necesita mas post-edicion.
- Traduccion de subtitulos o resumenes de noticias de fuentes hebreas a danes y sueco: el modelo es lo bastante ligero (238 M de parametros) para inferencia en CPU o en una GPU de consumo dentro de un flujo por lotes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre `flores101-devtest`:

| Tarea | Dataset | BLEU | chr-F |
|---|---|---|---|
| Traduccion heb-dan | flores101-devtest | 31,4 | 0,58023 |
| Traduccion heb-isl | flores101-devtest | 14,0 | 0,41998 |
| Traduccion heb-nob | flores101-devtest | 23,7 | 0,53086 |
| Traduccion heb-swe | flores101-devtest | 29,6 | 0,56881 |

Estos valores aparecen marcados como `verified: false` en el model-index: son los declarados por el autor y no han sido verificados de forma independiente en el Hub.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~0,95 GB solo para los pesos (238 M de parametros), con un margen adicional por activaciones y cache de secuencias que depende de la longitud de las frases; en practica se recomienda reservar entre 2 y 3 GB.
- En FP16 o BF16 los pesos bajan a ~0,48 GB, con lo que el modelo cabe comodamente en GPU de consumo.
- GPU recomendadas: cualquier RTX 3060, RTX 4060, RTX 4090 o superior; en dataset, A100, H100, L4 o T4 para volumen alto.
- Cabe en GPU de consumo: si, incluso en tarjetas con 4-6 GB de VRAM, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `MarianMTModel`, TorchServe o un servidor Triton; el formato original de MarianNMT permite usar `marian-decoder`; los endpoints de Hugging Face lo marcan como compatible. No hay conversion oficial a GGUF documentada para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-he-gmq | 238.096.201 | no disponible | heb a gmq (dan, nob, swe, isl y otras) | Apache 2.0 / CC-BY 4.0 | Hugging Face, safetensors y PyTorch |
| Helsinki-NLP opus-mt-he-sv (modelo OPUS-MT especifico de par) | no disponible | no disponible | heb a swe | permisiva OPUS-MT | Hugging Face |
| Modelos OPUS-MT de pares individuales `heb-dan` / `heb-nob` | no disponible | no disponible | heb a un idioma | permisiva OPUS-MT | Hugging Face |
| Sistemas de traduccion propietarios (DeepL, Google Cloud Translation) para heb-gmq | no disponible | no disponible | multilingue | propietaria, por API | Servicios en la nube |

No se han encontrado en la documentacion del modelo comparativas cuantitativas declaradas frente a esos sistemas; los datos de BLEU y chr-F de la tabla de benchmarks son el unico punto de referencia publicado por el autor.

## Limitaciones y advertencias

- Sesgos y contenido: el modelo se entrena con huile publicas de OPUS que pueden contener contenido ofensivo, perturbador o estereotipos historicos y actuales. La propia model card advierte de ello.
- Riesgo de alucinacion en traduccion: como sistema encoder-decoder puede omitir, inventar o distorsionar segmentos, especialmente en frases largas y en pares de menor calidad como `heb-isl` (BLEU 14,0).
- Limitacion de idioma: solo traduce desde hebreo; no es un modelo bidireccional ni de proposito general. Exige la etiqueta `>>id<<` inicial y las etiquetas validas son limitadas (dan, fao, isl, jut, nno, nob, non, nrn, ovd, qer, rmg, swe).
- Limitacion de contexto: la longitud maxima de secuencia no esta documentada; frases muy largas podrian truncarse.
- Cambios de API: la documentacion indica que el pipeline `translation` fue eliminado en `transformers` 5, por lo que hay que usar directamente `MarianMTModel.generate` o instalar `transformers<5`.
- Licencia: el modelo se distribuye bajo doble licencia Apache 2.0 o CC-BY 4.0; el uso comercial esta permitido, pero conviene verificar obligaciones de atribucion cuando se elige CC-BY 4.0.
- Caveat de produccion: el checkpoint tiene muy pocas descargas (63) y un solo "like" en el Hub, y los resultados de benchmark estan marcados como no verificados; conviene hacer una evaluacion propia sobre el dominio antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-he-gmq
- Repositorio OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Pipeline de entrenamiento OPUS-MT-train: https://github.com/Helsinki-NLP/OPUS-MT-train
- Tatoeba Translation Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par heb-gmq: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/heb-gmq/README.md
- Documentacion de Marian en transformers: https://huggingface.co/docs/transformers/model_doc/marian
- Corpus OPUS: https://opus.nlpl.eu/
- Modelo original MarianNMT: https://object.pouta.csc.fi/Tatoeba-MT-models/heb-gmq/opusTCv20210807_transformer-big_2022-07-23.zip
