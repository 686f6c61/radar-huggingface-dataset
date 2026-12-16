# chhatramani/nyayalm-byte-bpe-scriptaware-64k-v5

## Resumen

NyayaLM Byte-Level BPE (script-aware) 64K v5 es un tokenizador de 64.000 tokens desarrollado por Chhatramani Yadav, disenado especificamente para un corpus trilingue de nepali en escritura devanagari, ingles y nepali romanizado. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que acompanaria a un futuro modelo NyayaLM orientado al ambito juridico nepali. Forma parte de un conjunto de tres tokenizadores de 64.000 tokens entrenados sobre el mismo corpus para comparar variantes de pre-tokenizacion: SentencePiece-BPE, Byte-Level BPE estilo GPT-2 y esta variante byte-level con separacion por script.

La relevancia actual reside en que el nepali en devanagari y el nepali romanizado presentan problemas de fragmentacion muy distintos en tokenizadores occidentales, y este trabajo cuantifica el impacto mediante metricas intrinsecas de fertilidad, tasa de palabras en un solo token y bytes por token. Su licencia Apache 2.0 y su integracion directa con la libreria `transformers` lo hacen facilmente reutilizable en pipelines de NLP para nepali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenizacion consciente de script |
| Parametros totales | No aplica (tokenizador, no modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepali (devanagari), ingles, nepali romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de la libreria `transformers` (vocabulario y merges) |

| Parametro adicional | Valor |
|---|---|
| Vocabulario total | 64.000 (63.983 aprendidos + 17 especiales + 0 reservados) |
| Familia | byte-level-bpe |
| Pre-tokenizacion | `Split(Regex, isolated)` + `ByteLevel(use_regex=False)` |
| Normalizacion | Ninguna (corpus normalizado NFKC offline) |
| Tokens especiales | EOS `<\|im_end\|>` (63985), PAD y BOS `<\|endoftext\|>` (63983) |
| Corpus de entrenamiento | 61,9 M de caracteres (31,4 M nepali, 21,5 M ingles, 9,0 M nepali romanizado), 141.178 lineas |
| Tiempo de entrenamiento | 0,9 minutos en CPU |
| SHA-256 del corpus | `11e2e4e7e9199654e434c56b0483f9d427c40703687bbe2c44d7f3ecde91e11f` |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE con una etapa previa de pre-tokenizacion que separa segmentos de forma aislada mediante una expresion regular, seguida de `ByteLevel` con `use_regex=False`. Este diseno pretende evitar que la expresion regular estandar de GPT-2 fragmente de forma agresiva el texto en devanagari y el nepali romanizado, tratando cada script de manera controlada. No se aplica normalizacion durante la tokenizacion porque el corpus ya fue normalizado con NFKC en una fase offline.

El entrenamiento se realizo sobre 141.178 lineas y 61,9 millones de caracteres, con una distribucion aproximada de 51 % nepali en devanagari, 35 % ingles y 15 % nepali romanizado. El autor advierte que una parte de la porcion de nepali romanizado es sintetica, generada a partir de plantillas y no revisada por anotadores humanos, lo que conviene tener en cuenta al interpretar los resultados en esa categoria. El entrenamiento completo requirio 0,9 minutos en CPU, lo que indica un coste computacional bajo y un proceso reproducible a partir del manifiesto del corpus.

## Capacidades

- Segmentacion de texto nepali en devanagari, ingles y nepali romanizado en un unico vocabulario de 64.000 tokens.
- Pre-tokenizacion consciente de script que trata de forma diferenciada los bloques devanagari frente al texto latino.
- Codificacion byte-level, lo que garantiza cobertura de cualquier secuencia UTF-8 sin tokens desconocidos.
- Metricas intrinsecas publicadas para evaluar la calidad de la segmentacion: fertilidad, STRR y BPT.
- Compatibilidad con `AutoTokenizer` de `transformers` mediante una unica llamada a `from_pretrained`.
- Soporte de tokens especiales para chat y control de secuencia (`<|im_end|>`, `<|endoftext|>`).
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling, al ser exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje para nepali: el tokenizador puede usarse como base en la construccion de un LLM desde cero o en el ajuste de un modelo existente, gracias a su fertilidad de 1,288 tokens por palabra en nepali en devanagari, inferior a la que suelen obtener tokenizadores entrenados principalmente en ingles.
- Procesamiento de documentos juridicos nepalis: el nombre del proyecto (NyayaLM) sugiere aplicacion al ambito legal; el tokenizador maneja terminos en devanagari y citas en ingles dentro del mismo texto, lo que facilita pipelines de analisis de sentencias y contratos.
- Normalizacion y analisis de texto romanizado: con una fertilidad de 1,540 tokens por palabra y una tasa de palabras de un solo token del 64,5 % en nepali romanizado, es adecuado para clasificacion de textos en redes sociales o formularios donde los usuarios escriben nepali con alfabeto latino.
- Sistemas de busqueda y recuperacion de informacion multilingue: la tokenizacion consistente entre devanagari, ingles y romanizado permite indexar y consultar corpus mixtos sin duplicar vocabularios.
- Investigacion comparativa de tokenizadores: al compartir corpus y tamano de vocabulario con las variantes SentencePiece y Byte-Level BPE estilo GPT-2, permite reproducir experimentos controlados sobre el efecto de la pre-tokenizacion en lenguas de baja recursos.
- Preprocesado en pipelines de traduccion automatica nepali-ingles: la cobertura byte-level evita tokens desconocidos en nombres propios y transliteraciones, un problema frecuente en corpus nepalis.
- Evaluacion de modelos en contexto: las metricas publicadas (fertilidad, STRR, BPT) sirven como referencia para comparar tokenizadores candidatos antes de entrenar un modelo propio.

## Benchmarks y rendimiento

Resultados intrinsecos en conjunto de validacion (3.000 frases por categoria, evaluacion en contexto):

| Categoria | Fertilidad (tokens/palabra) | STRR | BPT (bytes/token) |
|---|---:|---:|---:|
| Nepali (devanagari) | 1,288 | 0,801 | 13,19 |
| Nepali romanizado | 1,540 | 0,645 | 4,28 |
| Ingles | 1,309 | 0,820 | 4,44 |
| Mixto | 1,380 | 0,776 | 8,65 |

No se han publicado resultados de benchmarks extrinsicos (MMLU, HumanEval, GSM8K u otros) porque el artefacto es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el tokenizador es un conjunto de tablas de vocabulario y merges que ocupa unos pocos megabytes en memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Despliegue: integracion directa con `transformers` mediante `AutoTokenizer`; tambien puede exportarse a otros formatos de tokenizador si el framework destino lo permite (no documentado en la model card).
- Latencia y throughput: no se han publicado mediciones; el entrenamiento completo del tokenizador requirio 0,9 minutos en CPU, lo que sugiere un coste de tokenizacion muy bajo, aunque no se aportan cifras de tokens por segundo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Pre-tokenizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NyayaLM Byte-Level BPE script-aware 64K v5 (este) | 64.000 | ne, en, ne romanizado | `Split(Regex, isolated)` + `ByteLevel` | Apache 2.0 | Hugging Face |
| NyayaLM SentencePiece-BPE 64K v5 | 64.000 | ne, en, ne romanizado | SentencePiece | No disponible en la informacion | Hugging Face (companero) |
| NyayaLM Byte-Level BPE GPT-2 64K v5 | 64.000 | ne, en, ne romanizado | ByteLevel estilo GPT-2 | No disponible en la informacion | Hugging Face (companero) |

Los tres tokenizadores comparten corpus y tamano de vocabulario, por lo que la comparativa se centra en la pre-tokenizacion; no se dispone de sus metricas intrinsecas en la informacion proporcionada para establecer una comparacion numerica.

## Limitaciones y advertencias

- El artefacto es un tokenizador, no un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento por si mismo.
- Parte del corpus de nepali romanizado es sintetica y generada con plantillas sin revision humana, lo que puede sesgar la calidad de la tokenizacion en esa variante.
- El corpus de entrenamiento no se redistribuye por variaciones en las licencias de las fuentes; solo se publica el manifiesto y el hash.
- La normalizacion NFKC se aplica offline al corpus, no en tiempo de tokenizacion; textos de entrada sin normalizar pueden producir segmentaciones distintas a las evaluadas.
- No se proporcionan resultados de benchmarks extrinsicos que permitan estimar el impacto real en tareas aguas abajo.
- El tokenizador no cubre otros idiomas del subcontinente indio ni otras escrituras fuera de devanagari y latin.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de las fuentes del corpus deben revisarse en el manifiesto antes de reentrenar o redistribuir derivados.
- La fecha de creacion y actualizacion del repositorio es 2026-12-16, y el proyecto no registra descargas ni valoraciones, por lo que no existe validacion externa de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v5
- Repositorio companero SentencePiece-BPE: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v5
- Repositorio companero Byte-Level BPE GPT-2: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v5
- Ficheros de configuracion y resultados en el repositorio: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
