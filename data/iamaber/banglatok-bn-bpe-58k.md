# iamaber/banglatok-bn-bpe-58k

## Resumen

`banglatok bn-bpe-58k` es un tokenizador BPE (Byte Pair Encoding) de la versión 3 del proyecto banglatok, desarrollado por el autor independiente iamaber. No es un modelo de lenguaje: es un componente de tokenización diseñado específicamente para bengalí (bn), inglés (en) y banglish (bengalí romanizado), incluyendo texto code-mixed y transcripciones de dialectos regionales. Cuenta con 57.925 identificadores de token y se distribuye bajo licencia CC BY-SA 4.0.

El problema que aborda es la ineficiencia de los tokenizadores multilingües genéricos sobre texto bengalí y code-mixed: los vocabularios de modelos como Qwen3, mBERT o XLM-R fragmentan el bengalí en muchas más piezas de las necesarias, lo que encarece la inferencia y reduce la ventana efectiva. Según los datos publicados por el autor, `bn-bpe-58k` produce un 25% menos de tokens que `o200k_base` de GPT-4o, un 24% menos que BanglaBERT y un 23% menos que XLM-R sobre un corpus de reseñas de comercio electrónico banglish.

Es relevante ahora porque incorpora dialectos regionales (Chittagong, Noakhali, Sylhet, Rajshahi, Mymensingh y Feni) y texto romanizado, dos áreas habitualmente desatendidas por los tokenizadores multilingües. Los ficheros de este repositorio son compatibles con banglatok 0.6.0 y posteriores; las versiones 0.5.0 y anteriores incluían un `bn-bpe-58k` con identificadores de token distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (byte-level, pre-tokenizador `unicode-v1`, merges SuperBPE en dos etapas solo de palabra) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | bn (bengalí), en (inglés), banglish (bengalí romanizado) y dialectos regionales |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | tokenizer de Transformers (vocab, merges y configuración); no hay safetensors ni GGUF |
| Tamano de vocabulario | 57.925 identificadores de token |
| Version compatible | banglatok 0.6.0 y posteriores |
| Normalizacion | NFC, colapso y recorte de espacios en blanco |
| Tokens especiales | `<s>` y `</s>` anadidos por defecto en Transformers (no en `banglatok.encode()`) |
| Fallback de caracteres | tokens de byte UTF-8 para caracteres no vistos |

## Arquitectura y entrenamiento

El tokenizador emplea BPE con piezas nativas de espacio inicial, un pre-tokenizador rápido `unicode-v1` que separa por script, dígitos y puntuación, y merges SuperBPE en dos etapas restringidos a palabras completas. La normalización es NFC con colapso y recorte de espacios. Los caracteres no vistos se representan mediante tokens de byte UTF-8, lo que garantiza round trip exacto del 100% sobre los conjuntos evaluados.

El vocabulario se aprendió de 584.009 registros de entrenamiento: el corpus original `iamaber/banglatok-training-corpus` (563.476 registros, con Wikipedia bengalí CC BY-SA 3.0/GFDL, Tatoeba CC BY 2.0 y BanglaTLit MIT), transcripciones de habla dialectal Ben-10 de Bengali.AI (12.171 registros, CC0 1.0), FeniVerse v1 del dialecto Feni (497 registros, CC BY 4.0), BD-Dialect v2 con los dialectos Chittagong, Noakhali, Sylhet, Rajshahi y Mymensingh (560 registros, CC BY 4.0), un dataset interno privado de transcripciones de habla bengalí (2.649 registros) y 4.656 frases banglish sintéticas generadas con OpenAI gpt-6-luna. El fichero de entrenamiento combinado no se publica por restricciones del dataset privado; su SHA-256 es `294c2c2688e844c79ba021244c9511bccd63fd3320f73649cde29912605c2604`. El preprocesado aplicó normalización NFC, filtros de calidad y privacidad, y deduplicación consciente de fugas contra todos los conjuntos de evaluación; el autor advierte que estos filtros son heurísticos y no eliminan PII por completo.

## Capacidades

