# IslombekT/uzbek-bpe-v2-64k

## Resumen

`uzbek-bpe-v2-64k` es un tokenizador BPE a nivel de byte desarrollado por IslombekT para el idioma uzbeko, con un vocabulario de 64.040 tokens (64.000 tokens aprendidos mas 40 tokens de relleno). Forma parte de una familia de tres tamanos derivados del mismo entrenamiento (`uzbek-bpe-v2-32k`, `uzbek-bpe-v2-64k` y `uzbek-bpe-v2-128k`), pensada para cubrir modelos de distintos tamanos: el de 32k para modelos pequenos, el de 64k para modelos de aproximadamente 1.000 millones de parametros y el de 128k para modelos de 7.000 millones o mas.

Su propuesta diferencial es la cobertura simultanea de latin actual, cirilico, el alfabeto latin reformado (con ö, ğ, ş, ç, en vigor desde el 22 de abril de 2027) y texto de escritura mixta, con un normalizador interno que unifica las marcas de o' y g' a U+02BB y gestiona el tutuq U+02BC. Segun las mediciones del autor, el tokenizador reduce el coste en tokens por palabra frente a tokenizadores multilingues genericos (GPT-4o o200k, Gemma 3, Llama 3.2, Qwen3) y elimina practicamente la penalizacion del cirilico (ratio Cyr/Lat de 1,034 frente a 2,479 del tokenizador v1 de 16k).

Es relevante ahora porque el uzbeko es un idioma de bajos recursos con cambios ortograficos en curso y coexistencia de dos alfabetos, y un tokenizador especifico reduce de forma medible el coste de entrenamiento e inferencia (38 % menos tokens en el mismo corpus, segun el autor) sin sacrificar calidad en tareas posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE) |
| Parametros totales | No aplica: 64.040 tokens de vocabulario (64.000 aprendidos + 40 de relleno) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (artefacto de tokenizacion) |
| Idiomas soportados | Uzbeko (`uz`): latin actual, cirilico, latin reformado y escritura mixta |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (compatible con `transformers.AutoTokenizer`) |

## Arquitectura y entrenamiento

