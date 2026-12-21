# akulasairohit/mahesvara7-bpe-16k

## Resumen

Māheśvara-7 BPE (16K) es un tokenizador BPE de vocabulario compacto (16.384 tokens) diseñado específicamente para lenguas índicas y sánscrito, desarrollado por el usuario akulasairohit. No es un modelo de lenguaje generativo, sino un componente de tokenización que combina un codec fonético determinista de 7 bits (0..127) basado en los Śivasūtras de Pāṇini con una capa BPE de 14 bits, con el objetivo de eliminar el coste de cruzar fronteras entre escrituras bráhmicas.

El problema que resuelve es la "tasa de Unicode entre escrituras": un mismo texto en devanagari, telugu o tamil ocupa secuencias de tokens distintas en tokenizadores genéricos, lo que penaliza el entrenamiento multilingüe y el intercambio de representaciones entre lenguas. Al mapear primero a un espacio fonético común y aplicar después BPE, el tokenizador produce identificadores de token idénticos bit a bit para el mismo contenido fonético escrito en escrituras distintas.

Es relevante porque los tokenizadores multilingües de gran vocabulario (GPT-4o, Qwen2.5, Llama 3.1, Sarvam) reservan una parte sustancial del vocabulario a inglés y código, lo que encarece el procesamiento de lenguas índicas. Este tokenizador reporta reducciones de tokens del 17-18 % frente a un BPE UTF-8 de idéntico tamaño y del 30-88 % frente a tokenizadores de modelos abiertos y frontera en FLORES-200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: codec fonético determinista de 7 bits (0..127) + capa BPE de 14 bits |
| Parametros totales | No aplica (tokenizador; tabla de embeddings de 64 MB a d=2048 en BF16) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | 11: hi, mr, sa, te, kn, ml, ta, bn, gu, or, pa |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (formato de la librería tokenizers de Hugging Face) |

## Arquitectura y entrenamiento

El tokenizador tiene dos etapas. La primera es Māheśvara-7, un codec fonético determinista de 7 bits que asigna a cada unidad fonética un código en el rango 0..127. Está fundamentado en los Śivasūtras de Pāṇini y extendido para cubrir fonología drávida y del indoario moderno: vocales e/o, consonantes ḻ/ṟ/ṉ, consonantización con nuqta y los chillu malayalams. Al ser determinista y de caja blanca, la codificación fonética es reproducible y auditable sin dependencia de un modelo entrenado.

La segunda etapa aplica un BPE de vocabulario 16.384 (suelo de 14 bits) sobre la representación fonética intermedia. El vocabulario resultante ocupa 64 MB en una tabla de embeddings con dimensión d=2048 en BF16. La tokenización se realiza mediante la función `to_bpe_string(encode_mahesvara7(texto, script)[0])` y el `tokenizer.json` descargado del repositorio.

Los datos de entrenamiento provienen de una porción de 11 lenguas de `ai4bharat/BPCC`, con 10.450 frases y cero solapamiento exacto de frases con FLORES-200 o DCS (Digital Corpus of Sanskrit). El autor reporta que la evaluación de ablación se hizo con protocolo "boundary-preserving Split + Fuse" frente a un BPE UTF-8 de idéntico tamaño entrenado con los mismos datos.

## Capacidades

- Tokenización BPE con vocabulario de 16.384 tokens y suelo de 14 bits por token.
- Codificación fonética determinista de 7 bits (0..127) basada en los Śivasūtras de Pāṇini, con extensiones para drávida e indoario moderno.
- Paridad entre escrituras: el mismo contenido fonético en devanagari, telugu, tamil, etc. produce identificadores de token idénticos bit a bit (verificado en el ejemplo de la model card con `san_Deva` y `tel_Telu`).
- Cobertura de 11 lenguas índicas: hindi, maratí, sánscrito, telugu, canarés, malayalam, tamil, bengalí, guyaratí, oriya y panyabí.
- Cero tokens `[UNK]` reportados en FLORES-200.
- No es un modelo generativo: no hace tool calling, no razona, no genera texto. Su función es la tokenización y la codificación fonética.

