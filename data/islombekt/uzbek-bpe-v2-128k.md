# IslombekT/uzbek-bpe-v2-128k

## Resumen

`IslombekT/uzbek-bpe-v2-128k` es un tokenizador BPE a nivel de byte (byte-level BPE) para el idioma uzbeko, desarrollado por el usuario IslombekT y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenizacion de la familia `uzbek-bpe-v2`, de la que existen tres tamanos (32k, 64k y 128k) cortados de un mismo entrenamiento; esta variante de 128.040 tokens esta pensada para modelos de 7B de parametros o superiores.

Su relevancia radica en que cubre de forma conjunta latin actual, cirilico, el alfabeto latin reformado (ö ğ ş ç, en vigor desde el 22 de abril de 2027) y texto de escritura mixta, con un vocabulario de 128.000 tokens aprendidos mas 40 tokens de relleno. Segun los datos del autor, reduce el numero de tokens por palabra frente a tokenizadores genericos como Llama 3.2, Qwen3, Gemma 3 o GPT-4o o200k, y elimina practicamente la penalizacion del cirilico (ratio cirilico/latin de 1,017 frente a 2,479 del tokenizador v1 de 16k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador); 128.000 tokens aprendidos + 40 tokens de relleno, vocabulario total 128.040 |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Uzbeko (`uz`) en latin, cirilico, latin reformado y escritura mixta |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (formato de Hugging Face `transformers`, cargable con `AutoTokenizer`) |

## Arquitectura y entrenamiento

El tokenizador combina un normalizador incluido en `tokenizer.json` (normalizacion NFC; las marcas de oʻ/gʻ en cualquiera de sus variantes tipograficas se convierten a ʻ U+02BB, y una marca entre otras letras se convierte en el tutuq ʼ U+02BC; el cirilico nunca se translitera a latin) con un pre-tokenizador que aplica el patron de division de GPT-4o y despues tokenizacion a nivel de byte. Como ʻ y ʼ son letras Unicode, palabras como "oʻzbek" permanecen enteras durante la division.

Los datos de entrenamiento proceden de `Digitaluz/uzbek-language-corpus` (corpus del Ministerio de Tecnologias Digitales de la Republica de Uzbekistan, licencia ODC-By v1.0): 192.024.300 palabras muestreadas con ponderacion por raiz cuadrada entre fuentes, con una composicion de 45% latin actual, 30% cirilico, 20% latin actual convertido al alfabeto reformado y 5% escritura mixta. Se excluyeron los documentos que compartian cualquier secuencia de 24 palabras con un documento de evaluacion y 106 documentos con restos de OCR en chino, japones o coreano. Como tokens especiales se incluye `<|endoftext|>` y los 20 marcadores de datos personales del corpus (`[NAME]`, `[PHONE]`, etc.) como tokens unicos, con y sin espacio inicial.

## Capacidades

- Tokenizacion de texto uzbeko en latin, cirilico, alfabeto latin reformado y escritura mixta en un mismo vocabulario.
- Normalizacion interna de las variantes tipograficas de oʻ/gʻ y del tutuq, sin transliterar el cirilico.
- Tratamiento de los 20 marcadores de datos personales del corpus como tokens unicos, con y sin espacio inicial.
- Token especial de fin de texto `<|endoftext|>`.
- Vocabulario dimensionado para modelos de 7B o mas (la variante de 128k), dentro de una familia con tamanos de 32k y 64k.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en uzbeko de 7B o mas: usar esta variante como tokenizador del modelo reduce el numero de tokens por palabra frente a tokenizadores multilingues genericos (1,430 tokens/palabra en web latin frente a 3,110 de Llama 3.2 o 3,199 de Qwen3 segun los datos del autor), lo que abarata el entrenamiento y la inferencia.
- Procesamiento de prensa y documentos en cirilico: el ratio cirilico/latin de 1,017 implica que el texto cirilico cuesta practicamente lo mismo que el latin, algo relevante para corpus historicos o de medios en cirilico.
- Adaptacion al alfabeto reformado de 2027: el tokenizador ya incluye el alfabeto con ö ğ ş ç, por lo que pipelines que empiecen a recibir texto en la nueva ortografia no necesitan reentrenar el tokenizador.
- Normalizacion de texto mixto en preprocesado: el normalizador interno unifica las variantes de oʻ/gʻ y el tutuq, util en pipelines de limpieza de corpus con fuentes heterogeneas.
- Clasificacion de noticias y tareas de comprension en uzbeko: como tokenizador de modelos BERT o GPT pequenos en tareas como clasificacion de temas (15 clases) o UzLiB, donde el autor reporta mejoras de calidad con la variante v2-32k frente a la v1-16k.
- Anonimizacion de datos personales: los marcadores `[NAME]`, `[PHONE]`, etc. son tokens unicos, lo que facilita detectar y enmascarar entidades en corpus uzbekos.
- Tokenizacion de consultas en buscadores y sistemas de recuperacion en uzbeko: un menor numero de tokens por palabra reduce el coste de indexacion y de calculo de embeddings.

## Benchmarks y rendimiento

Tokens por palabra (menor es mejor), segun los datos del autor; los conjuntos de evaluacion se congelaron antes del entrenamiento y se excluyeron de el:

