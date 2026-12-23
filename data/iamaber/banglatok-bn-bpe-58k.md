# iamaber/banglatok-bn-bpe-58k

## Resumen

`banglatok bn-bpe-58k` es un tokenizador BPE (Byte Pair Encoding) de la versión 3 del proyecto banglatok, desarrollado por el autor iamaber, diseñado específicamente para bengalí (bangla), inglés y banglish (bengalí romanizado), incluyendo habla dialectal regional. No es un modelo de lenguaje, sino el componente de tokenización que se usa junto a modelos de lenguaje o de embeddings para procesar texto bangla y code-mixed. Cuenta con 57.925 identificadores de token y está pensado para reducir el número de tokens necesarios por palabra en comparación con tokenizadores multilingües genéricos, lo que se traduce en menor coste computacional y mejor representación de texto bengalí.

La versión 3 introduce piezas nativas con espacio inicial, un pre-tokenizador rápido `unicode-v1` para script, dígitos y puntuación, y fusiones SuperBPE en dos etapas restringidas a palabras completas. Se entrenó sobre 584.009 registros que combinan Wikipedia en bengalí, Tatoeba, BanglaTLit, transcripciones dialectales de Ben-10 y otros corpus dialectales, además de 4.656 frases sintéticas de banglish. El repositorio incluye únicamente el tokenizador, no un modelo de lenguaje.

Su relevancia actual radica en que los tokenizadores multilingües convencionales (XLM-R, mBERT, MuRIL, Qwen3) fragmentan el texto bengalí de forma ineficiente y con pérdida de información (tasas de ida y vuelta del 47-98%), mientras que este tokenizador logra un 100% de ida y vuelta exacta, cero tokens UNK y una velocidad de procesamiento notablemente superior en un solo hilo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE con pre-tokenizador `unicode-v1` y fusiones SuperBPE en dos etapas (solo palabras) |
| Parámetros totales | No aplica (no es un modelo de lenguaje; 57.925 IDs de token) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Bengalí (bn), inglés (en), banglish (bengalí romanizado) y dialectos regionales |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Archivos de tokenizador para `transformers` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE con piezas nativas de espacio inicial, un pre-tokenizador `unicode-v1` que segmenta por script, dígitos y puntuación, y fusiones SuperBPE en dos etapas aplicadas únicamente a nivel de palabra. El texto se normaliza a NFC, con colapso y recorte de espacios en blanco; los caracteres no vistos se representan mediante tokens de byte UTF-8. La versión 0.6.0 de la librería `banglatok` y posteriores producen los mismos IDs de token que la implementación de `transformers`, con la diferencia de que `transformers` añade `<s>` y `</s>` por defecto y `banglatok.encode()` no.

El entrenamiento se realizó sobre 584.009 registros: 563.476 del corpus original `iamaber/banglatok-training-corpus` (Wikipedia en bengalí con CC BY-SA 3.0 / GFDL, Tatoeba con CC BY 2.0 y BanglaTLit con MIT), 12.171 transcripciones dialectales de Ben-10 (CC0 1.0), 497 del dialecto Feni (FeniVerse v1, CC BY 4.0), 560 de dialectos de Chittagong, Noakhali, Sylhet, Rajshahi y Mymensingh (BD-Dialect v2, CC BY 4.0), 2.649 transcripciones de voz internas privadas y 4.656 frases sintéticas de banglish generadas por OpenAI gpt-6-luna. El archivo combinado de entrenamiento no se publica por contener datos privados; su SHA-256 es `294c2c2688e844c79ba021244c9511bccd63fd3320f73649cde29912605c2604`. Se aplicaron filtros de calidad, privacidad y deduplicación con conciencia de fuga contra todos los conjuntos de evaluación.

## Capacidades

- Tokenización y detokenización de texto en bengalí, inglés y banglish con ida y vuelta exacta del 100%.
- Manejo de texto code-mixed (bengalí con inglés intercalado) y de dígitos y puntuación mediante el pre-tokenizador `unicode-v1`.
- Cobertura de dialectos regionales de Bangladés (Chittagong, Noakhali, Sylhet, Rajshahi, Mymensingh, Feni).
- Representación sin pérdida de caracteres no vistos mediante tokens de byte UTF-8.
- Integración con la librería `transformers` mediante `AutoTokenizer` y con la librería nativa `banglatok` (versión 0.6.0 o posterior).
- No dispone de capacidades de generación, razonamiento, visión, tool calling ni agentes, al no ser un modelo de lenguaje.
- Compatible con endpoints de Hugging Face según las etiquetas del repositorio.

