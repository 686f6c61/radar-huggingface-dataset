# DarioSL/aciciapla-pl-en-code-64k-ns

## Resumen

`DarioSL/aciciapla-pl-en-code-64k-ns` es un tokenizer BPE a nivel de byte (byte-level BPE) para polaco, ingles y codigo, desarrollado por DarioSL en el marco de la comunidad Fabryka AI. No es un modelo de lenguaje: es exclusivamente un fichero de tokenizacion de 65.536 IDs (256 bytes + 65.024 merges + 256 tokens especiales) que se distribuye a traves de la libreria `tokenizers` de Hugging Face. Su interes radica en que esta disenado especificamente para un corpus trilingue con un 42% de contenido en polaco, algo poco habitual en tokenizers genericos orientados a ingles.

La variante `-ns` significa "no superwords": aplica unicamente la primera etapa de SuperBPE (BPE plano), sin la segunda etapa que genera tokens multi-palabra. Segun el autor, esto sacrifica compresion (produce mas tokens por texto que su hermano con superwords) pero mejora la calidad del modelo a pequena escala: en una comprobacion con un modelo de 30 millones de parametros obtuvo un bits per byte inferior, tambien con el mismo numero de pasos de entrenamiento.

Es relevante para quienes entrenan modelos pequenos o medianos en polaco e ingles con codigo, donde la calidad por paso de entrenamiento importa mas que la longitud de secuencia, y como referencia de diseno de tokenizers con soporte nativo de tokens de herramientas, razonamiento y relleno de codigo (FIM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE a nivel de byte (byte-level BPE), sin normalizador, primera etapa de SuperBPE |
| Parametros totales | no aplica (tokenizer, no modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizer) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl), ingles (en); mezcla de entrenamiento con codigo, matematicas, agentes, lenguas de la UE, chat y notacion |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `training_config.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El tokenizer es BPE plano a nivel de byte con un vocabulario de 65.536 IDs: 256 bytes base, 65.024 merges y 256 tokens especiales (IDs 65280-65535). No tiene normalizador. El pre-tokenizer es el preset `seed-coder` de llama.cpp, compuesto por un `Split` con comportamiento `Isolated` y la regex `(?i:'s|'t|'re|'ve|'m|'ll|'d)|[^\r\n\p{L}\p{N}]?\p{L}+|\p{N}{1}| ?[^\s\p{L}\p{N}\r\n]+|\s*[\r\n]+|\s+(?!\S)|\s+`, seguido de `ByteLevel` con `use_regex` desactivado. Los digitos se tokenizan uno a uno (rama `\p{N}{1}`). El token mas largo mide 31 bytes (`max_token_bytes` 32) y no existe token `unk`: cada byte tiene su propio token. No hay post-procesador, por lo que bos/eos no se anaden automaticamente.

La mezcla de entrenamiento base, en porcentaje de bytes, es: polaco 42, ingles 14,215, codigo 12,692, agentes 3,554, matematicas 2,538, lenguas de la UE 5, chat 10 y notacion 10. Durante el entrenamiento se anadio ademas un 20% de documentos polacos en forma NFD (`nfd_frac` 0,2), aunque el texto NFD sigue costando mas tokens. Esta variante desactiva la segunda etapa de SuperBPE (sin superwords, `scope` none). El fichero de 64k se entreno de forma independiente del de 128k (`aciciapla-pl-en-code-128k-ns`); no son un par anidado y los IDs del 64k no son prefijo de los del 128k.

## Capacidades

- Tokenizacion de texto en polaco e ingles con soporte de codigo fuente, matematicas y notacion.
- Tokenizacion sin perdida (lossless) en los conjuntos evaluados: la distancia de Levenshtein por bytes entre entrada y `decode(encode(text))` es cero.
- Tokens especiales para tool calling: `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`.
- Tokens especiales para razonamiento: etiquetas think (`<|think_start|>`, `<|think_end|>`).
- Tokens para relleno de codigo (FIM): `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`.
- Tokens para contexto de repositorio: `<|repo_name|>`, `<|file_sep|>`.
- Tokens de delimitacion de contenido no confiable: `<|untrusted_start|>`, `<|untrusted_end|>`.
- Tokens de chat genericos (`<|im_start|>`, `<|im_end|>`) y 237 IDs reservados.
- Separacion opcional de tokens especiales en texto no confiable (`split_special_tokens: true` por defecto en `tokenizer_config.json`).
- No incluye plantilla de chat: los tokens existen, pero no se define ningun formato de conversacion.

## Casos de uso

- Entrenamiento de modelos pequenos en polaco e ingles: el autor reporta mejor bits per byte en un modelo de 30M de parametros frente a la variante con superwords, lo que lo hace adecuado cuando prima la calidad del modelo sobre la longitud de secuencia.
- Tokenizacion de corpus de codigo con FIM: los tokens `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` permiten construir tareas de infilling de codigo sin definir tokens adicionales.
- Pipelines de agentes con tool calling: los tokens de llamada y resultado de herramienta (`<|tool_call_start|>`, `<|tool_result_end|>`, etc.) permiten estructurar trazas de agente de varios pasos en el preprocesado.
- Preprocesado de repositorios: `<|repo_name|>` y `<|file_sep|>` facilitan concatenar ficheros de un mismo repositorio manteniendo la estructura en la secuencia tokenizada.
- Entrenamiento con modo de razonamiento: las etiquetas think permiten delimitar cadenas de razonamiento en los datos de entrenamiento sin recurrir a tokens fuera de vocabulario.
- Tratamiento seguro de texto no confiable: con `split_special_tokens=True` o `encode_special_tokens=True`, el texto de usuarios, herramientas o web que contenga literales como `<|eot|>` no se interpreta como token especial, algo critico en pipelines expuestos a entrada externa.
- Evaluacion comparativa de tokenizers: las metricas publicadas (B/tok, EBPB, H1_BPB, paridad PL/EN) permiten usarlo como referencia al disenar tokenizers bilingues polaco-ingles.

## Benchmarks y rendimiento

Resultados propios del autor sobre un conjunto OOD (464 documentos PL, 786 EN, 432 de codigo). B/tok = bytes UTF-8 por token (mayor es mejor); EBPB = entropy bits per byte (menor es mejor); H1_BPB = entropia unigrama normalizada; lossless indica si la reconstruccion es exacta.

| Conjunto | Tokenizer | B/tok | V_obs | EBPB(obs) | EBPB_full | H1_BPB | Lossless |
|---|---|---:|---:|---:|---:|---:|---|
| PL | v0.1-64k | 4,709 | 22648 | 3,072 | 3,398 | 2,401 | si |
| PL | P42 64k (superwords) | 4,769 | 23672 | 3,047 | 3,355 | 2,377 | si |
| PL | P42-ns 64k | 4,365 | 22899 | 3,318 | 3,666 | 2,404 | si |
| EN | v0.1-64k | 4,572 | 19896 | 3,123 | 3,499 | 2,474 | si |
| EN | P42 64k (superwords) | 4,449 | 18100 | 3,179 | 3,597 | 2,531 | si |
| EN | P42-ns 64k | 4,034 | 16156 | 3,466 | no disponible | no disponible | no disponible |

El autor senala que esta variante sin superwords produce mas tokens por texto que su hermano con superwords en todos los conjuntos, pero que en la comprobacion con un modelo de 30M de parametros obtuvo menor bits per byte con el mismo numero de pasos. No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K) porque no se libera ningun modelo con este tokenizer.

