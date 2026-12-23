# iamaber/banglatok-bn-bpe-28k

## Resumen

`banglatok bn-bpe-28k` es un tokenizador BPE (Byte Pair Encoding) de vocabulario cerrado con 27.760 identificadores de token, disenado especificamente para bengali (bangla), ingles y banglish (bengali romanizado), incluyendo habla dialectal regional. Lo desarrolla el autor independiente `iamaber` dentro del proyecto banglatok, y no es un modelo de lenguaje: es el componente de tokenizacion que se situa aguas arriba de cualquier modelo que procese texto bengali o code-mixed.

Su relevancia radica en que los tokenizadores multilingues genericos (XLM-R, mBERT, MuRIL, tiktoken) fragmentan el bengali de forma ineficiente, con ratios de 1,5 a 2,1 tokens por palabra y tasas de round-trip exacto que caen por debajo del 50 % en varios casos. `bn-bpe-28k` reduce el vocabulario a 27.760 piezas manteniendo un 100 % de round-trip exacto y cero tokens UNK sobre el corpus de evaluacion, lo que reduce el coste de secuencia y el tamano de las matrices de embedding en modelos downstream. La version actual corresponde a banglatok 0.6.0 o posterior (ultima publicada: 0.6.3); las versiones 0.5.0 y anteriores distribuyen un `bn-bpe-28k` con identificadores distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con pre-tokenizador `unicode-v1` y merges SuperBPE en dos etapas (solo palabras) |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo downstream) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Bengali (bn), ingles (en) y banglish (bengali romanizado), con dialectos regionales |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y merges); compatible tambien con la libreria `banglatok` |
| Tamano de vocabulario | 27.760 identificadores de token |
| Normalizacion | NFC, con colapso y recorte de espacios en blanco |
| Manejo de caracteres no vistos | Tokens de byte UTF-8 |
| Tokens especiales | `<s>` y `</s>` anadidos por defecto en el tokenizador de Transformers; `banglatok.encode()` no los anade |
| Descargas / likes | 21 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE con piezas nativas de espacio inicial, un pre-tokenizador rapido `unicode-v1` que separa script, digitos y puntuacion, y merges SuperBPE restringidos a palabras y aplicados en dos etapas. El resultado es un vocabulario de 27.760 piezas que preserva la integridad de las palabras bengali y de las palabras banglish romanizadas sin partir unidades morfologicas innecesariamente.

El entrenamiento se realizo sobre 633.629 registros: el corpus original `iamaber/banglatok-training-corpus` (Wikipedia en bengali bajo CC BY-SA 3.0 / GFDL, Tatoeba bajo CC BY 2.0 y BanglaTLit bajo MIT, deduplicados), Global Voices Bengali (61.351 registros, CC BY 3.0) y Storybooks Bangladesh (40 registros, CC BY 3.0/4.0); transcripciones de habla dialectal de Ben-10 (12.171 registros, CC0 1.0, con el split de validacion reservado); FeniVerse v1 de dialecto Feni (497 registros, CC BY 4.0); BD-Dialect v2 de los dialectos de Chittagong, Noakhali, Sylhet, Rajshahi y Mymensingh (560 registros, CC BY 4.0); un conjunto privado interno de transcripciones de habla bengali (2.649 registros, con permiso del propietario y una parte reservada para evaluacion); y 4.656 frases sinteticas en banglish generadas con gpt-6-luna a partir de Ben-10 y de frases internas. El fichero combinado de entrenamiento no se publica porque el conjunto privado no es redistribuible; su SHA-256 es `1da5f0ca8bf3db55f188a282c9cd8900d4d7ce32f575affce6d57bba03ab105e`. El preprocesado aplico normalizacion NFC y de espacios, filtros de calidad y privacidad, y deduplicacion consciente de fugas frente a todos los conjuntos de evaluacion.

## Capacidades

