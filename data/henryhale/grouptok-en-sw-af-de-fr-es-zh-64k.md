# henryhale/grouptok-en-sw-af-de-fr-es-zh-64k

## Resumen

grouptok-en-sw-af-de-fr-es-zh-64k es un tokenizador de tipo byte-level BPE con un vocabulario de 65.536 tokens desarrollado por Henry Ssenono (henryhale) para siete idiomas: ingles, suajili, afrikaans, aleman, frances, espanol y chino. No es un modelo de lenguaje, sino un componente de tokenizacion que puede integrarse en la fase de preprocesado de cualquier LLM o sistema de traduccion automatica. Su particularidad es que el vocabulario se organiza en grupos de traduccion mediante la herramienta grouptok: cada grupo reune tokens que se traducen entre si en distintos idiomas (por ejemplo, los equivalentes de "water" en ingles, aleman, frances, espanol y suajili).

La propuesta es relevante para quienes construyen modelos multilingues o sistemas de traduccion, porque expone de forma explicita la equivalencia semantica entre subpalabras de distintas lenguas, algo que un BPE convencional deja implicito. El tokenizador mantiene exactamente el mismo vocabulario y el mismo comportamiento de tokenizacion que el BPE base, de modo que es un reemplazo directo en cualquier libreria que lea `tokenizer.json`. La capa adicional de informacion (los grupos) se distribuye en un fichero `groups.json` aparte.

