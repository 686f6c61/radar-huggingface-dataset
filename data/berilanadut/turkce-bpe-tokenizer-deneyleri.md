# berilanadut/turkce-bpe-tokenizer-deneyleri

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto experimental de 18 tokenizadores Byte-Level BPE entrenados específicamente para turco por el usuario `berilanadut`. El objetivo del trabajo es comparar cómo varía la eficiencia de tokenización (medida mediante el estadístico *fertility*, el número de tokens por palabra) en función de tres variables: la fuente de datos (FineWeb-2, Wikipedia y una mezcla denominada Karma), el número de documentos de entrenamiento (de 10.000 a 200.000) y el tamaño del vocabulario (32K, 64K y 128K).

El resultado principal es que el tamaño del vocabulario es el factor que más reduce el fertility, pasando de valores en torno a 1,65-1,79 con 32K tokens a valores de 1,42-1,52 con 128K tokens. El mejor valor registrado, 1,4208 tokens por palabra, se obtiene con 100.000 documentos de FineWeb-2 y un vocabulario de 128K. La fuente de datos influye de forma apreciable: Wikipedia produce tokenizadores menos eficientes que FineWeb-2 o la mezcla Karma.

Para desarrolladores e investigadores es relevante como referencia reproducible y como utilidad práctica: permite elegir un tokenizador turco con una eficiencia de compresión conocida antes de entrenar o servir un LLM para ese idioma, donde los tokenizadores multilingües genéricos suelen sobre-segmentar morfología aglutinante. Advertir que no es un modelo generativo: no existe evaluación de perplejidad, MMLU ni generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje; no hay red neuronal) |
| Parametros totales | No disponible (no aplica; solo vocabulario) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr); corpus FineWeb-2 y Wikipedia |
| Licencia | no disponible |
| Formato de pesos | Ficheros del tokenizador (vocabulario y merges); no se indica el formato exacto en la informacion disponible |
| Tamano de vocabulario | 32K, 64K y 128K en las 18 variantes publicadas |
| Dataset de evaluacion | 2.000 documentos, 770.088 palabras del primer experimento FineWeb-2 |

## Arquitectura y entrenamiento

El trabajo emplea Byte-Level BPE, es decir, un tokenizador de subpalabras que parte de bytes en lugar de caracteres Unicode y aplica fusiones BPE aprendidas. Se entrenaron seis grupos experimentales que dan lugar a 18 tokenizadores: variantes de FineWeb-2 (50.000 documentos), subconjuntos de FineWeb-2 (10.000 y 100.000 documentos), Wikipedia turca (50.000 documentos) y dos configuraciones de "Karma" (mezcla de fuentes, 50.000 y 200.000 documentos), cada una en vocabularios de 32K, 64K y 128K.

El protocolo de evaluación es homogéneo: todos los tokenizadores se miden sobre el mismo conjunto de test de 2.000 documentos y 770.088 palabras separadas por espacios, reservado a partir del primer experimento con FineWeb-2 y almacenado en `fineweb_sabit_test.json` (no incluido en el repositorio). Las versiones 3-11 del trabajo eliminan de los datos de entrenamiento las coincidencias exactas de texto tras normalización de espacios, mitigando la contaminación del test. No hay entrenamiento de pesos, RLHF ni ajuste por instrucciones; todo es preparación de vocabulario por frecuencia estructural.

## Capacidades

- Segmentación de texto en subpalabras byte-level BPE optimizada para turco (morfología aglutinante con sufijos productivos).
- Compresión de texto de entrada para modelos generadores o codificadores de texto en turco, con fertility medible (1,42-1,79 tokens por palabra según configuración).
- Comparación reproducible: las 18 variantes permiten analizar el compromiso entre tamaño de vocabulario (más matrices de embeddings y softmax) y longitud de secuencia (más coste de atención).
- Codificación/decodificación byte-level: robusta ante caracteres fuera del vocabulario y sin tokens `<unk>`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni conversación: es un componente de preprocesado.
- No dispone de *chat template* ni de `pipeline` declarado.

## Casos de uso

