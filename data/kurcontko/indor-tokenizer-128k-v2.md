# kurcontko/indor-tokenizer-128k-v2

## Resumen

Indor Tokenizer 128K v2 es un tokenizador de tipo Unigram desarrollado por el usuario kurcontko, disenado especificamente para polaco, ingles y codigo fuente. No es un modelo de lenguaje generativo, sino el componente de tokenizacion que convertiria texto UTF-8 en secuencias de IDs para alimentar un modelo de lenguaje. Su vocabulario consta de 131 072 entradas, lo que lo situa en el rango de vocabularios grandes (128K) habituales en modelos modernos de gran escala.

La caracteristica diferencial declarada por el autor es que la codificacion es reversible byte a byte sobre texto UTF-8: preserva espacios, tabulaciones, indentacion y la forma Unicode original, de modo que la decodificacion de los IDs devuelve exactamente el texto de entrada. Esto es relevante para tareas de generacion de codigo y para pipelines que necesitan reconstruir el texto original sin perdida de formato.

El proyecto se publica bajo la libreria `tokenizers` de Hugging Face y esta orientado a un publico que trabaja con corpus polacos y codigo. En el momento de la consulta el repositorio registra 0 descargas y 1 like, y no declara licencia ni pipeline asociado, lo que limita su uso en produccion sin una revision previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Unigram (no es un modelo de lenguaje) |
| Parametros totales | no disponible (no aplica: es un tokenizador) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | polaco (pl) e ingles (en), mas codigo fuente |
| Licencia | no disponible |
| Formato de pesos | `tokenizer.json` (formato nativo de la libreria `tokenizers`); SHA-256 del fichero: `23f9c9478b74256f79d40359dcfbd6a0eb45db500ef55a4c0e27c26f1ad08323` |

Datos adicionales declarados en la model card:

| Parametro | Valor |
|---|---|
| Tamano del vocabulario | 131 072 entradas |
| Tokens especiales | `<|endoftext|>` (ID 0), `<|beginoftext|>` (ID 1), `<|pad|>` (ID 2) |
| Reversibilidad | codificacion/decodificacion exacta sobre UTF-8 (preserva espacios, tabulaciones e indentacion) |
| Libreria | `tokenizers` (Hugging Face) |
| Fecha de creacion | 2026-12-10 |
| Fecha de actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El componente es un tokenizador basado en el algoritmo Unigram, una variante de tokenizacion subword que modela la probabilidad de las piezas del vocabulario y selecciona la segmentacion mas probable para una secuencia dada. Unigram se usa habitualmente en modelos como T5 y en variantes multilingues, y suele entrenarse con un corpus representativo del dominio objetivo. La model card no detalla el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset ni si se aplicaron tecnicas de normalizacion o pre-tokenizacion especificas.

La innovacion tecnica declarada es la preservacion exacta de la forma original del texto: la codificacion de un texto y su posterior decodificacion (con `skip_special_tokens=False`) devuelven la misma cadena UTF-8, incluyendo espacios, tabulaciones e indentacion. Esto sugiere un diseno orientado a code generation y a tareas donde el formato es informacion (por ejemplo, reconstruccion de ficheros o generacion de parches). No se publican detalles sobre el algoritmo de pre-tokenizacion, el tratamiento de bytes de reserva ni la estrategia de normalizacion Unicode.

## Capacidades

