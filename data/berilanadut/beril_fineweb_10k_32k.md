# berilanadut/beril_fineweb_10k_32k

## Resumen

`beril_fineweb_10k_32k` es un tokenizer de tipo Byte-Level BPE entrenado específicamente sobre texto en turco (configuración `tur_Latn` del dataset FineWeb-2). Lo publica el usuario `berilanadut` en Hugging Face y forma parte de una serie de experimentos comparativos de tokenización turca (junto a variantes de 64K y 128K de vocabulario). No es un modelo de lenguaje: no contiene pesos ni parámetros de red neuronal, solo los ficheros del tokenizer y metadatos de entrenamiento.

El problema que aborda es la eficiencia de tokenización del turco, una lengua aglutinante y de morfología rica donde los tokenizers genéricos (pensados para inglés) producen secuencias excesivamente fragmentadas. Este tokenizer se entrenó con 10.000 documentos de FineWeb-2 (`tur_Latn`, split `train`, columna `text`) y un tamaño objetivo de vocabulario de 32.000 tokens, con frecuencia mínima de fusión BPE de 2.

Su relevancia es acotada pero útil: sirve como referencia reproducible para comparar eficiencia de tokenización turca (fertility de 1,6729 tokens por palabra, 4,58 caracteres por token sobre un conjunto de prueba de 2.000 documentos) y como componente base para entrenar modelos de lenguaje en turco con un vocabulario más adecuado que los tokenizers multilingües genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Byte-Level BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (vocabulario y merges BPE); no hay safetensors ni GGUF |

Datos adicionales de entrenamiento: tamaño objetivo de vocabulario 32.000 tokens, frecuencia mínima de merge BPE 2, 10.000 documentos de entrenamiento.

## Arquitectura y entrenamiento

El componente es un tokenizer Byte-Level BPE, la familia de tokenizadores usada habitualmente por modelos tipo GPT y por la librería `transformers`. Opera a nivel de bytes, lo que evita tokens fuera de vocabulario (UNK) y permite representar cualquier cadena UTF-8, incluyendo caracteres turcos como `ğ`, `ş`, `ı`, `İ`, `ç` y `ö`.

El entrenamiento se realizó sobre 10.000 documentos del dataset `HuggingFaceFW/fineweb-2`, configuración `tur_Latn`, split `train`, columna `text`. El vocabulario objetivo es de 32.000 tokens y la frecuencia mínima de fusión BPE es 2. Según la model card, el conjunto de prueba compartido proviene del primer experimento de FineWeb; en la versión de 32K se usaron los primeros 10.000 registros de entrenamiento, mientras que en las versiones de 64K y 128K se filtraron coincidencias exactas con el texto de prueba. La evaluación se hizo sobre 2.000 documentos y 770.088 palabras separadas por espacios.

## Capacidades

- Tokenización y detokenización de texto en turco con Byte-Level BPE.
- Cobertura completa de bytes UTF-8, sin tokens desconocidos.
- Segmentación morfológica implícita adaptada al turco (sufijos aglutinantes).
- Integración directa con `transformers` mediante `AutoTokenizer`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente: es exclusivamente un tokenizer.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como base para preentrenar o afinar modelos desde cero, con un vocabulario de 32K más eficiente para turco que los tokenizers multilingües genéricos de 100K+ tokens.
- Evaluación comparativa de tokenizadores: reproducir la métrica de fertility (1,6729 tokens/palabra) frente a otros tokenizers turcos o multilingües para decidir cuál usar en un pipeline concreto.
- Preprocesado de corpus turcos: tokenizar grandes volúmenes de texto de FineWeb-2 u otras fuentes para calcular estadísticas, longitudes de secuencia o construir datasets de entrenamiento.
- Ajuste de longitud de contexto: estimar cuántos tokens consume un documento turco antes de entrenar, usando la ratio de 4,58 caracteres por token como referencia.
- Investigación en morfología computacional: analizar cómo el BPE segmenta sufijos y raíces en turco para estudios lingüísticos o de eficiencia de representación.
- Integración en pipelines de `transformers`: sustituir el tokenizer por defecto de un modelo turco existente por este vocabulario si se reentrena el embedding correspondiente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Fertility (token/kelime) | 1,6729 |
| Tokens por 1.000 palabras | 1.673 |
| Caracteres por token | 4,58 |

Evaluado sobre 2.000 documentos y 770.088 palabras del conjunto de prueba derivado de FineWeb-2. No se han publicado resultados de benchmarks comparativos con otros tokenizers en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; un tokenizer no requiere GPU ni memoria de acelerador.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU y en cualquier dispositivo, incluidos móviles y entornos sin aceleración.
- Despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`); no requiere vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; el coste es el de la tokenización BPE en CPU, habitualmente del orden de microsegundos a milisegundos por frase.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `beril_fineweb_10k_32k` | 32.000 | Turco | No disponible | Hugging Face |
| Variantes `beril` 64K y 128K | 64.000 / 128.000 | Turco | No disponible | Hugging Face (mismo autor) |
| Tokenizers multilingües genéricos (p. ej. los de modelos tipo Llama o Mistral) | 32K–150K+ | Multilingüe | Según el modelo base | Hugging Face |

No se dispone de datos comparativos de fertility frente a esos alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- El vocabulario de 32K puede ser insuficiente para corpus turcos muy especializados (técnico, jurídico, médico) donde se necesiten más tokens dedicados.
- La evaluación se hizo únicamente sobre texto de FineWeb-2; el rendimiento en otros dominios o registros (coloquial, redes sociales, código) no está medido.
- La model card indica que no se midieron copias cercanas en el conjunto de prueba, lo que puede inflar ligeramente las métricas de eficiencia.
- Licencia no disponible: antes de uso comercial o redistribución conviene contactar con el autor o revisar el repositorio de experimentos.
- El entrenamiento usó solo 10.000 documentos, por lo que la cobertura de vocabulario puede ser menor que la de tokenizers entrenados sobre corpus mucho mayores.
- No hay garantía de compatibilidad con modelos preentrenados existentes: usar este tokenizer exige entrenar los embeddings desde cero o reajustarlos.

## Enlaces

- Hugging Face: https://huggingface.co/berilanadut/beril_fineweb_10k_32k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/02_beril_fineweb_10k_32k.ipynb
- Repositorio de experimentos con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de experimento: `metadata.json` (en el repositorio del tokenizer)
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
