# berilanadut/turkce-bpe-tokenizer-deneyleri

## Resumen

Este repositorio, `berilanadut/turkce-bpe-tokenizer-deneyleri`, no contiene un modelo de lenguaje con pesos entrenados, sino un conjunto de experimentos y artefactos de investigación sobre tokenizadores byte-level BPE especializados en turco. Lo publica el usuario de Hugging Face `berilanadut` y documenta una comparativa sistemática de 21 tokenizadores: 18 de una primera fase y 3 de una fase posterior denominada V2, entrenados variando fuentes de datos, volumen de entrenamiento y tamaño de vocabulario (32K, 64K y 128K).

El problema que aborda es la eficiencia de la tokenización en turco, una lengua aglutinante y de morfología rica en la que los tokenizadores diseñados para inglés fragmentan en exceso las palabras. La métrica principal es la *fertility* (número de tokens dividido entre palabras separadas por espacios), y el objetivo es reducirla mediante vocabulario y corpus específicos. La fase V2 emplea 250.000 documentos de siete fuentes, 597.599.158 caracteres y añade normalización NFC, limpieza de texto, deduplicación exacta de textos completos y una regla de pre-división específica para apóstrofes turcos.

Su relevancia es fundamentalmente metodológica: ofrece tablas reproducibles de *fertility* en tres conjuntos de evaluación y notebooks de entrenamiento, útiles para quien quiera construir un tokenizador turco propio o evaluar tokenizadores existentes antes de entrenar un LLM. No incluye pesos de modelo ni mergeable vocabularies completos según la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de tokenizador byte-level BPE (no es una red neuronal) |
| Parametros totales | No aplica (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | No disponible; el repositorio incluye notebooks (`.ipynb`) y una tabla comparativa `karsilastirma_sonuclari_v2.csv` |

## Arquitectura y entrenamiento

Se trata de una familia de tokenizadores byte-level BPE. En la fase V2 se entrenaron tres variantes con vocabularios de 32K, 64K y 128K sobre un corpus de 250.000 documentos repartidos en siete fuentes: FineWeb-2 (100.000 documentos, 262.428.224 caracteres), Wikipedia de Wikimedia (60.000, 148.274.585), `p0uy4/thd-temporal` (35.000, 111.652.652), `turkish-nlp-suite/ForumSohbetleri` (15.000, 33.856.488), `turkish-nlp-suite/AkademikDerlem` (25.000, 31.836.348), `CtnkyaABC/turkish-law-corpus` (10.000, 8.853.129) y `asparius/Turkish-Movie-Review` (5.000, 697.732). El total asciende a 250.000 documentos y 597.599.158 caracteres.

El preprocesamiento V2 incorpora normalización NFC, limpieza de texto, deduplicación de textos completos, una regla de pre-división por apóstrofe (relevante en turco para sufijos tras nombres propios) y nuevos conjuntos de evaluación: 1.750 documentos apartados del propio corpus de entrenamiento (250 por fuente) y un conjunto independiente de 450 documentos (150 por fuente) extraído de `umutphp/masallar`, `TFLai/Turkish-Dialog-Dataset` y `boun-tabilab/Turkish-Product-Reviews`, del que se filtran coincidencias exactas normalizadas con el nuevo corpus. Un conjunto "antiguo" de 2.000 documentos de FineWeb-2 sirve como referencia común con los experimentos previos.

## Capacidades

- Tokenización byte-level BPE de texto en turco con vocabularios de 32K, 64K y 128K.
- Cálculo y comparación de *fertility* (tokens por palabra separada por espacios) sobre tres conjuntos de evaluación.
- Preprocesamiento de corpus turco: normalización NFC, limpieza, deduplicación exacta de textos completos y pre-división por apóstrofe.
- Reproducción del proceso de entrenamiento mediante notebooks de Jupyter.
- Evaluación en dominios heterogéneos: web, enciclopédico, académico, legal, foros, crítica de cine, cuentos, diálogo y reseñas de producto.
- No ofrece generación de texto, razonamiento, tool calling, visión, audio ni capacidades de agente: no es un modelo de lenguaje.

## Casos de uso

- Selección de tokenizador para un LLM turco propio: comparar las curvas de *fertility* por tamaño de vocabulario (32K/64K/128K) para estimar el coste en secuencia y memoria por palabra antes de fijar el vocabulario del modelo.
- Adaptación de modelos multilingües al turco: evaluar si extender el vocabulario con uno de estos tokenizadores reduce el número de tokens por palabra respecto al tokenizador original y, con ello, el coste de inferencia.
- Análisis de morfología aglutinante: usar las distintas reglas de pre-división (incluida la de apóstrofe) para estudiar cómo afectan a la segmentación de sufijos y formas derivadas.
- Investigación en NLP turco: reutilizar los conjuntos de evaluación descritos (2.000 documentos FineWeb-2, 1.750 documentos por fuente y 450 documentos independientes) como banco de pruebas estandarizado para comparar tokenizadores de terceros.
- Reproducibilidad de experimentos de tokenización: los notebooks documentados permiten replicar el entrenamiento y la evaluación, útil como plantilla metodológica en trabajos académicos o internos.
- Diseño de corpus de entrenamiento: consultar el reparto por fuente y las cifras de caracteres (597.599.158 en total) como referencia de composición y volumen para construir corpus turcos equilibrados.
- Evaluación de dominios específicos: la separación de fuentes legal, académica y de reseñas permite validar si un tokenizador penaliza determinados registros antes de desplegarlo en un pipeline concreto.

## Benchmarks y rendimiento

Los resultados publicados son de *fertility* (tokens / palabras separadas por espacios); a menor valor, mayor eficiencia de compresión. La tabla siguiente incluye las tres métricas reportadas, ordenadas por el conjunto de test independiente.

| Tokenizador | Test antiguo | Test nuevo | Test de fuente independiente |
|---|---:|---:|---:|
| `beril_fineweb_10k_128k` | 1,4476 | 1,4237 | 1,4766 |
| `beril_fineweb_100k_128k` | 1,4208 | 1,4049 | 1,4839 |
| `fineweb_tr_bpe_128k` | 1,4251 | 1,4082 | 1,4854 |
| `beril_karma_250k_v2_128k` | 1,4109 | 1,3669 | 1,4854 |
| `beril_karma_200k_128k` | 1,4272 | 1,3992 | 1,4929 |
| `beril_karma_50k_128k` | 1,4453 | 1,4147 | 1,5017 |
| `beril_fineweb_10k_64k` | 1,5399 | 1,5087 | 1,5630 |
| `fineweb_tr_bpe_64k` | 1,5174 | 1,4937 | 1,5700 |
| `beril_wikipedia_50k_128k` | 1,5287 | 1,4745 | 1,5717 |
| `beril_fineweb_100k_64k` | 1,5132 | 1,4913 | 1,5743 |
| `beril_karma_250k_v2_64k` | 1,5088 | 1,4530 | 1,5766 |
| `beril_karma_200k_64k` | 1,5238 | 1,4872 | 1,5834 |
| `beril_karma_50k_64k` | 1,5462 | 1,5060 | 1,5953 |
| `beril_wikipedia_50k_64k` | 1,6413 | 1,5775 | 1,6776 |
| `beril_fineweb_10k_32k` | 1,6729 | 1,6335 | 1,6793 |
| `fineweb_tr_bpe_32k` | 1,6503 | 1,6178 | 1,6917 |
| `beril_fineweb_100k_32k` | 1,6465 | 1,6171 | 1,6969 |
| `beril_karma_250k_v2_32k` | 1,6461 | 1,5781 | 1,6983 |
| `beril_karma_200k_32k` | 1,6593 | 1,6117 | 1,7062 |
| `beril_karma_50k_32k` | 1,6871 | 1,6339 | 1,7200 |
| `beril_wikipedia_50k_32k` | 1,7911 | 1,7141 | 1,8087 |

Observaciones reportadas por el autor: la variante V2 de 128K obtiene el mejor valor en los dos primeros conjuntos (1,4109 y 1,3669); en el conjunto independiente, `beril_fineweb_10k_128k` logra el menor valor (1,4766) y V2 128K queda en 1,4854. El propio autor advierte de que estos resultados no demuestran la superioridad de un único tokenizador para todo tipo de texto. El tamaño de vocabulario es el factor dominante: los 128K se sitúan por debajo de 1,50 en el test independiente y los 32K por encima de 1,67.

## Requisitos de hardware

- No aplica VRAM de pesos: no hay parámetros de red neuronal que cargar.
- El entrenamiento y la evaluación de tokenizadores BPE se realizan sobre CPU y son ligeros en comparación con el entrenamiento de LLMs; la carga principal es el tamaño del corpus de texto (597.599.158 caracteres en la fase V2).
- GPU: no se especifican requisitos; los notebooks pueden ejecutarse en CPU o en GPU de consumo sin restricciones conocidas.
- Opciones de despliegue: los artefactos publicados son notebooks y una tabla CSV; la integración posterior en un pipeline dependería de exportar el tokenizador a formatos compatibles con librerías como `tokenizers` o `transformers`, dato no disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Criterio | Este repositorio | Tokenizadores por defecto de modelos multilingües (p. ej. de la familia XLM-R o similares) |
|---|---|---|
| Tipo | Suite de tokenizadores BPE turcos con evaluación propia | Tokenizador integrado en un modelo publicado |
| Tamaño de vocabulario | 32K, 64K y 128K | Habitualmente 250K en vocabularios multilingües grandes |
| *Fertility* en turco | 1,3669-1,7911 según configuración | No disponible en la información proporcionada |
| Idiomas | Solo turco | Multilingüe |
| Licencia | No disponible | No disponible en esta comparativa |
| Disponibilidad | Pública en Hugging Face, sin descargas ni *likes* | Ampliamente implantada |

No se dispone de datos en la información proporcionada para comparar con tokenizadores turcos publicados por terceros (por ejemplo, los del proyecto `turkish-nlp-suite`), por lo que no se incluyen cifras.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni debe citarse como LLM; las secciones de arquitectura, parámetros y benchmarks de ML no aplican más allá del tokenizador.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- El propio autor reconoce que ningún tokenizador es universalmente superior y que la *fertility* depende del tipo de texto; los valores obtenidos en sus propios conjuntos de evaluación pueden no transferirse a otros corpus.
- En el conjunto independiente (cuentos, diálogo y reseñas de producto), el mejor resultado no es el del V2 128K, sino el de `beril_fineweb_10k_128k` (1,4766 frente a 1,4854), lo que indica un posible sesgo de los conjuntos derivados del propio corpus de entrenamiento.
- El autor advierte de que no se excluyeron por completo las copias cercanas ni los solapamientos entre fuentes en los corpus de entrenamiento previos, y de que las coincidencias exactas normalizadas solo se filtraron en el conjunto independiente.
- La reproducibilidad de los conjuntos de test depende de archivos externos (un archivo de test guardado en Google Drive y los datos originales no incluidos en el repositorio); si cambia el orden o el contenido de las fuentes, los resultados pueden diferir.
- El repositorio no contiene los archivos de texto en bruto ni, según el texto visible, los pesos o vocabularios exportados del modelo, lo que limita su uso directo en producción.
- Los conjuntos de evaluación son pequeños (2.000, 1.750 y 450 documentos), por lo que las diferencias de milésimas en *fertility* deben interpretarse con cautela.
- Cobertura exclusiva del turco: no hay evaluación de código, cifras, otros idiomas ni de manejo de emojis o caracteres especiales.
- Repositorio recién creado (diciembre de 2026) con 0 descargas y 0 *likes*: no hay evidencia externa de uso o validación independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Tokenizadores del estudio:
  - https://huggingface.co/berilanadut/beril_fineweb_10k_128k
  - https://huggingface.co/berilanadut/beril_fineweb_100k_128k
  - https://huggingface.co/berilanadut/fineweb_tr_bpe_128k
  - https://huggingface.co/berilanadut/beril_karma_250k_v2_128k
  - https://huggingface.co/berilanadut/beril_karma_200k_128k
  - https://huggingface.co/berilanadut/beril_karma_50k_128k
  - https://huggingface.co/berilanadut/beril_fineweb_10k_64k
  - https://huggingface.co/berilanadut/fineweb_tr_bpe_64k
  - https://huggingface.co/berilanadut/beril_wikipedia_50k_128k
  - https://huggingface.co/berilanadut/beril_fineweb_100k_64k
  - https://huggingface.co/berilanadut/beril_karma_250k_v2_64k
  - https://huggingface.co/berilanadut/beril_karma_200k_64k
  - https://huggingface.co/berilanadut/beril_karma_50k_64k
  - https://huggingface.co/berilanadut/beril_wikipedia_50k_64k
  - https://huggingface.co/berilanadut/beril_fineweb_10k_32k
  - https://huggingface.co/berilanadut/fineweb_tr_bpe_32k
  - https://huggingface.co/berilanadut/beril_fineweb_100k_32k
  - https://huggingface.co/berilanadut/beril_karma_250k_v2_32k
  - https://huggingface.co/berilanadut/beril_karma_200k_32k
  - https://huggingface.co/berilanadut/beril_karma_50k_32k
  - https://huggingface.co/berilanadut/beril_wikipedia_50k_32k
- Conjuntos de datos de entrenamiento:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/p0uy4/thd-temporal
  - https://huggingface.co/datasets/asparius/Turkish-Movie-Review
  - https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
  - https://huggingface.co/datasets/turkish-nlp-suite/AkademikDerlem
  - https://huggingface.co/datasets/CtnkyaABC/turkish-law-corpus
- Conjuntos de evaluación independientes:
  - https://huggingface.co/datasets/umutphp/masallar
  - https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
  - https://huggingface.co/datasets/boun-tabilab/Turkish-Product-Reviews
- Tabla comparativa (CSV dentro del repositorio): `karsilastirma_sonuclari_v2.csv`
- Notebook de la primera fase (dentro del repositorio): `notebooks/11_beril_karma_200k_64k_128k_final.ipynb`
- Notebook de la fase V2 (dentro del repositorio): `notebooks/turkce_bpe_tokenizer_v2_gelistirme.ipynb`
