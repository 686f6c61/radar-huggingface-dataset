# DarioSL/aciciapla-pl-en-code-128k

## Resumen

Aliciapla v0.2 "P42" 128k es un tokenizador BPE a nivel de byte para polaco, ingles y codigo, desarrollado por DarioSL en el seno de la comunidad Fabryka AI. No es un modelo de lenguaje: se distribuye unicamente como tokenizer (libreria `tokenizers`) y su proposito es servir de base para entrenar modelos desde cero con una tokenizacion eficiente en polaco y codigo, manteniendo un rendimiento razonable en ingles. El sufijo "P42" indica que el polaco constituye el 42% de la mezcla base de entrenamiento.

Tecnicamente implementa SuperBPE en dos etapas (paper arXiv 2503.13423): una primera fase de BPE convencional bajo un pre-tokenizador regex y una segunda que anade "superwords", merges que unen varias palabras en un solo token dentro de una misma linea. El vocabulario final tiene 131.072 IDs (130.560 merges y 256 tokens especiales), con un maximo de 32 bytes por token y digitos individuales.

Su relevancia practica es doble: por un lado, el pre-tokenizador incluido coincide con el preset `superbpe` de llama.cpp, por lo que es compatible con la herramienta estandar; por otro, la variante de 64k es un prefijo estricto de esta, lo que permite reutilizar embeddings entre ambos tamanos. La licencia MIT facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte con SuperBPE (dos etapas) |
| Parametros totales | no disponible (no es un modelo de lenguaje) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no es un modelo; el nombre "128k" se refiere al tamano del vocabulario, no al contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Polaco (pl), ingles (en), codigo; mezcla con lenguas de la UE, matematicas, chat y notacion |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json`, `special_tokens_map.json`, `training_config.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema SuperBPE en dos fases. La etapa 1 aplica BPE convencional bajo un pre-tokenizador regex; la etapa 2 anade merges de superwords que combinan varias palabras en un unico token dentro de una linea, sin saltos de linea ni digitos, con un maximo de 8 tokens base por superword (`max_super_parts` 8). El vocabulario de 128k se construye extendiendo el de 64k (48.896 merges base + 16.128 superwords) con 65.536 superwords adicionales, hasta 81.664 superwords, mas 256 tokens especiales.

La mezcla base de entrenamiento, en porcentaje de bytes, es: polaco 42, ingles 14,215, codigo 12,692, agente 3,554, matematicas 2,538, lenguas de la UE 5, chat 10 y notacion 10. Los digitos se tokenizan individualmente (un digito = un token) y el vocabulario no contiene tokens multi-digito. No hay normalizador; durante el entrenamiento se anadio un 20% de documentos polacos en forma NFD (`nfd_frac` 0,2), de modo que el texto NFD resulta solo ligeramente mas caro que el NFC. El pre-tokenizador incluido es identico al preset `superbpe` de llama.cpp: `Digits` (con `individual_digits` false), seguido de `Split` con el patron lookahead `(?=(\d{3})+(?!\d))` (comportamiento `Isolated`) y despues `ByteLevel` (`use_regex` false). El vocabulario se entreno con un regex mas fino (tipo o200k, con aislamiento de saltos de linea) y solo se sustituyo el pre-tokenizador final, con un efecto medido de +0,08% en el recuento de tokens sobre el conjunto out-of-distribution de 2026.

## Capacidades

- Tokenizacion BPE a nivel de byte para polaco, ingles y codigo, con cobertura completa de bytes (no hay token `unk`).
- Generacion de superwords: merges que agrupan varias palabras en un token dentro de una linea, con un maximo de 8 tokens base.
- Tokenizacion de digitos individuales, sin tokens multi-digito.
- 256 tokens especiales en el bloque 65280-65535, identicos en las variantes 64k y 128k: `<|eot|>`, `<|bos|>`, `<|pad|>`, `<|im_start|>`, `<|im_end|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|think_start|>`, `<|think_end|>`, `<|tool_call_start|>`, `<|tool_call_end|>`, `<|tool_result_start|>`, `<|tool_result_end|>`, `<|untrusted_start|>`, `<|untrusted_end|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>` y 236 tokens reservados.
- Soporte de tokens para tool calling y resultados de herramientas a nivel de vocabulario (sin plantilla de chat definida).
- Compatibilidad con llama.cpp mediante el preset `superbpe`.
- Anidamiento: el vocabulario de 64k es un prefijo estricto del de 128k (mismos IDs, mismos tokens especiales), lo que permite reutilizar embeddings.

## Casos de uso