- Tokenizacion de texto en polaco e ingles con un vocabulario de 131 072 entradas.
- Tokenizacion de codigo fuente con preservacion de indentacion, tabulaciones y saltos de linea.
- Codificacion y decodificacion reversible byte a byte sobre UTF-8: `decode(encode(text)) == text`.
- Gestion de tokens especiales para control de secuencia: inicio (`<|beginoftext|>`, ID 1), fin (`<|endoftext|>`, ID 0) y relleno (`<|pad|>`, ID 2).
- Integracion con `transformers.AutoTokenizer` y con la API nativa `tokenizers.Tokenizer.from_file`.
- No incluye capacidades de generacion, razonamiento, vision, audio, tool calling ni agentes: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de corpus polacos para entrenamiento de modelos de lenguaje: el tokenizador puede convertir grandes volumenes de texto en polaco a secuencias de IDs con un vocabulario de 131K, reduciendo la longitud media de secuencia frente a tokenizadores con vocabularios mas pequenos.
- Generacion de codigo con preservacion de formato: al mantener tabulaciones e indentacion de forma reversible, es adecuado para pipelines que generan parches, ficheros completos o fragmentos de codigo donde el espaciado es significativo (Python, YAML, Makefile).
- Construccion de datasets mixtos polaco-codigo: permite tokenizar de forma homogenea corpus que combinan documentacion en polaco con ejemplos de codigo, manteniendo un unico vocabulario.
- Tokenizacion de configuraciones y ficheros de infraestructura: la reversibilidad permite reconstruir ficheros de configuracion (JSON, TOML, YAML) sin perdida de formato tras un ciclo de codificacion/decodificacion.
- Analisis de corpus y estadisticas de lenguaje: util para medir distribuciones de tokens, longitudes de secuencia y cobertura de vocabulario en corpus polacos antes de decidir la arquitectura de un modelo.
- Integracion en pipelines de evaluacion de modelos: como tokenizador de referencia para comparar la eficiencia de compresion (tokens por caracter) frente a otros tokenizadores en polaco e ingles.
- Prototipado de modelos desde cero: sirve como capa de tokenizacion para experimentos de entrenamiento de modelos pequenos o medianos en polaco, dado su vocabulario amplio y su compatibilidad con la libreria `tokenizers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de compresion (tokens por caracter o tokens por palabra), comparaciones con otros tokenizadores ni evaluaciones de cobertura de vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador Unigram de 131 072 entradas ocupa del orden de decenas de megabytes en memoria RAM y no requiere GPU.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabida en GPU de consumo: no aplica.
- Opciones de despliegue: `tokenizers` (Rust/Python), `transformers.AutoTokenizer`, y cualquier framework que consuma `tokenizer.json` (por ejemplo, servidores de inferencia que carguen tokenizadores en formato Hugging Face).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del volumen de texto, pero al ser una implementacion en Rust de la libreria `tokenizers` el throughput suele ser alto en CPU.

## Comparativa con modelos similares

No se dispone de informacion sobre tokenizadores comparables en la busqueda realizada. La model card no incluye comparaciones con otros tokenizadores (por ejemplo, los de Llama, Mistral o GPT-4) ni datos de compresion que permitan establecer una comparativa fundamentada. Se indica por tanto: no disponible.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide determinar si el uso comercial esta permitido; es imprescindible contactar con el autor o revisar el repositorio antes de integrarlo en produccion.
- El repositorio registra 0 descargas y 1 like, y fue creado y actualizado el mismo dia; no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- La model card esta redactada en polaco y no detalla el corpus de entrenamiento, el algoritmo de pre-tokenizacion ni el tratamiento de caracteres fuera de los idiomas declarados (pl, en).
- Aunque el autor declara reversibilidad byte a byte sobre UTF-8, no se aportan pruebas formales ni conjuntos de validacion publicos que lo respalden; conviene verificar la propiedad con el propio corpus antes de confiar en ella.
- Al ser un tokenizador y no un modelo de lenguaje, no genera texto ni razona; cualquier expectativa de capacidades generativas es infundada.
- La cobertura de idiomas se limita a polaco e ingles; el comportamiento con otros idiomas (especialmente con alfabetos no latinos) no esta documentado.
- No se especifica el tratamiento de tokens especiales en el flujo de codificacion por defecto (`add_special_tokens`), por lo que el integrador debe decidir explicitamente si los anade.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurcontko/indor-tokenizer-128k-v2
- Fichero `tokenizer.json` (SHA-256 `23f9c9478b74256f79d40359dcfbd6a0eb45db500ef55a4c0e27c26f1ad08323`): disponible en el repositorio anterior
- Libreria `tokenizers` de Hugging Face: https://github.com/huggingface/tokenizers
- Documentacion de `transformers.AutoTokenizer`: https://huggingface.co/docs/transformers/main_classes/tokenizer
