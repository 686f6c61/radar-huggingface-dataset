# Beyzabaysall/by-tr-tokenizer-128k

## Resumen

BY Türkçe tokenizer · 128k es un tokenizador byte-level BPE entrenado específicamente para turco por Beyza Baysal en el contexto de la comunidad Magibu (tarea 02, diciembre de 2026). No es un modelo de lenguaje, sino el componente de tokenización que se acopla a un LLM para procesar texto en turco con mayor eficiencia de compresión que los tokenizadores multilingües genéricos.

El vocabulario alcanza 128k tokens, con reglas de normalización NFC, una regla de segmentación de apóstrofos (`Türkiye'de` se divide en `Türkiye` + `'de`) y tokens especiales `<pad>`, `<unk>`, `<s>` y `</s>`. Se entrenó sobre 39,8 millones de caracteres procedentes de 7 dominios (web, foro, noticias, jurídico, académico, cuentos y subtítulos), lo que permite cubrir registros formales e informales del turco.

Su relevancia práctica radica en la tasa de compresión: 194,9 tokens por cada 1.000 caracteres en el conjunto de test y 200,1 tokens por 1.000 caracteres en texto no visto (590 documentos publicados tras el entrenamiento). Además, la reconstrucción texto → tokens → texto es sin pérdida y no genera tokens `<unk>`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (librería `tokenizers` de Hugging Face) |
| Parámetros totales | No aplica (tokenizador, vocabulario de 128k tokens no entrenables) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica (la ventana la define el modelo que use el tokenizador) |
| Tipos de cuantización | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizer de Hugging Face (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte (byte-level BPE), lo que garantiza cobertura completa de cualquier secuencia UTF-8 sin necesidad de tokens desconocidos. La cadena de procesamiento incluye normalización NFC, una regla específica de corte en apóstrofo para sufijos turcos (`Türkiye'de` → `Türkiye` + `'de`) y un umbral de frecuencia mínima de 2 (`min_frequency=2`). El vocabulario final contiene 128.000 tokens, con los tokens especiales `<pad>`, `<unk>`, `<s>` y `</s>`.

El corpus de entrenamiento suma 39,8 millones de caracteres repartidos en 7 dominios: web (BellaTurca OzenliDerlem), foro (ForumSohbetleri), noticias (TR-News), jurídico (sentencias del Yargıtay), académico (DergiPark), cuentos populares (masallar) y subtítulos (OpenSubtitles 2024 en turco). Para cada dominio se reservó un 90 % para entrenamiento y un 10 % para test.

## Capacidades

- Tokenización y detokenización sin pérdida de texto turco: los 590 documentos de texto no visto se reconstruyen carácter a carácter.
- Compresión eficiente: 194,9 tokens/1.000 caracteres en el conjunto de test y 200,1 tokens/1.000 caracteres en texto no visto.
- Sin emisión de tokens `<unk>` en texto turco.
- Manejo correcto de sufijos turcos unidos por apóstrofo (genitivo, locativo, etc.) mediante la regla de corte dedicada.
- Cobertura de múltiples registros: prensa, texto jurídico, académico, foros, narrativa y subtítulos.
- Integración directa con `transformers.AutoTokenizer` y, por tanto, con cualquier pipeline que cargue el tokenizador desde Hugging Face.
- No dispone de capacidades de generación, razonamiento, visión, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Preentrenamiento y ajuste fino de LLMs en turco: usar este tokenizador reduce el número de tokens necesarios para representar el mismo corpus turco frente a tokenizadores multilingües de 100k–256k, lo que baja el coste de cómputo y permite ventanas de contexto efectivas mayores con el mismo límite de tokens.
- Reducción de longitud de prompts en producción: en aplicaciones de chat o RAG en turco, 200 tokens por cada 1.000 caracteres implica un menor consumo de cuota de contexto y de coste por llamada que tokenizadores con tasas de 1,8–2,0 tokens por palabra.
- Procesamiento de documentos jurídicos turcos: el entrenamiento incluye sentencias del Yargıtay y el tokenizador comprime texto jurídico con un ratio de 192,2 tokens por 1.000 caracteres en documentos no vistos, lo que facilita indexar y resumir expedientes largos.
- Indexación y búsqueda semántica en prensa turca: los textos periodísticos no vistos se tokenizan a 186,5 tokens por 1.000 caracteres, lo que resulta adecuado para sistemas de embedding y motores de búsqueda sobre hemerotecas.
- Normalización y ampliación de vocabulario de modelos ya existentes: su condición de byte-level BPE permite añadirlo como vocabulario adicional o emplearlo en experimentos de sustitución de tokenizador (tokenizer swapping) en modelos entrenados con vocabularios multilingües.
- Construcción de conjuntos de datos y pipelines de evaluación para turco: la reconstrucción sin pérdida permite validar que el pipeline de tokenización no introduce errores antes de entrenar o evaluar modelos.
- Análisis de corpus académicos turcos (DergiPark): se puede contar y segmentar abstracts con precisión, dado que el dominio académico forma parte del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son las métricas de compresión del propio tokenizador:

| Métrica | Valor |
|---|---:|
| Tokens por 1.000 caracteres (test, 7 dominios) | 194,9 |
| Tokens por 1.000 caracteres (texto no visto) | 200,1 |
| Tokens por palabra (test) | 1,42 |
| Tokens por palabra (texto no visto) | 1,51 |
| Noticias (no visto) | 186,5 tokens / 1.000 caracteres |
| Boletín Oficial turco (no visto) | 192,2 tokens / 1.000 caracteres |
| Nuevos artículos de Wikipedia en turco (no visto) | 227,4 tokens / 1.000 caracteres |
| Documentos no vistos reconstruidos sin pérdida | 590 de 590 |
| Tokens `<unk>` emitidos | 0 |

## Requisitos de hardware

- El tokenizador en sí es ligero: los ficheros de un vocabulario de 128k tokens ocupan típicamente unos pocos MB y pueden cargarse en CPU sin requisitos relevantes de memoria.
- No necesita GPU para funcionar; la tokenización se ejecuta en CPU con muy baja latencia (microsegundos a milisegundos por documento).
- Los requisitos de VRAM dependen exclusivamente del LLM al que se acople, no del tokenizador.
- Despliegue: compatible con `transformers` en Python; puede exportarse a formatos de llama.cpp/Ollama/tiktoken según el motor del modelo que lo use. No hay servidores específicos que soporten un tokenizador aislado salvo su uso dentro de pipelines de inferencia.
- Latencia y throughput estimados: no disponibles de forma explícita, si bien el coste de tokenizar es despreciable frente a la inferencia del modelo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| BY Türkçe tokenizer · 128k | 128k | Turco | Apache 2.0 | Hugging Face (`Beyzabaysall/by-tr-tokenizer-128k`) |
| Tokenizadores multilingües tipo SentencePiece/mBPE de modelos grandes (p. ej. Llama, Mistral) | 32k–256k | 100+ idiomas | Variables (Llama Community, Apache 2.0, etc.) | Hugging Face |
| Tokenizadores dedicados a turco de la turkish-nlp-suite (p. ej. derivados de BERTurk) | 32k–64k | Turco | Apache 2.0 | Hugging Face |

Nota: no se dispone de una comparativa cuantitativa oficial contra estos alternativos en la información proporcionada; el único dato objetivo es la tasa de compresión en texto turco no visto (200,1 tokens / 1.000 caracteres).

## Limitaciones y advertencias

- Es un tokenizador monolingüe: no está diseñado para inglés ni para otros idiomas, aunque es byte-level BPE y por tanto no falla con caracteres fuera de dominio.
- El rendimiento en dominios no representados (por ejemplo, código de programación, turco muy dialectal o conversaciones con mucho código) no está evaluado.
- El corpus de entrenamiento es relativamente pequeño en términos globales (39,8M caracteres) y procede de fuentes públicas; pueden existir sesgos de dominio (prensa estatal, foros, subtítulos) que afecten a la segmentación de registros especializados.
- Aunque no emite `<unk>`, su partición de tokens puede no ser óptima para tokens técnicos, siglas o emojis.
- No incluye ningún mecanismo de normalización de errores tipográficos ni transcripción fonética; la normalización se limita a NFC y la regla de apóstrofo.
- Licencia Apache 2.0: uso comercial permitido bajo los términos de dicha licencia, con la obligación de incluir la atribución y el aviso de licencia.
- Al ser un recurso muy reciente (creado el 27 de diciembre de 2026) con 0 descargas, no existe todavía validación independiente ni casos de producción documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-128k
- Datasets citados en el entrenamiento:
  - BellaTurca OzenliDerlem: https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
  - ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
  - TR-News: https://huggingface.co/datasets/batubayk/TR-News
  - Sentencias del Yargıtay: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
  - DergiPark abstracts: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
  - Masallar: https://huggingface.co/datasets/umutphp/masallar
  - OpenSubtitles v2024: https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
- Paper, blog o repositorio adicionales: no disponibles.