| Tokenizador | Vocab | Web latin (a) | Latin (e) | Reformado (c) | Cirilico (b) | Mixto (d) | Cyr/Lat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| v2-128k | 128.040 | 1,430 | 1,440 | 1,454 | 1,479 | 1,568 | 1,017 |
| v1 uzbek-bpe-16k | 16.384 | 1,749 | 1,819 | 2,353 | 4,578 | 3,458 | 2,479 |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 1,907 | 2,296 | 3,952 | 3,161 | 2,060 |
| XLM-RoBERTa | 250.002 | 2,218 | 2,313 | 2,268 | 3,304 | 2,840 | 1,432 |
| GPT-4o o200k | 200.019 | 2,578 | 2,836 | 2,605 | 3,078 | 2,846 | 1,066 |
| NeuronAI-Uzbek (uz) | 180.000 | 2,659 | 2,822 | 2,689 | 4,678 | 3,771 | 1,646 |
| Gemma 3 | 262.145 | 2,817 | 3,068 | 2,775 | 3,351 | 3,063 | 1,076 |
| Llama 3.2 | 128.256 | 3,110 | 3,537 | 3,016 | 4,333 | 3,760 | 1,204 |
| mGPT | 100.000 | 3,159 | 3,442 | 3,072 | 4,410 | 3,752 | 1,258 |
| Qwen3 | 151.669 | 3,199 | 3,518 | 3,103 | 4,509 | 3,838 | 1,259 |

Calidad de modelo (dos GPT identicos de 8 capas y 25,3M de parametros sin embeddings, entrenados sobre el mismo 1 GB de texto uzbeko; estas pruebas usaron la variante 32k, no la 128k):

| Conjunto de evaluacion | v1-16k | v2-32k | Cambio |
| --- | --- | --- | --- |
| Bits por byte, web latin (a) | 1,3005 | 1,2471 | -4,1% |
| Bits por byte, latin (e) | 0,9560 | 0,9322 | -2,5% |
| Bits por byte, reformado (c) | 1,2929 | 1,2645 | -2,2% |
| Bits por byte, cirilico (b) | 0,5609 | 0,5327 | -5,0% |
| Bits por byte, mixto (d) | 0,8902 | 0,8577 | -3,6% |

Tiempo de entrenamiento sobre el mismo texto: 116 minutos con v1 frente a 87 minutos con v2 (38% menos tokens).

| Tarea | v1-16k | v2-32k |
| --- | --- | --- |
| UzLiB, 1.861 preguntas, opcion mas probable (aleatorio = 0,250) | 0,585 | 0,630 |
| UzLiB, ortografia correcta (1.501 preguntas) | 0,640 | 0,692 |
| Clasificacion de temas de noticias, 15 clases, 40.000 articulos, media de 3 semillas | 0,879 (0,877-0,880) | 0,868 (0,866-0,872) |

## Requisitos de hardware

- Un tokenizador no requiere GPU ni VRAM: el proceso de tokenizacion es CPU y el repositorio ocupa 0,0 GB.
- Se carga con `transformers.AutoTokenizer.from_pretrained("IslombekT/uzbek-bpe-v2-128k")`; el coste en memoria es el de la tabla de vocabulario (128.040 entradas), del orden de decenas de megabytes en RAM.
- No aplican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI: el tokenizador se integra en el pipeline del modelo que lo utilice.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocab | Web latin (tokens/palabra) | Cirilico (tokens/palabra) | Cyr/Lat | Licencia |
| --- | --- | --- | --- | --- | --- |
| uzbek-bpe-v2-128k | 128.040 | 1,430 | 1,479 | 1,017 | Apache 2.0 |
| uzbek-bpe-v2-64k | 64.000 (segun el autor) | No disponible | No disponible | No disponible | Apache 2.0 |
| v1 uzbek-bpe-16k | 16.384 | 1,749 | 4,578 | 2,479 | No disponible |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 3,952 | 2,060 | No disponible |
| Llama 3.2 | 128.256 | 3,110 | 4,333 | 1,204 | Llama 3.2 Community License |
| Qwen3 | 151.669 | 3,199 | 4,509 | 1,259 | No disponible |

Frente a los tokenizadores multilingues genericos (Llama 3.2, Qwen3, Gemma 3, GPT-4o o200k), el v2-128k obtiene entre un 44% y un 55% menos de tokens por palabra en web latin, a costa de un vocabulario especializado solo en uzbeko.

## Limitaciones y advertencias

- El texto de entrenamiento en alfabeto reformado es sintetico (convertido por regla), porque aun casi no existe texto real en esa ortografia; los nombres extranjeros escritos con sh/ch (por ejemplo, Chrome) tambien se convierten.
- Los numeros se dividen en grupos de hasta 3 digitos, por lo que el texto con muchos numeros (noticias, listas) cuesta mas tokens por palabra.
- Solo cubre uzbeko: no es un tokenizador multilingue y no debe usarse para otros idiomas.
- No es un modelo de lenguaje: no genera texto ni resuelve tareas por si mismo; su calidad depende del modelo que lo use.
- Los resultados de calidad de modelo del autor se obtuvieron con la variante 32k y modelos de 25,3M de parametros sobre 1 GB de texto; la variante 128k no se evaluo en esas pruebas.
- La evaluacion UzLiB se hizo por verosimilitud de opciones, no por generacion, por lo que no es comparable con la tabla publica de UzLiB.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (`Digitaluz/uzbek-language-corpus`) estan bajo ODC-By v1.0 y exigen atribucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IslombekT/uzbek-bpe-v2-128k
- Dataset de entrenamiento: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset UzLiB: https://huggingface.co/datasets/tahrirchi/uzlib
- Dataset de clasificacion de noticias: https://huggingface.co/datasets/murodbek/uz-text-classification
