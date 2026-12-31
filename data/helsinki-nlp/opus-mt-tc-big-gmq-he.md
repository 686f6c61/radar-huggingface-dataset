# Helsinki-NLP/opus-mt-tc-big-gmq-he

## Resumen

opus-mt-tc-big-gmq-he es un modelo de traduccion automatica neuronal desarrollado por el grupo de investigacion de tecnologia del lenguaje de la Universidad de Helsinki, dentro del proyecto OPUS-MT. Traduce desde lenguas nordicas germánicas (danes, noruego bokmal, sueco e islandes) hacia hebreo, resolviendo la necesidad de traduccion de calidad en un par de idiomas con pocos recursos disponibles en la direccion hacia el hebreo.

El modelo emplea la arquitectura transformer-big de Marian NMT, una implementacion en C++ convertida posteriormente a PyTorch para su uso con la libreria transformers. Cuenta con 237.870.701 parametros y se distribuye bajo licencia dual Apache 2.0 o CC-BY 4.0. Forma parte de la serie tc-big, que agrupa varios idiomas origen en un unico modelo multilingue para traducir hacia un idioma destino comun, lo que permite reducir el numero de modelos necesarios en produccion.

Es relevante para desarrolladores que necesiten traducir contenido nordico a hebreo sin depender de APIs comerciales, con la ventaja de ser un modelo abierto, razonablemente pequeno y desplegable en infraestructura modesto. Su publicacion y actualizacion en el Hub (ultima actualizacion en diciembre de 2026) confirman su mantenimiento y compatibilidad con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer-big (Marian NMT) |
| Parametros totales | 237.870.701 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y PyTorch precargables; cuantizacion no documentada por el autor) |
| Idiomas soportados | Danes (da), sueco (sv), noruego bokmal (nob), islandes (isl) como origen; hebreo (he) como destino |
| Licencia | Apache 2.0 o CC-BY 4.0 (licencia dual) |
| Formato de pesos | safetensors, PyTorch (bin), TensorFlow |
| Tamano del repositorio | 2.5 GB |
| Tokenizador | SentencePiece (spm32k, spm32k) |
| Fecha de creacion | 12 de agosto de 2022 |
| Ultima actualizacion | 28 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer-big de Marian NMT, con codificador-decocador y mecanismos de atencion estandar. Fue entrenado sobre el corpus opusTCv20210807 del proyecto Tatoeba Challenge, compuesto por datos paralelos extraidos de OPUS. El preprocesamiento utiliza SentencePiece con vocabularios de 32.000 piezas (spm32k) tanto para origen como para destino.

No se documenta en la model card informacion sobre tecnicas de alineacion como RLHF o DPO, ni sobre regimen de decodificacion especulativa o atencion lineal. El modelo es un NMT puro supervisado. La version original de Marian se distribuye como un zip independiente y se ha convertido a PyTorch para su integracion en transformers mediante las clases `MarianMTModel` y `MarianTokenizer`. Los scripts de entrenamiento estan publicos en el repositorio OPUS-MT-train.

## Capacidades

- Traduccion automatica de texto entre danes, sueco, noruego bokmal e islandes hacia hebreo.
- Modelo multilingue de un solo decodificador (hebreo) para multiples idiomas origen, lo que simplifica el despliegue.
- Generacion de texto a partir de texto (text-to-text generation) en el contexto de la tarea de traduccion.
- No dispone de soporte documentado de tool calling, function calling ni agentes.
- No dispone de modo de razonamiento, vision, audio ni otras modalidades.
- No se documenta soporte de razonamiento multi-paso fuera de la propia secuencia de traduccion.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias escritas en sueco o danes al hebreo, integrandose en pipelines de procesamiento por lotes donde se envian frases o parrafos con `MarianMTModel.generate`.
- Atencion al cliente multilingue: se puede incorporar como microservicio que recibe mensajes de usuarios nordicos y devuelve su traduccion al hebreo para que los agentes humanos la revisen, aprovechando su ejecucion ligera en CPU o GPU modesta.
- Localizacion de productos: traduccion de fichas, catalogos y descripciones desde danes o sueco hacia hebreo antes de una revision humana, dado que el modelo soporta varios idiomas origen con una unica instancia.
- Traduccion de contenidos editoriales y noticias: procesamiento de titulares y articulos de medios nordicos al hebreo para seguimiento informativo, beneficiandose del entrenamiento sobre datos OPUS de dominio general.
- Analitica de opinion y clasificacion posterior: traducir resenas o comentarios en danes, sueco o noruego bokmal al hebreo como paso previo a modelos de analisis de sentimiento entrenados solo en hebreo.
- Traduccion de documentacion academica y juridica: flujo de traduccion de resumenes o clausulas contractuales del sueco o danes al hebreo, con posterior revision humana dado el dominio especializado.
- Integracion en aplicaciones de chat: como componente de un sistema de mensajeria que normaliza los mensajes entrantes en lenguas nordicas a hebreo, gestionando el texto frase a frase mediante la API de transformers.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index sobre el conjunto de test flores101-devtest:

