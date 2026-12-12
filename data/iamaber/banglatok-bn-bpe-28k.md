# iamaber/banglatok-bn-bpe-28k

## Resumen

banglatok `bn-bpe-28k` es un tokenizador BPE (Byte Pair Encoding) especializado en bengalí, inglés y banglish (bengalí romanizado), incluyendo variantes dialectales regionales. No es un modelo de lenguaje, sino la pieza de tokenización que se usaría como componente de un LLM entrenado desde cero para ese dominio lingüístico. Lo desarrolla el autor independiente iamaber y se publica bajo licencia CC BY-SA 4.0.

La versión 3 del tokenizador introduce piezas nativas con espacio inicial, un pre-tokenizador rápido `unicode-v1` que separa script, dígitos y puntuación, y fusiones SuperBPE en dos etapas restringidas a palabras completas. El vocabulario resultante tiene 27.760 identificadores de token, lo que lo sitúa en el rango de vocabularios compactos orientados a lenguas con escritura no latina y a texto code-mixed.

Su relevancia actual radica en que los tokenizadores multilingües generalistas (XLM-R, mBERT, Qwen3) fragmentan el bengalí de forma ineficiente, mientras que los específicos para bengalí (BanglaBERT, BNLP) pierden información en la reconstrucción exacta. Este tokenizador declara reconstrucción exacta del 100% sobre el conjunto de evaluación y una velocidad de procesamiento notablemente superior en un solo hilo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (SuperBPE de dos etapas, solo palabras) con pre-tokenizador `unicode-v1` |
| Parametros totales | No aplica (no es un modelo neuronal); vocabulario de 27.760 tokens |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Bengalí (bn), inglés (en), banglish (bengalí romanizado) y dialectos regionales |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Ficheros de tokenizador compatibles con `transformers` y con la librería `banglatok` (no disponible el detalle exacto de ficheros) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE con piezas nativas que incluyen el espacio inicial, de modo que la segmentación preserva la información de separación de palabras sin prefijos artificiales. El pre-tokenizador `unicode-v1` separa script, dígitos y puntuación antes de aplicar las fusiones, y las fusiones SuperBPE se aplican en dos etapas restringidas a palabras completas, lo que evita cruzar límites de palabra. El texto se normaliza a NFC, se colapsan y recortan espacios, y los caracteres no vistos se codifican con tokens de byte UTF-8.

El entrenamiento se realizó sobre 633.629 registros: el corpus original banglatok (Wikipedia bengalí con CC BY-SA 3.0/GFDL, Tatoeba CC BY 2.0 y BanglaTLit MIT, más Global Voices Bengali con 61.351 registros y Storybooks Bangladesh), transcripciones dialectales de Ben-10 (12.171 registros, CC0 1.0), FeniVerse v1 para el dialecto Feni (497 registros), BD-Dialect v2 para Chittagong, Noakhali, Sylhet, Rajshahi y Mymensingh (560 registros), un conjunto interno privado de transcripciones de habla bengalí (2.649 registros) y 4.656 frases sintéticas en banglish generadas con OpenAI gpt-6-luna. El pipeline aplicó normalización NFC, filtros de calidad y privacidad, y deduplicación consciente de fugas contra todos los conjuntos de evaluación. El fichero combinado de entrenamiento no se publica por contener datos privados; se ofrece su SHA-256. Estos ficheros corresponden a banglatok 0.6.0 y posteriores; la versión 0.5.0 y anteriores distribuyen un `bn-bpe-28k` con identificadores distintos.

## Capacidades

