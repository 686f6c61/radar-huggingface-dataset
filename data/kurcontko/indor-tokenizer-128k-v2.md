# kurcontko/indor-tokenizer-128k-v2

## Resumen

Indor Tokenizer 128K v2 es un tokenizador de tipo Unigram desarrollado por el usuario kurcontko y publicado en Hugging Face bajo licencia Apache 2.0. No es un modelo de lenguaje, sino el componente de tokenizacion que convierte texto UTF-8 en secuencias de identificadores enteros y viceversa, disenado especificamente para polaco, ingles y codigo fuente.

Su relevancia radica en que los tokenizadores determinan la eficiencia de un modelo de lenguaje: un vocabulario bien ajustado al polaco reduce el numero de tokens necesarios para representar texto en ese idioma, lo que se traduce directamente en menor coste computacional y mayor longitud efectiva de contexto. El vocabulario declarado tiene 131 072 entradas, una cifra considerable que permite una cobertura amplia de subpalabras en polaco, ingles y construcciones de programacion.

El modelo se distribuye exclusivamente como fichero `tokenizer.json` compatible con la libreria `tokenizers` de Hugging Face y con `AutoTokenizer` de `transformers`. La model card destaca que la codificacion preserva espacios, tabulaciones e indentacion, y que el proceso de encode/decode es reversible sobre texto UTF-8 arbitrario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica; es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (libreria `tokenizers`) |
| Tamano de vocabulario | 131 072 entradas |
| Tokens especiales | `<\|endoftext\|>` (ID 0), `<\|beginoftext\|>` (ID 1), `<\|pad\|>` (ID 2) |
| SHA-256 de `tokenizer.json` | `23f9c9478b74256f79d40359dcfbd6a0eb45db500ef55a4c0e27c26f1ad08323` |

## Arquitectura y entrenamiento

Se trata de un tokenizador Unigram, un modelo probabilistico de segmentacion que asigna una probabilidad a cada pieza del vocabulario y selecciona la segmentacion mas probable para una secuencia de entrada (tipicamente mediante el algoritmo de Viterbi). A diferencia de BPE, Unigram parte de un vocabulario grande y lo poda iterativamente eliminando las piezas menos relevantes segun su impacto en la verosimilitud del corpus de entrenamiento.

La model card no detalla el corpus de entrenamiento, el numero de tokens utilizados, ni el proceso de poda del vocabulario. Tampoco se documenta si se aplico normalizacion Unicode especifica o pre-tokenizacion por expresiones regulares. Lo que si se indica es que el tokenizador codifica texto UTF-8 crudo y conserva espacios, indentacion y la forma Unicode original, lo que sugiere un diseno orientado a preservar la fidelidad del texto de entrada en lugar de normalizarlo agresivamente.

## Capacidades

- Tokenizacion y detokenizacion reversible de texto UTF-8 en polaco, ingles y codigo fuente.
- Preservacion de espacios en blanco, tabulaciones e indentacion, aspecto relevante para el procesamiento de codigo.
- Vocabulario de 131 072 entradas, con cobertura amplia de subpalabras para polaco.
- Tres tokens especiales definidos: fin de texto, inicio de texto y relleno (pad).
- Compatible con `tokenizers.Tokenizer.from_file` y con `transformers.AutoTokenizer.from_pretrained`.
- No incluye capacidades de generacion, razonamiento, vision, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Preprocesamiento de corpus en polaco para entrenar o ajustar modelos de lenguaje: el vocabulario de 131 072 entradas reduce la fragmentacion de palabras polacas en comparacion con tokenizadores disenados solo para ingles, lo que disminuye el numero de tokens por documento y abarata el entrenamiento.
- Analisis de codigo fuente: al preservar indentacion y espacios, el tokenizador es adecuado para pipelines que necesitan reconstruir el codigo original tras la tokenizacion, por ejemplo en tareas de deteccion de clones o analisis estatico.
- Construccion de datasets tokenizados para investigacion en PLN (procesamiento de lenguaje natural) en polaco: permite generar ficheros de indices consistentes con un SHA-256 documentado, lo que facilita la reproducibilidad entre experimentos.
- Integracion en pipelines de inferencia que requieran un tokenizador ligero y determinista: al ser un unico fichero JSON sin pesos neuronales, su despliegue en produccion es trivial y no consume GPU.
- Evaluacion comparativa de tokenizadores: sirve como linea base para medir la eficiencia de compresion (tokens por caracter) frente a otros tokenizadores en polaco e ingles.
- Tokenizacion de prompts en sistemas de recuperacion (RAG) sobre documentacion tecnica bilingue polaco-ingles: el soporte de ambos idiomas y de codigo permite usar el mismo tokenizador para consultas y fragmentos recuperados.
- Validacion de ida y vuelta en pipelines de anonimizacion o censura de texto: la reversibilidad declarada permite tokenizar, aplicar transformaciones sobre IDs y reconstruir el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por caracter o por palabra), comparativas con otros tokenizadores ni evaluaciones de cobertura de vocabulario.

