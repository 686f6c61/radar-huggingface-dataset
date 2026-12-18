# kurcontko/indor-tokenizer-128k-v2.8

## Resumen

Indor Tokenizer 128K V2.8 es un tokenizer de tipo Unigram distribuido como repositorio de Hugging Face por el usuario kurcontko, disenado especificamente para polaco e ingles, con enfasis en codigo y JSON, incluyendo llamadas a herramientas (tool calling). No es un modelo de lenguaje completo: el repositorio contiene unicamente el tokenizer y un enkoder opcional compilable en C, sin pesos de modelo ni pipeline asociado.

El vocabulario tiene 131.072 entradas (128K) con identificadores especiales definidos: eos_token_id 0, bos_token_id 1 y pad_token_id 2. El archivo `tokenizer.json` es identico byte a byte al de la variante V2.7 syntax, por lo que mantiene sus reglas de segmentacion, vocabulario e identificadores. Su relevancia radica en ofrecer una tokenizacion optimizada para estructuras JSON y codigo en polaco e ingles, con licencia Apache 2.0 permisiva para uso comercial.

La ficha se centra en las caracteristicas del tokenizer; al no tratarse de un modelo generativo, no hay arquitectura de red neuronal, parametros, contexto de atencion ni benchmarks de rendimiento asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizer Unigram (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: es un tokenizer) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (formato Hugging Face tokenizers); enkoder opcional en C compilable a `indor.so` |
| Tamano de vocabulario | 131.072 entradas |
| Tokens especiales | eos_token_id=0, bos_token_id=1, pad_token_id=2 |
| Libreria | transformers |
| SHA-256 de tokenizer.json | 917e4cd12c20584023d2d32fb47be481f1cb3d79f39da2bf59dbd3433655e58f |

## Arquitectura y entrenamiento

El tokenizer utiliza el algoritmo Unigram, implementado mediante la libreria `tokenizers` de Hugging Face y expuesto a traves de `AutoTokenizer` con `trust_remote_code=False`. El vocabulario cubre polaco, ingles, codigo fuente y JSON, con atencion especifica a las llamadas a herramientas (tool calling), lo que sugiere que el conjunto de entrenamiento del vocabulario incluyo corpus de codigo y estructuras JSON serializadas.

No se dispone de informacion sobre el corpus de entrenamiento del tokenizer (numero de tokens, composicion del dataset, proporciones por idioma o fuente). El repositorio incluye un enkoder opcional escrito en C que se compila con `python indor_fast.py --build ./indor.so`, requiriendo un compilador de C y el paquete Python `tokenizers`. La clase `IndorEncoder` expone el metodo `encode_ordinary(text)`, que trata los tokens especiales como texto literal. El archivo `tokenizer.json` es identico byte a byte al de la variante V2.7 syntax, lo que garantiza compatibilidad de identificadores con datos ya codificados con esa version.

## Capacidades

- Tokenizacion y detokenizacion de texto en polaco e ingles con vocabulario de 131.072 entradas.
- Segmentacion optimizada para codigo fuente y JSON, incluyendo estructuras de llamadas a herramientas.
- Soporte de tokens especiales configurables (bos, eos, pad) con identificadores fijos.
- Parametro `split_special_tokens=True` para preservar como texto literal secuencias que coincidan con tokens especiales (por ejemplo, `<|pad|>`).
- Enkoder opcional en C (`indor_fast`) para tokenizacion rapida con `encode_ordinary`.
- Compatibilidad directa con `AutoTokenizer` de Transformers sin necesidad de codigo remoto.
- No incluye generacion de texto, razonamiento, vision ni capacidades de agente: es exclusivamente un componente de tokenizacion.

## Casos de uso

- Preprocesamiento de corpus polacos para entrenamiento de modelos de lenguaje: el tokenizer permite codificar grandes volumenes de texto en polaco con un vocabulario de 128K, reduciendo la fragmentacion de palabras frente a tokenizers multilingues genericos.
- Serializacion y analisis de JSON en pipelines de datos: al estar optimizado para JSON, produce secuencias mas cortas al codificar objetos como `{"name":"pogoda","arguments":{"city":"Łódź","id":"FX-000123"}}`, lo que reduce el coste computacional en tareas de extraccion estructurada.
- Tokenizacion de llamadas a herramientas en sistemas de function calling: el vocabulario cubre patrones de tool calling, adecuado para entrenar o servir modelos que emiten llamadas estructuradas a funciones.
- Integracion en modelos de codigo para polaco: util como tokenizer base en proyectos de generacion de codigo que necesiten soporte nativo de polaco junto a ingles.
- Verificacion de compatibilidad en migraciones de vocabulario: el SHA-256 publicado y la identidad byte a byte con V2.7 syntax permiten validar que los datos codificados previamente siguen siendo decodificables sin recodificar.
- Despliegue de tokenizacion de baja latencia en entornos con restricciones: el enkoder C opcional (`indor.so`) ofrece una alternativa compilada a la implementacion Python para servicios que requieran throughput elevado.
- Auditoria de tokens especiales en datos de entrenamiento: `split_special_tokens=True` permite tratar secuencias como `<|pad|>` como contenido literal, evitando colisiones en la preparacion de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un tokenizer y no de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K. Tampoco se proporcionan cifras de compresion (tokens por caracter) ni de throughput del enkoder C.

## Requisitos de hardware

- VRAM: no aplica; un tokenizer no requiere GPU para su uso estandar con Transformers.
- CPU: suficiente para la tokenizacion; el enkoder C opcional reduce la latencia en CPU.
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica (no consume VRAM).
- Opciones de despliegue: `AutoTokenizer` de Transformers; enkoder C `indor_fast` compilado con `python indor_fast.py --build ./indor.so`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre otros tokenizers de 128K para polaco e ingles. Como referencia estructural, los tokenizers multilingues de uso comun (por ejemplo, los de familias Llama o Mistral) tambien emplean vocabularios de 32K a 128K, pero no se han publicado aqui cifras de compresion ni comparativas directas con Indor V2.8.

| Tokenizer | Vocabulario | Idiomas | Licencia | Datos comparativos |
|---|---|---|---|---|
| Indor Tokenizer 128K V2.8 | 131.072 | pl, en | Apache 2.0 | no disponible |
| Alternativas multilingues | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza inferencia; solo tokeniza y detokeniza.
- Cobertura linguistica limitada a polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- La compatibilidad de identificadores solo esta garantizada con la variante V2.7 syntax; al migrar desde otro vocabulario es necesario recodificar los documentos y verificar la correspondencia de filas en la matriz de embeddings y la cabeza de salida del modelo.
- El numero de entradas del vocabulario (131.072) no garantiza por si solo compatibilidad de identificadores con otros tokenizers del mismo tamano.
- Los tokens especiales deben gestionarse explicitamente: para texto crudo hay que usar `split_special_tokens=True` y anadir los marcadores de control por separado.
- Los IDs deben almacenarse en `uint32` o un tipo entero de mayor tamano para evitar desbordamientos.
- El acceso al repositorio requiere autenticacion (`hf auth login`) segun la model card, lo que puede limitar su uso en entornos sin credenciales.
- No hay informacion sobre sesgos del vocabulario ni sobre el corpus utilizado para construirlo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantias del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.8
- Licencia Apache 2.0: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2.8/blob/main/LICENSE
