# kurcontko/indor-tokenizer-64k-v2.4c

## Resumen

Indor Tokenizer 64K V2.4c es un tokenizador de tipo Unigram con un vocabulario de 65 536 posiciones disenado especificamente para polaco, ingles y codigo fuente. Lo desarrolla el usuario kurcontko y se distribuye como un artefacto independiente dentro del ecosistema Transformers, no como un modelo de lenguaje completo. Su proposito es servir de capa de tokenizacion para entrenar o adaptar modelos que trabajen con esos tres dominios, reduciendo el numero de tokens necesarios para representar el mismo texto.

La version V2.4c es una revision incremental de la familia Indor 64K: conserva 56 807 identificadores de la V2.3, lo que permite migrar matrices de embeddings y cabezas de salida sin reinicializar la mayor parte del vocabulario. Segun la model card, con pesos iguales por dominio necesita de media un 1,85 % menos de tokens que Indor 64K V2.3 y un 15,05 % menos que Slayer v9.2 64K sobre un corpus de evaluacion de 1 512 documentos.

Su relevancia actual es practica: para modelos entrenados desde cero o ajustados en polaco e ingles con mucho codigo, un tokenizador mas eficiente reduce coste de entrenamiento, longitud efectiva de secuencia y latencia de inferencia. Se publica bajo licencia Apache 2.0 y con un mapa de identificadores para facilitar la migracion desde versiones anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (SentencePiece-style) |
| Parametros totales | no disponible (no es un modelo de lenguaje; 65 536 entradas de vocabulario) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (artefacto de tokenizacion) |
| Idiomas soportados | polaco (pl), ingles (en) y codigo fuente |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json de Hugging Face Transformers; enkoder C opcional (libindor.so) |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram, habitual en SentencePiece, con un vocabulario de 65 536 entradas. La model card no detalla el corpus de entrenamiento ni el numero de tokens procesados; unicamente describe el conjunto de evaluacion: 1 512 documentos compuestos por 448 textos en polaco, 480 en ingles y 584 archivos de codigo, agrupados en 17 bloques para comparar sumas de tokens.

La innovacion principal de la version V2.4c es la compatibilidad hacia atras: 56 807 identificadores se mantienen identicos a la V2.3 y 62 464 fragmentos son comunes con la V2.3g, de modo que solo 8 729 posiciones requieren inicializacion nueva. Se incluye un archivo `id_map.json` que asigna cada identificador antiguo a su nuevo indice o a `null` si el fragmento se elimino. Ademas, el repositorio ofrece un enkoder en C compilable (`indor_fast.py --build ./libindor.so`) que, segun el autor, produjo identificadores identicos a los de Hugging Face en 93 534 casos. El SHA-256 del `tokenizer.json` es `df878be52e100e24cf7c7b461f3930413bfad7b9c7126b270b47e7b0baab31b7`.

## Capacidades

- Tokenizacion de texto en polaco e ingles con cobertura de caracteres diacriticos polacos (por ejemplo, Ł, ó, ń).
- Tokenizacion de codigo fuente, con mejoras de compresion notables frente a Slayer v9.2 64K (24,26 % menos tokens en el dominio de codigo).
- Manejo de tokens especiales literales mediante `split_special_tokens=True`, permitiendo tratar cadenas como `<|pad|>` como texto crudo.
- Identificadores especiales definidos: `eos_token_id=0`, `bos_token_id=1`, `pad_token_id=2`.
- Round-trip garantizado en la model card: `decode(encode(text)) == text` para el ejemplo proporcionado.
- Enkoder C opcional para procesamiento por lotes de alta velocidad.
- No es un modelo generativo: no realiza razonamiento, tool calling, agentes ni vision.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero en polaco e ingles: el tokenizador reduce la longitud media de secuencia un 1,85 % frente a Indor V2.3, lo que se traduce en menos pasos de entrenamiento y menor coste computacional por epoch.
- Adaptacion de modelos existentes con vocabulario propio: el mapa de identificadores permite reutilizar 56 807 filas de embeddings y de la cabeza de salida, reduciendo el coste de inicializacion y el riesgo de degradacion.
- Preprocesado de corpus mixtos de texto y codigo: al cubrir los tres dominios con pesos equilibrados, es adecuado para pipelines que ingieren repositorios y documentacion tecnica en polaco e ingles.
- Indexacion y busqueda semantica: un tokenizador mas eficiente permite empaquetar mas documentos por ventana de contexto en sistemas de recuperacion (RAG) sobre documentacion tecnica bilingue.
- Analisis de codigo estatico asistido por modelos: la compresion un 24,26 % superior en codigo frente a Slayer v9.2 64K reduce el numero de tokens por archivo, lo que facilita procesar repositorios grandes en una sola pasada.
- Procesamiento por lotes de alta velocidad: el enkoder C opcional permite tokenizar grandes volumenes de documentos sin depender del runtime de Python, util en pipelines de datos offline.
- Investigacion en tokenizacion multilingue: sirve como linea base reproducible para comparar estrategias de vocabulario en contextos eslavo-germanicos.

