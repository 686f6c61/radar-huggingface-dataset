# latincy/la_core_web_trf

## Resumen

`la_core_web_trf` es un pipeline de procesamiento de lenguaje natural para latín construido sobre spaCy (versión 3.9.10) y desarrollado por Patrick J. Burns bajo el proyecto LatinCy. Implementa un modelo de etiquetado de tokens basado en transformer (backbone Latin BERT) que resuelve las tareas clásicas de análisis lingüístico: segmentación de oraciones, tokenización con separación de enclíticos, etiquetado POS (UPOS y XPOS), análisis morfológico (UFeats), lematización, análisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se entrenó sobre treebanks de Universal Dependencies armonizados (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) junto con datos del léxico LASLA, lo que le permite cubrir latín clásico, tardío, medieval y escolástico con una única pipeline. Su relevancia actual reside en que es una de las pipelines de latín más completas y mejor mantenidas del ecosistema spaCy, con métricas declaradas por el autor por encima del 97 % en POS y lematización y del 91 % de F1 en NER.

El repositorio ocupa 20,3 GB y acumula 39.507 descargas. La licencia MIT facilita su uso tanto en investigación como en productos comerciales de humanidades digitales, filología computacional y edición de textos latinos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy con backbone transformer (Latin BERT); componentes `enclitic_splitter`, `transformer`, `senter`, `token_fix`, `normer`, `tagger`, `morphologizer`, `trainable_lemmatizer`, `lookup_lemmatizer`, `uv_normalizer`, `parser`, `harmonizer`, `remorpher`, `ner`, `trf_vectors` |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos de spaCy/transformer en formato nativo del pipeline) |
| Idiomas soportados | latín (`la`) |
| Licencia | MIT |
| Formato de pesos | paquete spaCy instalable (rueda `la_core_web_trf-3.9.10-py3-none-any.whl`); tokenizador en `tokenizer.json` |
| Versión | 3.9.10 |
| Requisito de spaCy | `>=3.8.11,<3.9.0` |
| Vectores estáticos | 0 claves, 0 vectores únicos (0 dimensiones) |

## Arquitectura y entrenamiento

El modelo es una pipeline de spaCy de tipo transformer: un backbone Latin BERT (versión 1.1.1 → 1.2.0 en la release 3.9.9) alimenta una serie de componentes entrenables y deterministas encadenados. El pipeline incluye un separador de enclíticos latinos, un segmentador de oraciones (`senter`), corrección de tokens, normalización, etiquetador POS, morfologizador, lematizador entrenable complementado con un lematizador por búsqueda léxica, normalizador de u/v, parser de dependencias, armonizador y remorfologizador, reconocedor de entidades y extracción de vectores del transformer.

El entrenamiento se realizó sobre treebanks de Universal Dependencies armonizados (Perseus, PROIEL, ITTB, LLCT, UDante y CIRCSE) junto con datos de LASLA, más anotaciones NER del proyecto LatinCy NER. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. En la versión 3.9.9 se corrigió el tokenizador de Latin BERT (que insertaba los subtokens `\ 32 ;_` entre cada par de palabras) sin cambiar los pesos, y se eliminó la dependencia de código remoto (`trust_remote_code = false`). La versión 3.9.10 es un parche solo de código que corrige un error de carga cuando se han cargado previamente `la_core_web_sm`, `md` o `lg` en el mismo proceso.

## Capacidades

- Segmentación de oraciones en latín (`senter`).
- Tokenización con separación de enclíticos latinos (`enclitic_splitter`).
- Etiquetado POS con inventario UPOS (97,38 % de precisión declarada) y XPOS (94,42 %).
- Análisis morfológico con rasgos UFeats (94,28 % de precisión declarada).
- Lematización mediante lematizador entrenable más lematizador de búsqueda léxica (97,39 % de precisión declarada).
- Análisis de dependencias sintácticas (UAS 87,56; LAS 82,69).
- Reconocimiento de entidades nombradas (NER) con F1 de 91,95.
- Normalización de variantes ortográficas (u/v) y remorfologización.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio): es un modelo de etiquetado de tokens.

## Casos de uso

- Filología computacional y edición crítica: la pipeline permite anotar automáticamente textos latinos con POS, lemas y dependencias para construir ediciones digitales y corpus anotados, aprovechando su cobertura sobre UD_Latin-Perseus, PROIEL y UDante.
- Búsqueda y recuperación de información en corpus latinos: la lematización (97,39 % de precisión) y el etiquetado POS permiten indexar por lema y categoría gramatical en bibliotecas digitales de textos clásicos.
- Reconocimiento de entidades en documentos históricos: con F1 de 91,95 en NER, se puede extraer nombres de personas, lugares y organizaciones de crónicas medievales y textos eclesiásticos.
- Análisis sintáctico para didáctica del latín: las puntuaciones UAS (87,56) y LAS (82,69) permiten generar árboles de dependencias para ejercicios y herramientas de aprendizaje de gramática latina.
- Procesamiento de latín eclesiástico y escolástico: el entrenamiento sobre ITTB y LLCT hace que el modelo sea adecuado para textos de la Vulgata, patrística y documentación notarial medieval.
- Integración en pipelines de humanidades digitales: al ser un paquete spaCy instalable con `pip install la-core-web-trf`, se integra en flujos existentes de Python y permite anotar lotes de textos con una API estándar (`spacy.load("la_core_web_trf")`).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente) en el conjunto de test de Universal Dependencies:

