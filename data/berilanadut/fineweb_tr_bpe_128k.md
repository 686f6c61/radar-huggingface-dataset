# berilanadut/fineweb_tr_bpe_128k

## Resumen

`berilanadut/fineweb_tr_bpe_128k` no es un modelo de lenguaje, sino un tokenizador Byte-Level BPE entrenado especificamente sobre texto en turco. Lo publica el usuario berilanadut en Hugging Face y su proposito es ofrecer un vocabulario de 128.000 tokens optimizado para turco, un idioma que suele quedar mal cubierto en tokenizadores multilingues genericos.

El tokenizador se entrena con 50.000 documentos del config `tur_Latn` del dataset FineWeb-2, con una frecuencia minima de fusion BPE de 2. El autor reporta una fertility de 1,4251 tokens por palabra y 5,37 caracteres por token sobre un conjunto de evaluacion de 2.000 documentos, lo que indica una compresion razonablemente eficiente para turco.

Es relevante para quienes entrenan modelos de lenguaje en turco o construyen pipelines de procesamiento de texto turco, porque permite reducir la longitud de las secuencias y, con ello, el coste computacional de entrenamiento e inferencia. No incluye pesos de modelo: solo los ficheros del tokenizador y metadatos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica: tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | Turco (tr) |
| Licencia | no disponible |
| Formato de pesos | Ficheros de tokenizador compatibles con `transformers` (no safetensors ni GGUF) |
| Tamano de vocabulario | 128.000 tokens |
| Dataset de entrenamiento | HuggingFaceFW/fineweb-2, config `tur_Latn`, split `train`, columna `text` |
| Documentos de entrenamiento | 50.000 |
| Documentos de evaluacion | 2.000 |
| Frecuencia minima de fusion BPE | 2 |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE, una variante de BPE que opera sobre bytes en lugar de caracteres Unicode. Esto garantiza cobertura de cualquier secuencia de bytes y evita tokens desconocidos (UNK), algo especialmente util en turco, donde las terminaciones aglutinantes y los caracteres especiales (ç, ğ, ı, ö, ş, ü) generan mucha variabilidad morfologica.

El entrenamiento se realizo sobre los primeros 50.000 registros del config `tur_Latn` de FineWeb-2, con un vocabulario objetivo de 128.000 tokens y una frecuencia minima de fusion de 2. Los 2.000 registros siguientes se reservaron para evaluacion. El autor no documenta tecnicas adicionales como normalizacion Unicode, pre-tokenizacion especifica o tratamiento de espacios, mas alla de lo que implica el esquema Byte-Level BPE estandar de `transformers`.

## Capacidades

- Tokenizacion y detokenizacion de texto en turco con vocabulario de 128.000 tokens.
- Cobertura completa de bytes, sin tokens desconocidos.
- Compatible con la libreria `transformers` mediante `AutoTokenizer`.
- Integrable en pipelines de entrenamiento e inferencia de modelos de lenguaje en turco.
- No realiza generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un componente de preprocesamiento.
- No soporta tool calling, agentes ni modos de razonamiento.
- Capacidad multilingue limitada al turco como idioma objetivo de entrenamiento.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco: usar este tokenizador como componente de tokenizacion en un LLM entrenado desde cero o en ajuste fino, reduciendo la longitud media de las secuencias gracias a la fertility de 1,4251 tokens por palabra.
- Reduccion de coste de inferencia en produccion: al comprimir mas texto turco por token (5,37 caracteres por token), se reduce el numero de tokens procesados por peticion y, con ello, el coste de GPU y la latencia en servicios de generacion de texto en turco.
- Clasificacion de documentos turcos: tokenizar articulos, noticias o resenas antes de pasarlos a un modelo de clasificacion, con un vocabulario amplio que captura morfologia aglutinante.
- Busqueda y recuperacion (RAG) en turco: indexar y trocear documentos turcos con un tokenizador adaptado al idioma mejora la coherencia de los chunks y la calidad de las representaciones.
- Analisis de datos de redes sociales y foros turcos: procesar texto informal con caracteres turcos y variantes ortograficas sin perder informacion por tokens desconocidos.
- Investigacion comparativa de tokenizadores: el autor publica resultados de 18 tokenizadores, por lo que este repositorio sirve como referencia reproducible para comparar eficiencia de tokenizacion en turco.
- Construccion de datasets tokenizados: preprocesar corpus turcos antes de almacenarlos en formato tokenizado para entrenamiento distribuido.

