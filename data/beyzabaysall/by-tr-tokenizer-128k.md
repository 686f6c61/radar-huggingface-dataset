# Beyzabaysall/by-tr-tokenizer-128k

## Resumen

`by-tr-tokenizer-128k` es un tokenizador byte-level BPE en turco con un vocabulario de 128.000 entradas, publicado por Beyza Baysal en diciembre de 2026 dentro del marco del "Magibu toplulugu Görev 02". Se distribuye como repositorio de Hugging Face con licencia Apache 2.0 y no contiene pesos de modelo: es un componente de preprocesado pensado para entrenar o servir modelos de lenguaje en turco con una segmentacion mas eficiente que los tokenizadores multilingues genericos.

Su relevancia radica en el sesgo de compresion: los tokenizadores multilingues suelen reservar una fraccion pequena de su vocabulario al turco, lo que infla el numero de tokens por palabra y encarece tanto el entrenamiento como la inferencia. Este tokenizador reporta **194,9 tokens por cada 1.000 caracteres** en la particion de test de sus siete dominios, sin producir el token `<unk>`, lo que lo hace directamente comparable con alternativas como los tokenizadores de Llama o Qwen aplicados al turco.

El proyecto incluye una regla explicita de segmentacion de apostrofes (`Türkiye'de` → `Türkiye` + `'de`) y normalizacion NFC, detalles que afectan a la coherencia entre entrenamiento e inferencia en corpus turcos con sufijos posesivos y de caso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (libreria `tokenizers` de Hugging Face) |
| Parametros totales | No aplica (no es un modelo neuronal; vocabulario de 128.000 entradas) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; artefactos `tokenizer.json` y `tokenizer_config.json` de Hugging Face |

## Arquitectura y entrenamiento

El tokenizador emplea byte-level BPE sobre texto normalizado en NFC, con `min_frequency=2` como umbral de fusion y cuatro tokens especiales: `<pad>`, `<unk>`, `<s>` y `</s>`. La regla de apostrofo separa el sufijo enclitico del lexema, lo que reduce la fragmentacion de palabras turcas con sufijos y facilita que el modelo aguas abajo aprenda representaciones mas estables de las raices.

El corpus de entrenamiento abarca siete dominios y un total de **39,8 millones de caracteres**, con una division del 90% para entrenamiento y 10% para test en cada dominio: web (BellaTurca / OzenliDerlem), foro (ForumSohbetleri), noticias (TR-News), jurisprudencia (decisiones del Yargitay), academico (DergiPark), cuentos (masallar) y subtitulos (OpenSubtitles 2024 en turco). No se menciona el uso de algoritmos de destilacion de vocabulario ni de inicializacion a partir de un tokenizador existente.

## Capacidades

- Segmentacion de texto turco en unidades subpalabra con vocabulario de 128.000 entradas.
- Normalizacion Unicode NFC y tokenizacion byte-level, que evita la aparicion de `<unk>` ante caracteres fuera del vocabulario.
- Separacion determinista de apostrofes y sufijos (`Türkiye'de` → `Türkiye` + `'de`).
- Integracion directa con `transformers.AutoTokenizer` y con la libreria `tokenizers`.
- Cobertura de registros diversos: web, conversacional, periodistico, juridico, academico, narrativo y subtitulado.
- No soporta generacion de texto, razonamiento, tool calling, vision ni audio: es exclusivamente un componente de preprocesado.

## Casos de uso

