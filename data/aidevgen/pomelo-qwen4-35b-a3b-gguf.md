# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo es una cuantizacion GGUF en dos shards del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de Qwen con 56.376.690.560 parametros totales segun los metadatos del Hub. La publica el usuario aidevgen como variante de investigacion dentro de una ronda de cuantizacion propia, y no como version recomendada para produccion: fue evaluada contra el finalista CPU de aidevgen (Mango) y descartada por velocidad, aunque conserva la mejor fidelidad frente al original de todas las candidatas CPU medidas en esa ronda.

El archivo emplea una receta mixta de precision por grupos de tensores: proyecciones DeltaNet (`dn_in`) y mezcladores de hiperconexion (`hc`) en Q4_K, atencion (`attn`) en Q6_K, cabeza de salida (`head`) en Q4_K, y `ssm_out`, `shexp` (expertos compartidos) en Q8_0. Los expertos enrutados se mantienen sin cambios respecto al GGUF original de Unsloth. El resultado es un archivo que lee 2,32 GB por token frente a los 2,10 GB/token de Mango, lo que explica su menor velocidad en CPU.

Su relevancia es doble: por un lado documenta de forma transparente una decision de ingenieria (que criterio de calidad y velocidad se aplico para elegir el archivo final), y por otro sirve como referencia de hasta donde se puede llevar la precision de tensores criticos en un MoE sin degradar la calidad. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura `qwen4exp` (DeltaNet, hiperconexiones, expertos enrutados y expertos compartidos) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | No disponible (el nombre del base model indica 35B-A3B, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible en la model card; el ejemplo de arranque usa `-c 8192` |
| Tipos de cuantizacion | Receta mixta GGUF: Q4_K (`dn_in`, `hc`, `head`), Q6_K (`attn`), Q8_0 (`ssm_out`, `shexp`), IQ4_NL (tabla de embeddings n-grama) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 2 shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

Pomelo no es un modelo entrenado desde cero, sino una recuantizacion del GGUF `UD-Q4_K_M` de Unsloth para Qwen4-35B-A3B, que a su vez deriva de Qwen/Qwen4-35B-A3B. La arquitectura subyacente es `qwen4exp`, un transformer de tipo MoE que incorpora capas DeltaNet, mezcladores de hiperconexion (`hc`), atencion clasica, expertos enrutados, expertos compartidos (`shexp`) y una cabeza MTP (multi-token prediction) que permite decodificacion especulativa.

El trabajo de aidevgen se concentra en la asignacion de precision por grupo de tensores: se protegen a Q6_K/Q8_0 los tensores que se leen de forma densa en cada token (atencion, salida SSM, expertos compartidos), mientras que los expertos enrutados, el router, los embeddings y la cabeza MTP se copian sin cambios del archivo de Unsloth. El segundo shard (11,52 GB) es identico al de Unsloth, ya que contiene la tabla de embeddings n-grama `per_layer_token_embd.weight` en IQ4_NL. No se dispone de informacion sobre el dataset de entrenamiento ni sobre fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `--jinja` en llama.cpp.
- Razonamiento y respuesta conversacional multi-turno, orientado a uso como LLM local.
- Decodificacion especulativa mediante cabeza MTP (el benchmark de velocidad se midio con MTP 1 ahead en ik_llama.cpp).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible` en el Hub).
- Capacidad de ejecucion en CPU con `llama-server` y con ik_llama.cpp.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion en cuantizacion de MoE: usar Pomelo como referencia para medir el impacto de subir atencion a Q6_K y tensores densos a Q8_0 frente a recetas mas agresivas, comparando KLD y precision en un set de preguntas fijo.
- Investigacion reproducible sobre decisiones de despliegue: el archivo documenta un criterio pre-registrado (KLD, intervalo de confianza de precision y velocidad back-to-back) que sirve como plantilla metodologica para evaluar otros GGUF.
- Servicio local en CPU para pruebas de calidad: en un Ryzen 9 5900X rinde 18,55 tok/s con ik_llama.cpp y MTP 1 ahead, suficiente para prototipos interactivos en maquinas sin GPU.
- Evaluacion comparativa de fidelidad: con KLD medio de 0,0804 y 89,06% de mismo token top-1 frente al original, es adecuado cuando prima la fidelidad al modelo base sobre la velocidad.
- Integracion en pipelines de llama.cpp: carga directa con `llama-server -hf aidevgen/Pomelo-Qwen4-35B-A3B-GGUF` (b12969 o superior descarga ambos shards), util para entornos de CI que validan cuantizaciones.
- Estudio de coste por token en memoria: su lectura de 2,32 GB/token frente a 2,10 GB/token de Mango permite calibrar modelos de coste de ancho de banda en inferencia MoE sobre CPU.
- Base para derivados de investigacion: al estar bajo Apache-2.0 y conservar la arquitectura `qwen4exp`, se puede reutilizar como punto de partida para nuevas recetas de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Pomelo | Mango (finalista CPU) | Original |
|---|---|---|---|
| KLD medio vs. original (held-out) | 0,0804 | 0,099 | referencia |
| Mismo token top-1 vs. original | 89,06% | No disponible | referencia |
| Precision en test de 300 preguntas | 97,7% | No disponible | 96,0% |
| Velocidad CPU (Ryzen 9 5900X, ik_llama.cpp, MTP 1 ahead) | 18,55 tok/s | 19,97 tok/s | No disponible |
| Bytes leidos por token | 2,32 GB | 2,10 GB | No disponible |

Diferencia de precision frente al original: +1,67 puntos, IC 95% [+0,00, +3,67], McNemar p = 0,125 (no estadisticamente significativa). Diferencia de velocidad frente a Mango: -7,1% (85-86% de la velocidad de Mango en la medicion back-to-back). La regla de decision pre-registrada exigia IC inferior >= -2 puntos y velocidad >= 97% de Mango: la precision paso, la velocidad no.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 34,3 GB en dos shards; el segundo shard son 11,52 GB. Con la receta mixta, la inferencia lee 2,32 GB por token, por lo que el ancho de banda de memoria es el cuello de botella.
- GPU recomendadas: no se documentan en la model card; el ejemplo de arranque usa `-ngl 0`, es decir, inferencia integramente en CPU.
- Consumer GPU: no hay datos especificos de VRAM para GPU en la informacion disponible; por tamano del archivo (34,3 GB) no cabe en GPUs de 24 GB sin offload parcial o cuantizacion adicional.
- Despliegue: llama.cpp b12969 o superior, ik_llama.cpp y el motor aidevgen (`aidevgen-engine`). Ejemplo: `llama-server -m ./Pomelo-Qwen4-35B-A3B-00001-of-00002.gguf -ngl 0 -ot per_layer_token_embd.weight=CPU -c 8192 --jinja`.
- Throughput: 18,55 tok/s en CPU Ryzen 9 5900X con ik_llama.cpp y MTP 1 ahead. Latencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs. original | Velocidad CPU | Licencia | Estado |
|---|---|---|---|---|---|---|
| Pomelo (esta ficha) | 56,38B totales | No disponible | KLD 0,0804 / 97,7% en 300 preguntas | 18,55 tok/s | Apache-2.0 | Variante de investigacion, no recomendada |
| Mango | Mismo base | No disponible | KLD 0,099 | 19,97 tok/s | Apache-2.0 | Finalista CPU recomendado |
| Yuzu | Mismo base | No disponible | No supera el control de calidad | No disponible | Apache-2.0 | Hermano mas agresivo, fallo el quality gate |
| Kiwi (1-bit) | Mismo base | No disponible | ~3x la perdida de precision de Mango | No disponible | Apache-2.0 | Aprox. 21 GB, para maquinas de baja RAM |
| Cherry | Mismo base | No disponible | No disponible | No disponible | Apache-2.0 | Finalista GPU max-speed |
| Durian | Mismo base | No disponible | No disponible | No disponible | Apache-2.0 | Finalista CPU sin censura |

## Limitaciones y advertencias

- El propio autor indica explicitamente que esta variante no esta recomendada para produccion: fue evaluada y no elegida frente a Mango.
- Menor velocidad que Mango (-7,1% en medicion back-to-back), por debajo del umbral del 97% fijado en la regla de decision.
- Mayor consumo de ancho de banda de memoria por token (2,32 GB frente a 2,10 GB), lo que penaliza despliegues en CPU con memoria lenta.
- Solo ingles declarado; no hay evidencia de rendimiento multilingue.
- La mejora de precision frente al original (+1,67 puntos) no es estadisticamente significativa (p = 0,125), por lo que no debe presentarse como ganancia de calidad demostrada.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de seguridad en la informacion disponible.
- La model card no detalla sesgos conocidos ni el dataset de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el archivo es una modificacion de un GGUF de Unsloth y conviene conservar las atribuciones; los metadatos GGUF mantienen `general.quantized_by = Unsloth`.
- El segundo shard es identico al de Unsloth: si ya se dispone de el, debe copiarse o enlazarse con el nombre de parte 2 de este repo para evitar descargas duplicadas.
- No hay datos publicados de VRAM, latencia ni rendimiento en GPU para este archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Mango (finalista CPU recomendado): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Cherry (finalista GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Lemon: https://huggingface.co/aidevgen/Lemon-Qwen4-35B-A3B-GGUF
- Lime: https://huggingface.co/aidevgen/Lime-Qwen4-35B-A3B-GGUF
- Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Citron: https://huggingface.co/aidevgen/Citron-Qwen4-35B-A3B-GGUF
- Kiwi (1-bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Resultados y notas tecnicas: https://github.com/aiddevgen-dev/aidevgen-findings
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine
- Web del autor: https://aidevgen.org
