# ExtraX1/TinyCyclic-Tokenizer

## Resumen

TinyCyclic Tokenizer es un tokenizador de tipo Byte-Level BPE con un vocabulario de 64.000 tokens, desarrollado por el usuario ExtraX1 como componente del proyecto experimental TinyCyclic, una arquitectura de modelo de lenguaje de aproximadamente 0,4B parametros. No se trata de un modelo generativo, sino de la pieza de tokenizacion que acompana a dicho modelo base, y su interes radica en que esta disenado especificamente para un equilibrio multilingue entre ingles, ruso, chino y codigo Python, algo poco habitual en tokenizadores genericos.

El tokenizador incorpora tokens especiales reservados para el formato de chat ChatML y para el razonamiento en cadena (etiquetas think), lo que lo alinea con las convenciones actuales de modelos conversacionales y de razonamiento. Su compatibilidad declarada con GPT-2, Llama y Qwen sugiere una implementacion estandar de BPE por bytes, lo que facilita su integracion en pipelines existentes.

Es relevante ahora por su caracter de componente abierto y reproducible: el autor publica el script de entrenamiento y describe la composicion del corpus (Wikipedia y CodeParrot), lo que permite auditar y replicar el proceso. No obstante, el proyecto presenta un nivel de madurez bajo, sin descargas ni validacion externa, y con una licencia personalizada poco documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-Level BPE (tokenizador, no modelo generativo) |
| Parametros totales | no disponible (no aplica a un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo que lo use; TinyCyclic-0.4B-Base no especifica) |
| Tipos de cuantizacion | no disponible (no aplica a tokenizadores) |
| Idiomas soportados | Ingles, ruso, chino y codigo Python |
| Licencia | ul-lodl (licencia personalizada, ver LICENSE) |
| Formato de pesos | Ficheros de la libreria `tokenizers` de Hugging Face (tokenizer.json y asociados) |

Especificaciones adicionales del vocabulario:

| Parametro | Valor |
|---|---|
| Tamano del vocabulario | 64.000 tokens |
| Tokens especiales de chat | `<|im_start|>`, `<|im_end|>` |
| Tokens especiales de razonamiento | etiquetas think de apertura y cierre |
| Compatibilidad declarada | GPT-2, Llama, Qwen |
| Script de entrenamiento | train_tokenizer.py (incluido en el repositorio) |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE, una variante de BPE que opera sobre la representacion en bytes de UTF-8 en lugar de sobre caracteres Unicode. Esto garantiza cobertura completa de cualquier secuencia de bytes, incluidos caracteres de idiomas no representados en el corpus, sin necesidad de tokens de fallback. La compatibilidad con GPT-2, Llama y Qwen implica que el pre-tokenizador y las reglas de fusion siguen convenciones ampliamente soportadas por las librerias de inferencia.

Segun la model card, el entrenamiento se realizo con el script train_tokenizer.py sobre una mezcla de cuatro dominios: ingles, ruso y chino a partir de `wikimedia/wikipedia`, y codigo Python a partir de `codeparrot/codeparrot-clean`. No se detalla la proporcion exacta de tokens por dominio ni el numero total de tokens de entrenamiento, por lo que no es posible evaluar el equilibrio real del vocabulario. Tampoco se documentan tecnicas de normalizacion, pre-tokenizacion ni estrategias de muestreo del corpus.

La innovacion principal es la reserva de tokens especiales dedicados a ChatML y a razonamiento, cada uno ocupando exactamente una posicion en el vocabulario, lo que evita fragmentaciones y asegura que los marcadores de control no se mezclen con tokens de contenido. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal, ya que el objeto publicado es unicamente el tokenizador.

## Capacidades

- Tokenizacion y detokenizacion de texto en ingles, ruso, chino y codigo Python con un unico vocabulario de 64.000 tokens.
- Cobertura completa de bytes UTF-8 gracias al esquema Byte-Level BPE, sin tokens desconocidos para caracteres fuera del corpus.
- Soporte nativo de formato de chat ChatML mediante los tokens `<|im_start|>` y `<|im_end|>`.
- Soporte de marcado de razonamiento en cadena mediante las etiquetas think de apertura y cierre.
- Compatible con las librerias `tokenizers` y `transformers` de Hugging Face y con pipelines que esperan convenciones GPT-2, Llama o Qwen.
- No realiza generacion de texto, razonamiento, codigo ni vision por si mismo: es un componente auxiliar de un modelo.
- Capacidades multilingues limitadas a los tres idiomas del corpus mas codigo; otros idiomas se tokenizan a nivel de bytes, con mayor coste en tokens.

## Casos de uso