- Tokenizacion y detokenizacion de texto bengali nativo, ingles y banglish (bengali escrito en alfabeto latino).
- Manejo de texto code-mixed bengali-ingles, frecuente en redes sociales, resenas de producto y conversaciones informales.
- Cobertura de habla dialectal regional: Feni, Chittagong, Noakhali, Sylhet, Rajshahi y Mymensingh.
- Round-trip exacto del 100 % sobre los conjuntos de evaluacion publicados, sin tokens UNK.
- Codificacion de caracteres no vistos mediante tokens de byte UTF-8.
- Pre-tokenizacion rapida de script, digitos y puntuacion mediante `unicode-v1`.
- Compatibilidad con la API `AutoTokenizer` de `transformers` y con la libreria `banglatok` (mismos identificadores desde la version 0.6.0).
- No dispone de capacidades de generacion, razonamiento, vision, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje y embedding para bengali: al reducir el vocabulario a 27.760 piezas frente a las 250.000 de XLM-R, las matrices de embedding se reducen drasticamente. El modelo downstream `iamaber/banglatok-embed-base` (107 M de parametros, 427 MB) baja los parametros de embedding de 256 M a 21,3 M entrenando de forma nativa con `bn-bpe-28k`.
- Sistemas de recuperacion de informacion (RAG) sobre documentos bengali: el round-trip exacto del 100 % y la ausencia de UNK evitan perdida de informacion en la indexacion y en la reconstruccion de pasajes citados.
- Procesamiento de resenas de comercio electronico code-mixed: el tokenizador esta evaluado especificamente sobre 10.000 resenas de BanglishRev, con una reduccion del 4,28 % en numero de tokens frente a la version 0.5.0, lo que abarata el coste por documento en pipelines de analisis de sentimiento.
- Transcripcion y analisis de habla dialectal: la inclusion de Ben-10, FeniVerse y BD-Dialect v2 permite tokenizar transcripciones de dialectos que los tokenizadores multilingues genericos fragmentan en exceso (reduccion del 1,35 % en Ben-10 reservado y del 10,19 % en habla privada reservada frente a 0.5.0).
- Tokenizacion de bajo coste en produccion: con 82,0 MB/s en llamadas individuales y 91,3 MB/s en lotes de 64 (un hilo de Apple M5), supera a SentencePiece BPE 28k (16,6 / 16,3 MB/s) y a tiktoken `o200k_base` (37,1 / 12,6 MB/s), lo que lo hace adecuado para preprocesado de grandes volumenes en CPU.
- Modelos de traduccion automatica bengali-ingles: el vocabulario compartido para ambos idiomas y el tratamiento del banglish facilitan la construccion de sistemas de traduccion que cubren tanto texto formal como romanizaciones informales.
- Alineacion con modelos downstream existentes: cualquier modelo entrenado con banglatok 0.6.0 o posterior comparte exactamente los mismos identificadores de token, lo que permite reutilizar checkpoints y pipelines sin reentrenar el tokenizador.

## Benchmarks y rendimiento

Evaluacion sobre 10.000 resenas no vistas de BanglishRev, medida con banglatok 0.6.0 el 2 de diciembre de 2026 en un hilo de Apple M5. La velocidad se expresa en MB/s para llamadas individuales / lotes de 64, mediana de cinco pasadas. ↓ indica que menor es mejor; ↑ indica que mayor es mejor.

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Round-trip exacto ↑ | Textos con UNK ↓ | MB/s ↑ |
|---|---:|---:|---:|---:|---:|
| banglatok `bn-bpe-58k` | 57.925 | 1,340 | 100,00 % | 0 | 79,6 / 91,8 |
| banglatok `bn-bpe-28k` | 27.760 | 1,499 | 100,00 % | 0 | 82,0 / 91,3 |
| SentencePiece Unigram 58k | 57.925 | 1,410 | 100,00 % | 0 | 44,0 / 41,0 |
| SentencePiece BPE 58k | 57.925 | 1,407 | 100,00 % | 0 | 17,7 / 17,4 |
| SentencePiece Unigram 28k | 27.760 | 1,572 | 100,00 % | 0 | 45,4 / 44,1 |
| SentencePiece BPE 28k | 27.760 | 1,578 | 100,00 % | 0 | 16,6 / 16,3 |
| BNLP `bn_spm` | 50.000 | 1,825 | 80,14 % | 1.932 | 40,4 / 39,3 |
| tiktoken `o200k_base` (GPT-4o) | 200.019 | 1,780 | 100,00 % | 0 | 37,1 / 12,6 |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10 % | 1.110 | 9,1 / 9,1 |
| MuRIL (Google) | 197.258 | 1,498 | 47,94 % | 1.617 | 8,8 / 8,8 |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16 % | 109 | 6,5 / 6,4 |
| mBERT cased | 119.547 | 2,122 | 47,9 % (truncado en la fuente) | no disponible | no disponible |

Cambio en el numero de tokens frente al `bn-bpe-28k` anterior (version 0.5.0), donde ↓ es mejor:

| Evaluacion | Cambio vs 0.5.0 ↓ |
|---|---:|
| Validacion congelada, 14.779 textos | -3,10 % |
| Resenas de producto BanglishRev no vistas, 10.000 | -4,28 % |
| Validacion extra (Wikipedia EN/BN + Pralekha, 50.253 textos) | -5,56 % |
| Habla dialectal Ben-10 reservada, 259 registros | -1,35 % |
| Global Voices Bengali reservado, 1.403 registros | -5,64 % |
| Habla privada reservada, 47 registros | -10,19 % |

## Requisitos de hardware