| Par de idiomas | Dataset | BLEU | chr-F |
|---|---|---|---|
| Danes -> hebreo | flores101-devtest | 22.9 | 0.52815 |
| Islandes -> hebreo | flores101-devtest | 14.2 | 0.42284 |
| Noruego bokmal -> hebreo | flores101-devtest | 19.2 | 0.49492 |
| Sueco -> hebreo | flores101-devtest | 23.0 | 0.52408 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparativas oficiales con modelos similares.

## Requisitos de hardware

- Inferencia con pesos completos en float32: aproximadamente 950 MB de VRAM solo para pesos (4 bytes x 237,9 M), mas el overhead de activaciones y memoria del entorno; en la practica se recomienda reservar entre 2 y 3 GB de VRAM.
- En float16 o bfloat16 los pesos ocupan aproximadamente 475 MB; el total con overhead de activaciones puede mantenerse por debajo de 1,5 GB.
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o cualquier GPU con al menos 2 GB de VRAM efectiva en float16; tambien es ejecutable en CPU para lotes pequenos.
- GPU recomendadas para alta concurrencia: A100, H100 o L4 para servir lotes grandes; para desarrollo y pruebas, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: libreria transformers (clases `MarianMTModel` y `MarianTokenizer`), servidor de inferencia con FastAPI o TorchServe, vLLM no documentado para Marian, llama.cpp no aplica (no es un modelo GGUF), TGI no documentado.
- Nota: la pipeline `translation` de transformers fue eliminada en transformers 5; en versiones >=5 debe usarse la API `MarianMTModel.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| opus-mt-tc-big-gmq-he | 237,9 M | No disponible | da, sv, nob, isl -> he | Apache 2.0 / CC-BY 4.0 | BLEU 14,2-23,0 en flores101-devtest |
| Otros modelos OPUS-MT tc-big para pares nordicos (p. ej., gmq-* hacia otras lenguas) | No disponible | No disponible | Segun par | Apache 2.0 / CC-BY 4.0 | No disponible en la informacion |
| Modelos OPUS-MT estandar (no big) para gmq-he | No disponible | No disponible | No disponible | Apache 2.0 / CC-BY 4.0 | No disponible en la informacion |

La informacion disponible no incluye datos de otros modelos comparables, por lo que no es posible establecer una comparativa cuantitativa fiable. No disponible.

## Limitaciones y advertencias

- Sesgos y contenido: el modelo se entrena sobre corpus publicos de OPUS que pueden contener contenido ofensivo, estereotipos historicos y sesgos; el autor advierte explicitamente de este riesgo.
- Riesgo de alucinacion: como todo NMT, puede producir traducciones fluidas pero incorrectas, especialmente en terminos especializados, nombres propios y expresiones idiomaticas.
- Cobertura de idiomas: la calidad varia notablemente entre pares; el islandes (BLEU 14,2) obtiene resultados sensiblemente inferiores al sueco o danes (BLEU 22,9-23,0), por lo que se recomienda precaucion en textos islandeses.
- Direccion unica: el modelo solo traduce hacia hebreo; no esta entrenado para la direccion inversa hebreo -> lenguas nordicas.
- Restricciones de licencia: licencia dual Apache 2.0 o CC-BY 4.0; el uso comercial es permisible, pero conviene verificar la atribucion requerida por CC-BY si se elige esa via.
- Compatibilidad de API: la pipeline `translation` de transformers fue eliminada en transformers 5; los despliegues existentes deben migrar a la API `MarianMTModel` o fijar `transformers<5`.
- No se documentan tecnicas de alineacion ni filtros de contenido; el modelo puede reflejar estereotipos presentes en los datos de entrenamiento.
- Longitud de contexto no documentada por el autor; se recomienda segmentar textos largos en frases para evitar degradacion de calidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-gmq-he)
- [Repositorio OPUS-MT](https://github.com/Helsinki-NLP/Opus-MT)
- [Repositorio OPUS-MT-train](https://github.com/Helsinki-NLP/OPUS-MT-train)
- [Tatoeba Translation Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge)
- [README del par gmq-heb en Tatoeba Challenge](https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/gmq-heb/README.md)
- [Corpus OPUS](https://opus.nlpl.eu/)
- [Documentacion de MarianNMT en transformers](https://huggingface.co/docs/transformers/model_doc/marian)
- [Frameworks Marian NMT](https://marian-nmt.github.io/)
- [Modelo original MarianNMT (zip)](https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-heb/opusTCv20210807_transformer-big_2022-07-28.zip)
- [Traducciones de test](https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-heb/opusTCv20210807_transformer-big_2022-07-28.test.txt)
- [Resultados de evaluacion del modelo](https://object.pouta.csc.fi/Tatoeba-MT-models/gmq-heb/opusTCv20210807_transformer-big_2022-07-28.eval.txt)
- [Referencia sobre sesgos en modelos de lenguaje (Sheng et al., 2021)](https://aclanthology.org/2021.acl-long.330.pdf)
- [Referencia sobre sesgos en modelos de lenguaje (Bender et al., 2021)](https://dl.acm.org/doi/pdf/10.1145/3442188.3445922)
