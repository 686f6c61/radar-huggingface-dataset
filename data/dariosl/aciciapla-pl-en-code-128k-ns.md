# DarioSL/aciciapla-pl-en-code-128k-ns

## Resumen

Aciciapla v0.2 P42-ns 128k es un tokenizador BPE (byte-level) para polaco, ingles y codigo, desarrollado por DarioSL en el seno de la comunidad Fabryka AI. No es un modelo de lenguaje: se distribuye exclusivamente como tokenizador autonomo de 131.072 IDs (256 bytes + 130.560 merges + 256 tokens especiales), con licencia MIT y libreria `tokenizers`. Su rasgo definitorio es que desactiva la segunda etapa de SuperBPE, por lo que no genera superwords (tokens multi-palabra) y mantiene un vocabulario de merges estrictamente BPE plano.

La relevancia de esta variante reside en el compromiso que plantea: al no usar superwords, produce mas tokens por texto que su hermano `aciciapla-pl-en-code-128k` (menor compresion), pero en una comprobacion con un modelo de 30M de parametros obtuvo un bits per byte inferior (mejor modelado) con el mismo numero de pasos de entrenamiento. Es, por tanto, una eleccion orientada a calidad de modelo a pequena escala, no a longitud de secuencia.

El tokenizador cubre polaco (42% de la mezcla de bytes), ingles (14,2%), codigo (12,7%), agentes (3,6%), matematicas (2,5%), lenguas de la UE (5%), chat (10%) y notacion (10%), con un pre-tokenizer basado en el preset `seed-coder` de llama.cpp y un token mas largo de 31 bytes. No se publica ningun modelo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BPE byte-level plano (sin segunda etapa SuperBPE, sin superwords) |
| Parametros totales | no aplica (tokenizador, no modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador; el nombre 128k se refiere al tamano de vocabulario, 131.072 IDs) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | pl, en (con cuotas de code, agent, math, EU languages, chat, notation en la mezcla) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `training_config.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El tokenizador implementa BPE byte-level puro: 256 bytes base, 130.560 merges y 256 tokens especiales, totalizando 131.072 IDs. No hay normalizador, no hay post-procesador (bos/eos no se anaden automaticamente) y no existe token `unk`, ya que cada byte dispone de su propio token. El pre-tokenizer es el preset `seed-coder` de llama.cpp, identico en entrenamiento y en el fichero distribuido: un `Split` con comportamiento `Isolated` y la expresion regular `(?i:'s|'t|'re|'ve|'m|'ll|'d)|[^\r\n\p{L}\p{N}]?\p{L}+|\p{N}{1}| ?[^\s\p{L}\p{N}\r\n]+|\s*[\r\n]+|\s+(?!\S)|\s+`, seguido de `ByteLevel` con `use_regex` desactivado. Los digitos se tokenizan uno a uno mediante la rama `\p{N}{1}`. El token mas largo mide 31 bytes (`max_token_bytes` 32).

La mezcla de entrenamiento, en porcentaje de bytes, es: PL 42, EN 14,215, code 12,692, agent 3,554, math 2,538, EU languages 5, chat 10, notation 10. Un 20% de los documentos polacos se anadieron adicionalmente en forma NFD (`nfd_frac` 0,2), aunque el texto NFD sigue costando mas tokens. La variante P42-ns comparte mezcla y cuota del 42% de polaco con la P42sc (con superwords), pero desactiva la etapa 2 de SuperBPE. Es un fichero de 128k independiente del de 64k (`aciciapla-pl-en-code-64k-ns`); no forman pareja anidada, y los 256 IDs especiales se situan en la parte alta del vocabulario (130816-131071), no en 65280-65535 como en los ficheros de 64k.

## Capacidades

- Tokenizacion lossless de texto polaco, ingles y codigo fuente (verificado con distancia de edicion byte a byte igual a cero en el conjunto OOD).
- Tokenizacion de codigo con soporte de tokens FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`) para tareas de infilling.
- Tokens de chat y agentes predefinidos: `<|im_start|>`, `<|im_end|>`, `<|eot|>`, `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`, `<|untrusted_start|>`, `<|untrusted_end|>`, `<|repo_name|>`, `<|file_sep|>`.
- Tokens de razonamiento mediante etiquetas think (`<|think_start|>`, `<|think_end|>`).
- Sin plantilla de chat definida: los tokens existen, pero no se especifica formato de conversacion.
- Manejo seguro de texto no confiable mediante `split_special_tokens=True` (por defecto en `tokenizer_config.json`) o `encode_special_tokens = True` en la libreria `tokenizers`.
- Segmentacion de digitos uno a uno (un digito = un token), lo que facilita el alineamiento numerico.
- Soporte bilingue pl/en con paridad PL/EN medida sobre FLORES-200 devtest y Belebele.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero para polaco e ingles: la mezcla con 42% de polaco y cuotas explicitas de codigo, matematicas y chat lo hace adecuado como tokenizador base en preentrenamientos bilingues, especialmente cuando se prioriza la calidad del modelo a escala pequena frente a la compresion.
- Modelos pequenos (decenas de millones de parametros): segun la model card, en una comprobacion con 30M de parametros este tokenizador dio mejor bits per byte que su hermano con superwords, por lo que encaja en experimentos academicos y prototipos de bajo coste.
- Relleno de codigo (code infilling): los tokens FIM permiten tareas de completado en medio de un fichero, utiles en asistentes de programacion y pipelines de generacion de tests.
- Formateo de conversaciones y agentes: los tokens `<|im_start|>`, `<|tool_call_start|>` y `<|tool_result_start|>` permiten construir formatos de dialogo y de llamada a herramientas, aunque el desarrollador debe definir la plantilla de chat, ya que no viene incluida.
- Preprocesado de corpus mixtos pl/en/codigo: sirve para tokenizar datasets heterogeneos con cuotas conocidas de cada dominio antes de entrenar o evaluar modelos.
- Aislamiento de texto no confiable: en aplicaciones con entrada de usuario, web o resultados de herramientas, `split_special_tokens=True` evita que cadenas como `<|eot|>` se interpreten como tokens especiales, lo que resulta util en pipelines de seguridad y saneamiento.
- Evaluacion comparativa de tokenizadores: sus metricas publicadas (B/tok, V_obs, EBPB, H1_BPB, paridad PL/EN) permiten usarlo como referencia en estudios de compresion y equidad entre idiomas.

## Benchmarks y rendimiento

Resultados propios del autor sobre un conjunto OOD de 464 documentos PL, 786 EN y 432 de codigo. B/tok = bytes UTF-8 por token (mayor es mejor); EBPB = bits por byte efectivos (menor es mejor); H1_BPB = entropia unigrama por byte.

| Conjunto | Tokenizador | B/tok | V_obs | EBPB(obs) | EBPB_full | H1_BPB | Lossless |
|---|---|---:|---:|---:|---:|---:|---|
| PL | v0.1-128k | 5,215 | 31.925 | 2,869 | 3,260 | 2,214 | si |
| PL | P42 128k (superwords) | 5,265 | 32.951 | 2,850 | 3,229 | 2,197 | si |
| PL | P42-ns 128k | 4,692 | 30.263 | 3,173 | 3,624 | 2,233 | si |

La model card indica que P42-ns produce mas tokens que el hermano con superwords en todos los conjuntos, pero obtuvo mejor bits per byte en la comprobacion con modelo de 30M de parametros al mismo numero de pasos. No se publican resultados completos para los conjuntos EN y code en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM para inferencia: es un tokenizador, no un modelo de lenguaje.
- El coste computacional es de CPU y memoria RAM; `tokenizer.json` es un fichero de vocabulario de 131.072 IDs que se carga en memoria del proceso.
- Cabe en cualquier maquina, incluidos entornos de CI y contenedores ligeros.
- Despliegue mediante la libreria `tokenizers` (Rust/Python) o `transformers` con `PreTrainedTokenizerFast`; no requiere GPU ni frameworks de inferencia como vLLM, llama.cpp u Ollama.
- Latencia y throughput no publicados; dependen del backend y del tamano del texto.

## Comparativa con modelos similares

| Tokenizador | Tamano de vocabulario | Superwords | Idiomas | Licencia | B/tok (PL) | EBPB(obs) (PL) |
|---|---|---:|---|---|---:|---:|
| P42-ns 128k (este) | 131.072 | no | pl, en, code | MIT | 4,692 | 3,173 |
| P42 128k (superwords) | 131.072 | si | pl, en, code | MIT | 5,265 | 2,850 |
| v0.1-128k | 131.072 | no disponible | pl, en, code | MIT | 5,215 | 2,869 |

Los tres comparten tamano de vocabulario y licencia; la diferencia esta en la compresion (superwords) frente a la calidad de modelado a pequena escala (P42-ns). No se dispone de comparacion con tokenizadores externos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no tiene capacidades de inferencia; solo tokeniza.
- Menor compresion que el hermano con superwords en todos los conjuntos (4,692 frente a 5,265 B/tok en PL), lo que implica secuencias mas largas y mayor coste en contexto para el mismo texto.
- El texto en forma NFD cuesta notablemente mas tokens que el NFC, pese a que un 20% de los documentos polacos se entrenaron en NFD.
- No hay plantilla de chat definida: los tokens de conversacion existen, pero el formato debe implementarlo el usuario.
- No se anaden bos/eos automaticamente; hay que insertarlos explicitamente en el codigo.
- Riesgo de inyeccion de tokens especiales con texto no confiable si no se usa `split_special_tokens=True` o `encode_special_tokens = True`.
- Los IDs especiales estan en 130816-131071, no en 65280-65535 como en los ficheros de 64k; no es un par anidado con `aciciapla-pl-en-code-64k-ns`, por lo que no se pueden intercambiar sin ajustar el codigo.
- Cobertura limitada a polaco e ingles (mas codigo); otras lenguas solo aparecen con cuota del 5% en la mezcla.
- Sin datos publicados de sesgos, alucinacion o rendimiento en produccion, al no existir modelo asociado.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar los checksums de `SHA256SUMS`.

## Enlaces

- Hugging Face: https://huggingface.co/DarioSL/aciciapla-pl-en-code-128k-ns
- Paper SuperBPE (arXiv 2503.13423): https://arxiv.org/abs/2503.13423
- Preset `seed-coder` de llama.cpp: no disponible como enlace directo en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