## Benchmarks y rendimiento

La model card unicamente publica metricas de compresion de tokens sobre 1 512 documentos (448 polacos, 480 ingleses, 584 de codigo), con pesos iguales por dominio:

| Oszczednosc względem | Polaco | Ingles | Codigo | Media |
|---|---:|---:|---:|---:|
| Indor V2.3 64K | 2,61 % | 1,13 % | 1,80 % | 1,85 % |
| Slayer v9.2 64K | 10,75 % | 10,13 % | 24,26 % | 15,05 % |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el artefacto no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo; el tokenizador ocupa unos pocos MB en memoria y el enkoder C es una biblioteca nativa de bajo consumo.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabe en cualquier consumer GPU y en CPU sin requisitos especiales.
- Opciones de despliegue: Transformers (`AutoTokenizer`), enkoder C propio (`libindor.so`) y cualquier pipeline que cargue `tokenizer.json`.
- Latencia y throughput estimados: no disponibles de forma cuantitativa; el autor reporta coincidencia de identificadores entre el enkoder C y Hugging Face en 93 534 casos, sin cifras de velocidad.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Licencia | Compresion relativa |
|---|---:|---|---|---|
| Indor 64K V2.4c | 65 536 | pl, en, codigo | Apache 2.0 | linea base (mejora 1,85 % sobre V2.3) |
| Indor 64K V2.3 | 65 536 | pl, en, codigo | Apache 2.0 | 1,85 % mas tokens que V2.4c |
| Slayer v9.2 64K | 65 536 | pl, en, codigo | no disponible | 15,05 % mas tokens que V2.4c |
| Indor 128K V2.4c | 131 072 | pl, en, codigo | Apache 2.0 | variante de mayor vocabulario, no comparable directamente |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; su unica funcion es la tokenizacion.
- Cobertura linguistica limitada a polaco, ingles y codigo; otros idiomas pueden fragmentarse de forma ineficiente.
- El acceso al repositorio requiere cuenta autenticada segun la model card (`token=True`), lo que condiciona su uso en entornos automatizados.
- La migracion desde V2.3 exige inicializar 8 729 posiciones nuevas; un mal uso del `id_map.json` puede corromper embeddings existentes.
- El enkoder C solo se ha verificado en macOS ARM64; su portabilidad a otras plataformas no esta documentada.
- No se publican datos sobre sesgos, ya que el artefacto no produce contenido; los sesgos dependeran del modelo que lo utilice.
- Riesgo de alucinacion: no aplica directamente al tokenizador, pero si al modelo que lo emplee.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la procedencia del corpus de entrenamiento (no documentada) por posibles implicaciones legales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.4c
- Variante 128K: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.4c
- Licencia: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.4c/blob/main/LICENSE
- Mapa de identificadores: https://huggingface.co/kurcontko/indor-tokenizer-64k-v2.4c/blob/main/id_map.json
