# na0x2c6/japanese-logit-bias-qwen-248k-vocab

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un artefacto auxiliar de inferencia: una lista de 28.679 identificadores de token de un vocabulario BPE byte-level de 248.044 entradas (compartido por las familias Qwen3.5, Qwen3.6 y Qwen4) que solo pueden producir caracteres ajenos al japones, junto con procesadores de logits para vLLM y mapas de `logit_bias` para llama.cpp. Lo publica el usuario na0x2c6 bajo licencia Apache 2.0.

El objetivo es reducir la probabilidad de que un modelo Qwen genere caracteres chinos (fuera de JIS X 0213) o hangul en respuestas en japones, sin prohibirlos de forma absoluta: el sesgo por defecto es suave (-5) y se puede desactivar por peticion, por ejemplo cuando el usuario pide una traduccion al chino. Resuelve un problema concreto de control de idioma en produccion, donde los modelos multilingues tienden a filtrar caracteres de otros sistemas de escritura.

La relevancia es practica: vLLM limita los mapas `logit_bias` por peticion a 1.024 identificadores (`MAX_NUM_LOGIT_BIAS_TOKENS`), por lo que una lista de casi 29.000 necesita aplicarse en el servidor mediante un procesador de logits. Este repositorio proporciona ese componente, el script que reconstruye la lista desde cualquier `tokenizer.json` y utilidades de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (artefacto de inferencia: lista de token ids y procesador de logits, no un modelo neuronal) |
| Parametros totales | no aplica |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (depende del modelo Qwen sobre el que se aplique) |
| Tipos de cuantizacion | no aplica (probado con GGUF UD-Q2_K_XL de Qwen4-35B-A3B en llama.cpp) |
| Idiomas soportados | ja (el sesgo esta disenado para respuestas en japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; artefactos: `token_ids.json`, `token_ids-top1024.json`, modulo Python `ja_script_filter.py`, script `build_token_ids.py` |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. El componente central es `build_token_ids.py`, que recorre un `tokenizer.json` y clasifica cada token leyendo sus bytes en crudo, no la cadena decodificada. Un token entra en la lista si todos los caracteres que puede producir pertenecen a: hangul (U+1100-11FF, U+3130-318F, U+A960-A97F, U+AC00-D7AF, U+D7B0-D7FF, U+FFA0-FFDC), bopomofo (U+3100-312F, U+31A0-31BF) o caracteres han que el codec `euc_jis_2004` de Python no puede codificar (fuera de JIS X 0213, como 这, 说, 们, 汉, 语; quedan fuera 的, 学, 国, 漢, 𠮟). Los tokens especiales nunca se incluyen.

La innovacion tecnica es la regla de prefijos incompletos: un token byte-level que termina en una secuencia UTF-8 incompleta se lista si todos los caracteres a los que puede completarse estan en los conjuntos anteriores. Esto importa para el hangul: con clasificacion de cadenas decodificadas solo se bloquean 983 de los 11.709 caracteres hangul prohibidos; con la regla de prefijos se alcanzan 11.195. El desglose de la lista es 21.601 tokens con caracter han completo, 6.807 con hangul completo, 266 prefijos UTF-8 incompletos de hangul y 5 de han. Con `--no-fragments` la lista baja a 28.408. Los caracteres han raros (Extension B y posteriores) se escriben con piezas de bytes compartidas con caracteres permitidos, por lo que un sesgo a nivel de token no los alcanza; `tools/check_coverage.py` imprime este desglose y detecta 452 ideogramas de compatibilidad CJK que el tokenizador normaliza a formas unificadas permitidas.

En vLLM, `ja_script_filter.py` implementa la interfaz `LogitsProcessor` de Model Runner V2. El sesgo se suma a los logits en crudo antes de temperatura y top-k/top-p, con la misma aritmetica que un mapa `logit_bias` de OpenAI. Se aplica a todos los tokens generados, incluido el modo thinking. Parametros de servidor por variables de entorno: `JA_SCRIPT_BIAS_DEFAULT` (-5 por defecto; 0 lo hace opt-in), `JA_SCRIPT_BIAS_AUTO_OFF` (8; si el prompt, incluido system prompt e historial, contiene al menos ese numero de tokens listados, la peticion no recibe sesgo; 0 lo desactiva) y `JA_SCRIPT_BIAS_IDS` (ruta de `token_ids.json`). Por peticion se ajusta con `vllm_xargs`: `ja_script_bias` fija el valor, `ja_script_bias_auto_off` a 0 mantiene el sesgo aunque el prompt contenga chino o coreano.

## Capacidades

- Reduccion controlada de caracteres chinos fuera de JIS X 0213 y de hangul en la salida de modelos Qwen con vocabulario de 248.044 tokens.
- Sesgo configurable por servidor y por peticion, con desactivacion puntual para traducciones al chino o al coreano.
- Desactivacion automatica cuando el prompt ya contiene texto chino o coreano (umbral configurable).
- Integracion con vLLM mediante `--logits-processors ja_script_filter:JaScriptBias` (Model Runner V2).
- Integracion con `llama-server` de llama.cpp mediante mapas `logit_bias`.
- Reconstruccion de la lista para cualquier `tokenizer.json` con `build_token_ids.py`.
- Utilidad de auditoria de cobertura (`tools/check_coverage.py`) y banco de comparacion de throughput (`vllm/bench_throughput.py`).
- No aporta capacidades generativas propias: hereda las del modelo Qwen subyacente.

## Casos de uso

- Asistentes conversacionales en japones: aplicar el sesgo por defecto (-5) en el servidor vLLM para que las respuestas no intercalen caracteres han simplificados ni hangul, manteniendo el texto natural sin prohibiciones duras.
- Traduccion y localizacion: desactivar el sesgo por peticion con `ja_script_bias: 0` cuando el usuario pide una traduccion al chino, evitando degradar la calidad del texto de destino.
- Atencion al cliente multilingue: usar la desactivacion automatica (`JA_SCRIPT_BIAS_AUTO_OFF`) para que las conversaciones que ya contienen texto chino o coreano no reciban sesgo, sin necesidad de logica adicional en la aplicacion.
- Despliegue en hardware de consumo: aplicar los mapas `logit_bias` en `llama-server` con un GGUF cuantizado (probado con Qwen4-35B-A3B UD-Q2_K_XL en backend Vulkan) para entornos sin GPU de datacenter.
- Control de calidad editorial: integrar el procesador en un pipeline de generacion de contenido japones para reducir la aparicion de caracteres fuera de JIS X 0213, que suelen delatar texto generado o mal localizado.
- Investigacion sobre sesgos de tokenizacion: usar `build_token_ids.py` y `check_coverage.py` para medir cuantos caracteres de una escritura quedan fuera del alcance de un sesgo a nivel de token en distintos tokenizadores.
- Ajuste fino del comportamiento por cliente: exponer `vllm_xargs` en la API para que cada aplicacion fije su propio sesgo (por ejemplo -10 para salida estricta, 0 para desactivado) sin reconfigurar el servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona `vllm/bench_throughput.py`, que compara throughput con el procesador desactivado, activado y con la alternativa de 1.024 identificadores a nivel de peticion (`token_ids-top1024.json`), pero no incluye cifras.

## Requisitos de hardware

- El artefacto en si no requiere GPU: `token_ids.json` es una lista de enteros y el procesador es codigo Python.
- vLLM: el procesador solo se ejecuta en builds con backend GPU; el backend CPU de vLLM no carga procesadores personalizados. Los tests unitarios (`vllm/test_ja_script_filter.py`) corren en CPU contra el modulo de interfaz de un checkout de vLLM (main, commit a4301652, 2026-12-06).
- Los requisitos de VRAM dependen exclusivamente del modelo Qwen sobre el que se aplique el sesgo, no de este repositorio.
- llama.cpp: probado con `llama-server` en revision 59b71652 con backend Vulkan y el GGUF unsloth Qwen4-35B-A3B UD-Q2_K_XL, un escenario viable en GPU de consumo.
- Despliegue: vLLM (imagen `vllm/vllm-openai:nightly` con el modulo en `PYTHONPATH`) o llama.cpp (`llama-server`).
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Artefacto | Enfoque | Tamano de lista | Integracion | Licencia |
|---|---|---|---|---|
| Este repositorio | Sesgo de logits para escrituras no japonesas en vocabulario Qwen de 248k | 28.679 ids | vLLM (procesador de servidor) y llama.cpp (`logit_bias`) | Apache 2.0 |
| `logit_bias` nativo de vLLM | Mapa por peticion | Maximo 1.024 ids por peticion | API OpenAI de vLLM | Segun vLLM |
| `logit_bias` de llama.cpp | Mapa por peticion en `llama-server` | Sin limite documentado en la informacion disponible | llama.cpp | MIT (llama.cpp) |

No se conocen en la informacion proporcionada otras listas equivalentes de sesgo por escritura para el vocabulario Qwen de 248k con las que comparar directamente.

## Limitaciones y advertencias

- No es un modelo: no genera texto por si mismo y no aporta ninguna capacidad que el modelo Qwen subyacente no tenga.
- El procesador de vLLM solo se ha validado con tests unitarios en CPU; no se ha ejecutado dentro de un servidor vLLM con GPU. La interfaz de Model Runner V2 es nueva y la documentacion de vLLM advierte de que puede cambiar.
- El sesgo es suave por defecto (-5): reduce la probabilidad, no prohibe. No garantiza la ausencia total de caracteres chinos o hangul.
- Los caracteres han raros (Extension B y posteriores) no son alcanzables con un sesgo a nivel de token porque comparten piezas de bytes con caracteres permitidos.
- La lista esta atada al vocabulario de 248.044 tokens de Qwen3.5/Qwen3.6/Qwen4; para otro tokenizador hay que reconstruirla con `build_token_ids.py`.
- El GGUF de llama.cpp rellena el vocabulario con tokens no usados hasta 248.320; la lista se construyo sobre `Qwen/Qwen3.5-35B-A3B` y produce un archivo identico para los tokenizadores listados.
- El sesgo se aplica tambien a los tokens de pensamiento (modo thinking), lo que puede alterar el razonamiento interno del modelo si este usa caracteres afectados.
- La desactivacion automatica depende de un umbral (8 tokens por defecto) que puede no ajustarse a todos los flujos; conviene calibrarlo por aplicacion.
- No hay datos publicados de impacto en calidad, latencia ni throughput; conviene medirlo con `bench_throughput.py` antes de produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo Qwen subyacente tiene su propia licencia que debe revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/na0x2c6/japanese-logit-bias-qwen-248k-vocab
- Tokenizador de referencia: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- GGUF usado en las pruebas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF (variante UD-Q2_K_XL)
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Libreria `tokenizers`: https://github.com/huggingface/tokenizers