- Entrenamiento del modelo TinyCyclic-0.4B-Base: el tokenizador es el componente oficial del proyecto, por lo que su uso principal es la tokenizacion de corpus y la inferencia con dicho modelo.
- Investigacion sobre equilibrio multilingue: permite estudiar como se reparte el vocabulario entre ingles, ruso, chino y codigo, util para experimentos de eficiencia de tokenizacion por idioma.
- Prototipado de asistentes conversacionales: los tokens de ChatML permiten construir plantillas de dialogo multi-turno sin ambiguedad en los delimitadores de turno.
- Implementacion de modos de razonamiento: las etiquetas think permiten separar el rastro de razonamiento de la respuesta final en pipelines de agentes.
- Analisis de coste por idioma: al ser Byte-Level BPE, se puede medir la tasa de compresion (caracteres por token) en ruso y chino frente a ingles para estimar costes de contexto.
- Reproduccion de experimentos de tokenizacion: el script train_tokenizer.py permite reentrenar el vocabulario con otras proporciones de corpus y comparar resultados.
- Integracion en herramientas de conteo de tokens o validacion de datos: util para verificar longitudes de secuencia antes de entrenar o desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por caracter o por palabra) por idioma, ni comparaciones con tokenizadores de referencia como los de Llama, Qwen o GPT-2.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica al tokenizador; el consumo es de CPU y memoria RAM, del orden de decenas de megabytes para el vocabulario de 64.000 tokens.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU. Si se usa junto al modelo TinyCyclic-0.4B-Base, este requeriria una GPU con VRAM suficiente para 0,4B parametros (no documentada).
- Cabida en GPU de consumo: el tokenizador no requiere GPU. El modelo asociado de 0,4B cabria previsiblemente en GPUs de consumo con 8 GB o mas, aunque no hay datos oficiales.
- Opciones de despliegue: libreria `tokenizers` de Hugging Face, `transformers`, y cualquier runtime que cargue tokenizer.json (vLLM, TGI, llama.cpp con conversion previa).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas principales | Tokens de chat | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyCyclic Tokenizer | 64.000 | EN, RU, ZH, codigo | ChatML y etiquetas think | ul-lodl (personalizada) | Hugging Face, sin descargas |
| Tokenizador de Llama 3 | 128.256 | Multilingue amplio | Cabeceras propias | Llama 3 Community License | Ampliamente disponible |
| Tokenizador de Qwen2 | 151.643 | Multilingue, enfasis en chino e ingles | ChatML | Apache 2.0 | Ampliamente disponible |
| Tokenizador de GPT-2 | 50.257 | Ingles | No | MIT | Ampliamente disponible |

La comparativa se limita a caracteristicas estructurales, ya que no existen metricas publicas de compresion para TinyCyclic Tokenizer. Frente a Llama 3 y Qwen2, su vocabulario es aproximadamente la mitad de grande, lo que reduce el tamano de la matriz de embeddings pero previsiblemente aumenta el numero de tokens por texto. Frente a GPT-2, anade cobertura de ruso y chino y tokens de control conversacional.

## Limitaciones y advertencias

- Proyecto sin validacion externa: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso en produccion.
- Licencia `ul-lodl` personalizada y poco documentada: es imprescindible revisar el fichero LICENSE antes de cualquier uso comercial; no se garantiza compatibilidad con licencias de codigo abierto estandar.
- No se especifican las proporciones del corpus de entrenamiento, por lo que el equilibrio real entre ingles, ruso, chino y codigo es desconocido.
- Idiomas fuera de EN, RU, ZH y codigo se tokenizan a nivel de bytes, con un coste en tokens notablemente mayor y posible degradacion en modelos que lo usen.
- Al ser un tokenizador, no dispone de capacidades generativas propias; cualquier evaluacion de calidad depende del modelo TinyCyclic-0.4B-Base, del que no hay benchmarks publicados.
- Riesgo de desalineacion con modelos existentes: aunque declara compatibilidad con GPT-2, Llama y Qwen, el vocabulario es propio y no es intercambiable con los pesos de esos modelos.
- Ausencia de documentacion sobre normalizacion Unicode y pre-tokenizacion, lo que dificulta auditar el comportamiento en textos con caracteres combinados o emojis.
- Fecha de creacion futura en los metadatos (2026), lo que sugiere un proyecto muy reciente o experimental y sin historial de mantenimiento.

## Enlaces

- Hugging Face del tokenizador: https://huggingface.co/ExtraX1/TinyCyclic-Tokenizer
- Modelo asociado TinyCyclic-0.4B-Base: https://huggingface.co/ExtraX1/TinyCyclic-0.4B-Base
- Dataset de Wikipedia usado en el entrenamiento: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de codigo usado en el entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Libreria `tokenizers` de Hugging Face: https://github.com/huggingface/tokenizers
- Licencia del proyecto: fichero LICENSE del repositorio en Hugging Face
