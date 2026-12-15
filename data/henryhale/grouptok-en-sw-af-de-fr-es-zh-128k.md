# henryhale/grouptok-en-sw-af-de-fr-es-zh-128k

## Resumen

`grouptok-en-sw-af-de-fr-es-zh-128k` es un tokenizador BPE a nivel de byte (byte-level BPE) de 131.072 tokens desarrollado por Henry Ssenono (usuario `henryhale`) para siete idiomas: inglés, suajili, afrikáans, alemán, francés, español y chino. Su particularidad no está en el vocabulario, que es idéntico al de un BPE base, sino en que los tokens están agrupados por traducción mediante la herramienta `grouptok`: cada grupo reúne tokens que se traducen entre sí en distintos idiomas (por ejemplo, ` water`, ` Wasser`, ` eau`, ` agua`, ` maji`).

El interés del proyecto es que permite trabajar con representaciones alineadas entre idiomas a nivel de subpalabra sin modificar el comportamiento de tokenización estándar: cualquier librería que lea `tokenizer.json` tokeniza exactamente igual que el BPE de referencia, y el archivo adicional `groups.json` expone a qué grupo y a qué posición dentro del grupo pertenece cada token. Esto lo hace relevante para investigación en multilingüismo, análisis de alineación léxica, interpretabilidad entre idiomas y diseño de modelos con vocabularios compartidos.

