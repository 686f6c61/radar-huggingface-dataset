# morel-ai/sporepiece-v2

## Resumen

SporePiece v2 128K es un tokenizador byte-level BPE desarrollado por MoreL AI para la próxima generación de sus modelos de lenguaje de tiempo lineal MoreL Flash (clase 6-8B). No es un modelo de lenguaje, sino el componente de tokenización que se distribuye de forma independiente para que la comunidad pueda integrarlo en sus propios entrenamientos e inferencias. Su vocabulario de 131.072 tokens cubre 29 idiomas, además de Unicode completo, emoji y símbolos poco frecuentes, y está diseñado para ser estrictamente sin pérdida: sin normalizador, de modo que `decode(encode(x)) == x` para cualquier cadena Unicode.

La relevancia de este lanzamiento radica en dos decisiones de diseño poco habituales. Por un lado, todos los merges se aprendieron desde cero sobre un corpus propio (fineweb-edu y fineweb-2), sin importar vocabulario ni tabla de merges de GPT, Llama, Qwen ni de ningún otro tokenizador existente. Por otro, incorpora 160 tokens especiales reservados en identificadores bajos y estables que cubren chat, razonamiento, uso de herramientas, agentes, código/FIM, multimodalidad, etiquetas de idioma y la estructura de registros propia de MoreL.