- Tokenización sin pérdida de bengalí, inglés, banglish y texto code-mixed, con round trip exacto del 100% en los conjuntos evaluados.
- Manejo de dialectos regionales bengalíes: Chittagong, Noakhali, Sylhet, Rajshahi, Mymensingh y Feni.
- Fallback mediante tokens de byte UTF-8 para cualquier carácter fuera del vocabulario, sin tokens UNK.
- Pre-tokenizador sensible a script, dígitos y puntuación, adecuado para texto con emojis y signos mezclados.
- Compatibilidad de identificadores entre la implementación de Transformers y la librería nativa `banglatok` 0.6.0 o posterior.
- Soporte de `return_tensors="pt"` a partir de banglatok 0.6.1.
- No incluye capacidades de generación, razonamiento, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de corpus bengalíes para entrenamiento de LLM: el tokenizador reduce el número de tokens por palabra a 1,340 frente a 3,588 de Qwen3 o 1,740 de XLM-R, lo que disminuye el coste computacional y aumenta la cantidad de texto que cabe en una ventana de contexto fija.
- Sistemas de atención al cliente sobre reseñas de comercio electrónico banglish: el corpus de evaluación son reseñas code-mixed de BanglishRev, donde el tokenizador rinde mejor que alternativas multilingües, por lo que es adecuado para pipelines de análisis de opiniones y clasificación.
- Procesamiento de habla dialectal transcrita: al haberse entrenado con Ben-10, FeniVerse y BD-Dialect, es apropiado para pipelines de ASR seguidos de NLP sobre dialectos del bengalí que los tokenizadores genéricos fragmentan en exceso.
- Tokenización en producción de bajo coste: la implementación nativa alcanza 115,8 MB/s en un solo hilo de Apple M5 (10 núcleos) sobre 10.000 reseñas, lo que permite procesar grandes volúmenes en CPU sin GPU.
- Integración en pipelines de Hugging Face Transformers: se carga con `AutoTokenizer.from_pretrained("iamaber/banglatok-bn-bpe-58k")` y encaja en flujos existentes de `datasets` y `tokenizers` sin cambios de infraestructura.
- Normalización y deduplicación de corpus bengalíes: el round trip exacto y la ausencia de tokens UNK facilitan tareas de limpieza, comparación y filtrado de datasets.
- Sustitución de tokenizadores multilingües en modelos bengalíes existentes: requiere reentrenar los embeddings del modelo, pero reduce la longitud de secuencia y puede ampliar la ventana efectiva.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 10.000 reseñas BanglishRev no vistas, medidos con banglatok 0.6.0 el 2 de diciembre de 2026 en un hilo de Apple M5. La flecha ↓ indica que menor es mejor y ↑ que mayor es mejor.

| Tokenizador | Vocab | Tokens/palabra ↓ | Round trip exacto ↑ | Textos con UNK ↓ | MB/s (llamada / lote 64) ↑ |
|---|---:|---:|---:|---:|---:|
| **banglatok bn-bpe-58k** | 57.925 | **1,340** | **100,00%** | **0** | 79,6 / **91,8** |
| banglatok bn-bpe-28k | 27.760 | 1,499 | 100,00% | 0 | **82,0** / 91,3 |
| SentencePiece Unigram 58k | 57.925 | 1,410 | 100,00% | 0 | 44,0 / 41,0 |
| SentencePiece BPE 58k | 57.925 | 1,407 | 100,00% | 0 | 17,7 / 17,4 |
| SentencePiece Unigram 28k | 27.760 | 1,572 | 100,00% | 0 | 45,4 / 44,1 |
| SentencePiece BPE 28k | 27.760 | 1,578 | 100,00% | 0 | 16,6 / 16,3 |
| BNLP bn_spm | 50.000 | 1,825 | 80,14% | 1.932 | 40,4 / 39,3 |
| tiktoken o200k_base (GPT-4o) | 200.019 | 1,780 | 100,00% | 0 | 37,1 / 12,6 |
| BanglaBERT | 32.000 | 1,771 | 51,10% | 1.110 | 9,1 / 9,1 |
| MuRIL (Google) | 197.258 | 1,498 | 47,94% | 1.617 | 8,8 / 8,8 |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | 109 | 6,5 / 6,4 |
| mBERT cased | 119.547 | 2,122 | 47,97% | 1.706 | 8,0 / 8,1 |
| Qwen3 | 151.669 | 3,588 | 100,00% | 0 | 6,0 / 5,9 |

Cambio en el recuento de tokens frente al `bn-bpe-58k` de la versión 0.5.0 (↓ mejor):

| Evaluación | Cambio vs 0.5.0 ↓ |
|---|---:|
| Validación congelada, 14.779 textos | -2,80% |
| Reseñas BanglishRev no vistas, 10.000 | -2,23% |
| Validación extra (Wikipedia EN/BN + Pralekha, 50.253 textos) | -5,84% |
| Habla dialectal Ben-10 retenida, 259 registros | -0,59% |
| Global Voices bengalí retenido, 1.403 registros | -4,66% |
| Habla privada retenida, 47 registros | -10,97% |

