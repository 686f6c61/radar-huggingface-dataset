# na0x2c6/japanese-logit-bias-qwen-248k-vocab

## Resumen

`na0x2c6/japanese-logit-bias-qwen-248k-vocab` no es un modelo de lenguaje, sino un artefacto auxiliar de inferencia: una lista de 28.679 identificadores de token del vocabulario byte-level BPE de 248.044 entradas compartido por Qwen3.5 y Qwen4, junto con implementaciones de sesgo de logits (logit bias) para vLLM y llama.cpp. El objetivo es penalizar de forma suave la generacion de caracteres chinos y hangul en respuestas en japones, sin prohibirlos de forma absoluta, de modo que el modelo tienda al registro japones cuando se le consulta en ese idioma.

El repositorio lo publica el usuario `na0x2c6` bajo licencia Apache 2.0 y no contiene pesos: el tamano del repo es de 0,0 GB. Incluye un procesador de logits del lado del servidor para vLLM (Model Runner V2, activado con `--logits-processors`), mapas `logit_bias` para `llama-server` de llama.cpp y el script `build_token_ids.py` que reconstruye la lista desde cualquier `tokenizer.json`.

Su relevancia es practica: los modelos Qwen, entrenados con fuerte presencia de chino, tienden a filtrar caracteres hanzi o hangul en respuestas japonesas. La limitacion tecnica que resuelve es que la API de `logit_bias` por peticion de vLLM admite como maximo 1.024 identificadores (`MAX_NUM_LOGIT_BIAS_TOKENS`), insuficiente para una lista de 28.679, por lo que el sesgo debe aplicarse en el servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (artefacto de sesgo de logits, no es un modelo neuronal) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (heredada del modelo servido) |
| Tipos de cuantizacion | No aplica (compatible con cualquier cuantizacion del modelo base) |
| Idiomas soportados | Japones (`ja`) como idioma objetivo del filtro |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repo contiene JSON, Python y scripts; no hay safetensors ni GGUF) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Vocabulario objetivo | 248.044 tokens base (Qwen3.5 y Qwen4); el GGUF de Qwen4 rellena hasta 248.320 |
| Tokens listados | 28.679 |
| De ellos, con caracter han completo | 21.601 |
| De ellos, con caracter hangul completo | 6.807 |
| Prefijos UTF-8 incompletos (hangul / han) | 266 / 5 |
| Listados con clasificacion solo por cadena decodificada (`--no-fragments`) | 28.408 |
| Sesgo por defecto | -5 (`JA_SCRIPT_BIAS_DEFAULT`) |
| Umbral de auto-desactivacion | 8 tokens listados en el prompt (`JA_SCRIPT_BIAS_AUTO_OFF`) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal implicada. El artefacto se construye mediante un analisis determinista del tokenizador: un token entra en la lista si todos los caracteres que puede producir pertenecen a alguno de estos conjuntos: hangul (U+1100–11FF, U+3130–318F, U+A960–A97F, U+AC00–D7AF, U+D7B0–D7FF, U+FFA0–FFDC), bopomofo (U+3100–312F, U+31A0–31BF) o caracteres han (U+3400–4DBF, U+4E00–9FFF, U+F900–FAFF, U+20000–3FFFF) que el codec `euc_jis_2004` de Python no puede codificar, es decir, fuera de JIS X 0213. Los tokens se leen como bytes crudos, no como cadenas decodificadas, y los tokens especiales nunca se incluyen.

La innovacion tecnica es la regla de prefijos: un token byte-level que termina en una secuencia UTF-8 incompleta se lista cuando todos los caracteres a los que esa secuencia puede completarse estan en los conjuntos anteriores. Esto importa en hangul: con clasificacion por cadena decodificada solo se bloquean 983 de los 11.709 caracteres hangul prohibidos (silabas y jamo) a traves de su tokenizacion canonica; con la regla de prefijos se alcanzan 11.195. Los caracteres han raros (sobre todo Extension B y posteriores) se escriben con piezas de byte compartidas con caracteres permitidos, de modo que un sesgo a nivel de token no puede alcanzarlos; `tools/check_coverage.py` imprime este desglose y tambien informa de 452 ideografos de compatibilidad CJK como "single token, not listed", porque el tokenizador los normaliza a sus formas unificadas, que estan permitidas.

