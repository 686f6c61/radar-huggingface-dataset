# akulasairohit/mahesvara7-bpe-16k

## Resumen

Māheśvara-7 BPE (16K) es un tokenizador BPE de 16.384 entradas desarrollado por el usuario akulasairohit, diseñado para lenguas índicas escritas en alfabetos bráhmicos. No es un modelo de lenguaje, sino un componente de preprocesado: un códec fonético determinista de 7 bits (0-127) basado en los Śivasūtras de Pāṇini y extendido para fonología drávida e indoaria moderna, sobre el que se apila una capa BPE de 14 bits. El objetivo es eliminar la penalización por cambio de escritura (script) entre lenguas bráhmicas, de modo que una misma palabra sánscrita escrita en devanagari, telugu o canarés produzca exactamente los mismos IDs de token.

El componente clave es la invariancia de escritura: el codificador fonético Māheśvara-7 normaliza cada grafema a un código de 7 bits independiente del alfabeto, y el BPE se entrena sobre esa representación, no sobre bytes UTF-8. Según los datos publicados por el autor, esto reduce el número de tokens entre un 10 % y un 20 % frente a un BPE UTF-8 entrenado con los mismos datos, y sitúa al tokenizador en primer lugar de 12 en paridad de escritura y en tercer lugar en tokens brutos en FLORES-200, por detrás de AI4Bharat IndicBERT (200K) y BharatGen Param-1-7B (128K).

Es relevante ahora porque la mayoría de los tokenizadores multilingües de código abierto reservan gran parte del vocabulario a inglés y código, y fragmentan de forma muy desigual las escrituras bráhmicas minoritarias. Un tokenizador paníndico con vocabulario compacto (16K, 14 bits por token) reduce el coste de embeddings y mejora la eficiencia en lenguas de bajos recursos como oriya, panyabí o malabar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE sobre códec fonético determinista de 7 bits (Māheśvara-7); no es un modelo neuronal |
| Parametros totales | No aplica (tokenizador); no disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Hindi (hi), maratí (mr), sánscrito (sa), telugu (te), canarés (kn), malabar (ml), tamil (ta), bengalí (bn), guyaratí (gu), oriya (or), panyabí (pa) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la librería `tokenizers`) más módulo Python `mahesvara_pan_indic` |

## Arquitectura y entrenamiento

El tokenizador consta de dos capas. La primera es Māheśvara-7, un códec fonético de 7 bits que asigna a cada unidad fonética un código en el rango 0-127, partiendo de los Śivasūtras de Pāṇini y ampliado con vocales drávidas (`e/o`), consonantes retroflejas y aproximantes (`ḻ/ṟ/ṉ`), el nuqta y los chillu malabares. La segunda capa es un BPE estándar de 16.384 entradas (suelo de 14 bits por token) entrenado sobre la salida del códec, no sobre texto UTF-8. Al operar sobre códigos fonéticos, la representación resultante es independiente del alfabeto de origen.

Los datos de entrenamiento proceden de una porción de 11 lenguas de `ai4bharat/BPCC`, con 10.450 frases y cero solapamiento exacto de frases con FLORES-200 ni con el Digital Corpus of Sanskrit (DCS). El autor no detalla el número total de tokens de entrenamiento ni si hubo fases adicionales de ajuste. El vocabulario de 16.384 entradas implica una tabla de embeddings de 64 MB con dimensión 2048 en BF16, según la model card.

## Capacidades

- Tokenización BPE determinista con vocabulario de 16.384 entradas (14 bits por token).
- Codificación fonética invariante de escritura: la misma secuencia fonética produce los mismos IDs en devanagari, telugu, canarés, tamil, malabar, bengalí, guyaratí, oriya y panyabí.
- Cobertura de 11 lenguas índicas, incluidas lenguas drávidas y lenguas indoarias modernas con nuqta.
- Soporte de sánscrito con extensión a fonología védica y clásica mediante los Śivasūtras.
- Interoperabilidad con la librería `tokenizers` de Hugging Face y con `huggingface_hub` para descarga.
- No dispone de generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales, al no ser un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus multilingües índicos: el tokenizador normaliza textos en 11 lenguas a una representación fonética común, lo que permite entrenar modelos con embeddings compartidos entre escrituras y reducir el tamaño efectivo del vocabulario.
- Sistemas de traducción entre lenguas índicas: al compartir IDs entre escrituras (20,8 %-61,4 % de solapamiento con hindi en FLORES-200, frente a 1,5 %-3,1 % en Sarvam-30B), se facilita el aprendizaje de correspondencias entre pares como hindi-telugu o sánscrito-tamil.
- Procesamiento de sánscrito clásico: el códec basado en Pāṇini y la evaluación sobre el DCS (271 obras, 770.071 frases) lo hacen adecuado para digitalización y análisis de corpus sánscritos con reducción de tokens del 10,13 % frente a UTF-8 BPE.
- Búsqueda y recuperación multilingüe: la invariancia de escritura permite indexar documentos en distintas escrituras bráhmicas con un único espacio de tokens, útil en buscadores de corpus paníndicos.
- Modelos compactos en dispositivos con recursos limitados: un vocabulario de 16.384 entradas con suelo de 14 bits reduce el coste de la tabla de embeddings (64 MB a d=2048 en BF16) frente a vocabularios de 128K-262K, lo que abarata el despliegue en entornos con poca memoria.
- Evaluación comparativa de tokenizadores: el propio autor publica un leaderboard interactivo (`akulasairohit/sanskrit-nlp-leaderboard`) donde este tokenizador se compara con 12-13 alternativas, útil como referencia metodológica para medir eficiencia de tokenización en lenguas índicas.
- Análisis fonético y lingüístico: el códec Māheśvara-7 expone una representación de 7 bits por unidad fonética que puede reutilizarse en tareas de transcripción, transliteración y estudio de correspondencias entre escrituras bráhmicas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan M7-BPE 16K con un BPE UTF-8 de 16K entrenado con los mismos datos (ablación controlada):

