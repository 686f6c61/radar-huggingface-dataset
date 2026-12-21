# chhatramani/nyayalm-byte-bpe-scriptaware-32k

## Resumen

NyayaLM 32K es un tokenizador byte-level BPE con conciencia de escritura (script-aware) desarrollado por Chhatramani Yadav dentro del proyecto NyayaLM, orientado al nepalí (devanagari), al inglés y al nepalí romanizado. No es un modelo de lenguaje generativo, sino el componente de tokenización de un pipeline mayor: convierte texto en identificadores que alimentan a un LLM, y su diseño condiciona directamente el rendimiento y el coste de entrenamiento e inferencia del modelo final.

Su rasgo diferencial es el pre-tokenizador script-aware, que aplica `Split([\p{L}\p{M}]+)` seguido de `ByteLevel(use_regex=False)` tras normalización NFKC. Esto mantiene las marcas combinantes del devanagari (matras, virama, anusvara) unidas a su letra base, evitando que un mismo carácter se fragmente en secuencias de tokens distintas según el contexto. El vocabulario es de 32.000 tokens: 31.983 tokens base más 17 tokens especiales curados, con `EOS` en `<|im_end|>`, `pad` en `<|endoftext|>` y sin `BOS` automático.

El tokenizador se entrenó sobre el mismo corpus bilingüe deduplicado que los tokenizadores NyayaLM de 64K, lo que lo hace directamente comparable con ellos en términos de cobertura y eficiencia de compresión. Su relevancia actual reside en que la tokenización del devanagari es un cuello de botella conocido en modelos multilingües: un esquema que respete las marcas combinantes reduce la longitud de secuencia efectiva y mejora la coherencia en tareas jurídicas y administrativas en nepalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenizador script-aware (`Split([\p{L}\p{M}]+)` + `ByteLevel(use_regex=False)`) y normalización NFKC |
| Parametros totales | No aplica (tokenizador, no modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (el tokenizador no define ventana de contexto; el "32K" del nombre se refiere al tamaño del vocabulario, no al contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (`ne`, devanagari y romanizado) e inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | Ficheros de tokenizador de `transformers` (`tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`); no son pesos neuronales |
| Tamaño de vocabulario | 32.000 tokens (31.983 base, incluido `<unk>` con id 0, más 17 tokens especiales) |
| Tokens especiales | `<|endoftext|>` (31993, pad), `<|im_start|>` (31994), `<|im_end|>` (31995, EOS), etiquetas think (31996-31997), `<tool_call>` y `</tool_call>` (31998-31999), entre otros |
| Librería | `transformers` |
| Normalización | NFKC |

## Arquitectura y entrenamiento

El componente es un tokenizador de subpalabras de tipo byte-level BPE. La cadena de procesamiento es: normalización Unicode NFKC, pre-tokenización con una expresión regular que agrupa letras (`\p{L}`) y marcas combinantes (`\p{M}`), y después `ByteLevel` con `use_regex=False` para que el splitting lo controle únicamente el paso anterior. El resultado es que cada grupo base+diacríticos del devanagari se trata como una unidad antes de aplicar BPE, en lugar de dejar que la regex por defecto de ByteLevel separe las marcas.

El entrenamiento se realizó sobre el mismo corpus bilingüe deduplicado empleado para los tokenizadores NyayaLM de 64K. El repositorio incluye `corpus_stats.json` con las fuentes y recuentos del corpus, `tokenizer_meta.json` con los ajustes exactos de entrenamiento y el cuaderno `01_Tokenizer_Training_ScriptAware_32K.ipynb` con el procedimiento completo. No se especifican en la información disponible el número de tokens del corpus, la composición porcentual por fuente ni la proporción nepalí/inglés.

Los 17 tokens especiales están curados para un formato de chat con roles (`<|im_start|>`, `<|im_end|>`), modo de razonamiento mediante etiquetas think y llamadas a herramientas (`<tool_call>`, `</tool_call>`). Esto indica que el tokenizador está pensado para un LLM conversacional con soporte de agentes, aunque el modelo asociado no forma parte de este repositorio.

## Capacidades

- Tokenización byte-level BPE de nepalí en devanagari, inglés y nepalí romanizado.
- Preservación de marcas combinantes del devanagari junto a su letra base mediante pre-tokenizador script-aware.
- Normalización Unicode NFKC previa a la tokenización.
- Vocabulario de 32.000 tokens con 17 tokens especiales curados.
- Soporte de plantilla de chat con roles vía `<|im_start|>` y `<|im_end|>`.
- Soporte de modo de razonamiento mediante etiquetas think reservadas en el vocabulario.
- Soporte de llamadas a herramientas mediante `<tool_call>` y `</tool_call>`.
- Compatibilidad con la API `AutoTokenizer` de `transformers` y con endpoints compatibles (`endpoints_compatible`).
- No es un modelo generativo: no produce texto, razonamiento, código ni visión por sí mismo.

## Casos de uso

- Preprocesado de corpus jurídicos y administrativos en nepalí: el tokenizador mantiene unidas las marcas combinantes, de modo que términos legales en devanagari no se fragmentan de forma inconsistente entre documentos, lo que estabiliza las estadísticas de frecuencia y los embeddings del modelo posterior.
- Entrenamiento de un LLM bilingüe nepalí-inglés desde cero: al fijar un vocabulario de 32.000 tokens compartido entre ambos idiomas, se reduce el tamaño de la matriz de embeddings y se evita duplicar vocabulario por idioma; el repositorio incluye el cuaderno de entrenamiento para reproducir el proceso.
- Ajuste fino supervisado de un modelo de chat en nepalí: los tokens `<|im_start|>` y `<|im_end|>` permiten serializar conversaciones multi-turno con roles de sistema, usuario y asistente sin ambigüedad en los delimitadores.
- Construcción de un asistente con llamadas a herramientas para consultas administrativas: los tokens `<tool_call>` y `</tool_call>` habilitan un formato de function calling consistente, útil para integrar el modelo con APIs de servicios públicos o bases de datos legales.
- Análisis de longitud y coste de secuencias antes de entrenar: al ser un tokenizador aislado y ligero, permite medir la ratio de compresión sobre corpus nepalí frente a tokenizadores genéricos (por ejemplo, los de modelos multilingües de propósito general) y decidir si conviene reentrenar el vocabulario.
- Normalización de texto mixto nepalí-inglés en pipelines de extracción de información: la combinación de NFKC y script-aware evita que variantes de normalización Unicode generen tokens distintos para el mismo texto, lo que reduce duplicados en índices de búsqueda y en tareas de deduplicación.
- Evaluación comparativa de esquemas de tokenización: al existir una versión de 64K del mismo proyecto entrenada sobre el mismo corpus, se puede comparar directamente la eficiencia de compresión y la cobertura de vocabulario entre 32K y 64K con un único cambio de tokenizador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de compresión (tokens por palabra o por carácter), cobertura de vocabulario ni comparaciones cuantitativas con otros tokenizadores.

## Requisitos de hardware

- VRAM para inferencia: no aplica como modelo neuronal; el tokenizador es un componente de CPU que ocupa del orden de unos pocos megabytes en memoria (vocabulario de 32.000 entradas más ficheros de configuración).
- GPU recomendadas: no aplica. La tokenización se ejecuta en CPU y no requiere aceleración.
- GPU de consumo: no aplica; funciona en cualquier máquina, incluidos portátiles sin GPU.
- Despliegue: se carga con `AutoTokenizer.from_pretrained` de `transformers`; es compatible con `endpoints_compatible` y puede servirse junto a cualquier modelo que use este vocabulario en servidores de inferencia (vLLM, TGI, llama.cpp) siempre que el formato de tokenizador sea convertible al backend correspondiente.
- Latencia y throughput: no disponibles. Al ser una operación de CPU sobre texto, la latencia depende del volumen de texto y del número de hilos, no de la VRAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de los tokenizadores NyayaLM de 64K más allá de que comparten corpus y esquema de entrenamiento. La comparación se limita a lo que la información disponible permite afirmar:

| Tokenizador | Tamaño de vocabulario | Idiomas | Pre-tokenizador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLM 32K script-aware (este) | 32.000 | ne, en | `Split([\p{L}\p{M}]+)` + `ByteLevel(use_regex=False)` | No disponible | Hugging Face, 0 descargas |
| NyayaLM 64K (mismo proyecto) | 64.000 | ne, en | Script-aware, mismo corpus | No disponible | No disponible en la información proporcionada |
| Tokenizadores multilingües genéricos de LLM abiertos | Variable (típicamente 32K-256K) | Decenas de idiomas | Regex ByteLevel estándar | Variable según modelo | Ampliamente disponibles |

La diferencia principal frente a tokenizadores multilingües genéricos es el tratamiento explícito de las marcas combinantes del devanagari; no hay datos cuantitativos en la información disponible que permitan afirmar cuánto mejora la compresión.

## Limitaciones y advertencias

- Cobertura lingüística restringida a nepalí e inglés; el comportamiento sobre otros idiomas o sobre devanagari de lenguas distintas (hindi, maratí) no está documentado.
- El nepalí romanizado se menciona como incluido en el entrenamiento, pero no se especifica su proporción en el corpus ni métricas de cobertura para esa variante.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que es un bloqueo para producción hasta que el autor la especifique.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; no hay evidencia pública de uso en producción ni de revisión por terceros.
- La model card muestra un ejemplo de carga con el identificador `chhatramani/nyayalm-byte-bpe-scriptaware-32k-v2`, distinto del identificador del repositorio (`...-32k`); conviene verificar qué artefacto corresponde a cada nombre antes de integrarlo.
- El nombre "32K" se refiere al tamaño del vocabulario, no a la longitud de contexto; no debe interpretarse como ventana de contexto del modelo asociado.
- Un vocabulario de 32.000 tokens puede tener menor cobertura de términos nepalíes poco frecuentes que una versión de 64K, con más fragmentación en dominios especializados; no hay métricas publicadas para confirmarlo.
- No se especifican los datos exactos de entrenamiento en la información disponible; los ficheros `corpus_stats.json` y `tokenizer_meta.json` del repositorio son la fuente a consultar.
- Al no añadir `BOS` automáticamente y usar `<|im_end|>` como `EOS`, cualquier integración debe configurar explícitamente esos identificadores para evitar errores silenciosos en el formateo de secuencias.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-32k
- Repositorio del tokenizador (incluye `corpus_stats.json`, `tokenizer_meta.json` y `01_Tokenizer_Training_ScriptAware_32K.ipynb`): https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-32k/tree/main
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