## Casos de uso

- Entrenamiento de modelos de lenguaje índicos: usar este tokenizador como capa de entrada reduce la longitud de secuencia entre un 17 % y un 18 % respecto a un BPE UTF-8 de igual tamaño en FLORES-200 y BPCC, lo que abarata el coste de entrenamiento y amplía el contexto efectivo.
- Sistemas de transliteración y normalización entre escrituras: la paridad de identificadores permite mapear texto entre devanagari, telugu, tamil y otras escrituras sin pasar por una tabla de transliteración, útil en pipelines de normalización de corpus.
- Procesamiento de sánscrito clásico: la evaluación sobre el Digital Corpus of Sanskrit (271 obras, 770.071 frases) reporta 3,128 tokens por unidad frente a 3,468 de un BPE UTF-8, lo que lo hace adecuado para corpus sánscritos de gran escala.
- Búsqueda y recuperación multilingüe entre lenguas índicas: al compartir identificadores entre escrituras, un índice construido con este tokenizador puede recuperar documentos escritos en otra escritura con el mismo contenido fonético, reduciendo la fragmentación de índices por lengua.
- Compresión de corpus para almacenamiento y transmisión: el autor reporta un suelo empaquetado en bits de 781,6 KiB en FLORES-200 y 22,49 MiB en DCS completo, relevante para archivar corpus índicos con menor huella.
- Investigación en fonología computacional: el codec de 7 bits expone de forma explícita las unidades fonéticas, lo que permite analizar alineamientos, fenómenos de sandhi y correspondencias entre lenguas sin depender de representaciones opacas.
- Integración en pipelines de NLP existentes: al distribuirse como `tokenizer.json` de la librería `tokenizers`, se puede cargar con `Tokenizer.from_file` y sustituir tokenizadores genéricos en tareas de clasificación, etiquetado o traducción.

## Benchmarks y rendimiento

Ablación controlada a 16K frente a un BPE UTF-8 de idénticos datos (protocolo boundary-preserving Split + Fuse):

| Benchmark | M7-BPE (16K) | UTF8-BPE (16K) | Reducción de tokens |
|---|---:|---:|---:|
| Meta FLORES-200 (11.132 frases paralelas, 11 lenguas) | 2,154x | 2,603x | -17,24 % (11/11 lenguas) |
| AI4Bharat BPCC (34.867 palabras de test, 11 lenguas) | 1,874x | 2,293x | -18,27 % (11/11 lenguas) |
| DCS sánscrito completo (271 obras, 770.071 frases) | 3,128x | 3,468x | -9,79 % (6/6 géneros) |

Comparación frente a tokenizadores de modelos abiertos y frontera, según la model card:

| Benchmark | Resultado reportado |
|---|---|
| FLORES-200, 12 modelos | #1 en paridad entre escrituras (1,106x), #2 en suelo empaquetado en bits (781,6 KiB, tras IndicBERT 200K con 754,5 KiB), 0,0000 % de `[UNK]` |
| FLORES-200 frente a GPT-4o (200K) | -30,2 % de tokens |
| FLORES-200 frente a Navarasa 2.0 (256K) | -47,7 % de tokens |
| FLORES-200 frente a Qwen2.5-3B (152K) | -76,2 % de tokens |
| FLORES-200 frente a Llama-3.1-8B (128K) | -77,6 % de tokens |
| FLORES-200 frente a ByT5-Sanskrit | -88,5 % de tokens |
| DCS sánscrito, 13 modelos | #1 de 12 modelos multilingües en suelo empaquetado en bits (22,49 MiB) |
| DCS frente a Sarvam-30B | -5,7 % de tokens |
| DCS frente a Sarvam-1 | -11,7 % de tokens |
| DCS frente a GPT-4o | -19,5 % de tokens |
| DCS frente a Navarasa 2.0 | -23,6 % de tokens |
| DCS frente a Llama-3.1-8B | -33,6 % de tokens |
| DCS frente a Qwen2.5-3B | -59,9 % de tokens |
| Solapamiento de IDs entre escrituras (FLORES-200) | 23,4 %–66,1 % con hindi en escrituras no devanagari, frente a 1,5 %–3,1 % de Sarvam-30B |