El tokenizador emplea un esquema BPE a nivel de byte con un normalizador embebido en `tokenizer.json`: aplica normalizacion NFC, convierte toda marca de o'/g' (‘ ’ ' ` ´) a ʻ U+02BB y transforma una marca entre otras letras en el tutuq ʼ U+02BC; el cirilico nunca se convierte a latin. El pre-tokenizador aplica el patron de division de GPT-4o (donde ʻ y ʼ son letras Unicode, de modo que "oʻzbek" permanece como una unidad) y a continuacion la segmentacion a nivel de byte.

El entrenamiento se realizo sobre 192.024.300 palabras muestreadas de `Digitaluz/uzbek-language-corpus` (corpus del Ministerio de Tecnologias Digitales de la Republica de Uzbekistan, licencia ODC-By v1.0), con la siguiente composicion: 45 % latin actual, 30 % cirilico, 20 % latin actual convertido al alfabeto reformado y 5 % escritura mixta, con ponderacion por raiz cuadrada entre fuentes. Se excluyeron los documentos que compartian cualquier fragmento de 24 palabras con un documento de evaluacion y 106 documentos con restos de OCR en chino, japones o coreano. Los tokens especiales incluyen `<|endoftext|>` y los 20 marcadores de datos personales del corpus (`[NAME]`, `[PHONE]`, etc.) como tokens unicos, con y sin espacio inicial.

## Capacidades

- Segmentacion de texto uzbeko en latin actual, cirilico y latin reformado desde un unico vocabulario.
- Manejo de escritura mixta (latin y cirilico en el mismo documento) con una penalizacion muy baja: 1,709 tokens por palabra en el conjunto mixto.
- Normalizacion integrada de apostrofos y modificadores del uzbeko, incluyendo el tutuq.
- Tratamiento de los 20 marcadores de datos personales del corpus como tokens atomicos, util para anonimizacion y preprocesado.
- Compatibilidad directa con la API `AutoTokenizer` de Hugging Face Transformers.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.

## Casos de uso

- Preentrenamiento de modelos de lenguaje en uzbeko: usar el tokenizador como base para modelos de aproximadamente 1.000 millones de parametros, reduciendo el numero de tokens por documento y, con ello, el coste de computo y de memoria de secuencia.
- Ajuste fino de modelos de clasificacion de texto uzbeko (noticias, opinion, tematica): el autor reporta 0,868 de exactitud en clasificacion de 15 clases tras ajuste fino sobre 40.000 articulos, con un tokenizador de la misma familia.
- Normalizacion y limpieza de corpus uzbeko: el normalizador interno unifica variantes de apostrofos y la tokenizacion de marcadores de datos personales facilita pipelines de anonimizacion previos al entrenamiento.
- Sistemas de recuperacion de informacion y busqueda en uzbeko: la tokenizacion consistente entre latin y cirilico permite indexar documentos de ambos alfabetos con el mismo vocabulario y ratios de compresion homogeneos.
- Evaluacion de conocimiento en uzbeko (tareas tipo UzLiB): el tokenizador se uso en los experimentos del autor con modelos pequenos de 42 millones de parametros, alcanzando 0,630 de precision por verosimilitud en las 1.861 preguntas.
- Procesado de texto para el alfabeto reformado: al incluir el 20 % de texto convertido por regla al alfabeto con ö, ğ, ş, ç, el tokenizador esta preparado para el cambio ortografico previsto para 2027 sin reentrenamiento.
- Tokenizacion de textos mixtos en entornos reales (redes sociales, OCR, prensa bilingue): el ratio Cyr/Lat de 1,034 evita el sobrecoste que sufren los tokenizadores multilingues genericos en documentos cirilicos.

## Benchmarks y rendimiento

Tokens por palabra (menor es mejor), segun el autor, sobre conjuntos de evaluacion congelados antes del entrenamiento:

| Tokenizador | Vocab | Web latin (a) | Latin (e) | Reformado (c) | Cirilico (b) | Mixto (d) | Cyr/Lat |
|---|---|---|---|---|---|---|---|
| v2-64k | 64.040 | 1,538 | 1,538 | 1,571 | 1,610 | 1,709 | 1,034 |
| v1 uzbek-bpe-16k | 16.384 | 1,749 | 1,819 | 2,353 | 4,578 | 3,458 | 2,479 |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 1,907 | 2,296 | 3,952 | 3,161 | 2,060 |
| XLM-RoBERTa | 250.002 | 2,218 | 2,313 | 2,268 | 3,304 | 2,840 | 1,432 |
| GPT-4o o200k | 200.019 | 2,578 | 2,836 | 2,605 | 3,078 | 2,846 | 1,066 |
| NeuronAI-Uzbek (uz) | 180.000 | 2,659 | 2,822 | 2,689 | 4,678 | 3,771 | 1,646 |
| Gemma 3 | 262.145 | 2,817 | 3,068 | 2,775 | 3,351 | 3,063 | 1,076 |
| Llama 3.2 | 128.256 | 3,110 | 3,537 | 3,016 | 4,333 | 3,760 | 1,204 |
| mGPT | 100.000 | 3,159 | 3,442 | 3,072 | 4,410 | 3,752 | 1,258 |
| Qwen3 | 151.669 | 3,199 | 3,518 | 3,103 | 4,509 | 3,838 | 1,259 |

Calidad de modelo (dos GPT identicos de 8 capas y 25,3 millones de parametros sin embeddings, entrenados sobre 1 GB de texto uzbeko; el test uso el tamano 32k, no el 64k):

| Conjunto | v1-16k | v2-32k | Cambio |
|---|---|---|---|
| Web latin (a), bits por byte | 1,3005 | 1,2471 | -4,1 % |
| Latin (e), bits por byte | 0,9560 | 0,9322 | -2,5 % |
| Reformado (c), bits por byte | 1,2929 | 1,2645 | -2,2 % |
| Cirilico (b), bits por byte | 0,5609 | 0,5327 | -5,0 % |
| Mixto (d), bits por byte | 0,8902 | 0,8577 | -3,6 % |

Tiempo de entrenamiento sobre el mismo texto: 116 minutos con v1 frente a 87 minutos con v2 (38 % menos tokens).

| Tarea | v1-16k | v2-32k |
|---|---|---|
| UzLiB, 1.861 preguntas, opcion mas probable (aleatorio = 0,250) | 0,585 | 0,630 |
| UzLiB, ortografia correcta (1.501 preguntas) | 0,640 | 0,692 |
| Clasificacion de tematica de noticias, 15 clases, exactitud (media de 3 semillas) | 0,879 (0,877-0,880) | 0,868 (0,866-0,872) |

No hay resultados de benchmarks para el tamano 64k en concreto; las cifras de calidad corresponden al 32k de la misma ejecucion de entrenamiento.

## Requisitos de hardware

- No requiere GPU: es un artefacto de tokenizacion de 64.040 entradas que se ejecuta en CPU.
- El fichero `tokenizer.json` ocupa del orden de unos pocos megabytes en disco y en memoria.
- Coste de inferencia despreciable frente al modelo que lo utilice; el ahorro relevante es indirecto (38 % menos tokens en el corpus de prueba, lo que reduce el coste de atencion y de memoria de secuencia del modelo asociado).
- Compatible con cualquier entorno que cargue tokenizadores de Hugging Face: `transformers`, `tokenizers`, y pipelines que consuman `tokenizer.json` (por ejemplo, vLLM o TGI al servir un modelo entrenado con este tokenizador).
- Latencia y throughput: no disponibles de forma aislada; dependen del modelo y del runtime.

## Comparativa con modelos similares

| Tokenizador | Vocab | Web latin (a) | Cirilico (b) | Mixto (d) | Cyr/Lat | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| uzbek-bpe-v2-64k | 64.040 | 1,538 | 1,610 | 1,709 | 1,034 | Apache 2.0 | Hugging Face |
| uzbek-bpe-16k (v1) | 16.384 | 1,749 | 4,578 | 3,458 | 2,479 | No disponible | Hugging Face |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 3,952 | 3,161 | 2,060 | No disponible | Hugging Face |
| NeuronAI-Uzbek (uz) | 180.000 | 2,659 | 4,678 | 3,771 | 1,646 | No disponible | Hugging Face |
| GPT-4o o200k | 200.019 | 2,578 | 3,078 | 2,846 | 1,066 | Propietaria | Solo API |
| Llama 3.2 | 128.256 | 3,110 | 4,333 | 3,760 | 1,204 | Licencia Llama | Pesos abiertos |
| Qwen3 | 151.669 | 3,199 | 4,509 | 3,838 | 1,259 | Apache 2.0 (segun variante) | Pesos abiertos |

Frente a los tokenizadores especificos de uzbeko, v2-64k obtiene el menor coste en tokens por palabra en todos los conjuntos y la menor penalizacion del cirilico. Frente a los tokenizadores genericos multilingues, gana en coste absoluto en uzbeko con un vocabulario entre 2 y 4 veces menor, a costa de no cubrir otros idiomas.

## Limitaciones y advertencias

- El texto de entrenamiento en alfabeto reformado es sintetico (convertido por regla), porque aun existe muy poco texto real en ese alfabeto; los nombres extranjeros escritos con sh/ch (por ejemplo, Chrome) tambien se convierten.
- Los numeros se dividen en grupos de hasta 3 digitos, por lo que el texto con muchos numeros (noticias, listas) cuesta mas tokens por palabra.
- No cubre idiomas distintos del uzbeko: no es un tokenizador multilingue y su uso en otros idiomas degrada el ratio de compresion.
- Las cifras de calidad de modelo publicadas corresponden al tamano 32k, no al 64k; el 64k y el 128k proceden de la misma ejecucion de entrenamiento pero no se evaluaron en ese experimento.
- Los resultados de UzLiB se obtuvieron por verosimilitud, no por generacion, y no son comparables con la tabla publica de UzLiB.
- El tokenizador no convierte cirilico a latin: los sistemas que necesiten normalizar entre alfabetos deben hacerlo en una etapa previa.
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (`Digitaluz/uzbek-language-corpus`) esta bajo ODC-By v1.0, que exige atribucion.
- No hay informacion sobre sesgos del corpus de entrenamiento ni sobre su composicion demografica.

## Enlaces

- Hugging Face: https://huggingface.co/IslombekT/uzbek-bpe-v2-64k
- Dataset de entrenamiento: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset de evaluacion UzLiB: https://huggingface.co/datasets/tahrirchi/uzlib
- Dataset de clasificacion de noticias: https://huggingface.co/datasets/murodbek/uz-text-classification
- Variantes de la familia: `IslombekT/uzbek-bpe-v2-32k` y `IslombekT/uzbek-bpe-v2-128k` (enlaces no verificados en la informacion proporcionada)