No es un modelo de lenguaje: es un componente de tokenización publicado con la librería `tokenizers` de Hugging Face, licencia Apache 2.0 y cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con agrupación por traducción (grouptok) |
| Parametros totales | No aplica (no es un modelo neuronal; 131.072 tokens de vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el sufijo `128k` del nombre hace referencia al tamaño del vocabulario, no a contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (en), suajili (sw), afrikáans (af), alemán (de), francés (fr), español (es), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `groups.json` |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamano de vocabulario | 131.072 tokens |
| Modelo BPE | Byte-level BPE, sin prefijo de espacio, alfabeto de 256 bytes |
| Tamano maximo de grupo | 14 miembros (el doble de los 7 idiomas) |
| Alineadores | awesome-align (capa 8) para de, fr, es y zh; XLM-R base (capa 8) para sw y af |
| Herramienta de entrenamiento | grouptok 0.5.0 (`GroupedTokenizer.train`) |
| Tokens reservados | ids 0-3: etiquetas de chat de inicio y fin, y etiquetas think; nunca se agrupan |
| Tokens pad/bos/eos | No declarados; el usuario debe definirlos si los necesita |
| Datos de entrenamiento | 1.000.000 de pares de frases inglés–X por idioma |

## Arquitectura y entrenamiento

El tokenizador es un byte-level BPE estándar cuyo vocabulario no se ha modificado respecto al BPE base. La capa añadida es la agrupación: cada par de frases se divide con el BPE y un alineador específico del idioma enlaza los subwords ingleses con los del otro lado. Los enlaces de todos los pares y de todos los idiomas se agrupan conjuntamente, de modo que un mismo grupo puede contener la palabra en varios idiomas aunque cada alineador solo haya visto inglés con uno de ellos. El inglés es siempre el primer lado de cada par, por lo que el miembro 0 de cada grupo es su palabra inglesa.

Los datos de entrenamiento son 1.000.000 de pares inglés–X por idioma, extraídos de corpus públicos: Europarl (WMT14) y News Commentary para alemán, francés y español; News Commentary (WMT19) y UN Parallel Corpus para chino; y pares minados de NLLB para suajili y afrikáans (los 1.000.000 mejor puntuados). Cuando un idioma tiene dos corpus, se usa el más pequeño completo y las primeras filas del mayor. La innovación técnica es, por tanto, el propio esquema de agrupación por traducción, no una arquitectura nueva de red.

## Capacidades

- Tokenización byte-level BPE multilingüe para siete idiomas con un único vocabulario de 131.072 tokens.
- Tokenización idéntica al BPE base en cualquier librería que lea `tokenizer.json` (por ejemplo, `transformers.AutoTokenizer`).
- Consulta de grupos de traducción mediante la librería `grouptok` (`GroupedTokenizer.from_pretrained`, `readable_groups()`).
- Consulta directa de grupo y posición de cada token a través de `groups.json` (`token_group`, `token_member`).
- Plantilla de chat incluida en `tokenizer_config.json` y cuatro tokens reservados (ids 0-3) para etiquetas de chat y etiquetas think.
- No incluye capacidades de generación, razonamiento, visión, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Investigación en alineación léxica entre idiomas: usar `groups.json` para analizar qué subwords se corresponden entre inglés y cada idioma de destino, y comparar la calidad de la alineación entre familias lingüísticas (germánicas, románicas, bantú, sino-tibetana).
- Diseño de modelos multilingües con vocabulario compartido: emplear los grupos para inicializar embeddings de forma que tokens que se traducen entre sí partan de una representación común o compartan parámetros.
- Análisis de interpretabilidad: proyectar activaciones o embeddings de un modelo sobre los grupos de traducción para estudiar si las representaciones internas se alinean entre idiomas.
- Tokenización multilingüe en pipelines de traducción automática: sustituir el tokenizador de un sistema en/entre los siete idiomas manteniendo el comportamiento BPE y añadiendo metadatos de grupo para análisis posteriores.
- Estudio de cobertura y fragmentación de subwords en lenguas de bajos recursos (suajili, afrikáans) frente a lenguas con más datos (alemán, francés), usando los grupos para medir cuántos tokens tienen correspondencia en inglés.
- Experimentos de destilación o compresión de vocabulario: identificar grupos con miembros redundantes entre idiomas y evaluar estrategias de poda o fusión de tokens guiadas por traducción.
- Evaluación de alineadores: comparar los enlaces producidos por awesome-align (de, fr, es, zh) y XLM-R base (sw, af) sobre los mismos pares, usando la estructura de grupos como señal de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador no requiere GPU. El archivo `tokenizer.json` de 131.072 tokens ocupa del orden de unos pocos megabytes en disco y en memoria.
- GPU recomendadas: ninguna; la tokenización se ejecuta en CPU con latencias de microsegundos por frase.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: cualquier librería compatible con `tokenizer.json` (Hugging Face `tokenizers`, `transformers`, `vLLM`, `TGI`, `llama.cpp` si el formato es compatible) y la librería `grouptok` para consultar los grupos.
- Latencia y throughput: no disponibles de forma explícita; al ser un BPE byte-level estándar, el rendimiento es comparable al de cualquier tokenizador BPE de vocabulario similar.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Agrupación por traducción | Licencia |
|---|---|---|---|---|
| grouptok-en-sw-af-de-fr-es-zh-128k | 131.072 | en, sw, af, de, fr, es, zh | Sí (grupos de hasta 14 miembros) | Apache 2.0 |
| BPE base de referencia (mismo vocabulario) | 131.072 | en, sw, af, de, fr, es, zh | No | No disponible |
| XLM-R base (tokenizador) | 250.000 | 100 idiomas | No | MIT |
| mT5 (tokenizador SentencePiece) | 250.000 | 101 idiomas | No | Apache 2.0 |

La comparativa se limita a tokenizadores multilingües de propósito general; no se dispone de datos de rendimiento comparativo porque el autor no publica benchmarks. La diferencia principal frente a XLM-R y mT5 es el tamaño de vocabulario (la mitad) y la existencia de grupos de traducción, ausentes en los otros.

## Limitaciones y advertencias

- Los grupos heredan los errores de los alineadores, y como los alineadores difieren por idioma (awesome-align para de, fr, es, zh; XLM-R base para sw, af), la calidad de los grupos varía entre idiomas.
- Los grupos enlazan subwords individuales uno a uno: las expresiones multipalabra y sus traducciones de una sola palabra nunca se agrupan.
- El texto de entrenamiento es mayoritariamente parlamentario, de noticias, de la ONU y minado de la web; los idiomas están equilibrados por número de pares de frases, no por cantidad de texto, lo que puede sesgar la cobertura hacia dominios concretos.
- No se declaran tokens pad, bos ni eos; si el modelo que usa el tokenizador los necesita, deben configurarse manualmente.
- El sufijo `128k` del nombre alude al tamaño del vocabulario, no a una ventana de contexto; no debe interpretarse como tal.
- Al ser un tokenizador y no un modelo de lenguaje, no genera texto ni tiene sesgos de generación propios; los sesgos relevantes son los de los corpus de entrenamiento y los alineadores.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus de origen (WMT, Europarl, UN Parallel Corpus, NLLB) si redistribuye datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/henryhale/grouptok-en-sw-af-de-fr-es-zh-128k
- Repositorio grouptok: https://github.com/henryhale/grouptok
- Alineador awesome-align: https://huggingface.co/aneuraz/awesome-align-with-co
- Alineador XLM-R base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Dataset Europarl (WMT14): https://huggingface.co/datasets/wmt/wmt14
- Dataset News Commentary: https://huggingface.co/datasets/Helsinki-NLP/news_commentary
- Dataset Europarl (Helsinki-NLP): https://huggingface.co/datasets/Helsinki-NLP/europarl
- Dataset News Commentary (WMT19): https://huggingface.co/datasets/wmt/wmt19
- Dataset UN Parallel Corpus: https://huggingface.co/datasets/Helsinki-NLP/un_pc
- Pares inglés–suajili (NLLB): https://huggingface.co/datasets/michsethowusu/english-swahili_sentence-pairs
- Pares inglés–afrikáans (NLLB): https://huggingface.co/datasets/michsethowusu/afrikaans-english_sentence-pairs