- **Entrenamiento de modelos de lenguaje en turco desde cero**: usar el tokenizador como base para un modelo encoder o decoder propio; sus 194,9 tokens por 1.000 caracteres reducen la longitud de las secuencias frente a tokenizadores multilingues genericos y, con ello, el coste de atencion cuadratica y de memoria de activaciones.
- **Adaptacion de vocabulario en modelos existentes**: sustituir o ampliar el tokenizador de un modelo multilingue para un corpus turco especializado, manteniendo la regla de apostrofo para corpus con sufijos frecuentes (juridico, administrativo, noticias).
- **Preprocesado de corpus juridicos turcos**: las decisiones del Yargitay contienen terminologia de caso y sufijos aglutinados; un vocabulario de 128.000 entradas con `min_frequency=2` mantiene como unidades unicas terminos recurrentes que otros tokenizadores parten en tres o cuatro subtokens.
- **Pipeline de analisis de sentimiento o clasificacion de foros**: tokenizar conversacion informal (ForumSohbetleri) con cobertura de errores tipograficos y coloquialismos gracias a la base byte-level, que evita `<unk>`.
- **Indexado y recuperacion (RAG) sobre documentacion academica y prensa**: un tokenizador con menor ratio de tokens por caracter permite indexar mas documentos dentro de un presupuesto fijo de tokens y mejora la densidad de informacion en los embeddings.
- **Evaluacion comparativa de tokenizadores**: utilizarlo como linea base turca en estudios de fertibilidad y compresion frente a tokenizadores de Llama, Qwen o Gemma, reproduciendo la metrica de tokens por 1.000 caracteres sobre las particiones de test.
- **Sistemas de subtitulado y transcripcion**: el dominio OpenSubtitles 2024 incluido en el entrenamiento cubre el registro de dialogo hablado, util para pipelines de ASR con salida en turco.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tokens por 1.000 caracteres | 194,9 | Particion de test de los 7 dominios del corpus |
| Aparicion de `<unk>` | 0 | Sobre la particion de test reportada |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de modelos de lenguaje, al tratarse de un tokenizador). El unico dato de rendimiento es la tasa de compresion anterior, medida sobre texto procedente de las mismas fuentes que el entrenamiento; el propio autor advierte de que los resultados sobre texto no visto estan pendientes.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es CPU-only y su huella en memoria es de decenas de megabytes (vocabulario de 128.000 entradas mas la tabla de fusiones BPE).
- GPU recomendadas: ninguna; no requiere aceleracion.
- Cabe en cualquier maquina, incluidos entornos sin GPU y contenedores de baja memoria.
- Opciones de despliegue: carga mediante `transformers.AutoTokenizer` y la libreria `tokenizers` de Hugging Face; puede incorporarse a servidores de inferencia (vLLM, TGI, llama.cpp) solo como componente de tokenizacion de un modelo que lo adopte, no de forma autonoma.
- Latencia y throughput: no disponibles en la informacion proporcionada; en la practica la tokenizacion BPE en CPU de un vocabulario de 128.000 entradas es del orden de megabytes por segundo, sin cifra oficial publicada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Beyzabaysall/by-tr-tokenizer-128k` | 128.000 | Byte-level BPE especifico para turco, 7 dominios, regla de apostrofo | Apache 2.0 | Hugging Face |
| Tokenizador de Llama 3 | 128.256 | BPE multilingue generico | Licencia Llama 3 | Hugging Face / Meta |
| Tokenizador de Qwen2.5 | ~151.000 | BPE multilingue generico | Apache 2.0 (segun variante) | Hugging Face / Alibaba |
| Tokenizadores turcos de la suite `turkish-nlp-suite` | no disponible | BPE/DL especificos para turco | no disponible | Hugging Face |

No se han publicado comparativas oficiales de este tokenizador frente a los anteriores en la informacion disponible; la unica metrica propia es la de 194,9 tokens por 1.000 caracteres sobre su propio test.

## Limitaciones y advertencias

- El resultado de compresion (194,9 tokens por 1.000 caracteres) se ha medido sobre texto de test procedente de las mismas fuentes que el entrenamiento, por lo que puede ser optimista frente a texto fuera de dominio; los resultados en texto no visto estan pendientes segun el propio autor.
- Solo cubre turco (`tr`); no esta validado para otros idiomas ni para codigo o notacion tecnica.
- El umbral `min_frequency=2` sobre un corpus de 39,8 millones de caracteres puede dejar terminos raros, nombres propios o jerga fuera del vocabulario y forzar su segmentacion en bytes.
- La regla de apostrofo es una decision de diseno que no comparten otros tokenizadores; mezclarla con modelos preentrenados con otro esquema de segmentacion degrada la coherencia de los embeddings y requiere reentrenamiento o ajuste de la capa de embeddings.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado en la misma fecha que la ficha: no hay evidencia de uso en produccion ni de validacion por terceros.
- Riesgo de alucinacion: no aplica directamente al tokenizador, pero si al modelo que lo utilice; el tokenizador no filtra ni evalua el contenido generado.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y manteniendo el aviso de licencia; no incluye garantias.

## Enlaces

- Hugging Face: https://huggingface.co/Beyzabaysall/by-tr-tokenizer-128k
- Dataset BellaTurca / OzenliDerlem: https://huggingface.co/datasets/turkish-nlp-suite/BellaTurca
- Dataset ForumSohbetleri: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset TR-News: https://huggingface.co/datasets/batubayk/TR-News
- Dataset Yargitay kararlari: https://huggingface.co/datasets/altaidevorg/yargitay-karar-data-raw
- Dataset DergiPark: https://huggingface.co/datasets/musapeker/dergipark-tr-en-abstracts
- Dataset masallar: https://huggingface.co/datasets/umutphp/masallar
- Dataset OpenSubtitles v2024 (TR): https://huggingface.co/datasets/alamios/OpenSubtitles-v2024
