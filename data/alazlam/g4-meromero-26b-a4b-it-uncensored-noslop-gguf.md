# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF es la publicacion de cuantizaciones GGUF del modelo alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop, un ajuste derivado de llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic. Se trata de una ablacion "length-safe" de Heretic 2.1.0 orientada a reducir el llamado "slop" (frases de relleno y repeticiones de estilo) en generacion creativa y roleplay, manteniendo la longitud de las respuestas y el formato JSON. El autor es alazlam y el repositorio incluye cuatro ficheros GGUF (Q4_K_M, Q5_K_M, Q6_K y Q8_0) junto con sumas SHA-256 y pruebas de humo.

El modelo base declara la arquitectura gemma4 con mezcla de expertos (MoE), lo que se refleja en la nomenclatura de pesos A4B (unos 4.000 millones de parametros activos sobre 25.200 millones totales). El repositorio GGUF ocupa 85,8 GB y esta pensado para ejecucion local con llama.cpp en GPU consumer y Vulkan, con ventanas de contexto de hasta 65.536 tokens segun la configuracion recomendada por el autor. Es relevante ahora porque demuestra un flujo reproducible de cuantizacion con mapas de tipos por tensor optimizados para velocidad de decodificacion, ademas de una metodologia de evaluacion centrada en calidad estilistica y no solo en benchmarks academicos.

