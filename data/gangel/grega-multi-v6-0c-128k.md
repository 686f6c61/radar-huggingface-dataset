# gangel/grega-multi-v6.0c-128k

## Resumen

grega-multi-v6.0c-128k es un tokenizador de tipo byte-level BPE desarrollado por gangel, no un modelo de lenguaje completo. Su funcion es convertir texto en secuencias de identificadores para alimentar modelos de lenguaje, y esta disenado de forma especifica para el polaco, el ingles, otras siete lenguas europeas, codigo y sesiones de agentes con tool calling. El vocabulario contiene 131.072 identificadores y es la variante C de la familia GregA v6, la version de mayor tamano frente a la variante de 64k.

La relevancia de este componente reside en su cobertura: incorpora 18.460 tokens multi-palabra (14,1% del vocabulario) gracias a la tecnica SuperBPE, que aprende fusiones sobre fragmentos que pueden cruzar limites de palabra sin atravesar saltos de linea. Ademas, reserva un bloque de 256 tokens especiales con etiquetas para inicio y fin de secuencia, turnos de conversacion, llamadas a herramientas, modo de razonamiento y FIM, lo que lo hace apto para pipelines de agentes.

El tokenizador se publica bajo licencia Apache 2.0, con un tokenizer.json completo que puede cargarse mediante AutoTokenizer o la libreria tokenizers. Su integracion en llama.cpp requiere un parche, ya que ninguna pre-tokenizacion de upstream reconoce su expresion regular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Byte-level BPE con SuperBPE (dos etapas) |
| Parametros totales | no aplica (es un tokenizador) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (el sufijo 128k se refiere al tamano del vocabulario) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | pl, en, de, es, fr, it, cs, uk, nl y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | tokenizer.json (Hugging Face y libreria tokenizers) |

## Arquitectura y entrenamiento

El tokenizador emplea un esquema BPE en dos etapas. La primera cubre 98.048 identificadores: los 256 bytes iniciales mas fusiones BPE ordinarias dentro de palabras individuales. La segunda anade 32.768 identificadores mediante fusiones SuperBPE aprendidas sobre piezas que pueden abarcar varias palabras (superwords de hasta 32 bytes, nunca a traves de un salto de linea). El bloque final de 256 identificadores (130.816-131.071) contiene tokens especiales con los mismos nombres y orden que slayer-tokenizer-v9.1 de SlayerLab: bos, eot, pad, im_start, im_end, tool-call, think, FIM y reservados.

El entrenamiento se realizo sobre 5,1 G de caracteres muestreados por cuota de caracteres: polaco 25,1% (FineWeb-2 pl, mC4 pl, SpeakLeash), ingles 15,1% (C4 en, Wikipedia en), otras lenguas 10,1% (FineWeb-2 de, es, fr, it, cs, uk, nl a partes iguales), codigo y Markdown 19,5% (The Stack v2 filtrado por calidad educativa: Python, JS, TS, Java, C, C++, Go, Rust, Shell y Markdown), sesiones de agentes 29,6% (mensajes de usuario y asistente, argumentos de tool-call y resultados de herramientas, sin razonamiento; trayectorias publicas de Hermes agent, Terminal-Bench, ToolBench, MCP-Atlas, Playwright MCP y Codex tool-use) y definiciones de herramientas 0,5% (esquemas MCP de verified-mcp-tools). Se excluyeron las filas con U+FFFD.

Entre las innovaciones destacables: 11.829 tokens contienen diacriticos polacos y 4.292 cirilico; los digitos se agrupan en bloques de hasta 3 contados desde la derecha; 530 tokens contienen un caracter UTF-8 incompleto, algo normal en BPE a nivel de byte. La higiene se verifico con decode(encode(x)) == x sobre 6.131 textos reservados y casos limite (NFD, emoji, CJK, caracteres de control, espacios largos), con 0 tokens muertos (los 130.286 tokens UTF-8 completos son alcanzables) y los 1.110 grupos de digitos presentes.

## Capacidades

- Tokenizacion byte-level robusta: cubre cualquier entrada UTF-8 sin tokens desconocidos.
- Compresion multilingue: CPT de 4,486 en polaco, 4,755 en ingles, 3,966 en espanol, 3,834 en frances y 3,746 en codigo.
- Soporte nativo de tokens especiales para agentes: tool-call, resultados de herramientas y definiciones de herramientas.
- Etiquetas de turno de conversacion (im_start, im_end) y etiquetas think para modo de razonamiento.
- Tokens FIM (fill-in-the-middle) para tareas de completado de codigo.
- Fusiones multi-palabra (SuperBPE) que reducen la fertilidad en textos con frases frecuentes.
- Manejo correcto de diacriticos polacos, cirilico y digitos agrupados.
- Compatibilidad con AutoTokenizer y PreTrainedTokenizerFast de Hugging Face.

## Casos de uso