| Tarea | Métrica | Valor |
|---|---|---|
| NER | Precisión | 0,9169 |
| NER | Recall | 0,9222 |
| NER | F1 | 0,9195 |
| TAG | Precisión XPOS | 0,9442 |
| POS | Precisión UPOS | 0,9738 |
| MORPH | Precisión UFeats | 0,9428 |
| LEMMA | Precisión de lema | 0,9739 |
| Dependencias | UAS | 0,8756 |
| Dependencias | LAS | 0,8269 |
| SENT | F1 de oraciones | 0,93 |

Evolución declarada en la model card entre 3.9.8 y 3.9.9: tag 94,13 → 94,42; POS 97,31 → 97,38; morph 93,95 → 94,28; lemma 97,20 → 97,39; UAS 86,88 → 87,56; LAS 82,01 → 82,69; NER dev F 91,06 → 91,95.

## Requisitos de hardware

- No se ha publicado en la información disponible el uso de VRAM para inferencia. El repositorio ocupa 20,3 GB, por lo que el almacenamiento en disco debe ser holgado.
- Al estar basado en un backbone transformer (Latin BERT), se recomienda GPU para inferencia en lotes; el modelo puede ejecutarse en CPU, aunque con mayor latencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Capacidad en GPU de consumo: no disponible; el tamaño de Latin BERT (no especificado en la model card) probablemente permita ejecución en GPU de consumo con suficiente VRAM, pero no hay dato confirmado.
- Opciones de despliegue: paquete spaCy (`pip install la-core-web-trf`) o la rueda del repositorio; no se detallan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un pipeline spaCy.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `latincy/la_core_web_trf` | Pipeline spaCy + transformer | la | no disponible | MIT | Hugging Face (20,3 GB) |
| LatinCy `la_core_web_lg` | Pipeline spaCy (sin transformer) | la | no disponible | MIT | Hugging Face / PyPI |
| Latin BERT (dbamman/latin-bert) | Backbone transformer | la | no disponible | no disponible en la información | GitHub / Hugging Face |
| `la_senter` (latincy) | Segmentador de oraciones | la | no disponible | no disponible en la información | Hugging Face |

La información disponible no ofrece métricas comparativas de estas alternativas, por lo que no es posible cuantificar la diferencia de rendimiento frente a `la_core_web_lg` ni frente a Latin BERT sin cabecera de tareas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible, pero el entrenamiento sobre treebanks concretos (Perseus, PROIEL, ITTB, LLCT, UDante, CIRCSE) puede sesgar el modelo hacia los géneros y periodos representados en esos corpus.
- Riesgo de alucinación: como modelo discriminativo de etiquetado, no genera texto libre, pero puede producir anotaciones erróneas en construcciones latinas ausentes del entrenamiento.
- Limitaciones de contexto: la longitud de contexto no está publicada; el modelo está orientado a análisis oración a oración, no a documentos extensos sin segmentación previa.
- Limitaciones de idioma: solo cubre latín (`la`).
- Restricciones de licencia: licencia MIT, permite uso comercial, modificación y redistribución siempre que se conserve el aviso de copyright.
- Caveats para producción: los benchmarks declarados por el autor no están verificados externamente (`verified: false`); la model card advierte de que las métricas actuales corresponden a la medición de la versión 3.9 y que el conjunto de test (treebanks 3.10.13) difiere del usado para entrenar los pesos. Es necesario usar spaCy `>=3.8.11,<3.9.0`. En la versión 3.9.10 se corrige un error de carga al combinar el pipeline `trf` con `sm`, `md` o `lg` en el mismo proceso. Los tokens `token_fix` con puntuación adjunta (por ejemplo `):`) requirieron correcciones específicas de balanceo de paréntesis en versiones anteriores.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/latincy/la_core_web_trf)
- [Repositorio LatinCy NER](https://github.com/latincy/latincy-ner)
- [Latin BERT](https://github.com/dbamman/latin-bert)
- [Perfil de Patrick J. Burns](https://diyclassics.github.io/)
- [UD_Latin-CIRCSE](https://github.com/UniversalDependencies/UD_Latin-CIRCSE)
- [UD_Latin-ITTB](https://github.com/UniversalDependencies/UD_Latin-ITTB)
- [UD_Latin-LLCT](https://github.com/UniversalDependencies/UD_Latin-LLCT)
- [UD_Latin-Perseus](https://github.com/UniversalDependencies/UD_Latin-Perseus)
- [UD_Latin-PROIEL](https://github.com/UniversalDependencies/UD_Latin-PROIEL)
- [UD_Latin-UDante](https://github.com/UniversalDependencies/UD_Latin-UDante)
- [Harmonized Latin treebanks](https://github.com/fjambe/Latin-variability)
- [LASLA](https://github.com/CIRCSE/LASLA)
- [la_senter](https://huggingface.co/latincy/la_senter)
- [Artículo arXiv:2009.10053](https://arxiv.org/abs/2009.10053)
