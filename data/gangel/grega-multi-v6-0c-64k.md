# gangel/grega-multi-v6.0c-64k

## Resumen

grega-multi-v6.0c-64k es un tokenizador BPE de nivel de byte (byte-level BPE) con un vocabulario de 65.536 ids, desarrollado por el autor independiente gangel. No es un modelo generativo sino una pieza de infraestructura lingüística: define cómo se segmenta el texto antes de entrar en un transformer. Su diseño está optimizado para el polaco como idioma principal, para siete lenguas europeas adicionales, para código y, de forma destacada, para sesiones de agentes (llamadas a herramientas, resultados de herramientas y definiciones de herramientas).

La innovación principal es el uso de SuperBPE: además de las fusiones BPE ordinarias dentro de palabras, incorpora 16.384 fusiones aprendidas sobre fragmentos que pueden cruzar límites de palabra (superwords de hasta 32 bytes, nunca a través de un salto de línea). Esto reduce el número de tokens necesarios para representar texto multilingüe y, sobre todo, para representar las estructuras repetitivas de las sesiones de agentes y las definiciones de herramientas MCP.

Es relevante ahora porque la eficiencia del tokenizador afecta directamente al coste de inferencia y a la longitud efectiva de contexto en despliegues con agentes. Un tokenizador que comprime mejor el polaco, el código y las trazas de herramientas reduce el número de tokens por petición y mejora la utilización de la ventana de contexto. La versión 64k se ofrece junto a una variante de 128k (`gangel/grega-multi-v6.0c-128k`) con mayor compresión pero mayor coste de embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con SuperBPE (dos etapas) |
| Parametros totales | no disponible (no es un modelo con pesos; vocabulario de 65.536 ids) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use; el tokenizador no impone ventana) |
| Tipos de cuantizacion | no aplica (artefacto de tokenización, no de pesos) |
| Idiomas soportados | pl, en, de, es, fr, it, cs, uk, nl, code |
| Licencia | apache-2.0 |
| Formato de pesos | tokenizer.json (compatible con AutoTokenizer / PreTrainedTokenizerFast / tokenizers.Tokenizer.from_file) |

## Arquitectura y entrenamiento

