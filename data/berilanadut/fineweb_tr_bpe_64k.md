# berilanadut/fineweb_tr_bpe_64k

## Resumen

`berilanadut/fineweb_tr_bpe_64k` es un tokenizer BPE por niveles de byte entrenado especificamente sobre texto en turco, publicado por el usuario berilanadut. No es un modelo linguistico: el repositorio contiene unicamente los ficheros del tokenizer y metadata de entrenamiento, sin pesos de modelo, por lo que no se puede usar directamente para generar texto.

La relevancia practica es de tipo infraestructural: el tokenizador esta calibrado para turco con un vocabulario objetivo de 64.000 unidades y una fertilidad medida de 1,5174 tokens por palabra sobre un conjunto de evaluacion de 2.000 documentos de FineWeb-2. Ese dato importa a quien vaya a preentrenar un modelo en turco, porque la eficiencia del tokenizador determina directamente el coste de calculo y la longitud efectiva de contexto consumida.

El entrenamiento se hizo con 50.000 documentos del subconjunto `tur_Latn` del split `train` de HuggingFaceFW/fineweb-2, con una frecuencia minima de fusion BPE de 2, y esta pensado para integrarse en pipelines basados en la libreria `transformers` mediante `AutoTokenizer`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: tokenizer Byte-Level BPE (sin pesos de modelo) |
| Parametros totales | No disponible (no es un modelo de lenguage) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`, config `tur_Latn` en el dataset de entrenamiento) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizer de `transformers` (no hay safetensors ni GGUF) |
| Tamano de vocabulario objetivo | 64.000 |
| Algoritmo de tokenizacion | Byte-Level BPE |
| Frecuencia minima de fusion BPE | 2 |
| Documentos de entrenamiento | 50.000 (FineWeb-2, `tur_Latn`, split `train`, columna `text`) |

## Arquitectura y entrenamiento

El tokenizador implementa Byte-Level BPE, un esquema de segmentacion subword que opera sobre bytes en lugar de caracteres Unicode, lo que le permite codificar cualquier secuencia de bytes sin tokens de respaldo desconocidos. Se entreno con `HuggingFaceFW/fineweb-2`, configuracion `tur_Latn`, split `train`, columna `text`, usando los primeros 50.000 registros como corpus de ajuste y reservando los 2.000 siguientes para evaluacion, lo que configura un esquema 50.000 / 2.000 sin solapamiento declarado.

La innovacion tecnica aqui no es arquitectonica sino de diseno de vocabulario: frente a un vocabulario generico de 100.000 o mas unidades, un vocabulario de 64.000 reduce el tamano de la matriz de embeddings y del head de salida del modelo que lo use, a costa de una mayor fragmentacion de palabras turcas. El ajuste esta hecho para compensar esa fragmentacion con un BPE especifico por idioma. El autor indica que el trabajo se limita a la fase de tokenizer training y no incluye pesos de modelo ni datos de RLHF/DPO.

## Capacidades

- Segmentacion de texto en turco en subpalabras mediante Byte-Level BPE, con cobertura completa de bytes (sin tokens fuera de vocabulario).
- Integracion directa con `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatible con el formato esperado por los endpoints de Hugging Face (`endpoints_compatible` en los tags del repositorio).
- Metadata de entrenamiento incluida en el repositorio (`metadata.json`) para reproducir el proceso.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues: es unicamente un componente de preprocesado.

## Casos de uso

- Preprocesado para preentrenamiento de modelos en turco: el tokenizer segmenta texto turco con una fertilidad medida de 1,5174 tokens por palabra, de modo que una secuencia equivalente a 4.096 palabras ocupa del orden de 6.200 tokens; el equipo de entrenamiento puede calcular el presupuesto de contexto y de calculo con esta cifra en lugar de estimarlo.
- Evaluacion comparativa de tokenizadores: el autor publico una comparacion de 18 tokenizadores sobre el mismo conjunto de 2.000 documentos y 770.088 palabras separadas por espacio, lo que permite comparar este `bpe_64k` con alternativas de 128.000 unidades o con tokenizadores mixtos de 200.000.
- Construccion de un corpus tokenizado en disco para entrenamiento: al ser un tokenizer Byte-Level BPE de `transformers`, se puede usar para pre-tokenizar masivamente el texto turco y guardar indices enteros, reduciendo el coste de CPU en cada epoca.
- Medicion de la deriva de dominio: se puede aplicar este tokenizer a corpus turcos de dominio especifico (prensa, legal, tecnica) y comparar la fertilidad resultante con el 1,5174 de FineWeb-2 para detectar si ese corpus queda mal representado en el vocabulario.
- Estimacion de costes de API: al conocer caracteres por token (5,04 medido), un integrador puede traducir volumen de caracteres de texto turco a tokens y presupuestar consumo de una API de inferencia.
- Integracion en demos y notebooks de investigacion: cargando el tokenizer con `AutoTokenizer` y llamando a `tokenize` o `encode` con `add_special_tokens=False` se inspecciona rapidamente como se rompen palabras turcas con sufijos, lo que es util para disenar preprocesados o para depurar problemas de fragmentacion en un modelo entrenado con este vocabulario.