## Casos de uso

- Preprocesado de corpus bengalí para entrenamiento de modelos: el tokenizador reduce el número de tokens por palabra a 1,340 frente a 1,740 de XLM-R o 3,588 de Qwen3, lo que disminuye el coste de entrenamiento y la longitud efectiva de las secuencias en modelos de lenguaje entrenados desde cero.
- Sistemas de recuperación de información y búsqueda semántica en bengalí: el modelo de embeddings asociado `iamaber/banglatok-embed-base` (107M parámetros, 427 MB) se entrenó nativamente sobre `bn-bpe-28k`, reduciendo los parámetros de embedding de 256M (XLM-R con vocabulario de 250k) a 21,3M.
- Análisis de reseñas de comercio electrónico code-mixed: el tokenizador mantiene el 100% de ida y vuelta exacta sobre 10.000 reseñas de BanglishRev, con cero tokens UNK, lo que permite procesar reseñas que mezclan bengalí, inglés y banglish sin pérdida de información.
- Procesamiento de transcripciones de voz dialectal: los datos de Ben-10 y los corpus dialectales permiten tokenizar habla regional con una reducción del 0,59% en tokens frente a la versión 0.5.0 en el conjunto de prueba de Ben-10 y del 10,97% en transcripciones privadas.
- Tokenización de alta velocidad en producción: con 79,6 MB/s en llamadas individuales y 91,8 MB/s en lotes de 64 en un solo hilo de Apple M5, es adecuado para pipelines de ingesta de texto a gran escala donde el cuello de botella es el preprocesado.
- Investigación en lingüística computacional del bengalí: la separación explícita de dialectos y la normalización NFC documentada facilitan estudios comparativos de variación dialectal y romanización.
- Integración en aplicaciones web mediante el playground de navegador y la documentación publicada, útil para depurar segmentaciones antes de desplegar en producción.

## Benchmarks y rendimiento

Los datos publicados corresponden a evaluaciones del tokenizador, no a benchmarks de modelos de lenguaje. La tabla siguiente muestra el cambio en el número de tokens frente a la versión anterior `0.5.0` de `bn-bpe-58k` (↓ menor es mejor):

| Evaluación | Cambio vs `0.5.0` ↓ |
|---|---:|
| Validación congelada, 14.779 textos | -2,80% |
| Reseñas de producto BanglishRev no vistas, 10.000 | -2,23% |
| Validación extra (Wikipedia EN/BN + Pralekha, 50.253 textos) | -5,84% |
| Habla dialectal Ben-10 retenida, 259 registros | -0,59% |
| Global Voices Bengali retenido, 1.403 registros | -4,66% |
| Habla privada retenida, 47 registros | -10,97% |