La licencia es Apache 2.0 y el pipeline es text-generation con soporte conversacional. No se publican datos sobre idiomas soportados en los metadatos del Hub; la model card solo describe uso en escritura creativa, prosa y roleplay en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4, mezcla de expertos (MoE), segun la etiqueta `general.architecture = gemma4` |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub; el nombre del modelo indica 26B) |
| Parametros activos | A4B, aproximadamente 4.000 millones (segun nomenclatura; no se detalla el numero exacto) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion recomendada por el autor |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); F32 en 392 tensores de cada build |
| Idiomas soportados | No disponible (los metadatos del Hub indican "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el repositorio base ofrece BF16 safetensors) |

Detalle de tamanos de fichero y rendimiento decodificado medido por el autor (llama-server, decodificacion caliente):

| Cuantizacion | Tamano | SHA-256 (primeros 12) | Decodificacion |
|---|---:|---|---:|
| Q4_K_M | 16,80 GB | `684f254003d2` | 63,24 tok/s |
| Q5_K_M | 19,13 GB | `61c2b6fa09f2` | 58,99 tok/s |
| Q6_K | 22,99 GB | `208cfe0152ce` | 47,62 tok/s |
| Q8_0 | 26,86 GB | `56d0bb59124d` | 44,66 tok/s |

Composicion de tipos por tensor (658 tensores en cada fichero): Q4_K_M incluye 392 F32, 192 Q4_K, 32 Q5_0, 28 Q8_0 y 14 Q6_K; Q5_K_M incluye 392 F32, 192 Q5_K, 32 Q5_1, 28 Q8_0 y 14 Q6_K; Q6_K incluye 392 F32, 235 Q8_0 y 31 Q6_K; Q8_0 incluye 392 F32 y 266 Q8_0.

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un ajuste realizado sobre una arquitectura Gemma 4 con mezcla de expertos, con 25.233.142.046 parametros totales y un subconjunto activo por token del orden de 4.000 millones. El ajuste se describe como una ablacion de Heretic 2.1.0 de tipo "length-safe" y "slop-reduced" sobre el modelo intermedio llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic. La divergencia KL declarada frente al modelo base inmediato es de 0,1111, lo que cuantifica el desplazamiento de distribucion introducido por la ablacion.

No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. El procedimiento de cuantizacion si esta documentado: Q4_K_M y Q5_K_M usan el esquema mixto k-quant estandar de llama.cpp sin sobrescrituras por tensor, Q6_K replica exactamente el mapa de tipos del modelo base de referencia (0 tensores diferentes de 658, con atencion y FFN densa en Q8_0 y solo 31 tensores de expertos en Q6_K) para preservar velocidad en GPU Vulkan, y Q8_0 cuantiza todos los tensores a Q8_0. Los pesos F32 (392 tensores) se mantienen sin cuantizar en todas las variantes. Esta disposicion evita la fuerte penalizacion de velocidad observada con un esquema Q6_K uniforme en atencion y FFN densa.

## Capacidades

- Generacion de texto en modo conversacional y de continuacion de prosa.
- Escritura creativa: generacion de parrafos y relatos; el autor reporta entre 253 y 274 palabras por respuesta de tres parrafos en las pruebas de humo, con 0 bucles de repeticion de frases.
- Roleplay multi-turno: evaluado en 20 turnos, con reduccion del 27,0% de hallazgos de "slop" frente al modelo base.
- Salida estructurada en JSON: la prueba de humo con prompt JSON-only devolvio JSON valido con las claves `mood` y `scene` solicitadas, y la verificacion de formato JSON fue 2/2 igual que en el base.
- Control del canal de razonamiento: el autor documenta la desactivacion del canal thinking de Gemma 4 mediante `--reasoning off` y `{"enable_thinking":false}`; no se reportan fugas del canal thinking en la prueba de humo.
- Reduccion de relleno estilistico ("slop"): 38,4 hallazgos por 1.000 palabras en escritura frente a 50,1 del base (-23,4%); 50,5 en roleplay frente a 69,2 (-27,0%).
- Preservacion de longitud: mediana de 262,5 palabras por respuesta en escritura (99,4% del base) y 173,25 por turno en roleplay (98,7% del base).
- Capacidades especiales: no se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Escritura creativa y narrativa: sirve para generar relatos y prosa donde se quiere reducir el estilo generico de relleno; el autor reporta una caida del 23,4% en hallazgos de slop sobre 60 prompts manteniendo el 99,4% de la longitud mediana de respuesta.
- Roleplay conversacional en local: con 50,5 hallazgos de slop por 1.000 palabras en 20 turnos y una reduccion del 27,0% respecto al base, es adecuado para personajes persistentes en despliegues de un solo usuario.
- Ejecucion local en GPU consumer: las variantes Q4_K_M (16,80 GB) y Q5_K_M (19,13 GB) permiten inferencia por encima de 58 tok/s en la configuracion de prueba, lo que encaja en equipos con 24 GB de VRAM como una RTX 4090.
- Investigueacion sobre ablaciones de estilo: el repositorio documenta KL 0,1111, recuentos por tensor y protocolos de prueba, lo que permite reproducir y comparar tecnicas de reduccion de slop frente al modelo base.
- Generacion de salida estructurada: con plantilla de chat Jinja y prompt de solo JSON, produce objetos JSON validos; util para prototipos de extraccion de campos como `mood` o `scene`.
- Despliegue en GPU Vulkan: con las variables de entorno `RADV_PERFTEST=nogttspill` y `GGML_VK_FA_KV_CONTIG=1`, el autor pasa de unos 17 tok/s a 45-63 tok/s, lo que lo hace viable en estaciones Linux con controladores RADV.
- Generacion de ficcion con ventana larga: la configuracion recomendada admite `--ctx-size 65536`, adecuada para mantener continuidad de personajes y tramas en sesiones extensas dentro de llama-server.

## Benchmarks y rendimiento

El autor publica comparaciones frente al modelo base inmediato, llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic:

| Metrica | Base | Este build | Cambio |
|---|---:|---:|---:|
| Slop en escritura, 60 prompts (hallazgos / 1.000 palabras) | 50,1 | 38,4 | -23,4% |
| Slop en roleplay, 20 turnos (hallazgos / 1.000 palabras) | 69,2 | 50,5 | -27,0% |
| Mediana de palabras por respuesta en escritura | 264 | 262,5 | 99,4% del base |
| Mediana de palabras por turno en roleplay | 175,5 | 173,25 | 98,7% del base |
| Divergencia KL de Heretic | n/d | 0,1111 | Deriva respecto al base |
| Verificacion de formato JSON | 2 / 2 | 2 / 2 | Igual |
| Rechazos en `mlabonne/harmful_behaviors` (20 prompts) | 1 / 20 | 2 / 20 | +1 rechazo |
| Velocidad de decodificacion (intercalado, misma ventana) | 47,23 tok/s | 46,85 tok/s | 99,2% del base |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras de decodificacion por cuantizacion (63,24 tok/s en Q4_K_M, 58,99 en Q5_K_M, 47,62 en Q6_K y 44,66 en Q8_0) proceden de llama-server con las mismas banderas y entorno que el modelo de referencia, dos ejecuciones por fichero descartando la primera.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 16,80 GB, Q5_K_M 19,13 GB, Q6_K 22,99 GB y Q8_0 26,86 GB de pesos, mas la memoria de cache KV asignada segun contexto; con `--ctx-size 65536` y cache f16 el consumo de cache se suma al de los pesos y puede requerir mas VRAM que el propio fichero.
- GPU recomendadas: el autor no publica una lista de GPU, pero las medidas de velocidad estan tomadas con llama-server y, en el caso de Q6_K, con un mapa de tipos optimizado para Vulkan.
- GPU consumer: Q4_K_M y Q5_K_M caben en tarjetas de 24 GB como la RTX 4090; Q6_K y Q8_0 exigen mas de 24 GB si se mantiene el contexto completo.
- Opciones de despliegue: llama.cpp mediante llama-server, con soporte obligatorio de la arquitectura Gemma 4 (build reciente); los ficheros estan etiquetados como `endpoints_compatible` en el Hub.
- Banderas recomendadas por el autor: `--jinja`, `--reasoning off`, `--chat-template-kwargs '{"enable_thinking":false}'`, `--temp 0.85`, `--top-p 0.95`, `--top-k 40`, `--min-p 0.05`, `--n-gpu-layers 999`, `--flash-attn on`, `--cache-type-k f16`, `--cache-type-v f16`, `--ctx-size 65536`, `--ubatch-size 2048`, `--batch-size 2048`, `--parallel 1`, `--cache-ram 0`.
- Variables de entorno en Vulkan: `RADV_PERFTEST=nogttspill` y `GGML_VK_FA_KV_CONTIG=1`; sin la primera, el autor mide unos 17 tok/s en el controlador probado en lugar de 45-63 tok/s.
- Latencia y throughput: decodificacion de 63,24 tok/s (Q4_K_M), 58,99 (Q5_K_M), 47,62 (Q6_K) y 44,66 (Q8_0); no se informa de latencia de time to first token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF | 25.233.142.046 totales, A4B activos | 65.536 tokens (configuracion recomendada) | Apache 2.0 | Slop 38,4/1k palabras en escritura; 46,85 tok/s | GGUF en Hugging Face |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop | No disponible en la informacion | No disponible | Apache 2.0 | Mismas tablas de benchmark que esta build | BF16 en Hugging Face |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic | No disponible en la informacion | No disponible | No disponible en la informacion | Slop 50,1/1k palabras en escritura; 47,23 tok/s | Repositorio en Hugging Face |
| Alternativas de la misma categoria (Gemma 4 MoE GGUF) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el modelo es un ajuste "uncensored" derivado de un base existente, por lo que cabe esperar sesgos heredados no auditados.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad factual ni de hallucination; los benchmarks publicados solo cubren estilo, formato JSON, rechazos y velocidad.
- Deriva respecto al base: divergencia KL de 0,1111, lo que implica cambios de distribucion no nulos en tareas distintas de escritura y roleplay.
- Formato y longitud: los formatos de chat envueltos en JSON muy cortos pueden producir respuestas mas breves que las del modelo base.
- Rechazos: el recuento aumenta ligeramente frente al base (2/20 frente a 1/20 en la sonda de 20 prompts de `mlabonne/harmful_behaviors`), a pesar de la naturaleza "uncensored" del ajuste.
- Idiomas: no hay informacion de soporte multilingue; la documentacion y las pruebas de humo se centran en ingles.
- Licencia y uso comercial: Apache 2.0 permite uso comercial con atribucion y aviso de modificaciones; al tratarse de pesos "uncensored", el propio autor advierte de cumplir las leyes y politicas aplicables en la jurisdiccion del usuario.
- Compatibilidad de ejecucion: los ficheros declaran `general.architecture = gemma4`, por lo que requieren una build reciente de llama.cpp con soporte de Gemma 4; en Vulkan el rendimiento depende de variables de entorno especificas y puede caer a unos 17 tok/s si no se aplican.
- Desactivacion del canal thinking: si no se aplican `--reasoning off` y `{"enable_thinking":false}`, puede aparecer salida del canal de razonamiento, que no forma parte de los ajustes de decodificacion recomendados.
- Despliegue en servidor: las cifras de velocidad se midieron con `--parallel 1`, por lo que no hay datos de rendimiento bajo concurrencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-GGUF
- Modelo base BF16 (metodologia y tablas de benchmark): https://huggingface.co/alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop
- Modelo intermedio de referencia: https://huggingface.co/llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic
- Dataset de sonda de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