- Entrenamiento de modelos multilingues europeos: el vocabulario equilibra polaco, ingles y siete lenguas adicionales, lo que reduce el coste por token en corpus mixtos y mejora la paridad respecto al ingles en FLORES+.
- Agentes con tool calling: los tokens especiales dedicados a llamadas y resultados de herramientas permiten serializar sesiones de agente sin ambiguedad, lo que simplifica el parseo en produccion.
- Generacion de codigo asistida: la cobertura de diez lenguajes de programacion y los tokens FIM lo hacen apto para modelos de completado en IDE.
- Atencion al cliente multilingue: la compresion en es, fr, it y de reduce el numero de tokens por consulta y, con ello, el coste de inferencia en despliegues europeos.
- Preprocesado de corpus para investigacion: la higiene verificada (sin tokens muertos, sin saltos de linea dentro de tokens) facilita la reproducibilidad de experimentos.
- Pipelines de RAG con documentos polacos: el CPT de 4,486 en polaco y la paridad de 1,14 frente al ingles reducen el desperdicio de ventana de contexto en recuperacion aumentada.
- Integracion en llama.cpp: con el parche indicado, permite desplegar modelos que usen este tokenizador en entornos de inferencia locales.

## Benchmarks y rendimiento

Resultados sobre eduagarcia/multilingual_tokenizer_benchmark (commit 74fa5907), comparando las variantes de 64k y 128k:

| Idioma | CPT 64k | CPT 128k | bytes/token 64k | bytes/token 128k | fertilidad 64k | fertilidad 128k |
|---|---:|---:|---:|---:|---:|---:|
| pl | 3,992 | 4,486 | 4,220 | 4,742 | 1,514 | 1,347 |
| en | 4,359 | 4,755 | 4,387 | 4,786 | 1,149 | 1,053 |
| de | 3,308 | 3,757 | 3,365 | 3,822 | 1,809 | 1,592 |
| es | 3,487 | 3,966 | 3,563 | 4,051 | 1,522 | 1,339 |
| fr | 3,409 | 3,834 | 3,525 | 3,964 | 1,526 | 1,357 |
| it | 3,349 | 3,760 | 3,386 | 3,802 | 1,634 | 1,455 |
| code | 3,473 | 3,746 | 3,506 | 3,782 | 1,379 | 1,278 |

Paridad en FLORES+ (tokens de la lengua / tokens del ingles con este mismo tokenizador): 128k pl 1,14, de 1,66, es 1,60, fr 1,62, it 1,62; 64k pl 1,18, de 1,73, es 1,66, fr 1,68, it 1,68. La columna de paridad del leaderboard difiere porque divide por un unico recuento ingles compartido (unos 77.240 tokens), no por el recuento propio de cada modelo.

## Requisitos de hardware

- No aplica VRAM para inferencia: es un tokenizador, no un modelo de lenguaje.
- El fichero tokenizer.json ocupa del orden de megabytes y se carga en CPU sin GPU.
- Compatible con cualquier hardware que ejecute Hugging Face tokenizers o llama.cpp.
- Despliegue en Hugging Face con AutoTokenizer o PreTrainedTokenizerFast.
- Despliegue en llama.cpp requiere un parche en src/llama-vocab.h, src/llama-vocab.cpp y conversion/base.py (mapeo del chkhsh a un nuevo pre-tipo, p. ej. grega-multi-v6) para que el GGUF reciba tokenizer.ggml.pre correcto.
- Latencia y throughput: no disponibles; dependen del modelo que consuma el tokenizador.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Multi-palabra | Licencia |
|---|---:|---|---|---|
| grega-multi-v6.0c-128k | 131.072 | pl, en, de, es, fr, it, cs, uk, nl, codigo | Si (SuperBPE, 18.460 tokens) | Apache 2.0 |
| grega-multi-v6.0c-64k | 65.536 | mismos | Si | Apache 2.0 |
| slayer-tokenizer-v9.1 (SlayerLab) | no disponible | no disponible | no disponible | no disponible |

La comparativa con tokenizadores de referencia como los de Llama 3 o Qwen no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde consultas; solo tokeniza.
- Requiere normalizar la entrada a NFC antes de codificar; el texto NFD (letras polacas descompuestas) consume mas tokens.
- No anade BOS ni EOS automaticamente (add_bos_token: false); el integrador debe gestionarlo.
- La integracion en llama.cpp no es directa: sin el parche, el conversor falla con "BPE pre-tokenizer was not recognized" y forzar otro tipo produce una tokenizacion distinta.
- No esta verificado que los identificadores coincidan entre Hugging Face y llama.cpp parcheado.
- Los datos de entrenamiento conservan sus propias licencias; se cita MCP-Atlas de Scale AI (CC BY 4.0) y verified-mcp-tools con datos del Neuronto ARD Index (CC BY 4.0).
- El sesgo linguistico favorece el polaco (25,1% del corpus) frente al resto de lenguas no inglesas (10,1% agregado).
- La cobertura de codigo se limita a diez lenguajes; otros lenguajes no estan representados de forma explicita.

## Enlaces

- Hugging Face: https://huggingface.co/gangel/grega-multi-v6.0c-128k
- Variante de 64k: https://huggingface.co/gangel/grega-multi-v6.0c-64k
- Benchmark de tokenizadores multilingues: https://huggingface.co/datasets/eduagarcia/multilingual_tokenizer_benchmark
- SlayerLab slayer-tokenizer-v9.1: no disponible
- Paper de SuperBPE: no disponible en la informacion proporcionada
- Repositorio llama.cpp: no disponible en la informacion proporcionada
