# hanaM-19/afri-mt5-gedeo-e1-raw-unigram-k2000-tokenizer

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un conjunto de ficheros de tokenizer para el idioma gedeo (tambien escrito como gede'o), una lengua cushitica de Etiopia con recursos digitales muy limitados. Lo publica el usuario hanaM-19 como parte de un experimento de extension de vocabulario sobre el tokenizer del modelo base `masakhane/afri-mt5-base`, un modelo de traduccion automatica multilingue para lenguas africanas derivado de la familia mT5.

La contribucion concreta es una extension de 2.000 tokens anadidos al vocabulario original de 250.100 entradas, generados con SentencePiece Unigram a partir de texto monolingue en gedeo y seleccionados mediante una regla de ranking sobre candidatos. El tokenizer resultante tiene 252.100 entradas y se distribuye como extension de tipo `AddedToken` en modo append-only, es decir, sin modificar ni reentrenar el modelo SentencePiece nativo de AfriMT5.

Es relevante para investigadores que trabajan en tokenizacion de lenguas de bajos recursos: documenta de forma transparente la metodologia de seleccion, las metricas intrinsecas de segmentacion (F1 micro 0,1893 y macro 0,3390 en test) y las advertencias sobre incompatibilidad dimensional con los pesos del modelo base. No es un modelo entrenado ni traducible por si mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer SentencePiece Unigram con extension append-only de `AddedToken` (no es un modelo neuronal) |
| Parametros totales | no disponible (el repositorio no contiene pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo base AfriMT5, no se especifica) |
| Tipos de cuantizacion | no aplica (solo ficheros de tokenizer) |
| Idiomas soportados | gedeo (objetivo del experimento); herencia multilingue de AfriMT5 no detallada |
| Licencia | no disponible; el repositorio upstream AfriMT5 declara AFL-3.0, pero el autor advierte que no cubre necesariamente las adiciones derivadas del corpus |
| Formato de pesos | no aplica; ficheros de tokenizer de Hugging Face `transformers` (tokenizer.json, tokenizer_config.json, etc.) mas CSV/JSON de metadatos |

## Arquitectura y entrenamiento

El componente es un tokenizer SentencePiece de tipo Unigram heredado de `masakhane/afri-mt5-base`, con 250.100 entradas originales. Sobre el se anaden 2.000 tokens nuevos con IDs 250.100 a 252.099. Los candidatos se generaron entrenando un modelo SentencePiece Unigram sobre texto monolingue crudo en gedeo y se seleccionaron los mejor rankeados segun una regla de elegibilidad; el modelo SentencePiece sirvio solo como generador de candidatos y no sustituye al original. La coincidencia de los tokens anadidos se configura con `single_word=False` y `normalized=False`, de modo que pueden coincidir en el interior de palabras, y el marcador de inicio de palabra `▁` se elimina de las superficies literales anadidas.

No hubo entrenamiento de pesos, RLHF, DPO ni ajuste fino: es una extension de vocabulario pura. La seleccion de K=2.000 se hizo con F1 macro de fronteras de tokenizacion sobre el conjunto de desarrollo, no sobre test. El repositorio incluye manifiestos de seleccion congelados, mapeo de IDs, resumen de evaluacion y sumas SHA-256 para reproducibilidad.

## Capacidades

- Extension de vocabulario para gedeo sobre el tokenizer de AfriMT5, con 2.000 tokens nuevos.
- Segmentacion morfologica de palabras en gedeo a nivel intrinseco de tokenizer (no genera texto ni traduce).
- Compatibilidad con la API `AutoTokenizer` de `transformers` en modo fast.
- Metadatos de trazabilidad: mapeo de IDs, manifiesto de seleccion, politica de coincidencia y checksums.
- No soporta tool calling, agentes, vision, audio ni razonamiento: no es un modelo generativo.
- No incluye embeddings redimensionados ni pesos; requiere adaptacion manual del modelo para su uso downstream.

## Casos de uso

- Investigacion en tokenizacion de lenguas de bajos recursos: sirve como artefacto reproducible para comparar estrategias de extension de vocabulario (Unigram crudo frente a otras fuentes de candidatos) en gedeo y lenguas cushiticas similares.
- Experimentos de adaptacion de embeddings: el investigador puede redimensionar la matriz de entrada y la proyeccion de salida de AfriMT5 a 252.100 filas, inicializar las filas nuevas y ajustar el modelo para traduccion gedeo-otras lenguas.
- Analisis de fertilidad y compresion: permite medir piezas por palabra sobre corpus monolingue (referencia 2,6781 en el corpus de entrenamiento) y comparar con el tokenizer original.
- Evaluacion de segmentacion morfologica: utilizable con anotaciones gold para calcular F1 de fronteras y exactitud de segmentacion primaria, como base para estudiar el efecto de tokens anadidos que coinciden dentro de palabra.
- Baseline para nuevos experimentos E2/E3: el manifiesto congelado y la regla de seleccion documentada permiten replicar o variar K y la fuente de candidatos de forma controlada.
- Docencia y auditoria de pipelines de tokenizacion: los ficheros de metadatos y checksums sirven para ilustrar buenas practicas de procedencia y verificacion en la publicacion de recursos linguisticos.

## Benchmarks y rendimiento

Metricas intrinsecas de tokenizer reportadas en la model card (no son benchmarks de traduccion):

| Metrica | Desarrollo | Test retenido |
|---|---|---|
| F1 micro (fronteras) | 0,1382 | 0,1893 |
| F1 macro (fronteras) | 0,3655 | 0,3390 |
| Exactitud de segmentacion primaria | no disponible | 0,2449 |
| Tipos de palabra anotados | no disponible | 98 |
| Analisis aceptados | no disponible | 99 |
| Fertilidad (piezas por palabra) | 2,6781 (corpus monolingue de entrenamiento) | no disponible |

No se han publicado resultados de benchmarks de traduccion (BLEU, chrF, etc.) en la informacion disponible. El autor advierte explicitamente que la evaluacion intrinseca no establece mejora en calidad de traduccion.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 0,0 GB; los ficheros de tokenizer son de pocos megabytes.
- VRAM: no aplica para el tokenizer; para el modelo AfriMT5 base completo, no disponible en la informacion proporcionada.
- GPU: no aplica a este repositorio; para el ajuste fino downstream de AfriMT5 se requeriria hardware acorde al tamano del modelo base (no especificado).
- Consumer GPU: el tokenizer en si se ejecuta en CPU sin requisitos relevantes.
- Despliegue: carga mediante `transformers` con `AutoTokenizer.from_pretrained(..., use_fast=True)`; no es compatible con vLLM, llama.cpp u Ollama como artefacto aislado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Tokenizer original AfriMT5 | Otros tokenizers de extension para lenguas africanas |
|---|---|---|---|
| Tipo | Extension de vocabulario (2.000 tokens) | SentencePiece Unigram nativo | no disponible |
| Tamano de vocabulario | 252.100 | 250.100 | no disponible |
| Pesos incluidos | No | Si (modelo completo) | no disponible |
| Licencia | no disponible (upstream AFL-3.0) | AFL-3.0 | no disponible |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face | no disponible |

No se dispone de datos sobre otros tokenizers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no traduce y no puede usarse como pipeline de inferencia por si solo.
- Incompatibilidad dimensional: el vocabulario publico de AfriMT5 declara `vocab_size=250112`, frente a las 252.100 entradas de este tokenizer; hay que inspeccionar y redimensionar las matrices de embedding antes de integrarlo.
- Los tokens anadidos pueden coincidir dentro de palabra (`single_word=False`), por lo que su comportamiento difiere del de las piezas nativas de SentencePiece.
- La metrica de F1 de fronteras se calcula con offsets de caracteres del fast tokenizer y no es la metrica oficial MorphScore.
- La fertilidad de 2,6781 se mide sobre el corpus usado para generar candidatos, no es una estimacion independiente en held-out.
- Algunas formas superficiales del test pueden aparecer tambien en el corpus monolingue no etiquetado, lo que limita la independencia estricta del conjunto de evaluacion.
- No se ha demostrado mejora en calidad de traduccion; se requiere ajuste fino y evaluacion downstream controlada.
- Licencia incierta: el autor advierte que la etiqueta AFL-3.0 del upstream no establece por si sola los terminos de redistribucion de las adiciones derivadas del corpus gedeo.
- Riesgo de sesgo y alucinacion: no aplica al tokenizer, pero el modelo base AfriMT5 puede presentar sesgos y errores propios de sistemas de traduccion.
- El corpus monolingue, el pool de candidatos, las anotaciones gold y los pesos no se incluyen en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanaM-19/afri-mt5-gedeo-e1-raw-unigram-k2000-tokenizer
- Modelo base AfriMT5: https://huggingface.co/masakhane/afri-mt5-base
