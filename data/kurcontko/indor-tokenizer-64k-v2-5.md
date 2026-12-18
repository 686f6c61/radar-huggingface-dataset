# kurcontko/indor-tokenizer-64k-v2.5

## Resumen

Indor Tokenizer 64K V2.5 es un tokenizador de tipo Unigram con un vocabulario de 65 536 tokens, publicado por el usuario kurcontko en Hugging Face. No es un modelo de lenguaje completo, sino el componente de tokenizacion disenado para entrenar o servir modelos que trabajen con texto en polaco e ingles, codigo fuente, JSON y llamadas a funciones (function calling). Su relevancia radica en que cubre de forma conjunta dos dominios que los tokenizadores genericos suelen tratar de forma suboptima: el polaco (idioma con abundante morfologia y caracteres diacriticos) y las estructuras serializadas tipicas de la integracion de agentes.

El tokenizador se distribuye bajo licencia Apache 2.0 y es compatible con la libreria `transformers` mediante `AutoTokenizer`. La model card incluye un ejemplo de codificacion de una cadena JSON con caracteres polacos, lo que sugiere que el vocabulario fue construido para preservar la eficiencia en la tokenizacion de texto polaco y de payloads estructurados.

Al tratarse de un tokenizador y no de un modelo generativo, no dispone de parametros, ventana de contexto ni capacidades de inferencia propias; estas dependen del modelo al que se acople. La informacion disponible es escasa y no incluye detalles sobre el corpus de entrenamiento, el algoritmo de construccion ni evaluaciones comparativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Vocabulario y ficheros de tokenizacion de `transformers` (no disponible el detalle exacto de ficheros) |

Datos adicionales de la ficha de Hugging Face: tamano de vocabulario de 65 536 tokens, libreria `transformers`, pipeline no disponible, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 18 de diciembre de 2026.

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram, un modelo probabilistico de segmentacion que asigna probabilidades a cada token y selecciona la segmentacion mas probable para una secuencia de entrada. A diferencia de BPE, Unigram permite podar el vocabulario inicial para quedarse con los tokens mas informativos, lo que facilita ajustar el tamano final del vocabulario (en este caso, 65 536 tokens).

Segun las etiquetas y la descripcion de la model card, el vocabulario esta orientado a cuatro dominios: texto en polaco, texto en ingles, codigo fuente y JSON, con enfasis en llamadas a herramientas (function calling). La model card menciona un mapa de identificadores heredado de la version V2.4c (`id_map.json`) y cuatro entradas procedentes de "pOnczka v1" (`build.json`), lo que indica una evolucion iterativa del tokenizador con compatibilidad parcial de IDs entre versiones. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de normalizacion o pre-tokenizacion especificas.

## Capacidades

- Tokenizacion de texto en polaco e ingles con un vocabulario de 65 536 tokens.
- Tokenizacion de codigo fuente y de estructuras JSON, orientada a preservar la eficiencia en payloads serializados.
- Soporte especifico para llamadas a funciones (function calling), segun las etiquetas del repositorio.
- Compatibilidad con la API `AutoTokenizer` de `transformers`, incluyendo `encode` con `add_special_tokens=False`.
- Mapa de identificadores (`id_map.json`) para traducir IDs entre la version V2.4c y la V2.5.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, vision, tool calling por si mismo ni agentes. Esas capacidades dependen del modelo de lenguaje al que se acople.

## Casos de uso