- VRAM para inferencia: no aplica al tokenizador por si mismo; el consumo depende del modelo downstream que lo utilice. Como referencia, el modelo de embedding asociado `iamaber/banglatok-embed-base` ocupa 427 MB en precision nativa (107 M de parametros).
- GPU recomendadas: innecesarias para tokenizar; el preprocesado se ejecuta en CPU. Para el modelo downstream de embedding, cualquier GPU consumer con al menos 2 GB de VRAM es suficiente.
- GPU consumer: el tokenizador cabe en cualquier equipo, incluidos portatiles sin GPU dedicada.
- Opciones de despliegue: `transformers` (`AutoTokenizer.from_pretrained`) y la libreria `banglatok` (`Tokenizer.from_pretrained("bn-bpe-28k")`). No se publican ficheros GGUF, vLLM ni TGI porque no es un modelo generativo.
- Latencia y throughput: 82,0 MB/s en llamadas individuales y 91,3 MB/s en lotes de 64 sobre un hilo de Apple M5, medidos con banglatok 0.6.0. No se han publicado mediciones en otras plataformas.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Round-trip exacto ↑ | MB/s ↑ | Licencia |
|---|---:|---:|---:|---:|---|
| banglatok `bn-bpe-28k` | 27.760 | 1,499 | 100,00 % | 82,0 / 91,3 | CC BY-SA 4.0 |
| banglatok `bn-bpe-58k` | 57.925 | 1,340 | 100,00 % | 79,6 / 91,8 | CC BY-SA 4.0 (no confirmado en la informacion disponible) |
| SentencePiece BPE 28k | 27.760 | 1,578 | 100,00 % | 16,6 / 16,3 | no disponible |
| BNLP `bn_spm` | 50.000 | 1,825 | 80,14 % | 40,4 / 39,3 | no disponible |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16 % | 6,5 / 6,4 | no disponible |
| tiktoken `o200k_base` | 200.019 | 1,780 | 100,00 % | 37,1 / 12,6 | no disponible |

Frente a las alternativas de vocabulario comparable (SentencePiece 28k), `bn-bpe-28k` reduce el numero de tokens por palabra de 1,578 a 1,499 y multiplica por casi cinco la velocidad en llamadas individuales. Frente a los tokenizadores multilingues de gran vocabulario (XLM-R, 250.002 piezas), obtiene un ratio de tokens por palabra ligeramente mejor con una decima parte del vocabulario, lo que se traduce en matrices de embedding mucho mas pequenas. Frente a BNLP `bn_spm`, la diferencia es mayor en round-trip exacto (100 % frente a 80,14 %) y en ausencia de UNK (0 frente a 1.932 textos afectados).

## Limitaciones y advertencias

- Es un tokenizador, no un modelo de lenguaje: no genera texto, no razona y no responde preguntas por si mismo.
- La licencia CC BY-SA 4.0 es copyleft: obliga a atribucion y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de modelos o productos que lo incorporen.
- El fichero combinado de entrenamiento no se publica por contener un conjunto privado no redistribuible, lo que limita la reproducibilidad exacta del entrenamiento (solo se publica el SHA-256).
- Los filtros de calidad y privacidad aplicados durante la preparacion son heuristicos y no constituyen una eliminacion completa de PII.
- Los identificadores de token cambiaron entre banglatok 0.5.0 y 0.6.0: mezclar versiones del tokenizador con checkpoints entrenados con otra version produce resultados incorrectos.
- El tokenizador de Transformers anade `<s>` y `</s>` por defecto mientras que `banglatok.encode()` no lo hace; esta diferencia debe gestionarse explicitamente en produccion.
- La cobertura dialectal se apoya en conjuntos pequenos (497 registros de FeniVerse, 560 de BD-Dialect v2, 47 de habla privada reservada), por lo que el rendimiento en dialectos poco representados puede degradarse.
- El banglish sintetico se genero con gpt-6-luna, lo que introduce un sesgo de estilo en esa porcion del corpus.
- No se han publicado mediciones de rendimiento en GPU ni en plataformas distintas de Apple M5.
- El modelo tiene un uso muy limitado en la comunidad (21 descargas, 0 likes), por lo que la validacion externa es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Repositorio GitHub del proyecto: https://github.com/iamaber/banglatok
- Modelo de embedding asociado: https://huggingface.co/iamaber/banglatok-embed-base
- Repositorio GitHub del modelo de embedding: https://github.com/iamaber/banglatok-embed
- Playground del tokenizador en el navegador: https://huggingface.co/spaces/iamaber/banglatok-playground
- Documentacion del proyecto: https://iamaber.github.io/banglatok/
- Articulo sobre el diseno del tokenizador: https://iamaber.github.io/banglatok/articles/fast-lossless-bangla-tokenizer/
- Corpus de entrenamiento original: https://huggingface.co/datasets/iamaber/banglatok-training-corpus
- Conjunto Ben-10 (Bengali.AI): https://huggingface.co/datasets/bengaliAI/Ben-10
- Conjunto de evaluacion BanglishRev: https://huggingface.co/datasets/BanglishRev/bangla-english-and-code-mixed-ecommerce-review-dataset
- FeniVerse v1 (DOI): doi:10.17632/25r923frfj.1
- BD-Dialect v2 (DOI): doi:10.17632/k769s4vk5z.2