- Tokenización de texto bengalí nativo con reconstrucción exacta declarada del 100% sobre el conjunto de evaluación.
- Manejo de texto code-mixed bengalí-inglés y banglish (bengalí escrito en caracteres latinos).
- Cobertura de variantes dialectales regionales: Chittagong, Noakhali, Sylhet, Rajshahi, Mymensingh y Feni.
- Normalización NFC, colapso y recorte de espacios, y codificación de caracteres no vistos mediante tokens de byte UTF-8.
- Compatibilidad dual: `AutoTokenizer` de `transformers` y la librería nativa `banglatok` (desde 0.6.0 producen los mismos identificadores).
- Añadido automático de `<s>` y `</s>` en la ruta de `transformers`; `banglatok.encode()` no los añade.
- Soporte de offsets nativos y de un shim C compilado `cp310-abi3` en la versión 0.6.1 del runtime.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de un LLM desde cero para bengalí y banglish: usar `bn-bpe-28k` como vocabulario base reduce la longitud de secuencia frente a tokenizadores multilingües generalistas y, por tanto, el coste de entrenamiento e inferencia en ese dominio.
- Preprocesado de corpus code-mixed para modelos de clasificación: las reseñas de comercio electrónico con mezcla bengalí-inglés se tokenizan con 1,499 tokens por palabra y reconstrucción exacta, lo que evita pérdida de información en la fase de normalización.
- Sistemas de ASR para habla dialectal: al haberse entrenado con transcripciones de Ben-10, BD-Dialect v2 y FeniVerse, es adecuado para tokenizar salidas de reconocimiento de voz en dialectos regionales antes de alimentar un modelo de corrección o resumen.
- Indexación y búsqueda en bengalí: un vocabulario de 27.760 tokens con reconstrucción exacta facilita construir índices invertidos y pipelines de recuperación sin degradación por tokens desconocidos.
- Aplicaciones de traducción bengalí-inglés: la cobertura nativa de ambos idiomas y del banglish permite compartir un único vocabulario entre pares de traducción y texto romanizado.
- Desarrollo de herramientas de NLP ligero en producción: la velocidad declarada de 82,0 MB/s en un solo hilo (Apple M5) y 91,3 MB/s en lotes de 64 lo hace viable en servicios de preprocesado con requisitos de latencia estrictos.
- Investigación sobre tokenización de lenguas de bajos recursos: sirve como referencia reproducible para comparar BPE, SuperBPE y SentencePiece en bengalí, con conjuntos de evaluación públicos y privados documentados.

## Benchmarks y rendimiento

Evaluación sobre 10.000 reseñas no vistas de BanglishRev (productos de comercio electrónico), medida con banglatok 0.6.0 el 2 de diciembre de 2026 en un hilo de Apple M5. ↓ indica que menor es mejor; ↑ indica que mayor es mejor.

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Round trip exacto ↑ | Textos con UNK ↓ | MB/s ↑ |
|---|---:|---:|---:|---:|---:|
| banglatok `bn-bpe-58k` | 57.925 | 1,340 | 100,00% | 0 | 79,6 / 91,8 |
| **banglatok `bn-bpe-28k`** | 27.760 | 1,499 | 100,00% | 0 | 82,0 / 91,3 |
| SentencePiece Unigram 58k (corpus original) | 57.925 | 1,410 | 100,00% | 0 | 44,0 / 41,0 |
| SentencePiece BPE 58k (corpus original) | 57.925 | 1,407 | 100,00% | 0 | 17,7 / 17,4 |
| SentencePiece Unigram 28k (corpus original) | 27.760 | 1,572 | 100,00% | 0 | 45,4 / 44,1 |
| SentencePiece BPE 28k (corpus original) | 27.760 | 1,578 | 100,00% | 0 | 16,6 / 16,3 |
| BNLP `bn_spm` (SentencePiece) | 50.000 | 1,825 | 80,14% | 1.932 | 40,4 / 39,3 |
| tiktoken `o200k_base` (GPT-4o) | 200.019 | 1,780 | 100,00% | 0 | 37,1 / 12,6 |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10% | 1.110 | 9,1 / 9,1 |
| MuRIL (Google) | 197.258 | 1,498 | 47,94% | 1.617 | 8,8 / 8,8 |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | 109 | 6,5 / 6,4 |
| mBERT cased | 119.547 | 2,122 | 47,97% | 1.706 | 8,0 / 8,1 |
| Qwen3 | 151.669 | 3,588 | 100,00% | 0 | 6,0 / 5,9 |

Cambio en número de tokens respecto al `bn-bpe-28k` de la versión 0.5.0 (↓ menor es mejor):