En throughput de runtime con banglatok 0.6.1, que añade un shim C compilado `cp310-abi3` y offsets nativos, `bn-bpe-58k` alcanza 115,8 MB/s en un hilo de Apple M5 sobre las mismas 10.000 reseñas. El autor advierte que un recuento menor de tokens no implica mejor precisión downstream y que otros tokenizadores pueden usar menos tokens en textos concretos.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- VRAM estimada: 0 GB; el vocabulario y los merges ocupan unos pocos MB en memoria.
- CPU: cualquier procesador moderno; la implementación nativa `banglatok` con shim C alcanza 115,8 MB/s en un hilo de Apple M5.
- GPU: no aplica; no hay kernels de inferencia neuronal.
- Cabe en cualquier entorno, incluidos dispositivos de bajos recursos y contenedores ligeros.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), librería nativa `banglatok` (con soporte `return_tensors="pt"` desde 0.6.1) y cualquier pipeline que consuma tokenizers de Hugging Face.
- Latencia y throughput: 79,6 MB/s en llamadas individuales y 91,8 MB/s en lotes de 64 con banglatok 0.6.0; 115,8 MB/s con 0.6.1 en un hilo de Apple M5.

## Comparativa con modelos similares

| Tokenizador | Vocab | Tokens/palabra ↓ | Round trip exacto ↑ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| banglatok bn-bpe-58k | 57.925 | 1,340 | 100,00% | CC BY-SA 4.0 | Hugging Face y PyPI (`banglatok`) |
| banglatok bn-bpe-28k | 27.760 | 1,499 | 100,00% | CC BY-SA 4.0 | Hugging Face y PyPI (`banglatok`) |
| SentencePiece Unigram 58k (corpus original) | 57.925 | 1,410 | 100,00% | no disponible | no disponible |
| tiktoken o200k_base (GPT-4o) | 200.019 | 1,780 | 100,00% | no disponible | repositorio de OpenAI |
| XLM-R / multilingual-E5 / BGE-M3 | 250.002 | 1,740 | 98,16% | no disponible | Hugging Face |
| BanglaBERT (csebuetnlp) | 32.000 | 1,771 | 51,10% | no disponible | Hugging Face |

Frente a los tokenizadores multilingües de gran vocabulario, `bn-bpe-58k` consigue menos tokens por palabra con un vocabulario mucho menor, lo que reduce el tamaño de la matriz de embeddings en los modelos que lo adopten. Frente a los tokenizadores bengalíes específicos, la diferencia principal es el round trip exacto y la cobertura de dialectos y texto romanizado.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones; solo tokeniza.
- Los identificadores de token no son compatibles con las versiones 0.5.0 y anteriores de banglatok; mezclar versiones produce secuencias incorrectas.
- El fichero de entrenamiento combinado no se publica por incluir un dataset privado, lo que limita la reproducibilidad exacta del vocabulario.
- Los filtros de calidad y privacidad son heurísticos y no eliminan PII por completo.
- La licencia CC BY-SA 4.0 impone atribución y compartir-al-igual: los derivados del tokenizador deben distribuirse bajo la misma licencia, lo que puede condicionar su uso comercial en productos propietarios.
- El rendimiento se midió principalmente sobre reseñas banglish y corpus bengalíes; no hay datos de benchmarks downstream que demuestren mejor precisión en tareas finales.
- El autor advierte que un menor recuento de tokens no garantiza mejor precisión y que otros tokenizadores pueden usar menos tokens en textos concretos.
- La cobertura de dialectos se limita a los incluidos en el entrenamiento (Chittagong, Noakhali, Sylhet, Rajshahi, Mymensingh y Feni); otros dialectos pueden tokenizarse de forma menos eficiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/iamaber/banglatok-bn-bpe-58k
- Documentación del proyecto: https://iamaber.github.io/banglatok/
- Artículo de lanzamiento: https://iamaber.github.io/banglatok/articles/fast-lossless-bangla-tokenizer/
- Dataset de entrenamiento original: https://huggingface.co/datasets/iamaber/banglatok-training-corpus
- Ben-10 (Bengali.AI): https://huggingface.co/datasets/bengaliAI/Ben-10
- BanglishRev (evaluación): https://huggingface.co/datasets/BanglishRev/bangla-english-and-code-mixed-ecommerce-review-dataset
- FeniVerse v1: doi:10.17632/25r923frfj.1
- BD-Dialect v2: doi:10.17632/k769s4vk5z.2