| Benchmark | M7-BPE (16K) | UTF8-BPE (16K) | Reducción de tokens |
|---|---:|---:|---:|
| Meta FLORES-200 (11.132 frases paralelas, 11 lenguas) | 2,009x | 2,441x | -17,72 % (11/11 lenguas) |
| AI4Bharat BPCC (34.867 palabras de test, 11 lenguas) | 1,741x | 2,180x | -20,16 % (11/11 lenguas) |
| DCS sánscrito completo (271 obras, 770.071 frases) | 2,873x | 3,197x | -10,13 % (6/6 géneros) |

Comparación frente a tokenizadores de pesos abiertos y frontera:

| Criterio | Resultado |
|---|---|
| Meta FLORES-200 (12 modelos) | 1.º de 12 en suelo empaquetado en bits (728,9 KB) y en paridad de escritura (1,135x); 3.º en tokens brutos |
| Full DCS sánscrito (13 modelos, 271 obras) | 1.º de los 12 modelos multilingües (2,873x, 20,65 MiB de suelo empaquetado); solo por detrás de ALBERT-Sanskrit (32K), específico de sánscrito |
| Solapamiento de IDs entre escrituras (FLORES-200) | 20,8 %-61,4 % con hindi en escrituras no devanagari, frente a 1,5 %-3,1 % en Sarvam-30B |

En tokens brutos en FLORES-200 queda por detrás de AI4Bharat IndicBERT (200K) y BharatGen Param-1-7B (128K), y por delante de Sarvam-30B (262K), Sarvam-1 (68K), BharatGen Param2-17B (128K), OpenAI GPT-4o (200K), Navarasa 2.0 (256K), Qwen2.5-3B (152K), Meta-Llama-3.1-8B (128K) y ByT5-Sanskrit. El autor advierte de que las líneas base preentrenadas reservan vocabulario para inglés y código, por lo que la comparación debe leerse con esa cautela.

## Requisitos de hardware

- Al ser un tokenizador, no requiere GPU ni VRAM para inferencia; el coste computacional es de CPU y depende del tamaño del texto procesado.
- El único requisito de memoria es el vocabulario: 16.384 entradas, con una tabla de embeddings de 64 MB a dimensión 2048 en BF16 si se usa como capa de un modelo.
- Cabe en cualquier equipo, incluidos portátiles y dispositivos embebidos; no hay GPU recomendada ni mínima.
- Despliegue mediante la librería `tokenizers` (Rust/Python) de Hugging Face; no aplican vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput no publicados; el autor no proporciona mediciones de velocidad de tokenización.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Licencia | Notas |
|---|---|---|---|---|
| Māheśvara-7 BPE (16K) | 16.384 | BPE sobre códec fonético de 7 bits | Apache-2.0 | Invariancia de escritura; 11 lenguas índicas; 1.º en paridad de escritura en FLORES-200 |
| AI4Bharat IndicBERT | 200.000 | Tokenizador multilingüe índico | No disponible en la información | Mejor en tokens brutos en FLORES-200 según el autor; vocabulario 12 veces mayor |
| BharatGen Param-1-7B | 128.000 | Tokenizador de modelo de lenguaje | No disponible en la información | Por delante de M7-BPE en tokens brutos en FLORES-200 |
| Sarvam-30B | 262.000 | Tokenizador de modelo de lenguaje | No disponible en la información | Solapamiento entre escrituras del 1,5 %-3,1 % frente al 20,8 %-61,4 % de M7-BPE |
| ALBERT-Sanskrit | 32.000 | Tokenizador específico de sánscrito | No disponible en la información | Único modelo por delante de M7-BPE en el DCS sánscrito completo |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni agentes. Solo tokeniza.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye revisión por pares ni validación independiente de los resultados; los benchmarks son autoinformados por el autor.
- Los datos de entrenamiento son una porción de 10.450 frases de BPCC; el autor no detalla el número de tokens ni la composición por lengua, lo que limita la reproducibilidad.
- La cobertura se restringe a 11 lenguas índicas; no se documenta soporte para inglés, código, números, puntuación ni otras escrituras, y la model card advierte de que las líneas base comparadas sí reservan vocabulario para inglés y código.
- La invariancia de escritura depende de que el texto de entrada esté correctamente codificado en Unicode y en la escritura declarada (`san_Deva`, `tel_Telu`, etc.); errores de normalización o de detección de escritura pueden romper la equivalencia de IDs.
- La licencia Apache-2.0 permite uso comercial, pero el módulo Python `mahesvara_pan_indic` y el `tokenizer.json` deben verificarse individualmente; no se indica si el códec fonético tiene restricciones adicionales.
- No se publican mediciones de latencia, throughput ni comportamiento con texto ruidoso, transliteraciones informales o mezcla de escrituras en una misma frase.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akulasairohit/mahesvara7-bpe-16k
- Leaderboard interactivo y benchmarks completos: https://huggingface.co/spaces/akulasairohit/sanskrit-nlp-leaderboard
- Dataset de entrenamiento citado: `ai4bharat/BPCC` (no se proporciona URL en la información disponible)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