## Benchmarks y rendimiento

El autor publica metricas de eficiencia de tokenizacion sobre un conjunto de evaluacion de 2.000 documentos (770.088 palabras separadas por espacios):

| Metrica | Valor |
|---|---|
| Fertility (tokens por palabra) | 1,4251 |
| Tokens por 1.000 palabras | 1.425 |
| Caracteres por token | 5,37 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que este repositorio no contiene pesos de modelo.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU con un consumo de memoria minimo (del orden de decenas de MB para el vocabulario de 128.000 tokens).
- GPU recomendadas: no aplica.
- Cabe en cualquier consumer GPU y en cualquier CPU: el coste es despreciable.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`) en Python; tambien puede portarse a otros entornos que consuman tokenizadores BPE (por ejemplo, `tokenizers` de Hugging Face). No aplica vLLM, llama.cpp, Ollama ni TGI como servidores de modelo, aunque el tokenizador puede integrarse en pipelines que usen esas herramientas.
- Latencia y throughput: no se han publicado mediciones especificas; al ser un tokenizador BPE en CPU, la latencia por documento es del orden de microsegundos a milisegundos segun la longitud del texto.

## Comparativa con modelos similares

No se dispone de datos de otros tokenizadores en la informacion proporcionada para construir una comparativa con cifras verificables. El autor enlaza un repositorio con resultados comparativos de 18 tokenizadores, pero esos numeros no se incluyen en la ficha.

| Aspecto | fineweb_tr_bpe_128k | Alternativas |
|---|---|---|
| Tipo | Tokenizador Byte-Level BPE | no disponible |
| Vocabulario | 128.000 | no disponible |
| Idioma objetivo | Turco | no disponible |
| Licencia | no disponible | no disponible |
| Rendimiento | Fertility 1,4251 | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza tareas cognitivas; solo tokeniza.
- La evaluacion se limita a 2.000 documentos de FineWeb-2; el propio autor advierte que el rendimiento en otros tipos de texto (informal, tecnico, dominios especializados) no queda representado por estas cifras.
- No se han medido duplicados cercanos en el conjunto de evaluacion, lo que podria inflar ligeramente las metricas de eficiencia.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial debe verificarse antes de adoptarlo en produccion.
- El vocabulario de 128.000 tokens es grande: incrementa el tamano de la matriz de embeddings en modelos que lo usen, con el consiguiente coste de memoria y parametros.
- El entrenamiento se realizo sobre 50.000 documentos, un volumen moderado; tokenizadores entrenados con corpus mas amplios podrian ofrecer mejor cobertura de dominios especificos.
- Solo cubre turco; no esta disenado para texto multilingue.
- No se documentan detalles de normalizacion Unicode ni de pre-tokenizacion, lo que puede afectar a la reproducibilidad exacta en entornos distintos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/berilanadut/fineweb_tr_bpe_128k
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Notebook de entrenamiento del tokenizador: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri/blob/main/notebooks/01_fineweb_tr_bpe_32k_64k_128k.ipynb
- Repositorio de experimentos con 18 tokenizadores: https://huggingface.co/berilanadut/turkce-bpe-tokenizer-deneyleri
- Metadatos de la experimentacion: https://huggingface.co/berilanadut/fineweb_tr_bpe_128k/blob/main/metadata.json
