# DarioSL/aciciapla-pl-en-code-64k

## Resumen

Aliciapla v0.2 "P42" 64k es un tokenizador BPE a nivel de byte para polaco, ingles y codigo, desarrollado por DarioSL dentro de la comunidad Fabryka AI. No es un modelo de lenguaje: es unicamente un tokenizador, sin pesos ni arquitectura neuronal asociada. Su interes reside en que aplica la tecnica SuperBPE (un BPE en dos etapas que anade "superpalabras", es decir, tokens que agrupan varias palabras dentro de una misma linea) sobre una mezcla de entrenamiento con un 42% de polaco, un 14,2% de ingles, un 12,7% de codigo y proporciones menores de agentes, matematicas, idiomas de la UE, chat y notacion.

El vocabulario tiene 65.536 IDs (256 bytes, 48.896 merges base, 16.128 merges de superpalabras y 256 tokens especiales) y esta disenado como miembro de un par anidado: sus IDs son un prefijo estricto de la variante de 128k, de modo que los embeddings del modelo de 64k son un subconjunto de los del de 128k. Incluye tokens especiales para tool calling, resultados de herramientas, modo de razonamiento (etiquetas think), FIM (fill-in-the-middle) y delimitacion de contenido no confiable, aunque no define plantilla de chat.

Es relevante para quienes entrenan modelos orientados a polaco y codigo y quieren medir el coste real en tokens antes de fijar el vocabulario: el autor publica comparativas de bytes por token (B/tok) frente a su version anterior v0.1, con intervalos de confianza bootstrap sobre un conjunto fuera de distribucion de 2026. El pre-tokenizador enviado coincide con el preset `superbpe` de llama.cpp, por lo que el fichero es compatible con llama.cpp estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte con SuperBPE en dos etapas (BPE base + merges de superpalabras) |
| Parametros totales | no aplica (tokenizador, sin pesos neuronales) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | polaco (pl), ingles (en), codigo; mezcla con idiomas de la UE, matematicas y notacion |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `training_config.json`, `SHA256SUMS` |
| Tamano de vocabulario | 65.536 IDs (256 bytes + 48.896 merges base + 16.128 merges de superpalabras + 256 especiales) |
| Longitud maxima de token | 32 bytes |
| Token `unk` | no existe; cada byte tiene su propio token |
| Normalizador | ninguno (20% de documentos polacos anadidos en forma NFD durante el entrenamiento) |
| Pre-tokenizador | preset `superbpe` de llama.cpp: `Digits` (individual_digits false), `Split` con lookahead `(?=(\d{3})+(?!\d))` (Isolated), `ByteLevel` (use_regex false) |
| Post-procesador | ninguno; bos/eos no se anaden automaticamente |
| Libreria | `tokenizers` (tambien usable con `transformers` como `PreTrainedTokenizerFast`) |
| SHA256 de `tokenizer.json` | `2954d10e98de12b6ec3fc3de2e47448a5ca28229a5063c8bdc3f6e70a16b14bd` |

## Arquitectura y entrenamiento

El tokenizador sigue el esquema SuperBPE descrito en arXiv 2503.13423. La etapa 1 es un BPE ordinario bajo un pre-tokenizador basado en regex; la etapa 2 anade merges que unen varias palabras en un unico token dentro de una misma linea, con la restriccion de que una superpalabra abarca como maximo 8 tokens base (`max_super_parts` 8) y no cruza saltos de linea ni digitos. El vocabulario se entreno con una regex mas fina (tipo o200k, con aislamiento de saltos de linea) y despues solo se sustituyo el pre-tokenizador enviado; el vocabulario y los merges no cambiaron. El autor mide un efecto de +0,003% en numero de tokens sobre su conjunto fuera de distribucion de 2026, con cerca del 30% de documentos que reciben IDs ligeramente distintos.