| Evaluación | Cambio vs 0.5.0 ↓ |
|---|---:|
| Validación congelada, 14.779 textos | -3,10% |
| Reseñas de producto BanglishRev no vistas, 10.000 | -4,28% |
| Validación extra (Wikipedia EN/BN + Pralekha, 50.253 textos) | -5,56% |
| Habla dialectal Ben-10 retenida, 259 registros | -1,35% |
| Global Voices Bengali retenido, 1.403 registros | -5,64% |
| Habla privada retenida, 47 registros | -10,19% |

No se han publicado resultados de benchmarks de tareas downstream (por ejemplo, perplejidad de un LLM entrenado con este tokenizador) en la información disponible.

## Requisitos de hardware

- No requiere GPU: es un tokenizador de CPU.
- VRAM estimada: 0 GB; el consumo es de memoria del proceso, no de memoria de vídeo.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Cabe en cualquier consumer GPU y en cualquier equipo de desarrollo convencional.
- Despliegue mediante `transformers` (`AutoTokenizer`) o mediante la librería nativa `banglatok` (0.6.0 o superior para coincidencia de identificadores; 0.6.1 añade shim C compilado, offsets nativos y soporte de retorno de offsets).
- Throughput declarado: 82,0 MB/s en llamadas individuales y 91,3 MB/s en lotes de 64 sobre un hilo de Apple M5, mediana de cinco pasadas. La latencia por llamada no se publica.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Round trip exacto ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| banglatok `bn-bpe-28k` | 27.760 | 1,499 | 100,00% | CC BY-SA 4.0 | Hugging Face y PyPI (`banglatok`) |
| banglatok `bn-bpe-58k` | 57.925 | 1,340 | 100,00% | CC BY-SA 4.0 | Hugging Face y PyPI (`banglatok`) |
| SentencePiece Unigram 28k (corpus original) | 27.760 | 1,572 | 100,00% | No disponible | No disponible |
| MuRIL (Google) | 197.258 | 1,498 | 47,94% | No disponible | Hugging Face (google/muril) |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10% | No disponible | Hugging Face |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | No disponible | Hugging Face |

La comparación se limita a métricas de tokenización; no hay datos de rendimiento downstream que permitan comparar calidad de modelado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones. Solo convierte texto en identificadores y viceversa.
- Los identificadores de token difieren entre banglatok 0.5.0 y 0.6.0; mezclar versiones rompe la compatibilidad y produce secuencias incorrectas.
- La ruta de `transformers` añade `<s>` y `</s>` por defecto, mientras que `banglatok.encode()` no lo hace; hay que homogeneizar este comportamiento en producción.
- Los filtros de calidad y privacidad del corpus son heurísticos y no constituyen una eliminación completa de datos personales (PII).
- El fichero de entrenamiento combinado no se publica por incluir un conjunto interno privado, lo que limita la reproducibilidad exacta del vocabulario.
- El entrenamiento con 4.656 frases sintéticas de banglish generadas por un modelo puede introducir sesgos de estilo o de distribución en ese registro.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar su compatibilidad con el uso comercial previsto.
- Los resultados de velocidad se midieron en un único hilo de Apple M5; el rendimiento en otras arquitecturas puede diferir.
- La cobertura dialectal se basa en conjuntos pequeños (497 a 12.171 registros) y puede no representar toda la variación regional.
- No se han publicado evaluaciones downstream que confirmen mejoras en tareas finales frente a otros tokenizadores.

## Enlaces

- Hugging Face: https://huggingface.co/iamaber/banglatok-bn-bpe-28k
- Documentación del proyecto: https://iamaber.github.io/banglatok/
- Artículo de lanzamiento: https://iamaber.github.io/banglatok/articles/fast-lossless-bangla-tokenizer/
- Corpus de entrenamiento: https://huggingface.co/datasets/iamaber/banglatok-training-corpus
- Dataset Ben-10 (Bengali.AI): https://huggingface.co/datasets/bengaliAI/Ben-10
- Dataset de reseñas BanglishRev: https://huggingface.co/datasets/BanglishRev/bangla-english-and-code-mixed-ecommerce-review-dataset
- FeniVerse v1: doi:10.17632/25r923frfj.1
- BD-Dialect v2: doi:10.17632/k769s4vk5z.2