## Requisitos de hardware

- VRAM: no aplica. Un tokenizador Unigram no ejecuta inferencia neuronal; el fichero `tokenizer.json` se carga en memoria RAM.
- GPU recomendadas: no aplica; el proceso es CPU-bound.
- Cabe en cualquier equipo: el unico requisito es memoria RAM suficiente para cargar el vocabulario de 131 072 entradas (del orden de decenas de MB, aunque no se especifica el tamano exacto del fichero).
- Opciones de despliegue: libreria `tokenizers` (Rust/Python), `transformers.AutoTokenizer`, y cualquier runtime que consuma el formato `tokenizer.json` (por ejemplo, `llama.cpp` o `vLLM` si se integra en un modelo que lo use).
- Latencia y throughput: no disponibles. Al ser un tokenizador Unigram con vocabulario grande, el coste por token es mayor que en BPE, pero sigue siendo del orden de microsegundos por token en CPU; no se han publicado mediciones concretas.

## Comparativa con modelos similares

| Tokenizador | Tipo | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indor Tokenizer 128K v2 | Unigram | 131 072 | pl, en | Apache 2.0 | Hugging Face |
| Tokenizador de Llama 3 | BPE | 128 256 | multilingue | Llama 3 Community License | Hugging Face (Meta) |
| Tokenizador de Mistral / Tekken | BPE | 131 072 | multilingue | Apache 2.0 (Tekken) | Hugging Face (Mistral) |
| Tokenizador de GPT-4 (tiktoken cl100k) | BPE | 100 256 | multilingue | MIT (libreria tiktoken) | GitHub (OpenAI) |

La comparativa se limita a caracteristicas estructurales, ya que no hay datos publicados de rendimiento del tokenizador Indor. Frente a los BPE citados, el Indor emplea Unigram, un algoritmo distinto que puede ofrecer segmentaciones mas probables globalmente pero con mayor coste de computo por token. El vocabulario de 131 072 entradas es comparable al de Tekken y superior al de cl100k.

## Limitaciones y advertencias

- Solo cubre polaco e ingles de forma declarada; su comportamiento en otros idiomas (castellano, aleman, etc.) no esta documentado y probablemente fragmente en exceso.
- No se documenta el corpus de entrenamiento ni el metodo de poda del vocabulario, lo que dificulta evaluar sesgos de cobertura (por ejemplo, terminologia tecnica o dialectos del polaco).
- No hay benchmarks publicados de eficiencia de compresion ni comparativas con tokenizadores establecidos, por lo que no se puede afirmar que sea mejor que alternativas como Tekken o el tokenizador de Llama 3 en polaco.
- El modelo tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el autor no ofrece garantias sobre el origen de los datos de entrenamiento del tokenizador.
- La preservacion estricta de espacios y Unicode puede incrementar el numero de tokens en textos con formato irregular en comparacion con tokenizadores que normalizan.
- Al no ser un modelo de lenguaje, no debe esperarse ninguna capacidad de generacion, razonamiento o comprension; su unico proposito es la conversion texto-ID.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2
- Fichero `tokenizer.json` (referenciado en la model card): https://huggingface.co/kurcontko/indor-tokenizer-128k-v2/blob/main/tokenizer.json
- Licencia Apache 2.0 (referenciada en la model card): https://huggingface.co/kurcontko/indor-tokenizer-128k-v2/blob/main/LICENSE
- Documentacion de la libreria `tokenizers`: https://huggingface.co/docs/tokenizers
- Documentacion de `AutoTokenizer`: https://huggingface.co/docs/transformers/main_classes/tokenizer