El tokenizador se publica como un único `tokenizer.json` de unos 10 MB, cargable con `tokenizers` o `transformers`. Está pensado para modelos con dimensión de embedding d ≥ 2048, ya que una tabla de 131.072 × d supone unos 134M parámetros con d = 1024, una proporción excesiva para modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con alfabeto inicial de 256 bytes |
| Parametros totales | no disponible (es un tokenizador, no un modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no disponible (no aplica a un tokenizador) |
| Idiomas soportados | 29: zh, en, ja, ko, fr, es, de, ru, ar, pt, it, vi, th, hi, id, tr, nl, pl, uk, fa, ur, bn, ta, te, ms, sv, cs, ro, el |
| Licencia | morel-open-license-v1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `tokenizer.json` único (unos 10 MB), cargable con `tokenizers` y `transformers` |

## Arquitectura y entrenamiento

SporePiece v2 emplea byte-level BPE con un alfabeto inicial de 256 bytes, lo que garantiza ausencia total de tokens desconocidos y cobertura de cualquier entrada Unicode mediante fallback a bytes. La pre-tokenización sigue una expresión regular de estilo Llama-3: los dígitos se agrupan de uno en tres y las secuencias de puntuación y emoji se mantienen intactas para que aprendan merges reales. Esto corrige el peor comportamiento de v1 con emoji y dígitos, derivado del splitting de estilo GPT-2. No hay normalizador (ni NFC ni case folding), lo que hace que el round-trip sea estrictamente sin pérdida, incluidas secuencias ZWJ de emoji, banderas, tonos de piel, keycaps, braille, símbolos matemáticos y escrituras antiguas. La longitud máxima de token se limitó a 32 durante el entrenamiento para evitar tokens sobradamente específicos.

El corpus de entrenamiento procede de `HuggingFaceFW/fineweb-edu` (config `sample-10BT`) para inglés y de las configuraciones correspondientes de `HuggingFaceFW/fineweb-2` para los otros 28 idiomas: unos 3,3 GB de texto UTF-8, ponderado hacia chino (unos 733 MB) e inglés (unos 667 MB), seguidos de japonés y coreano. Se añadió un corpus suplementario de símbolos de unos 20 MB (0,5% del total) con texto sintético etiquetado que repite emoji, símbolos matemáticos, signos de moneda, flechas, caracteres de dibujo de cajas y puntuación de código en múltiples contextos, de modo que los símbolos comunes aprendan merges reales en lugar de recurrir siempre a bytes. La nota honesta de la model card indica que, tras varios fallos por falta de memoria, el entrenamiento final se ejecutó con `min_frequency=200` sobre una muestra determinista del 50% de las líneas del corpus, dentro de un presupuesto de 58 GB (RSS pico de unos 35 GB). Se generaron 130.656 merges y se verificaron el vocabulario y los 160 tokens especiales.

## Capacidades

- Tokenización sin pérdida de texto arbitrario en Unicode, con round-trip exacto verificado.
- Cobertura de 29 idiomas con merges reales, garantizando además cobertura por byte fallback en los idiomas menores.
- Manejo robusto de emoji (secuencias ZWJ, banderas, tonos de piel, keycaps), símbolos matemáticos, braille y escrituras antiguas.
- 160 tokens especiales reservados en identificadores 0-159, agrupados en: núcleo (`<|endoftext|>` en id 0, `<|beginoftext|>`, `<|pad|>`, `<|unk|>`), chat (`<|im_start|>`, `<|im_end|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|tool|>`, `<|end_of_turn|>`), razonamiento (etiquetas think, `<|reasoning|>`, `<|plan|>`, `<|reflection|>`, `<|scratchpad|>`, `<|hypothesis|>`, `<|verify|>`, `<|conclusion|>` y sus formas de cierre), herramientas (`<|tool_call|>`, `<|tool_result|>`, `<|function|>`, `<|arguments|>`, `<|observation|>`, `<|error|>`), agentes (`<|agent|>`, `<|subagent|>`, `<|task|>`, `<|result|>`, `<|memory|>`, `<|recall|>`, `<|goal|>`, `<|step|>`), registros MoreL (`<|record|>`, `<|key|>`, `<|field|>`, `<|value|>`, `<|query|>`, `<|answer|>`, `<|none|>`, `<|bind|>`, `<|missing|>`), código/FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|repo_name|>`, `<|file_sep|>`, `<|code|>`), multimodal (`<|image|>`, `<|audio|>`, `<|video|>`, `<|vision_start|>`, `<|vision_end|>`), documentos (`<|doc|>`, `<|title|>`, `<|section|>`, `<|table|>`, `<|equation|>`), etiquetas de idioma (29 tokens) y 64 tokens reservados para uso futuro.
- Soporte nativo de infilling de código mediante los tokens FIM.
- Estructura de registros clave-campo visible a nivel de token, con posibilidad de expresar una respuesta ausente como `<|none|>` en lugar de alucinarla.

## Casos de uso

- Entrenamiento de modelos de lenguaje multilingües desde cero: el vocabulario de 128K y la cobertura de 29 idiomas permiten construir modelos con buena compresión en chino, inglés, japonés y coreano sin sacrificar idiomas menores, que se benefician de los merges del vocabulario grande.
- Modelos con soporte de agentes y uso de herramientas: los tokens `<|tool_call|>`, `<|tool_result|>`, `<|agent|>` y `<|subagent|>` permiten delimitar de forma explícita las trazas de agente y las llamadas a funciones, lo que simplifica el parseo en pipelines de producción.
- Razonamiento multi-paso: las etiquetas think y los tokens de planificación, reflexión, hipótesis y verificación permiten separar el razonamiento interno de la respuesta final a nivel de tokenizador, sin necesidad de convenciones ad hoc.
- Autocompletado de código en IDE: los tokens FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`) y `<|repo_name|>` / `<|file_sep|>` habilitan infilling en el punto del cursor y contexto de repositorio dentro de pipelines de CI/CD y asistentes de editor.
- Procesamiento de documentos estructurados: los tokens `<|doc|>`, `<|title|>`, `<|section|>`, `<|table|>` y `<|equation|>` permiten marcar la estructura de documentos técnicos y científicos antes de la generación o el resumen.
- Modelos multimodales: los tokens `<|image|>`, `<|audio|>`, `<|video|>`, `<|vision_start|>` y `<|vision_end|>` reservan posiciones estables para intercalar modalidades en la secuencia.
- Extracción de información con registros clave-campo: los tokens `<|record|>`, `<|key|>`, `<|field|>`, `<|value|>`, `<|bind|>` y `<|missing|>` permiten representar de forma explícita la ausencia de un campo, reduciendo la propensión a inventar valores en tareas de extracción.
- Aplicaciones multilingües con mezcla de escrituras: al ser estrictamente sin pérdida y cubrir 29 idiomas, es adecuado para clasificación, traducción y moderación de contenido en entornos con texto mixto, emoji y símbolos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de compresión (tokens por palabra), fertilidad por idioma ni comparaciones cuantitativas con otros tokenizadores.

