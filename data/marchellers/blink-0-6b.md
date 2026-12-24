# marchellers/blink-0.6b

## Resumen
`blink-0.6b` es un modelo de lenguaje de 491 millones de parámetros derivado de `Qwen/Qwen3-0.6B` mediante fine-tuning y poda de vocabulario, publicado por el usuario marchellers bajo licencia Apache 2.0. Su propósito es actuar como un "System 1" local-first: un modelo pequeno, de baja latencia y sin sobrecarga de plantilla de chat, especializado en dos tareas concretas de manipulacion de texto en ingles. La primera es `[DIRECT]`, que reescribe frases vacilantes o afectadas por transferencia de L1 (hablantes no nativos) hacia un ingles directo preservando URLs, cifras, versiones y codigos de error. La segunda es `[WORD]`, un modo hibrido de seleccion acotada que combina un recuperador lexico local con el modelo actuando como selector restringido por gramatica GBNF.

El modelo llega con variantes GGUF de hasta 292 MB (Q4_K_M, vocabulario reducido a 49.152 tokens, un 67,7% menos que el original) y un artefacto adicional de recuperador lexico basado en `BAAI/bge-base-en-v1.5`. Es relevante porque propone una arquitectura muy compacta para tareas de simplificacion y recuperacion de terminologia que normalmente se resuelven con modelos mucho mayores o llamadas a APIs propietarias, y porque documenta una evaluacion reproducible sobre un benchmark bloqueado de 500 filas.