La mezcla base de entrenamiento, en porcentaje de bytes, es: polaco 42, ingles 14,215, codigo 12,692, agentes 3,554, matematicas 2,538, idiomas de la UE 5, chat 10 y notacion 10. Los digitos son tokens individuales (un digito = un token) y el vocabulario no contiene tokens multi-digito, de modo que la agrupacion de digitos del pre-tokenizador no altera los tokens de digitos. No hay normalizador; para mejorar el coste del texto NFD se anadio un 20% de documentos polacos en forma NFD durante el entrenamiento (`nfd_frac` 0,2). Los 256 tokens especiales ocupan el bloque 65280-65535 y son identicos en las variantes de 64k y 128k; en la de 128k los tokens regulares usan 0-65279 y 65536-131071.

## Capacidades

- Tokenizacion de texto polaco, ingles y codigo con un vocabulario de 65.536 IDs.
- Soporte de superpalabras: hasta 8 tokens base unidos en un solo token dentro de una linea, lo que reduce el numero de tokens en texto natural.
- Digitos como tokens individuales, sin tokens multi-digito.
- Cobertura completa de bytes sin token `unk`: cualquier entrada UTF-8 es representable.
- Tokens especiales para tool calling (`<|tool_call_start|>`, `<|tool_call_end|>`), resultados de herramientas (`<|tool_result_start|>`, `<|tool_result_end|>`), razonamiento (etiquetas think), FIM (`<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`), delimitacion de contenido no confiable (`<|untrusted_start|>`, `<|untrusted_end|>`), conversacion (`<|im_start|>`, `<|im_end|>`) y metadatos de repositorio (`<|repo_name|>`, `<|file_sep|>`).
- Compatibilidad con llama.cpp estandar gracias al preset `superbpe` del pre-tokenizador.
- Anidamiento con la variante de 128k: los IDs de 64k son prefijo estricto de los de 128k.
- No incluye plantilla de chat: los tokens existen pero no se define formato de conversacion.

## Casos de uso

- Entrenamiento de modelos de lenguaje orientados a polaco: el tokenizador reduce el coste en tokens del texto polaco (B/tok 4,709 en el conjunto fuera de distribucion de 2026, con mejora del +1,28% frente a v0.1) y permite fijar el vocabulario antes de disenar la arquitectura.
- Modelos de codigo con soporte de FIM: los tokens `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` permiten tareas de relleno en medio de codigo, utiles para autocompletado en editores.
- Asistentes con tool calling: los tokens de llamada y resultado de herramienta permiten serializar interacciones agente-herramienta en el flujo de tokens sin ambiguedad.
- Pipelines de CI/CD con contenido no confiable: el token `<|untrusted_start|>` y `<|untrusted_end|>` permite delimitar texto de usuarios, herramientas o web, y `split_special_tokens=True` evita que texto malicioso se interprete como token especial.
- Prototipado rapido en llama.cpp: al ser compatible con el preset `superbpe`, se puede cargar el `tokenizer.json` en llama.cpp estandar sin conversiones adicionales.
- Evaluacion comparativa de vocabularios: el par anidado 64k/128k permite entrenar con 64k y migrar a 128k reutilizando embeddings, util para experimentos de escalado de vocabulario.
- Procesamiento de documentacion tecnica bilingue polaco-ingles: la mezcla 42% PL / 14,2% EN y la presencia de tokens de notacion y matematicas cubren texto tecnico mixto.

## Benchmarks y rendimiento

Los datos publicados son mediciones propias del autor frente a su version anterior v0.1-64k, en bytes por token (B/tok, mayor es mejor). No se han publicado resultados de benchmarks de modelos en la informacion disponible, ya que se trata de un tokenizador.

Conjunto de desarrollo, media de 7 ejes (ronda 5), medido con el pre-tokenizador original (P42); el fichero enviado difiere en menos del 0,1% en numero de tokens:

| Metrica | v0.1-64k | P42 64k | Cambio |
|---|---:|---:|---:|
| Media 7 ejes (B/tok) | 3,8533 | 4,0330 | +4,66% |
| PL | no disponible | no disponible | +0,74% |
| EN | no disponible | no disponible | -3,62% |
| CODE | no disponible | no disponible | -4,62% |
| MATH | no disponible | no disponible | -1,51% |