## Requisitos de hardware

- El tokenizador en sí es un `tokenizer.json` de unos 10 MB; su carga no requiere GPU y puede ejecutarse en CPU con `tokenizers` (implementación en Rust) o `transformers`.
- El entrenamiento del tokenizador requirió un presupuesto de memoria de 58 GB (RSS pico de unos 35 GB) para el vocabulario de 128K con `min_frequency=200` sobre el 50% del corpus; no es un requisito de inferencia.
- Para el modelo que lo utilice: una tabla de embedding de 131.072 × d ocupa unos 134M parámetros con d = 1024, por lo que se recomienda d ≥ 2048, atar los embeddings de entrada y salida o emplear embeddings factorizados de bajo rango en modelos pequeños.
- VRAM de inferencia, GPU recomendadas, latencia y throughput: no disponible (dependen del modelo de lenguaje que emplee el tokenizador, no del tokenizador).
- Opciones de despliegue del tokenizador: `tokenizers`, `transformers`; integrable en servidores de inferencia como vLLM o TGI siempre que el modelo asociado lo soporte.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Sin pérdida estricto | Tokens especiales | Licencia |
|---|---|---|---|---|---|
| SporePiece v2 128K (MoreL AI) | 131.072 | 29 | Sí (sin normalizador) | 160 reservados | morel-open-license-v1 |
| Tokenizador de Llama 3 | 128.256 | Enfocado a inglés y código | No documentado como estricto | Conjunto reducido | Llama 3 Community License |
| Tokenizador de Qwen2 | 151.643 | Multilingüe amplio | No documentado como estricto | Conjunto reducido | Apache 2.0 (según variante) |
| Tokenizador de GPT-4 (tiktoken) | ~200.000 (cl100k/o200k) | Multilingüe | No documentado como estricto | Conjunto reducido | Propietaria |

No se dispone de datos públicos de compresión ni de fertilidad por idioma para SporePiece v2 que permitan una comparación cuantitativa con estas alternativas; la comparación se limita a parámetros estructurales.

## Limitaciones y advertencias

- El entrenamiento final usó `min_frequency=200` sobre una muestra determinista del 50% de las líneas del corpus por limitaciones de memoria, lo que puede reducir la calidad de algunos merges poco frecuentes en comparación con un entrenamiento sobre el corpus completo.
- Los idiomas menores dependen en parte del byte fallback y de los merges aprendidos del vocabulario grande; su compresión será peor que la de chino, inglés, japonés o coreano, que dominan el corpus.
- El corpus procede de fineweb-edu y fineweb-2, por lo que puede heredar sesgos de dominio (texto educativo y web) y de representación entre idiomas.
- La licencia `morel-open-license-v1` está etiquetada como `other` en Hugging Face; es necesario revisar el texto completo de la licencia antes de un uso comercial, ya que no se detallan aquí sus restricciones.
- Está diseñado para modelos con d ≥ 2048; usarlo en modelos más pequeños con embeddings no atados puede consumir una fracción excesiva de parámetros.
- No es un modelo de lenguaje: no genera texto ni razona por sí mismo; sus capacidades dependen enteramente del modelo que lo utilice.
- No se han publicado métricas de rendimiento ni evaluaciones de calidad de tokenización en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/morel-ai/sporepiece-v2
- Sitio de MoreL AI: https://morel.run
- Corpus de entrenamiento (inglés): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Corpus de entrenamiento (multilingüe): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