## Requisitos de hardware

- No aplica VRAM de inferencia: es un tokenizer, no un modelo de lenguaje.
- Coste de computo minimo: la tokenizacion BPE a nivel de byte se ejecuta en CPU en microsegundos por documento; no requiere GPU.
- Despliegue mediante la libreria `tokenizers` (Rust) o mediante `transformers.AutoTokenizer` (`PreTrainedTokenizerFast`).
- Integrable en pipelines de entrenamiento (por ejemplo, pre-tokenizacion offline de corpus) sin dependencias de aceleradores.
- No hay datos de latencia o throughput publicados; al tratarse de un tokenizer, el rendimiento depende del backend de `tokenizers`.

## Comparativa con modelos similares

| Tokenizer | Vocabulario | Idiomas | Superwords | Licencia | Notas |
|---|---:|---|---|---|---|
| P42-ns 64k (este) | 65.536 | pl, en, codigo | no | MIT | Mejor EBPB a pequena escala segun el autor |
| aciciapla-pl-en-code-64k (P42) | 65.536 | pl, en, codigo | si | MIT | Mayor B/tok (mejor compresion), peor EBPB en la prueba de 30M |
| aciciapla v0.1-64k | 65.536 | pl, en, codigo | no disponible | no disponible | Release anterior del mismo autor; peor B/tok en PL y EN que P42 |
| aciciapla-pl-en-code-128k-ns | 131.072 | pl, en, codigo | no | MIT | Fichero independiente, no anidado con el de 64k |

## Limitaciones y advertencias

- No es un modelo: no genera texto ni tiene pesos; solo tokeniza.
- No incluye plantilla de chat, aunque defina tokens de chat (`<|im_start|>`, `<|im_end|>`); el formato de conversacion debe definirse externamente.
- Menor compresion que la variante con superwords: mas tokens por texto en todos los conjuntos evaluados (por ejemplo, 4,365 frente a 4,769 B/tok en PL), lo que encarece el entrenamiento e inferencia en secuencias largas.
- El texto en forma NFD cuesta notablemente mas tokens que el NFC, pese al 20% de documentos NFD anadidos en entrenamiento.
- Los IDs del fichero de 64k no son prefijo de los del fichero de 128k; no se pueden intercambiar asumiendo correspondencia.
- Riesgo de inyeccion de tokens especiales: por defecto `transformers` interpreta literales como `<|eot|>` como token especial; para texto no confiable hay que usar `split_special_tokens=True` o `encode_special_tokens=True`.
- No hay token `unk`, lo que evita fallos de codificacion pero puede inflar la longitud en textos fuera de dominio.
- Los benchmarks publicados son mediciones propias del autor, no verificadas de forma independiente, y se limitan a comparaciones con sus releases anteriores.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/DarioSL/aciciapla-pl-en-code-64k-ns
- Paper de SuperBPE (arXiv 2503.13423): https://arxiv.org/abs/2503.13423
- Preset `seed-coder` de llama.cpp (pre-tokenizer): no disponible como enlace directo en la informacion proporcionada
- Repositorio de `tokenizers` (Hugging Face): https://github.com/huggingface/tokenizers
- Repositorio de `transformers` (Hugging Face): https://github.com/huggingface/transformers