Los ejes EU, CHAT y NOTATION se incluyen en la media, pero sus deltas por eje no se citan. Las puertas de la ronda 5 (a-f y B) pasan; superpalabras de mas de 8 tokens base: 0. Los conjuntos de desarrollo EU/CHAT/NOTATION provienen de las mismas fuentes que los nuevos pools de entrenamiento (documentos disjuntos), por lo que la ganancia media es una cota superior para benchmarks ocultos.

Texto fuera de distribucion (fuentes de 2026 ausentes del entrenamiento; IC bootstrap del 95%), medido con el pre-tokenizador original (P42); el fichero enviado difiere en menos del 0,1% en numero de tokens:

| Eje | v0.1-64k (B/tok) | Cambio de P42 64k frente a v0.1-64k [IC 95%] |
|---|---:|---|
| PL | 4,709 | +1,28% [+1,16; +1,40] |
| EN | 4,572 | -2,81% [-2,93; ...] (dato truncado en la informacion disponible) |

## Requisitos de hardware

- Al ser un tokenizador, no requiere VRAM ni GPU para inferencia; el coste es de CPU y memoria del proceso.
- El fichero `tokenizer.json` es de pequeno tamano (vocabulario de 65.536 IDs) y se carga en memoria de forma trivial.
- Despliegue mediante la libreria `tokenizers` (Rust/Python) o `transformers` con `AutoTokenizer`.
- Compatible con llama.cpp estandar gracias al preset `superbpe` del pre-tokenizador.
- No aplica latencia de inferencia neuronal; el rendimiento depende del backend de tokenizacion y del volumen de texto.
- No se dispone de datos de throughput medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Superpalabras | Licencia | Notas |
|---|---:|---|---|---|---|
| Aliciapla v0.2 P42 64k | 65.536 | pl, en, codigo | Si (max. 8 tokens base) | MIT | Compatible con llama.cpp; par anidado con 128k |
| Aliciapla v0.1 64k | 65.536 | pl, en, codigo | no disponible | no disponible | Version anterior del mismo autor; referencia de comparacion |
| Aliciapla v0.2 P42 128k | 131.072 | pl, en, codigo | Si | MIT | Variante superior del par anidado; IDs de 64k como prefijo |

No se dispone de comparacion con tokenizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene pesos; solo tokeniza.
- No incluye plantilla de chat, aunque existan los tokens `<|im_start|>` y `<|im_end|>`; el formato de conversacion debe definirse externamente.
- No anade bos/eos automaticamente; hay que insertar `tok.bos_token_id` y `tok.eos_token_id` en el codigo.
- Riesgo de inyeccion de tokens especiales: por defecto, el texto `<|eot|>` en la entrada se codifica como token especial. Para texto no confiable (usuarios, herramientas, web) debe usarse `tok(text, split_special_tokens=True)` en `transformers` o `t.encode_special_tokens = True` en `tokenizers`. `tokenizer_config.json` ya establece `split_special_tokens: true` por defecto.
- Sin normalizador: el texto NFD es ligeramente mas caro que el NFC, aunque se mitiga con el 20% de documentos NFD en el entrenamiento.
- El pre-tokenizador enviado difiere del usado en el entrenamiento del vocabulario; el autor mide un efecto de +0,003% en tokens, pero cerca del 30% de documentos reciben IDs distintos.
- Los deltas de los ejes EU, CHAT y NOTATION no se publican por eje, y la media de 7 ejes es una cota superior para benchmarks ocultos.
- El eje EN empeora un 2,81% en texto fuera de distribucion y el eje CODE un 4,62% en el conjunto de desarrollo; conviene evaluar el impacto en cargas centradas en ingles o codigo.
- El dato del intervalo de confianza para EN esta truncado en la informacion disponible.
- La licencia MIT permite uso comercial, pero al no haber modelo asociado no hay garantias de calidad de generacion.
- Vocabulario de 64k: si se necesita mayor cobertura, existe la variante de 128k con IDs anidados.

## Enlaces

- Hugging Face: https://huggingface.co/DarioSL/aciciapla-pl-en-code-64k
- Paper SuperBPE: arXiv 2503.13423 (referenciado en la model card)
- Preset `superbpe` de llama.cpp (referenciado en la model card)
