# kurcontko/tokenizer-128k-pl-en-kod-v2

## Resumen

`kurcontko/tokenizer-128k-pl-en-kod-v2` es un tokenizador de tipo Unigram desarrollado por el usuario kurcontko, no un modelo de lenguaje completo. Su funcion es convertir texto UTF-8 en secuencias de identificadores para alimentar modelos de lenguaje, con un vocabulario de 131 072 entradas disenado especificamente para polaco, ingles y codigo fuente. Conserva los espacios en blanco, la indentacion y la forma Unicode original del texto de entrada.

El tokenizador resulta relevante para quienes entrenan o ajustan modelos en polaco e ingles con presencia de codigo, ya que un vocabulario de este tamano y una tokenizacion que preserva la estructura del codigo reducen el numero de tokens necesarios para representar indentacion y caracteres diacriticos del polaco. Incluye tres tokens especiales: `<|endoftext|>` (ID 0), `<|beginoftext|>` (ID 1) y `<|pad|>` (ID 2).

La informacion disponible es limitada: no se especifican datos de entrenamiento del vocabulario, licencia, ni resultados de evaluacion. Se distribuye como un unico archivo `tokenizer.json` compatible con la libreria `tokenizers` y con `AutoTokenizer` de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica; es un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | polaco (pl), ingles (en) y codigo fuente |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (compatible con `tokenizers.Tokenizer.from_file` y `AutoTokenizer`) |
| Vocabulario | 131 072 entradas |
| Tokens especiales | `<|endoftext|>` (0), `<|beginoftext|>` (1), `<|pad|>` (2) |
| SHA-256 de `tokenizer.json` | `23f9c9478b74256f79d40359dcfbd6a0eb45db500ef55a4c0e27c26f1ad08323` |

## Arquitectura y entrenamiento

El tokenizador emplea el algoritmo Unigram, un modelo probabilistico de segmentacion que selecciona la secuencia de subtokens mas probable segun las frecuencias aprendidas durante la construccion del vocabulario. A diferencia de BPE, Unigram parte de un vocabulario grande y lo poda iterativamente, lo que suele producir segmentaciones mas estables en lenguas con morfologia rica como el polaco.

La model card no detalla el corpus de entrenamiento, el numero de documentos, la proporcion entre polaco, ingles y codigo, ni el proceso de construccion del vocabulario. Tampoco se documenta si se aplicaron normalizaciones Unicode o reglas de pre-tokenizacion especificas. Lo unico verificable es que la decodificacion es reversible: el ejemplo de la model card comprueba que `tok.decode(tok.encode(text)) == text` para una cadena con diacriticos polacos, tabuladores y comillas, lo que confirma que se preservan espacios, indentacion y forma Unicode.

## Capacidades

- Segmentacion de texto en polaco con manejo correcto de caracteres diacriticos (ą, ć, ę, ł, ń, ó, ś, ź, ż).
- Segmentacion de texto en ingles.
- Tokenizacion de codigo fuente preservando indentacion con tabuladores y espacios.
- Codificacion y decodificacion reversibles sobre texto UTF-8 sin perdida de formato.
- Gestion de tokens especiales de inicio, fin y relleno de secuencia.
- No realiza generacion de texto, razonamiento, tool calling ni ninguna tarea de inferencia: es exclusivamente un componente de preprocesamiento.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero en polaco e ingles: el vocabulario de 131 072 entradas ofrece granularidad suficiente para reducir la longitud media de las secuencias y, con ello, el coste computacional del entrenamiento.
- Fine-tuning de modelos existentes con nuevo vocabulario: util cuando se quiere adaptar un modelo base a polaco manteniendo cobertura de ingles y codigo en el mismo tokenizador.
- Preprocesamiento de repositorios de codigo: al preservar tabuladores e indentacion, es adecuado para pipelines que tokenizan ficheros fuente sin perder la estructura visual del codigo.
- Analisis de corpus mixtos polaco-ingles: permite procesar documentacion tecnica bilingue con un unico vocabulario, simplificando el pipeline.
- Construccion de datasets tokenizados para investigacion en PLN: la reversibilidad verificada facilita tareas de reconstruccion y auditoria de datos.
- Integracion en pipelines de `transformers` y `tokenizers`: se carga con `AutoTokenizer.from_pretrained` o directamente con `Tokenizer.from_file`, lo que facilita su uso en scripts existentes.
- Evaluacion comparativa de tokenizadores: sirve como referencia para medir la eficiencia de compresion de otros tokenizadores en polaco e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; un tokenizador no requiere GPU para funcionar.
- CPU: el proceso de tokenizacion se ejecuta en CPU y el consumo de memoria es minimo (un vocabulario de 131 072 entradas ocupa del orden de decenas de MB en RAM).
- GPU: no requiere GPU; puede ejecutarse en cualquier maquina que soporte la libreria `tokenizers` de Hugging Face.
- Despliegue: se integra en cualquier framework que use `tokenizers` (Transformers, vLLM, TGI, llama.cpp mediante conversion a formato compatible), pero la conversion a GGUF u otros formatos requiere herramientas adicionales no documentadas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Algoritmo | Licencia |
|---|---|---|---|---|
| kurcontko/tokenizer-128k-pl-en-kod-v2 | 131 072 | pl, en, codigo | Unigram | no disponible |
| Tokenizadores de Llama 3 | 128 256 | multilingue | BPE | Llama 3 Community License |
| Tokenizador de GPT-4 (cl100k_base) | 100 277 | multilingue | BPE | propietaria |
| Tokenizador de Mistral | 32 000 | multilingue | BPE | Apache 2.0 |

La comparativa es orientativa: los tokenizadores de Llama 3 y GPT-4 cubren mas idiomas, mientras que este se centra en polaco, ingles y codigo. No se dispone de datos de compresion (tokens por palabra) para comparar la eficiencia real.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni realiza inferencia; solo tokeniza.
- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial sin contactar con el autor.
- No se documenta el corpus de entrenamiento ni la distribucion de idiomas, lo que impide evaluar sesgos de cobertura.
- El soporte de idiomas se limita a polaco e ingles; otros idiomas pueden tokenizarse de forma ineficiente.
- No hay garantia de compatibilidad con modelos preentrenados existentes: usar este tokenizador requiere entrenar o ajustar un modelo desde cero o reemplazar el vocabulario.
- El SHA-256 del archivo esta publicado, lo que permite verificar integridad, pero no se ofrece informacion sobre versionado o cambios futuros.
- El numero de descargas es 0 y el de likes es 1, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kurcontko/tokenizer-128k-pl-en-kod-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
