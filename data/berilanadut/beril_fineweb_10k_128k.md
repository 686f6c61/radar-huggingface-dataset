# berilanadut/beril_fineweb_10k_128k

## Resumen

`beril_fineweb_10k_128k` es un tokenizer Byte-Level BPE entrenado específicamente para turco por el usuario berilanadut. No es un modelo de lenguaje: el repositorio contiene únicamente los ficheros del tokenizer y los metadatos de entrenamiento, sin pesos de red neuronal. Se entrenó sobre 10.000 documentos del config `tur_Latn` del dataset HuggingFaceFW/fineweb-2, con un vocabulario objetivo de 128.000 tokens y una frecuencia mínima de merge BPE de 2.

El interés de esta pieza es su eficiencia de tokenización sobre texto turco: en un conjunto de evaluación reservado de 2.000 documentos (770.088 palabras separadas por espacios), alcanza una fertilidad de 1,4476 tokens por palabra (1.448 tokens por cada 1.000 palabras) y 5,29 caracteres por token. Estos valores permiten comparar directamente el tokenizer con otras 17 variantes evaluadas por el mismo autor en su serie de experimentos.

El repositorio se publicó el 23 de diciembre de 2026, tiene 0 descargas y 0 likes, y no declara licencia. Está pensado para quien entrene modelos turcos desde cero o quiera sustituir el tokenizer por defecto de un modelo multilingüe por uno más eficiente en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo de lenguaje; no hay pesos) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tokenizer no define ventana de contexto) |
| Tipos de cuantizacion | no disponible (no hay pesos que cuantizar) |
| Idiomas soportados | turco (tr) |
| Licencia | no disponible |
| Formato de pesos | no disponible; ficheros de tokenizer para `transformers` (`AutoTokenizer`) |

## Arquitectura y entrenamiento

El componente es un tokenizer Byte-Level BPE, es decir, un algoritmo de segmentación entrenado sobre bytes que fusiona iterativamente los pares más frecuentes hasta llegar al tamaño de vocabulario objetivo. El vocabulario objetivo configurado es de 128.000 tokens y la frecuencia mínima de merge se fijó en 2.

Los datos de entrenamiento proceden del dataset HuggingFaceFW/fineweb-2, config `tur_Latn`, split `train`, columna `text`, con 10.000 documentos. Según la model card, en la versión de 32K se usaron los primeros 10.000 registros de entrenamiento, mientras que en las versiones de 64K y 128K se filtraron las coincidencias exactas con el texto de test completo para evitar contaminación. El conjunto de evaluación común proviene del primer experimento FineWeb: 2.000 documentos reservados y 770.088 palabras separadas por espacios.

## Capacidades

- Segmentación de texto turco en tokens mediante Byte-Level BPE, con vocabulario de 128.000 entradas.
- Tokenización character-aware: al operar sobre bytes, no produce tokens fuera de vocabulario (OOV) para ningún texto.
- Uso directo con `transformers` mediante `AutoTokenizer.from_pretrained("berilanadut/beril_fineweb_10k_128k")`.
- Método `tokenize()` y `encode(..., add_special_tokens=False)` documentados en el ejemplo de uso de la model card.
- No incorpora generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es un componente de preprocesado.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: el tokenizer fija la segmentación de entrada y reduce el coste computacional por palabra (1,4476 tokens/word) frente a tokenizers más fragmentados.
- Ajuste fino de un modelo multilingüe al turco: sustituir un tokenizer genérico por uno con mayor densidad de tokens turcos para mejorar la longitud efectiva de contexto procesada.
- Medición comparativa de tokenizers: la ficha proporciona métricas reproducibles (fertilidad, tokens por 1.000 palabras, caracteres por token) para comparar variantes de vocabulario 32K, 64K y 128K en el mismo test.
- Preprocesado de corpus para minería de datos: calcular longitudes en tokens de documentos turcos antes de empaquetar secuencias para entrenamiento.
- Análisis de costes de API: estimar cuántos tokens consumirá un texto turco con este vocabulario antes de enviarlo a un servicio de inferencia.
- Investigación en compresión y representación de texto: usar la fertilidad como métrica cuantitativa de la eficiencia del vocabulario en turco.

## Benchmarks y rendimiento

No hay benchmarks de modelos (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje. La única evaluación disponible es la del propio tokenizer sobre el conjunto reservado de 2.000 documentos y 770.088 palabras:

| Metrica | Valor |
|---|---:|
| Fertilidad (token/kelime) | 1,4476 |
| Tokens por 1.000 palabras | 1.448 |
| Caracteres por token | 5,29 |

Comparativa frente a otros tokenizers: el autor publica los resultados comparativos de 18 tokenizers en el repositorio `berilanadut/turkce-bpe-tokenizer-deneyleri`, pero los valores concretos de esas alternativas no están en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; un tokenizer de 128.000 entradas ocupa del orden de decenas de MB en disco y en memoria, sin necesidad de GPU.
- GPU recomendadas: ninguna específica; funciona en CPU.
- Cabe en cualquier equipo, incluidos consumer GPU y entornos sin GPU.
- Despliegue: integración directa con `transformers`; compatible con endpoints y cualquier pipeline de preprocesado (bibliotecas de entrenamiento que acepten tokenizers de Hugging Face).
- Latencia y throughput: no disponible; no se han publicado medidas.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Datos de entrenamiento | Fertilidad en el test | Licencia |
|---|---|---|---|---|
| beril_fineweb_10k_128k | 128.000 | 10.000 documentos, fineweb-2 `tur_Latn` | 1,4476 | no disponible |
| beril_fineweb_10k_64k (misma serie) | 64.000 | 10.000 documentos, fineweb-2 `tur_Latn` | no disponible en la informacion | no disponible |
| beril_fineweb_10k_32k (misma serie) | 32.000 | primeros 10.000 registros, fineweb-2 `tur_Latn` | no disponible en la informacion | no disponible |
| Karma 200K (misma serie) | 200.000 | corpus combinado | no disponible en la informacion | no disponible |

Los valores de fertilidad de las alternativas se recogen en el repositorio de experimentos del autor, pero no aparecen en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo tokeniza.
- La evaluación se realizó sobre FineWeb-2, de modo que puede no representar el rendimiento en otros tipos de texto (lenguaje técnico, informal, código, etc.).
- No se midió la proximidad de duplicados en el conjunto de evaluación ("yakın kopyalar ayrıca ölçülmemiştir"), por lo que las métricas podrían estar sesgadas por solapamiento con los datos de entrenamiento.
- La licencia no está declarada, lo que bloquea cualquier uso comercial con garantías legales hasta que el autor la especifique.
- Solo cubre turco; el comportamiento sobre otros idiomas no está documentado.
- El repositorio tiene 0 descargas y 0 likes: no hay validación externa ni uso en producción documentado.
- Una fertilidad baja en el conjunto de evaluación no garantiza mejor rendimiento del modelo que lo use; depende también de los embeddings y del resto del entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_128k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Experimentos comparativos de tokenizers en turco (18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final (karma 200K y comparación de 18 tokenizers): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Metadatos de entrenamiento: https://huggingface.co/berilanadut/beril_fineweb_10k_128k/blob/main/metadata.json