Nota del autor: las líneas base preentrenadas también reservan vocabulario para inglés y código; el desglose completo por lengua y género está en el leaderboard en vivo.

## Requisitos de hardware

- Al ser un tokenizador, no requiere GPU para inferencia: la codificación fonética y el BPE se ejecutan en CPU.
- Huella en disco: `tokenizer.json` y el módulo `mahesvara_pan_indic`; la tabla de embeddings asociada en un modelo que lo use sería de 64 MB a d=2048 en BF16.
- Memoria en tiempo de ejecución: despreciable frente a un modelo neuronal; el coste dominante es el propio modelo que consuma los tokens.
- Despliegue: se carga con la librería `tokenizers` de Hugging Face (`Tokenizer.from_file`) y `huggingface_hub.snapshot_download`. No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Cobertura índica | Licencia | Notas |
|---|---:|---|---|---|
| Māheśvara-7 BPE (16K) | 16.384 | 11 lenguas índicas + sánscrito | Apache 2.0 | Paridad entre escrituras, 0 % `[UNK]` reportado |
| Sarvam-30B | No disponible | Índico | No disponible | Solapamiento entre escrituras del 1,5 %–3,1 %; M7-BPE reporta -5,7 % de tokens en DCS |
| Sarvam-1 | No disponible | Índico | No disponible | M7-BPE reporta -11,7 % de tokens en DCS |
| Navarasa 2.0 | 256K | Índico | No disponible | M7-BPE reporta -47,7 % en FLORES-200 y -23,6 % en DCS |
| Qwen2.5-3B | 152K | Multilingüe general | No disponible | M7-BPE reporta -76,2 % en FLORES-200 y -59,9 % en DCS |
| Llama-3.1-8B | 128K | Multilingüe general | No disponible | M7-BPE reporta -77,6 % en FLORES-200 y -33,6 % en DCS |
| GPT-4o | 200K | Multilingüe general | Propietaria | M7-BPE reporta -30,2 % en FLORES-200 y -19,5 % en DCS |
| ByT5-Sanskrit | No disponible | Sánscrito | No disponible | M7-BPE reporta -88,5 % en FLORES-200 |

Los datos de comparación proceden de la model card del propio autor; no se han verificado de forma independiente.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación y actualización son posteriores a la fecha actual; conviene tratar los resultados como no replicados por terceros.
- Los benchmarks son autoinformados por el autor y se basan en métricas de longitud de tokenización, no en calidad downstream de modelos entrenados con este tokenizador.
- Al ser un tokenizador y no un modelo de lenguaje, no ofrece generación, razonamiento, tool calling ni capacidades de agente; no debe evaluarse con benchmarks de modelos generativos.
- La cobertura se limita a 11 lenguas índicas; no hay soporte declarado para inglés, código u otras familias lingüísticas, lo que puede penalizar corpus mixtos.
- El codec fonético asume correspondencia fonética entre escrituras; variantes dialectales, préstamos y ortografías irregulares pueden no mapear de forma limpia al espacio de 7 bits.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican términos sobre los datos de entrenamiento (BPCC) más allá de lo indicado en la model card.
- El autor advierte que las líneas base preentrenadas reservan vocabulario para inglés y código, por lo que las comparativas de reducción de tokens no son estrictamente equivalentes en cobertura funcional.
- No hay información sobre sesgos, alucinación ni comportamiento en producción, porque el componente no genera texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/akulasairohit/mahesvara7-bpe-16k
- Leaderboard interactivo y benchmarks completos: https://huggingface.co/spaces/akulasairohit/sanskrit-nlp-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/BPCC
