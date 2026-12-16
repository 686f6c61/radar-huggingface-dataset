# IslombekT/uzbek-bpe-v2-32k

## Resumen

`uzbek-bpe-v2-32k` es un tokenizador BPE a nivel de byte desarrollado por IslombekT para el idioma uzbeko, entrenado sobre el corpus `Digitaluz/uzbek-language-corpus` del Ministerio de Tecnologias Digitales de la Republica de Uzbekistan. Cubre las tres variantes ortograficas en uso: latin actual, cirilico, y el alfabeto latin reformado (con ö, ğ, ş, ç) que entra en vigor el 22 de abril de 2027, ademas de texto de escritura mixta.

El vocabulario contiene 32.040 tokens (32.000 aprendidos mas 40 de relleno) y forma parte de una familia de tres tamanos cortados del mismo entrenamiento: 32k para modelos pequenos, 64k para modelos de ~1B y 128k para 7B o superiores. Su relevancia radica en que reduce de forma sustancial el numero de tokens por palabra frente a tokenizadores multilingues genericos (GPT-4o o200k, XLM-RoBERTa, Llama 3.2, Qwen3) y elimina practicamente la penalizacion por escribir en cirilico (ratio cirilico/latin de 1,047 frente a 2,479 del tokenizador v1 del mismo autor).