El modelo se publica bajo licencia Apache 2.0, con 0 descargas y 1 like en el momento de la consulta, y fue creado en octubre de 2026. No se dispone de datos de rendimiento ni de benchmarks asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | byte-level BPE con agrupacion por traduccion (grouptok) |
| Parametros totales | no aplica (tokenizador, no modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en, sw, af, de, fr, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json, tokenizer_config.json, groups.json |
| Tamano de vocabulario | 65.536 tokens |
| Alfabeto base | 256 bytes (byte-level) |
| Prefijo de espacio | no (no prefix space) |
| Tokens reservados | etiquetas im_start, im_end y etiquetas think (ids 0-3), nunca agrupados |
| Tokens de pad/bos/eos | no declarados |
| Tamano maximo de grupo | 14 miembros (el doble de los 7 idiomas) |
| Alineadores | awesome-align (capa 8) para de, fr, es, zh; XLM-R base (capa 8) para sw, af |
| Libreria | tokenizers (Hugging Face) |
| Version de grouptok | 0.5.0 |

## Arquitectura y entrenamiento

El tokenizador es un BPE byte-level estandar con un vocabulario de 65.536 tokens, sin prefijo de espacio y con alfabeto de 256 bytes. Sobre esa base, grouptok 0.5.0 realiza unicamente alineacion y agrupacion: no modifica el vocabulario ni la tokenizacion. Para cada par de frases se segmenta con el BPE y se alinean los subwords del lado ingles con los del otro idioma mediante alineadores especificos: awesome-align (capa 8) para aleman, frances, espanol y chino, y XLM-R base (capa 8) para suajili y afrikaans. Los enlaces de todos los pares y de todos los idiomas se agrupan conjuntamente, de modo que un grupo puede contener la misma palabra en varios idiomas aunque cada alineador solo haya visto ingles con uno de ellos. El ingles es siempre el primer lado de cada par, por lo que el miembro 0 de cada grupo es la palabra inglesa.

Los datos de entrenamiento son los mismos del BPE base: 1.000.000 de pares de frases ingles-X por idioma. Para aleman se usan Europarl (WMT14) de-en (primeros 776.847 pares) y News Commentary de-en (223.153); para frances, Europarl fr-en (790.521) y News Commentary en-fr (209.479); para espanol, Europarl en-es (761.128) y News Commentary en-es (238.872); para chino, News Commentary (WMT19) zh-en (311.500) y UN Parallel Corpus en-zh (688.500); para suajili y afrikaans, pares minados de NLLB (1.000.000 cada uno, los mejor puntuados). Los idiomas se equilibran por numero de pares de frases, no por volumen de texto.

## Capacidades

- Tokenizacion byte-level BPE identica al BPE base para los siete idiomas.
- Agrupacion por traduccion: cada token tiene asignado un id de grupo y una posicion (slot) dentro del grupo.
- Consulta de grupos legibles mediante grouptok (`readable_groups()`), util para inspeccionar equivalencias entre idiomas.
- Lectura directa de `groups.json` para obtener el grupo y el slot de cada token sin instalar grouptok.
- Tokens reservados para plantillas de chat y razonamiento (etiquetas im_start, im_end y etiquetas think), excluidos de la agrupacion.
- Compatibilidad con `AutoTokenizer` de Transformers y con cualquier libreria que lea `tokenizer.json`.
- Soporte multilingue para en, sw, af, de, fr, es y zh.
- No incluye capacidades de generacion, vision, audio ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de LLM multilingues: sustituir el tokenizador de un modelo que cubra estos siete idiomas por este BPE, manteniendo la tokenizacion identica y anadiendo metadatos de equivalencia entre idiomas.
- Traduccion automatica: usar los grupos para inicializar embeddings de forma compartida entre lenguas, de modo que los tokens con la misma traduccion partan de representaciones cercanas.
- Analisis de equivalencia lexica: inspeccionar `groups.json` para extraer pares de subpalabras que se traducen entre si, util en estudios de alineacion lexica o construccion de diccionarios.
- Evaluacion de alineadores: comparar la calidad de los grupos generados por awesome-align frente a XLM-R base por idioma, ya que el autor advierte que la calidad varia segun el alineador.
- Sistemas de recuperacion multilingue: emplear el id de grupo como senal de similitud semantica entre terminos de distintos idiomas en indices invertidos o busquedas cross-lingual.
- Investigacion en tokenizacion: reproducir el pipeline de grouptok 0.5.0 sobre el mismo BPE base para experimentar con variantes de agrupacion o con otros idiomas.
- Construccion de vocabularios controlados: filtrar tokens por grupo para limitar el vocabulario efectivo a conceptos con traduccion conocida en los siete idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador y no de un modelo neuronal, no aplican metricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- Huella en disco minima: `tokenizer.json`, `tokenizer_config.json` y `groups.json`, del orden de unos pocos megabytes.
- Memoria RAM: suficiente con unos cientos de megabytes para cargar el tokenizador y los grupos en memoria.
- Despliegue: compatible con Transformers (`AutoTokenizer`), con la libreria `tokenizers` de Hugging Face y con grouptok (`pip install grouptok`).
- No aplican estimaciones de latencia ni throughput de inferencia neuronal; el coste es el de una tokenizacion BPE convencional.
- Puede integrarse en pipelines de vLLM, TGI o llama.cpp solo si estos aceptan un `tokenizer.json` compatible; no se ha verificado en la informacion disponible.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Agrupacion por traduccion | Licencia |
|---|---|---|---|---|
| grouptok-en-sw-af-de-fr-es-zh-64k | 65.536 | en, sw, af, de, fr, es, zh | si (grouptok) | Apache 2.0 |
| BPE base del autor (sin agrupar) | 65.536 | en, sw, af, de, fr, es, zh | no | no disponible |
| XLM-R base (tokenizador) | 250.002 | 100 idiomas | no | MIT |
| BPE de Llama 3 (tokenizador) | 128.256 | multilingue | no | Llama 3 Community License |

La comparativa se limita a tokenizadores porque el artefacto publicado no es un modelo de lenguaje. No se dispone de datos de rendimiento comparativo entre estos tokenizadores en la informacion proporcionada.

## Limitaciones y advertencias

- Los grupos heredan los errores de los alineadores, y como los alineadores difieren por idioma, la calidad de los grupos tambien varia entre lenguas.
- Los grupos enlazan subwords individuales uno a uno: las expresiones multi-palabra y sus traducciones de una sola palabra nunca se agrupan.
- El texto de entrenamiento es mayoritariamente parlamentario, de noticias, de la ONU y minado de la web; los idiomas se equilibran por numero de pares de frases, no por cantidad de texto.
- No declara tokens de pad, bos ni eos; hay que configurarlos manualmente si el modelo que lo integra los necesita.
- Los tokens reservados (etiquetas im_start, im_end y etiquetas think) ocupan los ids 0-3 y nunca se agrupan.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa de ese tipo es un error de uso.
- La licencia Apache 2.0 permite uso comercial, pero la calidad de los grupos no esta garantizada para produccion sin validacion previa.
- El modelo tiene 0 descargas y 1 like, por lo que no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/henryhale/grouptok-en-sw-af-de-fr-es-zh-64k
- Repositorio de grouptok: https://github.com/henryhale/grouptok
- Alineador awesome-align: https://huggingface.co/aneuraz/awesome-align-with-co
- Alineador XLM-R base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset Europarl (WMT14): https://huggingface.co/datasets/wmt/wmt14
- Dataset News Commentary: https://huggingface.co/datasets/Helsinki-NLP/news_commentary
- Dataset Europarl (Helsinki-NLP): https://huggingface.co/datasets/Helsinki-NLP/europarl
- Dataset WMT19: https://huggingface.co/datasets/wmt/wmt19
- Dataset UN Parallel Corpus: https://huggingface.co/datasets/Helsinki-NLP/un_pc
- Dataset pares ingles-suajili: https://huggingface.co/datasets/michsethowusu/english-swahili_sentence-pairs
- Dataset pares afrikaans-ingles: https://huggingface.co/datasets/michsethowusu/afrikaans-english_sentence-pairs