El tokenizador combina dos etapas. La etapa 1 (48.896 ids) cubre los 256 bytes base más fusiones BPE ordinarias dentro de palabras individuales. La etapa 2 (16.384 ids) aplica fusiones SuperBPE aprendidas sobre piezas que pueden abarcar varias palabras, con un límite de 32 bytes por superword y sin cruzar nunca un salto de línea. El bloque especial ocupa los ids 65.280-65.535 (256 ids) e incluye `<|bos|>`, `<|eot|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, tokens de llamada a herramienta, etiquetas think, FIM y reservados; mantiene los mismos nombres y orden que `SlayerLab/slayer-tokenizer-v9.1`.

Los datos de entrenamiento suman 5,1 G de caracteres muestreados por cuota de caracteres: polaco 25,1% (FineWeb-2 pl, mC4 pl, SpeakLeash), inglés 15,1% (C4 en, Wikipedia en), otras lenguas 10,1% (FineWeb-2 de, es, fr, it, cs, uk, nl a partes iguales), código y Markdown 19,5% (The Stack v2 filtrado por edu: Python, JS, TS, Java, C, C++, Go, Rust, Shell, Markdown a partes iguales), sesiones de agentes 29,6% (mensajes de usuario y asistente, argumentos de llamadas a herramientas y resultados de herramientas, sin razonamiento; trayectorias públicas de Hermes agent, Terminal-Bench, ToolBench, MCP-Atlas, Playwright MCP, Codex tool-use y sesiones propias) y definiciones de herramientas 0,5% (esquemas MCP de verified-mcp-tools). El conjunto presenta 8.165 tokens multi-palabra (12,5%), 5.159 tokens con diacríticos polacos, 1.836 con cirílico y 368 con un carácter UTF-8 incompleto (normal en byte-level BPE). Los dígitos se agrupan en bloques de hasta 3 contados desde la derecha.

En cuanto a higiene, el autor reporta `decode(encode(x)) == x` sobre 6.131 textos reservados y casos límite (NFD, emoji, CJK, caracteres de control, secuencias largas de espacios), 0 tokens muertos (los 64.912 tokens UTF-8 completos son alcanzables), los 1.110 grupos de dígitos presentes (10 + 100 + 1.000) y ningún token que contenga un salto de línea junto a otro texto. El tokenizador no tiene normalizador: el autor recomienda normalizar a NFC antes de codificar, ya que el texto NFD (letras polacas descompuestas) consume más tokens. El pre-tokenizador es un único `Split` con comportamiento `Isolated` y la regex `[^\S\r\n]*[\r\n]+|\p{N}{1,3}(?=(?:\p{N}{3})*(?!\p{N}))|[^\S\r\n]+(?!\S)`, seguido de `ByteLevel` con `add_prefix_space: false` y `use_regex: false`. El decodificador es `ByteLevel` y no hay post-procesador, por lo que no se añaden BOS/EOS automáticamente (`add_bos_token: false`).

## Capacidades

- Segmentación de texto multilingüe para polaco, inglés, alemán, español, francés, italiano, checo, ucraniano y neerlandés, además de código.
- Representación eficiente de sesiones de agentes: llamadas a herramientas, argumentos, resultados y definiciones de herramientas MCP.
- Tokens especiales para tool calling, etiquetas think, FIM (fill-in-the-middle) y plantillas de chat (`<|im_start|>`, `<|im_end|>`).
- Compresión superior en polaco y lenguas eslavas gracias a los 5.159 tokens con diacríticos y 1.836 con cirílico.
- Tokenización de código en Python, JS, TS, Java, C, C++, Go, Rust, Shell y Markdown.
- Agrupación numérica en bloques de hasta 3 dígitos, útil para tablas y datos estructurados.
- Compatibilidad con el ecosistema Hugging Face (AutoTokenizer, PreTrainedTokenizerFast, tokenizers) y, con parche, con llama.cpp.
- No es un modelo generativo: no genera texto, no razona ni produce embeddings semánticos; su función es exclusivamente la tokenización.

## Casos de uso

- Entrenamiento de modelos de lenguaje multilingües centrados en Europa del Este: el tokenizador reduce el número de tokens por palabra en polaco (fertilidad 1,514) y checo/ucraniano, lo que abarata el preentrenamiento y la inferencia en esas lenguas frente a tokenizadores genéricos.
- Despliegue de agentes con tool calling: la inclusión de tokens para llamadas, resultados y definiciones de herramientas MCP permite representar trazas de agente con menos tokens, lo que alarga la ventana efectiva en sesiones multi-turno con muchas llamadas.
- Pipelines de generación de código en producción: al tokenizar de forma compacta Python, Go, Rust y Markdown (CPT 3,473 en código), reduce el coste por petición en asistentes de programación y en tareas de FIM.
- Atención al cliente multilingüe en Europa: cubre español, francés, italiano, alemán, neerlandés y polaco con un único vocabulario, lo que simplifica el despliegue de un solo modelo para varios mercados.
- Preprocesamiento de corpus para investigación lingüística: la paridad FLORES+ documentada (pl 1,18, de 1,73, es 1,66, fr 1,68, it 1,68) permite comparar costes de tokenización entre lenguas con una metodología reproducible.
- Sustitución de tokenizadores en modelos existentes que necesiten mejor cobertura de polaco y de sesiones de agentes, siempre que se reentrene el embedding y se valide la equivalencia de ids.
- Evaluación comparativa de tokenizadores: el autor reproduce el benchmark `eduagarcia/multilingual_tokenizer_benchmark` con su propio código, lo que facilita la comparación con otros tokenizadores del leaderboard.

## Benchmarks y rendimiento

Resultados del benchmark `eduagarcia/multilingual_tokenizer_benchmark` (commit `74fa5907`), agregados como en su leaderboard. CPT = caracteres por token, bytes/token = compresión del leaderboard (ambos, mayor es mejor), fertility = tokens por palabra (menor es mejor).

| Idioma | CPT 64k | CPT 128k | bytes/token 64k | bytes/token 128k | fertility 64k | fertility 128k |
|---|---:|---:|---:|---:|---:|---:|
| pl | 3,992 | 4,486 | 4,220 | 4,742 | 1,514 | 1,347 |
| en | 4,359 | 4,755 | 4,387 | 4,786 | 1,149 | 1,053 |
| de | 3,308 | 3,757 | 3,365 | 3,822 | 1,809 | 1,592 |
| es | 3,487 | 3,966 | 3,563 | 4,051 | 1,522 | 1,339 |
| fr | 3,409 | 3,834 | 3,525 | 3,964 | 1,526 | 1,357 |
| it | 3,349 | 3,760 | 3,386 | 3,802 | 1,634 | 1,455 |
| code | 3,473 | 3,746 | 3,506 | 3,782 | 1,379 | 1,278 |

Paridad en FLORES+ (tokens del conjunto FLORES+ de cada lengua divididos por los del conjunto inglés, ambos con este tokenizador): 64k pl 1,18, de 1,73, es 1,66, fr 1,68, it 1,68; 128k pl 1,14, de 1,66, es 1,60, fr 1,62, it 1,62. El autor advierte de que la columna de paridad del leaderboard difiere de estas cifras porque allí todos los tokenizadores se dividen por un único recuento inglés (unos 77.240 tokens), no por el suyo propio.

No se han publicado resultados de benchmarks de modelos generativos (MMLU, HumanEval, GSM8K) en la información disponible, ya que no se trata de un modelo con pesos.

## Requisitos de hardware

- VRAM: no aplica; el tokenizador no requiere GPU. El coste es de CPU y memoria principal (unos pocos MB para el vocabulario y las fusiones).
- GPU recomendadas: ninguna específica. El tokenizador se ejecuta en CPU junto al modelo que lo utilice; la GPU la determina ese modelo.
- Consumer GPU: no aplica al tokenizador en sí; la viabilidad depende del modelo que lo emplee.
- Despliegue: `AutoTokenizer` / `PreTrainedTokenizerFast` de Hugging Face, `tokenizers.Tokenizer.from_file`, y llama.cpp con parche (el convertidor estándar falla con "BPE pre-tokenizer was not recognized" porque ningún tipo de pre-tokenizador upstream tiene esta regex).
- Latencia y throughput: no disponible; dependen de la implementación y del modelo. La compresión documentada (CPT y bytes/token) es el indicador indirecto del ahorro en tokens por petición.

## Comparativa con modelos similares

| Tokenizador | Ids | Idiomas destacados | Soporte de agentes | Licencia |
|---|---:|---|---|---|
| grega-multi-v6.0c-64k | 65.536 | pl, en, de, es, fr, it, cs, uk, nl, code | Sí (tool calls, MCP, etiquetas think) | apache-2.0 |
| grega-multi-v6.0c-128k | 131.072 | mismos | Sí | apache-2.0 |
| slayer-tokenizer-v9.1 (SlayerLab) | no disponible | no disponible | no disponible | no disponible |

La comparativa con tokenizadores de referencia como los de Llama 3 o Qwen no está disponible en la información proporcionada, ya que no se aportan sus métricas en el mismo benchmark. El autor sí ofrece la comparación directa entre las variantes 64k y 128k del mismo tokenizador, donde la de 128k mejora la compresión (por ejemplo, CPT en polaco de 3,992 a 4,486) a cambio de duplicar el tamaño del vocabulario.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, razonar ni producir embeddings; solo tokeniza.
- Requiere normalización NFC previa: el texto NFD (letras polacas descompuestas) consume más tokens, lo que puede degradar métricas si no se controla.
- No añade BOS/EOS automáticamente (`add_bos_token: false`); el pipeline debe gestionar los tokens especiales de forma explícita.
- Integración con llama.cpp no verificada: necesita un parche en `src/llama-vocab.h`, `src/llama-vocab.cpp` y `conversion/base.py`; el autor indica que la equivalencia de ids entre HF y llama.cpp parcheado aún no está verificada.
- Cobertura desigual entre lenguas: la fertilidad en alemán (1,809) es notablemente peor que en inglés (1,149) o polaco (1,514), lo que encarece el alemán en tokens.
- Sesgos de dominio: el 29,6% del entrenamiento son sesiones de agentes y el 25,1% polaco; el rendimiento en dominios no representados (por ejemplo, lenguas no europeas o textos científicos muy especializados) puede ser peor.
- Riesgo de alucinación: no aplica al tokenizador en sí, pero un tokenizador mal adaptado puede fragmentar términos raros y aumentar la confusión del modelo que lo use.
- Licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento conservan sus propias licencias; el autor cita atribución a MCP-Atlas (Scale AI, CC BY 4.0) y a verified-mcp-tools (datos del Neuronto ARD Index, CC BY 4.0).
- Los 368 tokens con UTF-8 incompleto son normales en byte-level BPE, pero pueden complicar el truncado o el filtrado a nivel de token.
- Advertencia de producción: al sustituir un tokenizador en un modelo existente es obligatorio reentrenar los embeddings y validar la equivalencia de ids; no es un reemplazo directo.

## Enlaces

- Hugging Face: https://huggingface.co/gangel/grega-multi-v6.0c-64k
- Variante 128k: https://huggingface.co/gangel/grega-multi-v6.0c-128k
- Benchmark de tokenizadores multilingües: https://huggingface.co/datasets/eduagarcia/multilingual_tokenizer_benchmark
- Tokenizador de referencia de SlayerLab: https://huggingface.co/SlayerLab/slayer-tokenizer-v9.1
- MCP-Atlas (Scale AI): https://huggingface.co/datasets/ScaleAI/MCP-Atlas
- Neuronto ARD Index: https://neuronto.com
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
