# chariot-ai/indic-shift-262k

## Resumen

Indic Shift 262K es un tokenizador byte-level BPE de 262.144 identificadores, desarrollado por Chariot AI, diseñado para las lenguas programadas de la India, el inglés y código. No es un modelo de pesos: el repositorio contiene únicamente la configuración de `transformers` y un cargador que delega en el paquete `indic-shift` de PyPI, donde se distribuyen los ficheros del tokenizador con comprobación de sha256 al cargar.

Su innovación principal es una transformación reversible de texto que se aplica antes del BPE y a la inversa tras la decodificación: las escrituras bráhmica comparten un único conjunto de símbolos de letra y un marcador registra la escritura activa. Así, caracteres como `क`, `ক`, `ਕ`, `ગ`, `କ`, `க`, `క`, `ಕ` y `ക` se mapean al mismo símbolo, de modo que el BPE aprende piezas de palabra una sola vez para varias escrituras. Los dígitos decimales de cada escritura comparten igualmente diez símbolos.

La relevancia práctica es doble: reduce el coste de vocabulario para modelos multilingües indios sin perder exactitud (la decodificación restaura el texto original para cualquier cadena Unicode y no hay tokens desconocidos) y ofrece dos tamaños, 262K y 131K, donde el segundo es un prefijo exacto del primero, lo que permite reutilizar embeddings y merges al escalar entre modelos pequeños y grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con transformación reversible de escrituras bráhmica |
| Parametros totales | No aplica (tokenizador, sin pesos de modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | en, hi, bn, ta, te, mr, gu, kn, ml, ur, ne, or, pa, as, sa, mai, gom, sd, sat, mni, brx, doi, ks (23 idiomas) |
| Licencia | Apache 2.0 (tablas de transformación derivadas de Unicode Character Database, también bajo Unicode License V3) |
| Formato de pesos | No aplica; ficheros de tokenizador en el paquete `indic-shift` y configuración `transformers` en el repositorio |

Especificaciones adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Tamaño de vocabulario | 262.144 ids |
| Variante reducida | indic-shift-131k, 131.072 ids (prefijo exacto del 262K) |
| Tokens especiales | Ninguno añadido (sin BOS ni EOS) |
| Tokens desconocidos | Ninguno |
| Offsets | No soportados (`return_offsets_mapping` no disponible) |
| Decodificación en streaming | Estado (escritura activa y espacio inicial); requiere `StreamDecoder` |

## Arquitectura y entrenamiento

El tokenizador aplica una transformación de texto reversible antes del BPE y su inversa después de la decodificación. Las escrituras bráhmica comparten un conjunto común de símbolos de letra y un marcador codifica la escritura activa; los dígitos decimales de cada escritura comparten diez símbolos. Sobre esa representación normalizada se entrena un BPE byte-level, de forma que las piezas de palabra se aprenden una sola vez y se reutilizan entre escrituras. La transformación es exacta e invertible para cualquier cadena Unicode, incluidos caracteres fuera de las escrituras cubiertas.

El repositorio no publica detalles de entrenamiento (corpus, número de tokens, composición del dataset) ni de procesos de alineación o RLHF, ya que no se trata de un modelo de lenguaje. Los ficheros del tokenizador se distribuyen dentro del paquete `indic-shift` de PyPI y se verifican contra valores sha256 fijados al cargar; el repositorio de Hugging Face contiene la configuración de `transformers`, un cargador pequeño y la documentación de la especificación (`SPEC.md` en GitHub).

## Capacidades

- Tokenización byte-level BPE con vocabulario de 262.144 ids para 23 idiomas, con foco en las lenguas programadas de la India.
- Compartición exacta y reversible de símbolos entre escrituras bráhmica: un mismo símbolo representa letras equivalentes de `hi`, `bn`, `pa`, `gu`, `or`, `ta`, `te`, `kn`, `ml`, etc.
- Compartición de los diez símbolos de dígitos decimales entre todas las escrituras.
- Decodificación exacta: `decode(encode(x)) == x` para cualquier cadena Unicode; sin tokens desconocidos.
- Soporte de inglés y código dentro del mismo vocabulario.
- Regla de espacio inicial: cada llamada a `encode` es una ejecución de texto y el tokenizador antepone un espacio cuando la ejecución empieza por espacio o por una letra de una escritura que separa palabras con espacios.
- Decodificación con estado mediante `StreamDecoder` (`tok.stream_decoder()`) para generación token a token.
- Adición de tokens especiales con `add_special_tokens`: reciben ids por encima del vocabulario y el texto entre ellos se codifica y decodifica por ejecuciones.
- Compatibilidad con `transformers` (`AutoTokenizer` con `trust_remote_code=True`) y con la API directa del paquete `indic_shift`.
- No soporta `return_offsets_mapping`.
- No incluye capacidades de generación, razonamiento, visión ni tool calling: es un componente de tokenización, no un modelo.

## Casos de uso

- Entrenamiento de modelos de lenguaje multilingües para la India: el tokenizador reduce el tamaño efectivo de vocabulario necesario para cubrir 23 idiomas, ya que las piezas de palabra se comparten entre escrituras bráhmica, lo que abarata la matriz de embeddings y mejora la eficiencia en modelos pequeños.
- Modelos pequeños o con restricciones de latencia: la variante `indic-shift-131k` es un prefijo exacto del 262K (mismos ids, primeros merges), por lo que se puede entrenar un modelo con 131K y migrar a 262K reutilizando embeddings y merges sin retokenizar el corpus.
- Tokenización de código y texto mixto inglés-hindi-bengalí: el vocabulario cubre inglés y código junto con las lenguas indias, adecuado para asistentes de programación o documentación técnica en contextos multilingües.
- Pipelines de evaluación y análisis de corpus: la decodificación exacta y la ausencia de tokens desconocidos permiten medir tasas de compresión y reconstruir el texto original sin pérdidas en corpus de las 23 lenguas.
- Servidores de inferencia con decodificación en streaming: `StreamDecoder` mantiene el estado de escritura activa y espacio inicial, necesario para integrar el tokenizador en stacks de serving con detokenizadores por ventana.
- Sistemas de búsqueda y recuperación multilingües: la compartición de símbolos entre escrituras facilita representaciones consistentes para indexar y comparar texto en distintas lenguas indias.
- Preprocesado en producción con verificación de integridad: los ficheros se validan contra sha256 fijados al cargar y el cargador se puede fijar a una revisión concreta (`revision="v1.0.0"`), lo que da reproducibilidad en despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de compresión, comparativas de fertibilidad ni evaluaciones frente a otros tokenizadores.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es una pieza de CPU sin pesos de modelo. El consumo de memoria es el de las tablas de transformación y merges del vocabulario (262.144 ids), del orden de decenas de megabytes, no cuantificado en la documentación.
- GPU recomendadas: no aplica al tokenizador; la GPU la determina el modelo de lenguaje que lo utilice.
- Cabe en cualquier máquina: al ser CPU-only, funciona en portátiles y contenedores sin acelerador.
- Opciones de despliegue: `transformers` con `AutoTokenizer` y `trust_remote_code=True` (o `indic_shift.hf.IndicShiftTokenizer.from_pretrained` para evitar ejecutar código del repositorio), o el paquete `indic_shift` directamente con `indic_shift.load("262k")`. La integración con stacks de serving (vLLM, TGI, llama.cpp, Ollama) no está documentada en la información disponible; la model card advierte que los detokenizadores por ventana deben respetar la semántica de `StreamDecoder`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros tokenizadores en la información disponible. La única comparación interna documentada es entre las dos variantes del propio proyecto:

| Tokenizador | Vocabulario | Relación | Uso previsto |
|---|---|---|---|
| indic-shift-262k | 262.144 ids | — | Modelos más grandes |
| indic-shift-131k | 131.072 ids | Prefijo exacto del 262K (mismos ids y primeros merges) | Modelos pequeños o con latencia crítica |

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: cargarlo con `AutoModel` falla; debe usarse `AutoTokenizer` o la API de `indic_shift`.
- `trust_remote_code=True` es obligatorio con `transformers`; sin él la carga falla en lugar de devolver ids incorrectos. En producción se recomienda fijar `revision="v1.0.0"` o usar la clase del paquete `indic_shift.hf.IndicShiftTokenizer`.
- No se añaden tokens especiales (BOS, EOS ni otros); si el modelo los necesita, deben añadirse con `add_special_tokens` y quedan por encima del vocabulario.
- No soporta `return_offsets_mapping`, lo que limita tareas que requieren alineación entre tokens y caracteres (por ejemplo, NER a nivel de carácter o resaltado de citas).
- La regla de espacio inicial implica que codificar un documento de una vez y codificar sus fragmentos por separado puede producir ids distintos; hay que codificar cada ejecución entre tokens de control del modelo de forma independiente.
- La decodificación es con estado: decodificar por separado trozos de ids no reconstruye el texto correcto; es obligatorio usar `StreamDecoder` o un detokenizador con la misma semántica en serving.
- La compartición de símbolos entre escrituras es una transformación previa al BPE: cualquier consumidor que inspeccione tokens directamente (análisis de tokens, reglas sobre piezas de palabra) debe tener en cuenta que un mismo id puede corresponder a letras de escrituras distintas según el marcador activo.
- Cobertura declarada de 23 idiomas; el comportamiento fuera de esas lenguas y escrituras no está documentado.
- Licencia Apache 2.0 para el tokenizador; las tablas de transformación derivadas de Unicode Character Database quedan además cubiertas por Unicode License V3, que debe respetarse en la redistribución.
- No hay datos publicados de compresión, fertibilidad ni rendimiento comparado, por lo que la evaluación debe hacerse en el corpus concreto de cada proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/chariot-ai/indic-shift-262k
- Variante 131K: https://huggingface.co/chariot-ai/indic-shift-131k
- Blog: https://chariot.in/news/indic-shift/
- Web: https://chariot.in/
- GitHub: https://github.com/Chariot-AI/indic-shift
- Especificación: https://github.com/Chariot-AI/indic-shift/blob/main/SPEC.md
- Regla de espacio inicial: https://github.com/Chariot-AI/indic-shift#the-leading-space-rule
- Decodificación en streaming: https://github.com/Chariot-AI/indic-shift#streaming-decode
- PyPI: https://pypi.org/project/indic-shift/
