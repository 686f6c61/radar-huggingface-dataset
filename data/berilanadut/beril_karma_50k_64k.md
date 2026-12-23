# berilanadut/beril_karma_50k_64k

## Resumen

`beril_karma_50k_64k` es un tokenizer de tipo byte-level BPE entrenado especificamente para turco por el usuario `berilanadut`. No es un modelo de lenguaje: el repositorio contiene unicamente los ficheros del tokenizer y metadatos de entrenamiento, sin pesos de red neuronal. Su proposito es ofrecer una tokenizacion mas eficiente para texto en turco que la que ofrecen los tokenizers multilingues genericos, reduciendo el numero de tokens por palabra y, con ello, el coste computacional y de contexto en futuros modelos.

El entrenamiento se realizo sobre 50.000 documentos: 25.000 de `HuggingFaceFW/fineweb-2` (config `tur_Latn`) y 25.000 de `wikimedia/wikipedia` (config `20231101.tr`), con un tamano objetivo de vocabulario de 64.000 entradas y una frecuencia minima de fusion BPE de 2. La evaluacion reportada sobre un conjunto de test de 2.000 documentos arroja una fertility de 1,5462 tokens por palabra y 4,95 caracteres por token.

Es relevante porque los tokenizers especializados por idioma son una pieza clave para mejorar la eficiencia de modelos turcos, un idioma de morfologia aglutinante donde los tokenizers multilingues suelen fragmentar en exceso. El repositorio esta etiquetado como compatible con endpoints, aunque no se especifica licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: no contiene pesos de modelo) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizer) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizer de la libreria `transformers` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente es un tokenizer byte-level BPE, la variante de BPE que opera sobre bytes en lugar de caracteres Unicode, lo que garantiza cobertura de cualquier secuencia de entrada sin tokens desconocidos. El vocabulario objetivo es de 64.000 entradas y la frecuencia minima de fusion se fijo en 2.

Los datos de entrenamiento combinan dos fuentes en partes iguales: 25.000 documentos de FineWeb-2 (subconjunto turco en escritura latina) y 25.000 articulos de Wikipedia en turco (volcado de 2023-11-01). Durante el entrenamiento se descartaron coincidencias exactas con el texto de test tras normalizar espacios, para evitar contaminacion. La evaluacion se realizo sobre 2.000 documentos reservados de FineWeb-2 con 770.088 palabras separadas por espacios.

## Capacidades

- Tokenizacion de texto en turco con codificacion byte-level, sin tokens desconocidos.
- Segmentacion subword mediante BPE con vocabulario de 64.000 entradas.
- Integracion directa con `AutoTokenizer` de la libreria `transformers`.
- Compatibilidad declarada con endpoints de Hugging Face (`endpoints_compatible`).
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es exclusivamente un tokenizer.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizer como base para preentrenar o ajustar modelos turcos, aprovechando su menor fertility (1,5462 tokens por palabra) para reducir la longitud efectiva de las secuencias y el coste de entrenamiento.
- Reduccion de costes de inferencia en produccion: al tokenizar con mayor eficiencia que tokenizers multilingues, se reduce el numero de tokens procesados por peticion, lo que disminuye el coste por token en APIs y el consumo de contexto.
- Procesamiento de corpus turcos a gran escala: indexacion, deduplicacion o analisis de frecuencia de terminos sobre grandes volumenes de texto turco con una segmentacion adaptada a la morfologia aglutinante del idioma.
- Sistemas de busqueda y recuperacion: construir indices invertidos o representaciones dispersas sobre texto turco con una tokenizacion mas compacta, mejorando la relacion senal-ruido en la recuperacion.
- Investigacion en tokenizacion comparada: el repositorio forma parte de un estudio con 18 tokenizers comparados, por lo que sirve como referencia reproducible para experimentos sobre vocabulario, fertility y cobertura en turco.
- Pipelines de preprocesado en NLP turco: normalizacion y segmentacion de textos para tareas posteriores (clasificacion, NER, analisis de sentimiento) donde un tokenizer especifico de idioma mejora la consistencia de las representaciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fertility (token/palabra) | 1,5462 |
| Tokens por 1.000 palabras | 1546 |
| Caracteres por token | 4,95 |

Estos valores se midieron sobre 2.000 documentos de test de FineWeb-2 con 770.088 palabras. El autor advierte que la evaluacion procede de FineWeb-2 y no representa por si sola el rendimiento en otros tipos de texto, y que no se midieron copias cercanas. No se han publicado comparaciones numericas con otros tokenizers en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un tokenizer y se ejecuta en CPU con coste minimo.
- Memoria estimada: del orden de decenas de MB al cargar el vocabulario de 64.000 entradas en memoria.
- Compatible con cualquier maquina, incluidos entornos de desarrollo y contenedores ligeros.
- Despliegue: se usa a traves de `transformers` (`AutoTokenizer.from_pretrained`); no aplica vLLM, llama.cpp ni Ollama porque no hay pesos de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica la tokenizacion BPE en CPU alcanza millones de tokens por segundo en hardware moderno, aunque no se reporta una cifra concreta.

## Comparativa con modelos similares

| Tokenizer | Idioma | Vocabulario | Licencia | Disponibilidad |
|---|---|---|---|---|
| beril_karma_50k_64k | Turco | 64.000 | no disponible | Hugging Face |
| Tokenizers multilingues genericos (p. ej. los de familias LLM) | Multiples | Variable | Variable | Hugging Face |

No se dispone de datos comparativos de fertility frente a tokenizers multilingues en la informacion proporcionada, por lo que no es posible establecer una comparacion numerica rigurosa. El autor referencia un estudio propio con 18 tokenizers comparados que podria contener dicha comparacion, pero sus resultados no estan incluidos en esta ficha.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo tokeniza.
- La evaluacion se limita a FineWeb-2; el rendimiento en otros dominios (redes sociales, textos tecnicos, dialectos) no esta medido.
- No se han medido copias cercanas en el conjunto de evaluacion, lo que podria sobreestimar ligeramente la eficiencia reportada.
- Licencia no especificada: antes de uso comercial es imprescindible contactar con el autor o consultar el repositorio para confirmar los terminos.
- Cobertura limitada al turco: aunque el byte-level BPE puede codificar cualquier texto, la eficiencia en otros idiomas no esta optimizada ni evaluada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.
- El vocabulario de 64.000 entradas puede resultar sobredimensionado para modelos pequenos, incrementando el tamano de la matriz de embeddings.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/beril_karma_50k_64k
- Notebook de entrenamiento: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/08_beril_karma_50k_32k_64k_128k.ipynb
- Estudio comparativo con 18 tokenizers: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