- Entrenamiento de modelos de lenguaje desde cero para polaco: la mezcla P42 (42% polaco) y la tokenizacion por bytes hacen que el polaco resulte mas barato en tokens que con vocabularios centrados en ingles, lo que reduce el coste de entrenamiento e inferencia en este idioma.
- Modelos de codigo con soporte de FIM: los tokens `<|fim_prefix|>`, `<|fim_middle|>` y `<|fim_suffix|>` permiten entrenar tareas de infilling (relleno de codigo) directamente, utiles en asistentes de autocompletado en IDE.
- Agentes con tool calling: los tokens `<|tool_call_start|>`, `<|tool_result_start|>` y `<|untrusted_start|>` permiten marcar llamadas a herramientas y contenido no fiable a nivel de tokenizador, lo que simplifica el parseo en pipelines de agentes.
- Razonamiento con modo thinking: los tokens `<|think_start|>` y `<|think_end|>` permiten delimitar cadenas de razonamiento en el entrenamiento y la inferencia, sin necesidad de definir un formato de chat ad hoc.
- Integracion en llama.cpp: al usar el preset `superbpe` como pre-tokenizador, el tokenizador puede cargarse en llama.cpp sin conversiones adicionales, lo que facilita prototipado y despliegue en entornos C++.
- Investigacion sobre tokenizacion multilingue: la estructura anidada 64k/128k y los datos de B/tok por eje (PL, EN, CODE, EU, MATH, CHAT, NOTATION) permiten estudiar el compromiso entre tamano de vocabulario y eficiencia por idioma.
- Preprocesado de corpus mixtos polaco-ingles-codigo: la tokenizacion de digitos individuales y la ausencia de normalizador facilitan el tratamiento de datos tabulares, logs y notacion cientifica sin perdida de informacion.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones propias del autor frente a su version anterior v0.1-128k. B/tok = bytes UTF-8 por token (mayor es mejor).

| Metrica | v0.1-128k | P42 128k | Cambio |
|---|---:|---:|---:|
| Media de 7 ejes (B/tok) | 4,2022 | 4,4358 | +5,56% |
| PL | no disponible | no disponible | +0,48% |
| EN | no disponible | no disponible | -3,68% |
| CODE | no disponible | no disponible | -4,45% |
| MATH | no disponible | no disponible | -1,71% |

Las cifras se midieron con el pre-tokenizador original (P42); el archivo distribuido difiere en menos del 0,1% en recuento de tokens. Los ejes EU, CHAT y NOTATION se incluyen en la media pero sus deltas por eje no se citan. Los conjuntos de desarrollo de EU/CHAT/NOTATION proceden de las mismas fuentes que los nuevos pools de entrenamiento (documentos disjuntos), por lo que la ganancia media es una cota superior para benchmarks ocultos. No se han publicado resultados de benchmarks de modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un tokenizador, no un modelo de lenguaje.
- GPU recomendadas: no aplica; la tokenizacion se ejecuta en CPU.
- Cabe en cualquier consumer GPU: no aplica (no requiere GPU).
- Opciones de despliegue: `transformers` (`AutoTokenizer`), libreria `tokenizers` (`Tokenizer.from_file`), llama.cpp con el preset `superbpe`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros tokenizadores en la informacion proporcionada. La unica referencia disponible es la version anterior del propio autor (v0.1-128k), ya recogida en la seccion de benchmarks.

| Tokenizador | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Aliciclapla v0.2 P42 128k | 131.072 IDs | pl, en, codigo | MIT | Hugging Face |
| Aliciclapla v0.1 128k | 131.072 IDs | pl, en, codigo | MIT | Hugging Face |
| Aliciclapla v0.2 P42 64k | 65.536 IDs | pl, en, codigo | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; solo tokeniza. Cualquier expectativa de inferencia es incorrecta.
- No hay plantilla de chat definida: los tokens `<|im_start|>` y `<|im_end|>` existen, pero el autor no especifica ningun formato de conversacion, lo que obliga a definirlo al entrenar.
- El tokenizador no anade bos/eos automaticamente; hay que insertar `tok.bos_token_id` y `tok.eos_token_id` de forma explicita en el codigo.
- Riesgo de inyeccion de tokens especiales: por defecto, el texto `<|eot|>` en la entrada se codifica como token especial. Para texto no fiable (usuarios, herramientas, web) debe usarse `tok(text, split_special_tokens=True)` en `transformers` o `t.encode_special_tokens = True` en `tokenizers`. `tokenizer_config.json` ya activa `split_special_tokens: true` por defecto.
- El pre-tokenizador distribuido difiere del usado en el entrenamiento del vocabulario (regex mas fino tipo o200k); el autor mide un +0,08% en recuento de tokens y cambios de IDs en aproximadamente el 30% de documentos, lo que puede afectar a la reproducibilidad exacta de los resultados.
- La ganancia media del +5,56% en B/tok es una cota superior: los conjuntos de desarrollo comparten fuentes con los pools de entrenamiento, aunque sean documentos disjuntos.
- El rendimiento en ingles y codigo empeora respecto a v0.1 (-3,68% y -4,45% en B/tok): no es adecuado si el objetivo principal es eficiencia en ingles o codigo.
- No hay datos de sesgos, alucinacion ni rendimiento en produccion porque no es un modelo generativo.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/DarioSL/aciciapla-pl-en-code-128k
- Variante 64k: https://huggingface.co/DarioSL/aciciapla-pl-en-code-64k
- Paper SuperBPE: https://arxiv.org/abs/2503.13423
- Preset `superbpe` de llama.cpp: no disponible como enlace directo en la informacion proporcionada.