- **Selección de vocabulario para un LLM turco desde cero**: servir `fineweb_tr_bpe_128k_*` o `beril_fineweb_100k_128k` como tokenizador base para minimizar la longitud de las secuencias durante el pretraining, reduciendo coste de atención y número de tokens vistos por epoch.
- **Redimensionado de un tokenizador multilingüe existente**: usar los datos de fertility para justificar cuántos tokens reservar al turco en una mezcla lingüística, comparando 32K (más barato en embeddings) frente a 128K (menos tokens por frase).
- **Auditoría de tokenización en pipelines de preprocesado**: ejecutar los 18 tokenizadores sobre un corpus de producción turco para comprobar empíricamente cuál minimiza la fragmentación y evitar sesgos derivados de un tokenizador entrenado dominado por inglés.
- **Investigación en morfología turca**: analizar qué segmentaciones BPE se aprenden para sufijos y raíces, comparando Wikipedia (registro formal, fertility más alto) frente a FineWeb-2 (web heterogénea, fertility más bajo).
- **Estimación de presupuesto de preprocesado a gran escala**: usar la tabla de tokens por 1.000 palabras para calcular cuántos tokens consumirá un corpus de evaluación o de entrenamiento antes de lanzar un job con un tokenizador concreto.
- **Línea base experimental reproducible**: replicar el protocolo (2.000 documentos de test reservados, normalización de espacios, exclusión de coincidencias exactas) para publicar nuevas variantes (4K, 256K, otros corpus) con métricas comparables.
- **Documentación interna o formación**: explicar a equipos de ingeniería el compromiso entre tamaño de vocabulario y longitud de contexto efectiva con un caso real turco y números publicados.

## Benchmarks y rendimiento

Los únicos resultados publicados son de eficiencia de tokenización (fertility y tokens por 1.000 palabras) sobre 2.000 documentos y 770.088 palabras del test de FineWeb-2. No hay resultados de MMLU, HumanEval, GSM8K ni de perplejidad.

| Tokenizador | Documentos | Vocabulario | Fertility | Tokens / 1.000 palabras | Caracteres / token |
|---|---:|---:|---:|---:|---:|
| fineweb_tr_bpe_32k | 50.000 | 32K | 1,6503 | 1650 | 4,64 |
| fineweb_tr_bpe_64k | 50.000 | 64K | 1,5174 | 1517 | 5,04 |
| fineweb_tr_bpe_128k | 50.000 | 128K | 1,4251 | 1425 | 5,37 |
| beril_fineweb_10k_32k | 10.000 | 32K | 1,6729 | 1673 | 4,58 |
| beril_fineweb_10k_64k | 10.000 | 64K | 1,5399 | 1540 | 4,97 |
| beril_fineweb_10k_128k | 10.000 | 128K | 1,4476 | 1448 | 5,29 |
| beril_fineweb_100k_32k | 100.000 | 32K | 1,6465 | 1646 | 4,65 |
| beril_fineweb_100k_64k | 100.000 | 64K | 1,5132 | 1513 | 5,06 |
| beril_fineweb_100k_128k | 100.000 | 128K | **1,4208** | 1421 | 5,39 |
| beril_wikipedia_50k_32k | 50.000 | 32K | 1,7911 | 1791 | 4,27 |
| beril_wikipedia_50k_64k | 50.000 | 64K | 1,6413 | 1641 | 4,66 |
| beril_wikipedia_50k_128k | 50.000 | 128K | 1,5287 | 1529 | 5,01 |
| beril_karma_50k_32k | 50.000 | 32K | 1,6871 | 1687 | 4,54 |
| beril_karma_50k_64k | 50.000 | 64K | 1,5462 | 1546 | 4,95 |
| beril_karma_50k_128k | 50.000 | 128K | 1,4453 | 1445 | 5,30 |
| beril_karma_200k_32k | 200.000 | 32K | 1,6593 | 1659 | 4,61 |
| beril_karma_200k_64k | 200.000 | 64K | 1,5238 | 1524 | 5,02 |
| beril_karma_200k_128k | 200.000 | 128K | 1,4272 | 1427 | 5,36 |

Lectura de los datos: pasar de 32K a 128K reduce el fertility entre un 14 % y un 16 % según la fuente; ampliar el número de documentos de 10.000 a 100.000 aporta una mejora marginal (de 1,4476 a 1,4208 con 128K), lo que sugiere rendimientos decrecientes a partir de cierto volumen. Wikipedia es la fuente menos eficiente (1,7911 con 32K frente a 1,6503 de FineWeb-2 con 32K).

## Requisitos de hardware

- No requiere GPU ni VRAM: la carga de un tokenizador BPE consume del orden de megabytes de RAM (vocabulario de 32K a 128K entradas más la tabla de merges); puede ejecutarse íntegramente en CPU.
- No hay modelo de pesos asociado; los requisitos de GPU aplican solo al modelo generador que se entrene o sirva con este tokenizador.
- Despliegue posible vía `tokenizers` / `transformers` (`AutoTokenizer`), y exportable a los formatos JSON/SentencePiece que aceptan llama.cpp, vLLM, TGI u Ollama como parte de un pipeline con modelo.
- Latencia y throughput de tokenización: no disponibles en la información proporcionada; en la práctica dominados por el coste de CPU y paralelizables por lotes.
- El coste real de hardware aparecerá en las matrices de embeddings y de proyección de salida del modelo: por ejemplo, un vocabulario de 128K frente a 32K multiplica por cuatro las filas de dichas matrices, lo que se traduce en memoria adicional proporcional a la dimensión oculta.