No es un modelo de lenguaje: es un componente de tokenizacion que se integra en el pipeline de preprocesado y entrenamiento de LLMs para uzbeko. El autor acompana el tokenizador con una evaluacion controlada de dos GPT de 42M de parametros entrenados sobre el mismo 1 GB de texto para demostrar que la mejora en tokenizacion se traduce en mejor calidad de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE) con pre-tokenizacion basada en el patron de GPT-4o |
| Parametros totales | No aplica (tokenizador). Vocabulario de 32.040 tokens: 32.000 aprendidos + 40 de relleno |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Uzbeko (`uz`): latin actual, cirilico, latin reformado y escritura mixta |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (compatible con `AutoTokenizer` de Transformers) |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema BPE a nivel de byte. El normalizador, incluido dentro de `tokenizer.json`, aplica NFC y unifica las marcas de la letra oʻ/gʻ: cualquier variante (‘, ’, ', `, ´) se convierte en ʻ (U+02BB), y una marca situada entre otras letras se transforma en el tutuq ʼ (U+02BC). El cirilico nunca se convierte a latin. La pre-tokenizacion usa el patron de division de GPT-4o, donde ʻ y ʼ son letras Unicode, de modo que palabras como "oʻzbek" permanecen enteras antes de aplicar el BPE a nivel de byte.

El entrenamiento se realizo sobre 192.024.300 palabras muestreadas de `Digitaluz/uzbek-language-corpus`, con la siguiente composicion: 45% latin actual, 30% cirilico, 20% latin actual convertido al alfabeto reformado y 5% escritura mixta, con ponderacion de raiz cuadrada entre fuentes. Se excluyeron los documentos que compartian cualquier secuencia de 24 palabras con un documento de evaluacion, y 106 documentos con restos de OCR en chino, japones o coreano. Los conjuntos de evaluacion se congelaron antes del entrenamiento.

Como tokens especiales incluye `<|endoftext|>` y los 20 marcadores de datos personales del corpus (`[NAME]`, `[PHONE]`, etc.) como tokens unicos, tanto con espacio inicial como sin el.

## Capacidades

- Segmentacion de texto uzbeko en latin actual, cirilico, latin reformado y escritura mixta con un unico vocabulario.
- Normalizacion interna de variantes ortograficas de oʻ/gʻ y del tutuq, sin intervencion del usuario.
- Manejo de los 20 placeholders de datos personales del corpus como tokens atomicos, lo que facilita el enmascarado en pipelines de anonimizacion.
- Integracion directa con la libreria Transformers mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad con el ecosistema de entrenamiento que consume `tokenizer.json` (Hugging Face `tokenizers`, `transformers`).
- No dispone de capacidades de generacion, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de LLMs en uzbeko desde cero: con 1,684 tokens por palabra en web latin frente a 2,578 de GPT-4o o200k o 3,110 de Llama 3.2, el mismo presupuesto de contexto cubre aproximadamente un 35% mas de texto, lo que reduce coste de entrenamiento e inferencia.
- Modelos pequenos de dominio (clasificacion de noticias, filtrado, moderacion): el autor demuestra entrenamiento de GPT de 42M de parametros con este tokenizador; el 32k es el tamano recomendado para modelos pequenos.
- Procesamiento de prensa y documentacion en cirilico: el ratio cirilico/latin de 1,047 (frente a 2,479 del v1 o 2,060 de tahrirchi-bert) evita la explosion de tokens en textos cirilicos, habituales en medios uzbecos.
- Normalizacion y anonimizacion de corpus: los placeholders `[NAME]`, `[PHONE]` y similares son tokens unicos, lo que simplifica detectar y enmascarar datos personales antes de entrenar o publicar datasets.
- Preparacion de datos para el alfabeto reformado (vigente desde el 22 de abril de 2027): el tokenizador ya cubre la ortografia con ö, ğ, ş, ç, por lo que los pipelines pueden migrar antes de la entrada en vigor sin cambiar de vocabulario.
- Tokenizacion de texto mixto latin-cirilico en redes sociales y foros: el conjunto mixto (d) obtiene 1,896 tokens por palabra frente a 3,458 del v1, lo que hace viable entrenar sobre contenido generado por usuarios con ortografia inconsistente.
- Analisis de longitud y coste de prompts en produccion: al ser determinista y ligero, permite estimar el consumo de tokens de un corpus o de un prompt antes de enviarlo a un LLM.

## Benchmarks y rendimiento

Tokens por palabra (menor es mejor). Conjuntos: (a) 474 documentos web de FineWeb-2 con ortografia original; (e) 1.000 documentos en latin; (c) conjunto (a) convertido al alfabeto reformado; (b) 803 documentos en cirilico; (d) 500 documentos de escritura mixta. Cyr/Lat = tokens del conjunto (b) dividido por los del mismo texto transliterado a latin.

| Tokenizador | Vocab | Web latin (a) | Latin (e) | Reformado (c) | Cirilico (b) | Mixto (d) | Cyr/Lat |
|---|---|---|---|---|---|---|---|
| v2-32k | 32.040 | 1,684 | 1,686 | 1,728 | 1,795 | 1,896 | 1,047 |
| v1 uzbek-bpe-16k | 16.384 | 1,749 | 1,819 | 2,353 | 4,578 | 3,458 | 2,479 |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 1,907 | 2,296 | 3,952 | 3,161 | 2,060 |
| XLM-RoBERTa | 250.002 | 2,218 | 2,313 | 2,268 | 3,304 | 2,840 | 1,432 |
| GPT-4o o200k | 200.019 | 2,578 | 2,836 | 2,605 | 3,078 | 2,846 | 1,066 |
| NeuronAI-Uzbek (uz) | 180.000 | 2,659 | 2,822 | 2,689 | 4,678 | 3,771 | 1,646 |
| Gemma 3 | 262.145 | 2,817 | 3,068 | 2,775 | 3,351 | 3,063 | 1,076 |
| Llama 3.2 | 128.256 | 3,110 | 3,537 | 3,016 | 4,333 | 3,760 | 1,204 |
| mGPT | 100.000 | 3,159 | 3,442 | 3,072 | 4,410 | 3,752 | 1,258 |
| Qwen3 | 151.669 | 3,199 | 3,518 | 3,103 | 4,509 | 3,838 | 1,259 |

Calidad de modelo: dos GPT identicos (8 capas, 25,3M de parametros sin embeddings, 42M totales) entrenados sobre el mismo 1 GB de texto uzbeco, uno con v1-16k y otro con v2-32k.

Bits por byte de texto crudo (menor es mejor):

| Conjunto | v1-16k | v2-32k | Cambio |
|---|---|---|---|
| Web latin (a) | 1,3005 | 1,2471 | -4,1% |
| Latin (e) | 0,9560 | 0,9322 | -2,5% |
| Reformado (c) | 1,2929 | 1,2645 | -2,2% |
| Cirilico (b) | 0,5609 | 0,5327 | -5,0% |
| Mixto (d) | 0,8902 | 0,8577 | -3,6% |

Tiempo de entrenamiento sobre el mismo texto: 116 minutos con v1 frente a 87 minutos con v2, porque v2 genera un 38% menos de tokens.

Tareas downstream (mismos dos modelos):

| Tarea | v1-16k | v2-32k |
|---|---|---|
| UzLiB, 1.861 preguntas, opcion mas probable (aleatorio = 0,250) | 0,585 | 0,630 |
| UzLiB, ortografia correcta (1.501 preguntas) | 0,640 | 0,692 |
| Clasificacion de temas de noticias, 15 clases, accuracy tras fine-tuning con 40.000 articulos, media de 3 semillas (rango) | 0,879 (0,877-0,880) | 0,868 (0,866-0,872) |

Los resultados de UzLiB se obtienen por verosimilitud (el modelo elige la opcion mas probable) y no por generacion, por lo que no son comparables con la tabla publica de UzLiB. Los modelos son pequenos (42M de parametros, 1 GB de entrenamiento); el objetivo de la comparacion es aislar el efecto del tokenizador.

## Requisitos de hardware

- Inferencia: no aplica como modelo; el tokenizador es una libreria de CPU con huella de memoria del orden de decenas de megas por el vocabulario de 32.040 tokens.
- GPU recomendadas: ninguna; funciona en CPU en cualquier maquina.
- Cabe en cualquier equipo, incluidos portatiles y entornos de CI sin GPU.
- Despliegue: `AutoTokenizer` de Transformers, libreria `tokenizers` (Rust/Python), integrable en pipelines de `datasets`, `vLLM` o `TGI` como tokenizador asociado a un modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser BPE a nivel de byte con vocabulario de 32k, el coste por token es bajo y el rendimiento tipico de la libreria `tokenizers` en Rust.

## Comparativa con modelos similares

| Tokenizador | Vocab | Web latin (a) | Cirilico (b) | Cyr/Lat | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| uzbek-bpe-v2-32k | 32.040 | 1,684 | 1,795 | 1,047 | Apache 2.0 | Hugging Face |
| uzbek-bpe-16k (v1) | 16.384 | 1,749 | 4,578 | 2,479 | no disponible en la informacion | Hugging Face |
| tahrirchi-bert (uz) | 30.528 | 1,878 | 3,952 | 2,060 | no disponible en la informacion | Hugging Face |
| XLM-RoBERTa | 250.002 | 2,218 | 3,304 | 1,432 | MIT (segun el repositorio original) | Hugging Face |
| GPT-4o o200k | 200.019 | 2,578 | 3,078 | 1,066 | propietaria (OpenAI) | API |
| NeuronAI-Uzbek (uz) | 180.000 | 2,659 | 4,678 | 1,646 | no disponible en la informacion | Hugging Face |
| Llama 3.2 | 128.256 | 3,110 | 4,333 | 1,204 | Llama Community License | Hugging Face |

Frente a los tokenizadores multilingues de proposito general (GPT-4o o200k, Gemma 3, Llama 3.2, Qwen3), `uzbek-bpe-v2-32k` logra entre un 35% y un 47% menos tokens por palabra en latin y un vocabulario 4 a 8 veces menor. Frente a los tokenizadores especificos de uzbeko (v1-16k, tahrirchi-bert, NeuronAI-Uzbek), reduce el coste en cirilico de forma drastica (1,795 frente a 3,952-4,678) y mantiene el mejor valor en latin actual. El unico tokenizador con mejor ratio Cyr/Lat es GPT-4o o200k (1,066 frente a 1,047), pero a costa de un vocabulario 6 veces mayor y peor rendimiento en latin.

## Limitaciones y advertencias

- El texto de entrenamiento en alfabeto reformado es sintetico (convertido por regla), porque aun existe muy poco texto real en esa ortografia; nombres extranjeros escritos con sh/ch (por ejemplo, "Chrome") tambien se convierten por regla.
- Los numeros se dividen en grupos de hasta 3 digitos, por lo que el texto con muchos numeros (noticias, listas) consume mas tokens por palabra.
- La evaluacion de calidad se realizo con modelos de 42M de parametros y 1 GB de texto; las ganancias en modelos de 7B o superiores no estan medidas en la informacion disponible.
- Los resultados de UzLiB son por verosimilitud y no comparables con la tabla publica del benchmark.
- El tokenizador solo cubre uzbeko; no incluye otros idiomas de la region y su comportamiento en texto en ruso, kazajo o karakalpako no esta documentado.
- No se han publicado datos sobre sesgos, alucinacion ni comportamiento en dominios especializados (legal, medico, tecnico).
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento (`Digitaluz/uzbek-language-corpus`) esta bajo ODC-By v1.0, que exige atribucion; conviene revisar los terminos del corpus si se redistribuyen derivados.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, y fue creado el 27 de noviembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El alfabeto reformado entra en vigor el 22 de abril de 2027; hasta entonces, la mayoria del texto real seguira en latin actual o cirilico, y la cobertura del reformado dependera de la conversion por regla.

## Enlaces

- Hugging Face: https://huggingface.co/IslombekT/uzbek-bpe-v2-32k
- Dataset de entrenamiento: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset de evaluacion UzLiB: https://huggingface.co/datasets/tahrirchi/uzlib
- Dataset de clasificacion de noticias: https://huggingface.co/datasets/murodbek/uz-text-classification
- Repositorio del tokenizador v1 (mencionado en la model card): `uzbek-bpe-16k` (no se proporciona URL directa en la informacion disponible)