## Benchmarks y rendimiento

No hay benchmarks de modelos de lenguaje, ya que el repositorio no contiene un modelo. Las metricas publicadas son de calidad del tokenizador, evaluadas sobre 2.000 documentos y 770.088 palabras separadas por espacio del FineWeb-2 reservado para evaluacion:

| Metrica | Valor |
|---|---:|
| Fertilidad (tokens/palabra) | 1,5174 |
| Tokens cada 1.000 palabras | 1.517 |
| Caracteres por token | 5,04 |

El autor advierte de que estas cifras provienen de FineWeb-2 y que no representan por si solas el rendimiento en otros tipos de texto, y que no se midio la tasa de casi-duplicados del conjunto de evaluacion.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo generativo. El tokenizer en si es un fichero de vocabulario; para 64.000 unidades BPE ocupa del orden de unos pocos MB en disco y en memoria, aunque el tamano exacto de los ficheros no se especifica en la informacion disponible.
- GPU recomendadas: no requiere GPU; la tokenizacion es una operacion de CPU.
- Uso en GPU de consumo: n/a como modelo; el tokenizer puede cargarse en cualquier maquina, incluido un portatil sin acelerador.
- Opciones de despliegue: carga mediante `transformers` (`AutoTokenizer.from_pretrained`), compatible con `endpoints_compatible` de Hugging Face. No hay pesos para servir con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. A modo de referencia, la tokenizacion de texto turco es coste O(longitud del texto) en CPU, pero no hay medidas publicadas del autor.

## Comparativa con modelos similares

No hay un conjunto de modelos equivalentes documentado en la informacion proporcionada. En el repositorio de experimentos del propio autor se mencionan 18 tokenizadores comparados y un experimento con vocabulario mixto de 200.000 unidades y variantes de 64.000 y 128.000, pero no se detallan los resultados individuales de los competidores, de modo que no se puede construir una tabla comparativa con cifras.

| Tokenizador | Vocabulario | Idioma | Fertilidad | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| berilanadut/fineweb_tr_bpe_64k | 64.000 | Turco | 1,5174 (FineWeb-2) | no disponible | Hugging Face (0 descargas) |
| Alternativas de la comparativa del autor | no disponible | no disponible | no disponible | no disponible | repositorio de experimentos del autor |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no contiene pesos y no puede generar texto, razonar ni hacer tool calling. Su uso es exclusivamente como tokenizer.
- La licencia no esta declarada en el repositorio, por lo que no se puede asumir su uso comercial con seguridad juridica; hay que contactar con el autor antes de integrarlo en produccion.
- El conjunto de entrenamiento es de 50.000 documentos, un tamano reducido frente a corpus de preentrenamiento completo; la cobertura de dominios especializados, dialectos y terminologia tecnica turca puede ser limitada.
- La evaluacion se hizo unicamente sobre FineWeb-2, con 770.088 palabras; el propio autor advierte de que no mide el rendimiento en otros tipos de texto.
- No se midio la tasa de casi-duplicados del conjunto de evaluacion, lo que puede inflar ligeramente las cifras de fertilidad.
- Vocabulario de 64.000 unidades: para turco, con morfologia aglutinante y sufijos largos, puede fragmentar mas que alternativas de 100.000 o 128.000, lo que aumenta la longitud efectiva de las secuencias del modelo que lo use.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, publicado el 23 de diciembre de 2026: no hay evidencia de uso ni de mantenimiento posterior.
- El idioma declarado es solo turco (`tr`); no se garantiza el comportamiento en otros idiomas.
- El README original esta en turco; cualquier integracion deberia revisarse contra los ficheros reales del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_64k
- Repositorio de experimentos (comparativa de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Notebook final de los experimentos (karma 200K y comparativa de 18 tokenizadores): https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/11_beril_karma_200k_64k_128k_final.ipynb
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Metadata de entrenamiento: https://huggingface.co/berilanadut/fineweb_tr_bpe_64k/blob/main/metadata.json