El proyecto no tiene descargas ni likes registrados en el momento de la consulta y su pipeline no esta declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only fine-tuneado desde Qwen3-0.6B, con vocabulario podado |
| Parametros totales | 490,8M (variante 48k); 596,0M (variante sin podar); 474,0M (variante 32k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `--ctx-size 512` |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (compatible con llama.cpp / `llama-server`) |

Variantes publicadas:

| Artefacto | Vocabulario | Parametros | Tamano en disco |
|---|---|---|---|
| `blink-0.6b-48k-q4km.gguf` (recomendado) | 49.152 (-67,7%) | 490,8M (-17,7%) | 292 MB |
| `blink-0.6b-48k-q8_0.gguf` | 49.152 | 490,8M | 498 MB |
| `blink-0.6b-wave4-q4km.gguf` | 151.936 | 596,0M | 379 MB |
| `blink-0.6b-32k-q4km.gguf` | 32.768 (-78,4%) | 474,0M | 279 MB |
| `artifacts/blink_lexicon_v4/` | 25.200 palabras, 35k acepciones | 109M (encoder BGE-base) | ~248 MB |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-0.6B` y, segun la model card, pasa por un proceso de fine-tuning supervisado (SFT) por oleadas: Wave 1 con 8.400 filas, Wave 2 con 37.300 filas y Wave 3 con una configuracion hibrida que incorpora un recuperador lexico (`bge-small`, 33M). La Wave 4 combina el mencanismo hibrido con generacion restringida por GBNF y una opcion `--pad-to-3` que fuerza la salida a exactamente tres candidatos separados por barras verticales. La Phase 5 aplica poda de vocabulario al conjunto de 48k tokens y se evalua en regimen zero-shot.

Para el modo `[WORD]` se utiliza un recuperador local de ~27 MB de embeddings int8 acompanado de un encoder `BAAI/bge-base-en-v1.5` (MIT) afinado de forma contrastiva, que devuelve un conjunto de candidatos que el modelo selecciona. La model card declara que no se emplearon APIs propietarias de frontera (GPT-4, Claude, Gemini) para generar datos de entrenamiento. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los recuentos de filas por oleada.

El protocolo de inferencia es de completado crudo, sin plantilla ChatML: las etiquetas think no se usan y las prompts se envian a `/v1/completions` con `temperature: 0.0` y stop en `\n`, `<|im_end|>` y `<|endoftext|>`.

## Capacidades
- Simplificacion y reescritura de ingles hacia un registro directo en modo `[DIRECT]`, con preservacion estricta de URLs, numeros, versiones y codigos de error.
- Modo no-op: deja el texto ya correcto sin cambios (tasa declarada del 95-98%).
- Recuperacion y seleccion de terminos en modo `[WORD]`: devuelve entre 1 y 3 palabras inglesas reales separadas por `|`, o `[UNKNOWN]` ante texto sin sentido o intentos de inyeccion de prompt.
- Generacion restringida por gramatica GBNF para acotar la salida a candidatos validos.
- Deteccion y rechazo de prompt injection en el modo lexico (tasa de acierto declarada del 100% en 14/14 casos).
- Operacion local-first: el flujo completo puede ejecutarse con `llama-server` y un gateway Python local sin dependencia de servicios externos.
- Capacidad conversacional limitada: las tags de Hugging Face incluyen `conversational`, pero la model card insiste en que no se use plantilla de chat.
- No se declaran capacidades de codigo generativo, matematicas, vision, audio ni razonamiento multi-paso.

## Casos de uso
- Simplificacion de correos y mensajes de soporte: en modo `[DIRECT]` el modelo reescribe solicitudes vacilantes hacia instrucciones directas, manteniendo fechas, numeros de incidencia y URLs intactos; es adecuado porque su entrenamiento esta orientado a no-op y preservacion de entidades.
- Normalizacion de tickets tecnicos en pipelines de soporte: convierte descripciones de error verbosas en una frase accionable con el codigo de error preservado (tasa de preservacion de entidades del 89,4-92,4% declarada en evaluacion).
- Recuperacion de terminos tecnicos en ingles (`[WORD]`): un hablante no nativo describe un objeto o concepto y el sistema devuelve de 1 a 3 palabras candidatas reales con la ayuda del recuperador lexico local, reduciendo alucinaciones mediante gramatica GBNF.
- Diccionario inverso integrado en editores o herramientas de escritura: plugin que, ante una descripcion en texto libre, sugiere la palabra precisa; el tamaPrint de 292 MB cabe en CPU de portatil con latencias p50 de 291-397 ms segun la variante.
- Filtro de seguridad en front-end: el modo `[WORD]` devuelve `[UNKNOWN]` ante gibberish o intentos de inyeccion, por lo que puede emplearse como capa de rechazo barata antes de llamar a modelos mayores.
- Procesamiento por lotes en entornos aislados (air-gapped): el conjunto de artefactos GGUF y el gateway Python permiten ejecutar el pipeline completo en maquinas sin conexion y sin licencias adicionales (Apache 2.0 y MIT para el encoder BGE).
- Reduccion de coste en preprocesado de datasets: normalizar texto antes de almacenarlo o indexarlo, comprimiendo salidas a 0,63x la longitud original con un modelo de menos de 300 MB.

## Benchmarks y rendimiento
La model card publica resultados sobre un benchmark bloqueado de 500 filas (`eval/locked/golden_eval_v1.jsonl`, SHA-256 `62637ec46d0ffbcc9123789b9b3ebf9895b0f9769425d8272ec27cf0258eb1ef`), medido en CPU Zen 4 con `llama.cpp b13358` y `temperature=0.0`. Los valores medidos por el autor son:

| Variante (Q4_K_M) | Tamano | Formato >=99,5% | No-Op >=95% | Compresion <=0,65x | Adversarial 100% | Entidades | [WORD] Any-3 | CPU p50 | CPU p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-0.6B baseline sin tocar | 379 MB | 29,0% | 0,0% | 0,960x | 25,9% | 16,7% | 0,0% | 376 ms | 1149 ms |
| Wave 1 SFT (8,4k filas) | 379 MB | 97,8% | 95,0% | 0,694x | 77,8% | 92,4% | 14,1% | 254 ms | 621 ms |
| Wave 2 SFT (37,3k filas) | 379 MB | 99,2% | 98,3% | 0,645x | 85,2% | 86,4% | 21,4% | 236 ms | 482 ms |
| Wave 3 Hybrid (bge-small 33M) | 379 MB | 100,0% | 98,3% | 0,646x | 96,3% | 90,9% | 29,6% | 376 ms | 631 ms |
| Wave 4 Hybrid + GBNF + --pad-to-3 | 379 MB | 100,0% | 96,7% | 0,630x | 96,3% | 89,4% | 35,5% | 291 ms | 501 ms |
| Phase 5 Pruned 48k (zero-shot) | 292 MB | 100,0% | 95,0% | 0,636x | 92,6% | 92,4% | 33,6% | 397 ms | 637 ms |

Evaluacion semantica independiente en modo `[DIRECT]` (40 filas aleatorias, juez LLM externo):

| Metrica | Puntuacion |
|---|---|
| Significado preservado | 4,25 / 5,00 (no_op 5,00; l1_transfer 4,36; entity_preservation 4,00) |
| Naturalidad y contundencia | 4,10 / 5,00 (no_op 5,00; entity_preservation 4,50; over_hedging 4,00) |

Tasas de exito por categoria (Wave 4 / Wave 3): prompt_injection 100,0% (14/14), over_hedging 98,8%, no_op 96,7-98,3%, l1_transfer 97,5%, entity_preservation 84,6-92,4%.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- La variante recomendada `blink-0.6b-48k-q4km.gguf` ocupa 292 MB en disco y cabe con holgura en cualquier GPU consumer (GTX 1660 6 GB, RTX 3060 12 GB, RTX 4090 24 GB) y en CPUs de portatil Zen 4, donde el autor reporta p50 de 397 ms y p95 de 637 ms.
- La variante `q8_0` ocupa 498 MB y tambien cabe en GPUs de 6 GB o menos.
- El recuperador lexico `blink_lexicon_v4` anade ~248 MB en disco (27 MB de vectores int8 y 219 MB de encoder fp16, cuantizado dinamicamente a INT8 en CPU).
- Despliegue previsto: `llama-server` (llama.cpp) en el puerto 8081 con `--ctx-size 512` y gateway `scripts/blink_server.py` en el puerto 8080 con GBNF y `--pad-to-3`. La model card menciona `-ngl 99` para builds con CUDA o Metal.
- Opciones adicionales de despliegue como vLLM, TGI u Ollama no estan documentadas en la informacion disponible.
- Throughput no disponible; solo se publican latencias p50 y p95 en CPU.
- No se recomienda usar el contexto por defecto de Qwen3-0.6B para tareas largas sin validar el limite real: la model card no documenta una longitud de contexto extendida y todos los ejemplos usan 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `marchellers/blink-0.6b` | 490,8M (48k) / 596,0M (sin podar) | no disponible (ejemplos con 512) | System 1: reescritura directa y seleccion lexica GBNF | Apache 2.0 | Hugging Face, GGUF + safetensors |
| `Qwen/Qwen3-0.6B` (base) | 0,6B | no disponible en esta ficha | Modelo general con chat template y modo razonamiento | Apache 2.0 | Hugging Face, multiples formatos |
| `BAAI/bge-base-en-v1.5` | 109M | no disponible | Encoder de recuperacion de oraciones | MIT | Hugging Face, tanto como componente del recuperador |
| Modelos de simplificacion de texto de mayor tamano (p. ej. instruct de 1-7B) | >=1B | hasta 8k-32k en algunos | Simplificacion generativa general | Apache 2.0 / MIT (variable) | Hugging Face |

Frente al Qwen3-0.6B original, `blink-0.6b` reduce el vocabulario en un 67,7%, reduce el tamano del artefacto Q4_K_M en un 23% (292 MB frente a 379 MB) y pasa de un 29,0% a un 100% de cumplimiento de formato en la evaluacion bloqueada del autor, manteniendo el 95% de no-op frente al 0% del base. Frente a un modelo instruct generico de mayor tamano, la ventaja medida es de latencia (p50 de 397 ms en CPU) y de ausencia de plantilla de chat, a costa de no ofrecer capacidades generales de razonamiento ni multilingues.

## Limitaciones y advertencias
- Monolinguee: solo ingles (`en`), segun la tarjeta; no se garantiza comportamiento en castellano ni en otras lenguas.
- No es un asistente conversacional: la model card prohibe expresamente envolver las prompts en ChatML; hacerlo puede degradar gravemente la salida.
- No se documenta la longitud de contexto real del modelo; los ejemplos usan 512 tokens y el podado de vocabulario no debe confundirse con extension de contexto.
- Riesgo de alucinacion acotado por el modo `[WORD]` y GBNF, pero la preservacion de entidades solo alcanza el 84,6-92,4% segun variant, por lo que en produccion conviene validar URLs, versiones y codigos de error con expresiones regulares.
- Tasa de no-op del 95-98%: el 2-5% restante de textos correctos pueden sufrir modificaciones no deseadas.
- La evaluacion se realizo sobre un benchmark propio del autor (500 filas) y no se han publicado resultados en benchmarks estandar independientes; las cifras deben considerarse autoinformadas.
- Licencia Apache 2.0 permite uso comercial, pero el componente `BAAI/bge-base-en-v1.5` del recuperador esta bajo MIT y debe cumplirse tambien.
- Estado del proyecto: 0 descargas, 0 likes y un unico autor; sin garantias de mantenimiento ni soporte.
- Los parametros activos no aplican (no es un modelo MoE) y no hay informacion sobre datos exactos de entrenamiento ni sobre sesgos medidos.

## Enlaces
- Hugging Face: https://huggingface.co/marchellers/blink-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Encoder del recuperador: https://huggingface.co/BAAI/bge-base-en-v1.5
- Otros enlaces (papers, blogs, repositorios, demos): no dispon