## Comparativa con modelos similares

No se han publicado comparativas frente a tokenizadores de terceros (por ejemplo, tokenizadores multilingües de modelos abiertos) en la información disponible. La comparativa interna del propio trabajo es la siguiente:

| Criterio | Wikipedia 50K / 64K / 128K | FineWeb-2 50.000 docs | Karma 200.000 docs |
|---|---|---|---|
| Fertility (32K) | 1,7911 | 1,6503 | 1,6593 |
| Fertility (64K) | 1,6413 | 1,5174 | 1,5238 |
| Fertility (128K) | 1,5287 | 1,4251 | 1,4272 |
| Caracteres por token (128K) | 5,01 | 5,37 | 5,36 |
| Licencia | no disponible | no disponible | no disponible |

Alternativas ajenas a este repositorio: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona ni responde instrucciones; cualquier uso como "modelo" es incorrecto.
- Licencia no declarada en la información proporcionada: no se puede asumir permiso de uso comercial; hay que contactar con el autor antes de publicar derivados.
- La métrica de fertility se mide sobre un único test de 2.000 documentos de FineWeb-2 y depende de la normalización de espacios; el texto de test no está incluido en el repositorio y su reproducción futura puede variar si la fuente cambia.
- El test pertenece a la misma fuente que algunos datos de entrenamiento; las versiones 3-11 excluyen coincidencias exactas, pero no se informa de deduplicación más agresiva, por lo que puede quedar solapamiento semántico.
- Evaluado únicamente en turco; el comportamiento en otros idiomas con fallback byte-level no está cuantificado.
- Ausencia de evaluación de impacto real en perplejidad o calidad de un LLM: un fertility menor no garantiza mejores resultados lingüísticos, solo más compresión y eficiencia de secuencia.
- Vocabularios grandes (64K, 128K) incrementan el coste de la capa de salida y el número de tokens raros poco entrenados; el compromiso no está analizado en la model card.
- No hay *chat template*, pipeline ni configuración de decodificación asociada.
- Repositorio recién creado (23-12-2026, 0 descargas, 0 likes): sin material de comunidad que valide la reproducibilidad.

## Enlaces

- Repositorio principal: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- fineweb_tr_bpe_32k: https://huggingface.co/berilanadut/fineweb_tr_bpe_32k
- fineweb_tr_bpe_64k: https://huggingface.co/berilanadut/fineweb_tr_bpe_64k
- fineweb_tr_bpe_128k: https://huggingface.co/berilanadut/fineweb_tr_bpe_128k
- beril_fineweb_10k_32k: https://huggingface.co/berilanadut/beril_fineweb_10k_32k
- beril_fineweb_10k_64k: https://huggingface.co/berilanadut/beril_fineweb_10k_64k
- beril_fineweb_10k_128k: https://huggingface.co/berilanadut/beril_fineweb_10k_128k
- beril_fineweb_100k_32k: https://huggingface.co/berilanadut/beril_fineweb_100k_32k
- beril_fineweb_100k_64k: https://huggingface.co/berilanadut/beril_fineweb_100k_64k
- beril_fineweb_100k_128k: https://huggingface.co/berilanadut/beril_fineweb_100k_128k
- beril_wikipedia_50k_32k: https://huggingface.co/berilanadut/beril_wikipedia_50k_32k
- beril_wikipedia_50k_64k: https://huggingface.co/berilanadut/beril_wikipedia_50k_64k
- beril_wikipedia_50k_128k: https://huggingface.co/berilanadut/beril_wikipedia_50k_128k
- beril_karma_50k_32k: https://huggingface.co/berilanadut/beril_karma_50k_32k
- beril_karma_50k_64k: https://huggingface.co/berilanadut/beril_karma_50k_64k
- beril_karma_50k_128k: https://huggingface.co/berilanadut/beril_karma_50k_128k
- beril_karma_200k_32k: https://huggingface.co/berilanadut/beril_karma_200k_32k
- beril_karma_200k_64k: https://huggingface.co/berilanadut/beril_karma_200k_64k
- beril_karma_200k_128k: https://huggingface.co/berilanadut/beril_karma_200k_128k
- Notebook de entrenamiento (v11, ruta relativa en el repositorio): notebooks/11_beril_karma_200k_64k_128k_final.ipynb