Medido con `banglatok` 0.6.0 el 2 de diciembre de 2026 en un hilo de Apple M5 sobre 10.000 reseñas BanglishRev de fuentes no vistas. La velocidad se expresa en MB/s para llamadas individuales / lotes de 64, mediana de cinco pasadas:

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Ida y vuelta exacta ↑ | Textos con UNK ↓ | MB/s ↑ |
|---|---:|---:|---:|---:|---:|
| **banglatok `bn-bpe-58k`** | 57.925 | **1,340** | **100,00%** | **0** | 79,6 / **91,8** |
| **banglatok `bn-bpe-28k`** | 27.760 | 1,499 | **100,00%** | **0** | **82,0** / 91,3 |
| SentencePiece Unigram 58k, corpus original | 57.925 | 1,410 | 100,00% | 0 | 44,0 / 41,0 |
| SentencePiece BPE 58k, corpus original | 57.925 | 1,407 | 100,00% | 0 | 17,7 / 17,4 |
| SentencePiece Unigram 28k, corpus original | 27.760 | 1,572 | 100,00% | 0 | 45,4 / 44,1 |
| SentencePiece BPE 28k, corpus original | 27.760 | 1,578 | 100,00% | 0 | 16,6 / 16,3 |
| BNLP `bn_spm` (SentencePiece) | 50.000 | 1,825 | 80,14% | 1.932 | 40,4 / 39,3 |
| tiktoken `o200k_base` (GPT-4o) | 200.019 | 1,780 | 100,00% | 0 | 37,1 / 12,6 |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10% | 1.110 | 9,1 / 9,1 |
| MuRIL (Google) | 197.258 | 1,498 | 47,94% | 1.617 | 8,8 / 8,8 |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | 109 | 6,5 / 6,4 |
| mBERT cased | 119.547 | 2,122 | 47,97% | 1.706 | 8,0 / 8,1 |
| Qwen3 | 151.669 | 3,588 | 100,00% | 0 | 6,0 / 5,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; al ser un tokenizador, no requiere GPU ni memoria de acelerador. El procesamiento es CPU puro.
- GPU recomendadas: no aplica; no hay aceleración por GPU documentada.
- Cabe en cualquier equipo: el rendimiento medido en un solo hilo de Apple M5 (79,6 MB/s en llamadas individuales, 91,8 MB/s en lotes de 64) indica que un portátil convencional es suficiente.
- Opciones de despliegue: `transformers` mediante `AutoTokenizer.from_pretrained`, librería nativa `banglatok` (versión 0.6.0 o posterior), y playground de navegador alojado en Hugging Face Spaces.
- Latencia y throughput estimados: los valores de MB/s de la tabla de benchmarks son la única referencia publicada; no se documentan latencias por token ni métricas en GPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra ↓ | Ida y vuelta exacta ↑ | Textos con UNK ↓ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| banglatok `bn-bpe-58k` | 57.925 | 1,340 | 100,00% | 0 | CC BY-SA 4.0 | Hugging Face y GitHub |
| banglatok `bn-bpe-28k` | 27.760 | 1,499 | 100,00% | 0 | CC BY-SA 4.0 | Hugging Face y GitHub |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | 109 | MIT (XLM-R) | Hugging Face |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10% | 1.110 | No disponible en la información | Hugging Face |
| MuRIL (Google) | 197.258 | 1,498 | 47,94% | 1.617 | Apache 2.0 (según información pública) | Hugging Face |
| tiktoken `o200k_base` | 200.019 | 1,780 | 100,00% | 0 | MIT | Repositorio OpenAI |
| Qwen3 | 151.669 | 3,588 | 100,00% | 0 | Apache 2.0 (según información pública) | Hugging Face |

La comparativa se limita a métricas de tokenización; no se dispone de comparativas de rendimiento en tareas downstream en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de visión, audio ni tool calling. Solo tokeniza.
- Los filtros de calidad y privacidad aplicados al corpus son heurísticos y no constituyen una eliminación completa de datos personales identificables.
- El archivo combinado de entrenamiento no se publica porque contiene un conjunto interno privado; solo se publica su hash SHA-256, lo que limita la reproducibilidad exacta del entrenamiento.
- La licencia CC BY-SA 4.0 impone atribución y compartir-al-igual: los trabajos derivados deben distribuirse bajo la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- Los IDs de token de la versión 0.6.0 y posteriores no son compatibles con los de la versión 0.5.0 y anteriores; mezclar versiones produce tokenizaciones distintas.
- La normalización a NFC con colapso de espacios puede alterar textos donde los espacios múltiples o la forma Unicode sean significativos.
- `transformers` añade `<s>` y `</s>` por defecto mientras que `banglatok.encode()` no lo hace; esta diferencia debe gestionarse explícitamente en pipelines que mezclen ambas librerías.
- El soporte se centra en bengalí, inglés y banglish; el rendimiento en otros idiomas o en variantes no cubiertas por el corpus no está documentado.
- Los resultados de benchmarks se midieron en un único hilo de Apple M5; el rendimiento en otras arquitecturas de CPU no está publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamaber/banglatok-bn-bpe-58k
- Repositorio GitHub del proyecto: https://github.com/iamaber/banglatok
- Modelo de embeddings asociado: https://huggingface.co/iamaber/banglatok-embed-base
- Repositorio GitHub del modelo de embeddings: https://github.com/iamaber/banglatok-embed
- Playground de tokenizador en navegador: https://huggingface.co/spaces/iamaber/banglatok-playground
- Documentación del proyecto: https://iamaber.github.io/banglatok/
- Artículo explicativo: https://iamaber.github.io/banglatok/articles/fast-lossless-bangla-tokenizer/
- Corpus de entrenamiento: https://huggingface.co/datasets/iamaber/banglatok-training-corpus
- Dataset Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- Dataset BanglishRev: https://huggingface.co/datasets/BanglishRev/bangla-english-and-code-mixed-ecommerce-review-dataset