- Entrenamiento de modelos de lenguaje para polaco e ingles: el tokenizador puede usarse como base para preentrenar o afinar modelos que necesiten un vocabulario equilibrado entre ambos idiomas, con 65 536 tokens que reducen la fragmentacion de palabras polacas con diacriticos.
- Integracion de agentes con function calling: al incluir tokens optimizados para JSON y llamadas a herramientas, reduce el numero de tokens necesarios para representar payloads de herramientas, lo que disminuye el coste y la latencia en pipelines de agentes.
- Generacion de codigo en produccion: su cobertura de codigo fuente permite tokenizar repositorios y prompts de programacion con mayor eficiencia que tokenizadores entrenados solo con texto natural.
- Procesamiento de APIs y microservicios: en escenarios donde el modelo recibe y emite JSON de forma constante, el tokenizador evita la fragmentacion excesiva de claves y valores, mejorando la consistencia de la salida.
- Migracion entre versiones del tokenizador: el mapa de IDs (`id_map.json`) permite reutilizar checkpoints o datasets tokenizados con V2.4c al pasar a V2.5, reduciendo el coste de re-tokenizacion.
- Analisis de texto polaco en entornos de investigacion: para tareas de clasificacion, extraccion de entidades o analisis morfologico en polaco, el vocabulario Unigram ofrece una segmentacion probabilistica adecuada para modelos encoder.
- Evaluacion comparativa de tokenizadores: puede servir como referencia en estudios sobre eficiencia de tokenizacion multilingue (polaco/ingles) y de dominios estructurados (JSON, codigo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizador, las metricas relevantes serian la tasa de compresion (tokens por caracter o por palabra) en polaco, ingles, codigo y JSON, asi como el porcentaje de tokens fuera de vocabulario; ninguno de estos datos aparece en la model card ni en la ficha de Hugging Face.

## Requisitos de hardware

- VRAM para inferencia: no aplica directamente; un tokenizador Unigram con 65 536 tokens ocupa del orden de unos pocos megabytes en memoria (vocabulario y probabilidades), aunque no se proporciona el tamano exacto de los ficheros.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta tipicamente en CPU.
- Cabe en cualquier consumer GPU: si, aunque no es necesario GPU para tokenizar.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y en general cualquier runtime que cargue tokenizadores compatibles con Hugging Face (por ejemplo, `tokenizers` de Hugging Face, vLLM, TGI o llama.cpp si el modelo asociado lo soporta). No se dispone de confirmacion especifica para cada runtime.
- Latencia y throughput: no disponibles. Dependen del hardware, del tamano del texto y de la implementacion (Rust `tokenizers` frente a Python).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de caracteristicas detalladas de tokenizadores comparables en la informacion proporcionada. Como referencia estructural, se puede comparar con tokenizadores multilingues de vocabulario similar (por ejemplo, los usados por familias de modelos abiertos con vocabularios de 64K-65K tokens), pero no hay datos en la ficha que permitan una comparacion cuantitativa rigurosa.

| Tokenizador | Vocabulario | Idiomas | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Indor Tokenizer 64K V2.5 | 65 536 | pl, en | Apache 2.0 | no disponible |
| Alternativas multilingues de ~64K-65K tokens | ~64K-65K | multilingue | variable | no disponible en esta ficha |

## Limitaciones y advertencias

- Al ser un tokenizador, no genera texto ni razona; cualquier capacidad de inferencia depende del modelo al que se acople.
- La cobertura linguistica declarada se limita a polaco e ingles; no hay evidencia de soporte para otros idiomas.
- No se documenta el corpus de entrenamiento ni el metodo de construccion del vocabulario, lo que dificulta evaluar sesgos o cobertura real.
- La model card esta redactada principalmente en polaco y es muy breve; faltan detalles sobre ficheros, normalizacion y compatibilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La compatibilidad de IDs con V2.4c es parcial (se menciona un mapa de IDs y cuatro entradas de "pOnczka v1"), por lo que no debe asumirse compatibilidad total entre versiones.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo asociado y los datos de entrenamiento del tokenizador cumplan con las condiciones de atribucion.
- No se dispone de datos sobre el comportamiento del tokenizador con caracteres fuera del alfabeto latino extendido, emojis o codigos de programacion exotico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.5
- Mapa de IDs (V2.4c): https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.5/blob/main/id_map.json
- Fichero de construccion (pOnczka v1): https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.5/blob/main/build.json
- Licencia Apache 2.0: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.5/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