El sesgo se suma a los logits crudos antes de temperatura y top-k/top-p, con la misma aritmetica que un mapa `logit_bias` de OpenAI con el mismo valor para cada id listado, y se aplica a todos los tokens generados, incluido el modo de razonamiento.

## Capacidades

- Reduccion de caracteres chinos (hanzi fuera de JIS X 0213), hangul y bopomofo en respuestas en japones mediante penalizacion suave de logits, no mediante prohibicion.
- Aplicacion en servidor en vLLM a traves de `ja_script_filter:JaScriptBias` como procesador de logits de Model Runner V2.
- Aplicacion en llama.cpp mediante mapas `logit_bias` para `llama-server`.
- Control por peticion en vLLM via `vllm_xargs`: `ja_script_bias` (valor de sesgo), `ja_script_bias: 0` (desactivar) y `ja_script_bias_auto_off: 0` (mantener activo aunque el prompt contenga chino o coreano).
- Auto-desactivacion cuando el prompt (incluidos system prompt e historial) contiene al menos 8 tokens listados, lo que evita penalizar peticiones legitimas de traduccion o contenido en chino o coreano.
- Reconstruccion de la lista de ids para otros tokenizadores con `build_token_ids.py`, con salida byte-identica verificada en seis tokenizadores de la familia Qwen.
- No ofrece generacion de texto, vision, audio, tool calling ni razonamiento: esas capacidades dependen del modelo base sobre el que se aplique.

## Casos de uso

- Despliegue de Qwen en japones con vLLM: activar el procesador con `--logits-processors ja_script_filter:JaScriptBias` en un servidor OpenAI-compatible para que las respuestas en japones eviten caracteres hanzi no japoneses y hangul, algo frecuente en modelos Qwen por la composicion de su corpus.
- Chatbot multilingue con deteccion automatica de idioma: gracias a `JA_SCRIPT_BIAS_AUTO_OFF=8`, las peticiones que ya contienen texto chino o coreano reciben sesgo cero, de modo que un unico servidor atiende japones, chino y coreano sin configuracion por peticion.
- Traduccion solicitada explicitamente: el usuario pide una traduccion al chino y el cliente envia `{"vllm_xargs": {"ja_script_bias": 0}}` para desactivar el filtro solo en esa peticion.
- Inferencia local con llama.cpp: cargar el GGUF de Qwen4-35B-A3B (probado con `unsloth/Qwen4-35B-A3B UD-Q2_K_XL`) en `llama-server` con el mapa `logit_bias` generado, para entornos sin GPU de datacenter, por ejemplo el backend Vulkan.
- Generacion de contenido editorial en japones: articulos, fichas de producto o documentacion donde la mezcla de caracteres chinos degrada la calidad percibida; el sesgo de -5 reduce la probabilidad sin eliminar terminos validos que el modelo decida usar.
- Pipelines de evaluacion de calidad linguistica: usar `tools/check_coverage.py` y el desglose de cobertura para medir cuanto del espacio de caracteres prohibidos es alcanzable por sesgo de token antes de fijar expectativas de calidad en japones.
- Ajuste fino del equilibrio entre pureza linguistica y fidelidad: subir el sesgo a -10 para respuestas mas estrictamente japonesas o bajarlo a valores menores cuando el dominio exige citar terminos chinos o coreanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta verificaciones funcionales: `vllm/test_ja_script_filter.py` se ejecuta en CPU contra el modulo de interfaz de un checkout de vLLM (rama main, commit a4301652, 2026-12-06) y comprueba que la aritmetica del sesgo coincide con un mapa `logit_bias` de OpenAI; `vllm/bench_throughput.py` compara el rendimiento con el procesador desactivado, activado y con la alternativa de 1.024 ids a nivel de peticion (`token_ids-top1024.json`). No se aportan cifras de latencia ni de throughput.

## Requisitos de hardware

