# adnaneahr/darija-tokenizer

## Resumen

`adnaneahr/darija-tokenizer` es un repositorio de Hugging Face que contiene los ficheros de un tokenizador para dariya marroquí (el árabe dialectal de Marruecos), no un modelo de lenguaje entrenado. El autor, `adnaneahr`, lo publica junto con un notebook de entrenamiento y remite a un repositorio de GitHub (`Orange-Translation-EnglishToDarija-Model`) como origen de la revisión. La model card es explícita: es un tokenizador, no un traductor entrenado, y el corpus paralelo se distribuye por separado.

Su relevancia es acotada pero real: el dariya marroquí está poco cubierto por los tokenizadores multilingües habituales, que suelen fragmentar en exceso el árabe dialectal y el código mezclado con francés o latín. Un tokenizador específico reduce la longitud de secuencia y mejora la eficiencia de entrenamiento e inferencia en tareas de traducción inglés-dariya. El repositorio no declara arquitectura de modelo, parámetros, contexto, licencia ni idiomas soportados más allá de lo que indica el propio nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador (no es un modelo de lenguaje; tipo concreto no disponible) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Dariya marroquí e inglés (según el nombre y la model card; no declarado en metadatos) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizador cargables con `AutoTokenizer.from_pretrained`; formato exacto no disponible |

## Arquitectura y entrenamiento

El repositorio contiene únicamente artefactos de tokenización y un notebook de entrenamiento, según la model card. No se especifica el algoritmo de tokenización (BPE, SentencePiece, Unigram u otro), ni el tamaño de vocabulario, ni el corpus utilizado para entrenarlo. La model card indica que el corpus paralelo se distribuye de forma separada y que los outputs del notebook y los metadatos de ejecución se han omitido cuando aplicaba, remitiendo a un fichero `SHA256SUMS` para comprobaciones de integridad.

La referencia de origen es una revisión concreta del repositorio de GitHub `Adnane-Ahroum/Orange-Translation-EnglishToDarija-Model` (commit `8c1b7a815641377fcfdfb90414647b83a1db34ce`). No hay información sobre si el tokenizador se entrenó desde cero o adaptando un tokenizador existente, ni sobre el número de tokens de entrenamiento.

## Capacidades

- Tokenización y detokenización de texto en dariya marroquí e inglés.
- Segmentación de texto mixto árabe dialectal y caracteres latinos, presumiblemente orientada a tareas de traducción inglés-dariya.
- Carga local mediante `AutoTokenizer.from_pretrained` apuntando a la carpeta descargada.
- No incluye generación de texto, razonamiento, código, matemáticas ni visión: es un tokenizador, no un modelo generativo.
- No hay soporte de tool calling, agentes ni modo de razonamiento.
- No se declaran capacidades multilingües adicionales más allá del par inglés-dariya.

## Casos de uso

- Preprocesado de corpus paralelos inglés-dariya: el tokenizador se usaría para convertir pares de frases en secuencias de IDs antes de entrenar un modelo de traducción automática, reduciendo la fragmentación que sufren los tokenizadores multilingües genéricos en árabe dialectal.
- Entrenamiento de modelos seq2seq de traducción: integrándolo como tokenizador del encoder y del decoder en arquitecturas tipo transformer para el par inglés-dariya, aprovechando que el vocabulario está adaptado al dialecto.
- Evaluación de calidad de tokenización: permite medir la ratio de tokens por palabra en dariya frente a tokenizadores estándar (por ejemplo, los de modelos multilingües) para justificar su uso en pipelines de investigación.
- Normalización y análisis de texto dialectal: uso en tareas de conteo, indexación o búsqueda sobre textos en dariya, donde un vocabulario específico mejora la cobertura léxica.
- Integración en pipelines de NLP para redes sociales marroquíes: el texto en dariya suele mezclar árabe y latín; un tokenizador dedicado facilita el preprocesado previo a clasificación de sentimiento o detección de temas.
- Reproducibilidad de experimentos: el repositorio incluye el notebook de entrenamiento y el fichero `SHA256SUMS`, lo que permite reproducir la construcción del tokenizador y verificar la integridad de los ficheros en un entorno de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia de un modelo generativo; un tokenizador se ejecuta en CPU con consumo de memoria mínimo (del orden de megabytes, dependiendo del tamaño del vocabulario, que no se declara).
- GPU recomendadas: no aplica para uso del tokenizador; para el entrenamiento del modelo de traducción asociado no hay datos en la información proporcionada.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin GPU.
- Opciones de despliegue: carga local con `transformers` (`AutoTokenizer.from_pretrained` sobre la carpeta descargada). No se indica compatibilidad con llama.cpp, vLLM, Ollama ni TGI, que no aplican a un tokenizador aislado.
- Latencia y throughput: no disponibles; dependen del tamaño del vocabulario y del volumen de texto, datos no publicados.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, los tokenizadores de modelos multilingües generalistas (por ejemplo, los de familias como mBERT o XLM-R) cubren árabe estándar pero no están adaptados específicamente al dariya marroquí; no obstante, no se aportan métricas que permitan una comparación cuantitativa.

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `adnaneahr/darija-tokenizer` | Tokenizador | Dariya marroquí e inglés | No disponible | Hugging Face |
| Tokenizadores multilingües genéricos | Tokenizador | Multilingüe (árabe estándar) | Variable | Hugging Face |
| Modelos de traducción inglés-dariya | Modelo generativo | Inglés-dariya | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de traducción ni un modelo de lenguaje: no genera texto ni traduce por sí solo. La model card lo advierte de forma explícita.
- La licencia no está declarada, por lo que el uso comercial queda sin cobertura legal clara hasta que el autor la especifique.
- No se declara el algoritmo de tokenización, el tamaño de vocabulario ni el corpus de entrenamiento, lo que dificulta evaluar su cobertura léxica.
- El corpus paralelo asociado se distribuye por separado; el repositorio no lo incluye.
- Sin descargas ni likes registrados y con fecha de creación reciente en los metadatos, no hay evidencia de uso o validación por parte de la comunidad.
- Riesgo de sesgo y de cobertura desigual según la variante regional del dariya y el grado de mezcla con francés o latín, aunque no hay datos publicados al respecto.
- No se han publicado benchmarks que permitan comparar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/adnaneahr/darija-tokenizer
- Repositorio de origen (revisión citada): https://github.com/Adnane-Ahroum/Orange-Translation-EnglishToDarija-Model/tree/8c1b7a815641377fcfdfb90414647b83a1db34ce