- VRAM: no aplica al artefacto; depende integramente del modelo servido. La lista de ids ocupa unos pocos cientos de kilobytes en JSON.
- GPU recomendadas: no aplica. El procesador de vLLM se ejecuta solo en builds con GPU; el backend CPU de vLLM no carga procesadores personalizados, por lo que los tests unitarios corren en CPU pero el procesador real no.
- Cabe en GPU de consumo: si, en la medida en que el modelo base quepa. La prueba con llama.cpp se realizo con Qwen4-35B-A3B en cuantizacion UD-Q2_K_XL sobre backend Vulkan.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:nightly`, montando el directorio en `PYTHONPATH` y usando `--logits-processors`), llama.cpp (`llama-server` con `logit_bias`, revision 59b71652 probada) y cualquier servidor que acepte mapas `logit_bias` de hasta 1.024 ids.
- Latencia y throughput: no disponibles en cifras; el propio repositorio incluye `vllm/bench_throughput.py` para medirlos.

## Comparativa con modelos similares

No hay modelos comparables en sentido estricto, porque el artefacto no es un modelo. Se compara con las alternativas funcionales para el mismo problema:

| Alternativa | Cobertura de ids | Aplicacion | Limitaciones | Licencia |
|---|---|---|---|---|
| Este artefacto (procesador vLLM) | 28.679 ids | Servidor, todos los tokens generados | Interfaz Model Runner V2 nueva y sujeta a cambios; no probado en servidor vLLM con GPU | Apache 2.0 |
| `logit_bias` por peticion de vLLM | Maximo 1.024 ids (`MAX_NUM_LOGIT_BIAS_TOKENS`) | Cliente, via API | Cobertura parcial; requiere enviar el mapa en cada peticion | Apache 2.0 (vLLM) |
| `logit_bias` de `llama-server` | Lista completa en el mapa | Servidor llama.cpp | Solo llama.cpp; el mapa debe cargarse en el arranque o por peticion | MIT (llama.cpp) |
| Filtrado en postproceso | No aplica | Cliente | No evita que el modelo genere el token; introduce latencia y artefactos | No disponible |

## Limitaciones y advertencias

- El procesador de vLLM solo se ha probado con tests unitarios en CPU contra el modulo de interfaz de un checkout concreto (main, commit a4301652); no se ha ejecutado dentro de un servidor vLLM con GPU. La interfaz de procesadores de Model Runner V2 es nueva y la documentacion de vLLM advierte de que puede cambiar.
- Los caracteres han raros, principalmente CJK Extension B y posteriores, se tokenizan en piezas de byte compartidas con caracteres permitidos, por lo que un sesgo a nivel de token no puede alcanzarlos.
- El sesgo es suave por diseno (-5 por defecto): reduce la probabilidad de chino y hangul, no la elimina. No garantiza respuestas libres de esos caracteres.
- Los caracteres han dentro de JIS X 0213 (por ejemplo 的, 学, 国, 漢) no se penalizan, porque son validos en japones; el filtro no distingue uso japones de uso chino de esos caracteres.
- La lista esta ligada al vocabulario de 248.044 tokens de Qwen3.5 y Qwen4; para otro tokenizador hay que reconstruirla con `build_token_ids.py`, y la lista resultante puede diferir.
- El sesgo se aplica tambien a los tokens del modo de razonamiento, lo que puede afectar a cadenas internas que no forman parte de la respuesta visible.
- La auto-desactivacion por umbral de 8 tokens listados en el prompt puede desactivar el filtro en conversaciones largas con historial mixto; se puede forzar con `ja_script_bias_auto_off: 0`.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no cubre los terminos de los modelos base Qwen sobre los que se aplique.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria independiente del funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/na0x2c6/japanese-logit-bias-qwen-248k-vocab
- Tokenizador de referencia usado para construir la lista: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- GGUF empleado en la prueba con llama.cpp: `unsloth/Qwen4-35B-A3B` (UD-Q2_K_XL)
- vLLM (procesador de logits de Model Runner V2): https://github.com/vllm-project/vllm
- llama.cpp (`llama-server`): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
