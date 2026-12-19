# hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF es una coleccion de cuantizaciones GGUF de tipo mixto por tensor, generadas por el usuario hUh63 a partir del checkpoint `balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD`, que a su vez deriva de la familia Nanbeige 4.3 de 3B parametros (arquitectura `NanbeigeForCausalLM`, 22 bloques, hidden 3072, FFN 10752, 48 cabezas de atencion y 8 cabezas KV). El modelo base ha sido sometido a abliteration (eliminacion de la direccion de rechazo) y a quantisation-aware distillation (QAD), y esta pensado para generacion de texto conversacional en ingles y chino con formato ChatML.

La aportacion principal de esta ficha no es el modelo en si, sino el metodo de cuantizacion: en lugar de aplicar un unico algoritmo a todo el checkpoint (`Q4_K_M`, `Q5_K_M`, etc.), un planificador asigna a cada matriz de pesos su propio tipo (`Q2_K`, `IQ3_XXS`, `Q3_K`, `IQ4_XS`, `Q4_K`, `Q5_K`, `Q6_K` u `Q8_0`) resolviendo un problema de mochila que minimiza el error de reconstruccion ponderado por activaciones bajo un presupuesto fijo de tamano. El resultado son tres ficheros GGUF unicos de 1,75 GB (3,61 bpw), 2,09 GB (4,31 bpw) y 2,43 GB (5,01 bpw) que permiten ejecutar un modelo de 4,17 B parametros en hardware muy modesto con perdida de perplejidad controlada.

Es relevante ahora porque demuestra que la cuantizacion dinamica por tensor con matriz de importancia completa (incluyendo el LM head, que `llama-imatrix` omite por defecto) puede reducir un checkpoint de 4,15 GB a 2,09 GB con solo un 3,8 % de aumento de perplejidad en Wikitext-103, lo que habilita despliegues en CPU y GPU de gama baja sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer decoder-only, 22 bloques, hidden 3072, FFN 10752, 48 cabezas / 8 cabezas KV, RoPE base 1.2e8) |
| Parametros totales | 4.169.800.704 (4,17 B), incluyendo embedding 166.144 x 3072 y LM head sin atar (24 % de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 tokens en metadatos (`nanbeige.context_length`); perplejidad medida con ventanas de 512 tokens |
| Tipos de cuantizacion | Mezcla por tensor de Q2_K, IQ3_XXS, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K y Q8_0; ficheros a 3,61, 4,31 y 5,01 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por variante), arquitectura `nanbeige` en llama.cpp |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only densa con 22 bloques, dimension oculta de 3072, FFN de 10752, 48 cabezas de atencion con 8 cabezas KV (GQA) y base RoPE de 1.2e8. El vocabulario ChatML tiene 166.144 tokens y el LM head no esta atado al embedding, lo que explica que ambos representen el 24 % de los pesos totales. El contexto declarado en metadatos es de 524.288 tokens, aunque las mediciones de perplejidad se han hecho con ventanas de 512 tokens.

El checkpoint base combina dos tecnicas: abliteration, que elimina la direccion de rechazo del modelo para reducir negativas a peticiones, y quantisation-aware distillation (QAD), que entrena el modelo teniendo en cuenta la cuantizacion posterior. Los GGUF de esta ficha no anaden entrenamiento ni fusion: parten del Q8_0 upstream, lo descomprimen a F16 y aplican cuantizacion mixta guiada por una matriz de importancia calculada con `llama-imatrix` sobre un corpus de calibracion de 6,0 MiB (1.356.288 tokens) que mezcla al 20 % WikiText-103, Chinese-FineWeb-Edu, OpenCodeReasoning, UltraChat-200k renderizado con plantilla ChatML y Cosmopedia v2. La matriz cubre los 22 bloques, el LM head (via `--process-output`) y los embeddings de tokens especiales (via `--parse-special`); el embedding no atado se mantiene fijo en Q4_K porque `llama-imatrix` no observa su consumo por `GET_ROWS`.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML (`<|im_start|>role ... <|im_end|>`).
- Razonamiento y generacion de codigo, reforzados por la inclusion de OpenCodeReasoning en el corpus de calibracion y por el entrenamiento QAD del checkpoint base.
- Capacidad multilingue limitada a ingles y chino.
- Modelo abliterated: reduce el rechazo a peticiones, lo que cambia el perfil de respuestas frente al modelo original.
- Compatible con endpoints de llama.cpp y con la arquitectura `nanbeige` del runtime.
- No se documentan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional en local para equipos con GPU de gama baja: la variante de 4,31 bpw ocupa 2,09 GB y puede cargarse en una GPU consumer de 4-6 GB, gestionando dialogos multi-turno con la plantilla ChatML incluida en los metadatos.
- Despliegue en CPU para prototipos y demos: la variante de 3,61 bpw (1,75 GB) permite inferencia en CPU con llama.cpp, adecuada para entornos sin GPU donde la perplejidad de 26,2 en Wikitext-103 es aceptable para tareas no criticas.
- Generacion de codigo asistida en entornos aislados: el modelo se ha calibrado con OpenCodeReasoning y puede integrarse en editores o scripts de autocompletado sin depender de APIs externas.
- Traduccion y generacion bilingue ingles-chino: el vocabulario ChatML de 166.144 tokens y el corpus de calibracion con Chinese-FineWeb-Edu lo hacen util para tareas de traduccion o redaccion en ambos idiomas.
- Evaluacion de tecnicas de cuantizacion: los tres ficheros con bpw y perplejidad documentados sirven como referencia reproducible para comparar metodos de cuantizacion mixta por tensor.
- Chatbot de proposito general con filtros reducidos: al estar abliterated, encaja en escenarios donde se requiere menor tasa de rechazo, siempre que el operador asuma la responsabilidad de moderacion.
- Servidor de inferencia ligero con llama.cpp o endpoints compatibles: el formato GGUF unico y la arquitectura `nanbeige` permiten levantar un servidor HTTP con `llama-server` en una maquina de 8 GB de RAM.

## Benchmarks y rendimiento

| Fichero | Tamano | bpw | Perplejidad Wikitext-103 test (4 x 512 tokens) |
|---|---|---|---|
| Q8_0 upstream (referencia) | 4,15 GB | 8,50 | 20,645 |
| DynamicMix 3,6 bpw | 1,75 GB | 3,61 | 26,198 |
| DynamicMix 4,3 bpw | 2,09 GB | 4,31 | 21,432 |
| DynamicMix 5,0 bpw | 2,43 GB | 5,01 | 21,231 |

Las cifras se midieron con `llama-perplexity -c 512 --chunks 4` en CPU con cache KV en F16 sobre `wikitext-103-raw-v1` test, fuera del conjunto de calibracion. El autor advierte que son muestras pequenas y solo validas para comparacion relativa. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para la variante de 3,61 bpw, 2,3 GB para 4,31 bpw y 2,6 GB para 5,01 bpw, sumando cache KV en F16 para ventanas de 512 tokens; con contexto completo de 524.288 tokens la cache KV crece de forma significativa y requiere planificacion aparte.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3050, RTX 4060, RTX 4090, A100 y H100 son validas, aunque en las de gama alta el modelo queda infrautilizado.
- Cabe en GPU consumer: si, en todas las variantes, incluso en GPUs integradas con 4 GB compartidos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF de arquitectura `nanbeige`; no se documenta soporte en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la calibracion se ejecuto en una instancia CPU de 2 nucleos preemptible, lo que da una idea del orden de magnitud pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix (esta ficha) | 4,17 B | 524.288 (metadatos) | Apache 2.0 | GGUF mixto 3,61-5,01 bpw | Cuantizacion por tensor con imatrix completa; solo en y zh |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD | 4,17 B | 524.288 | Apache 2.0 | safetensors / Q8_0 GGUF | Checkpoint base sin cuantizacion mixta; 4,15 GB en Q8_0 |
| Qwen2.5-3B-Instruct | ~3,1 B | 32.768 | Apache 2.0 | safetensors, GGUF | Contexto mucho menor; multilingue mas amplio; no abliterated |
| Llama-3.2-3B-Instruct | ~3,2 B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Licencia restrictiva para uso comercial; contexto menor |

La comparativa se limita a parametros, contexto, licencia y formato porque no hay benchmarks estandar publicados para esta ficha. El punto diferencial frente a Qwen2.5-3B y Llama-3.2-3B es el contexto declarado de 524.288 tokens y la cuantizacion mixta por tensor; en contra, el soporte idiomatico se reduce a ingles y chino y la licencia Apache 2.0 es mas permisiva que la de Llama 3.2.

## Limitaciones y advertencias

- El modelo esta abliterated: la supresion de la direccion de rechazo reduce la tasa de negativas, pero tambien puede degradar la coherencia en temas sensibles y aumenta la responsabilidad del operador en moderacion.
- Riesgo de alucinacion propio de un modelo de 3B, agravado en la variante de 3,61 bpw, cuya perplejidad sube de 20,6 a 26,2 frente al Q8_0.
- El contexto de 524.288 tokens esta declarado en metadatos, pero no hay evaluacion publicada de calidad en ventanas largas; las mediciones de perplejidad se hicieron con 512 tokens.
- Soporte idiomatico limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La cuantizacion se ha calibrado con un corpus de 6,0 MiB y 1,35 M tokens; dominios muy alejados de ese corpus (por ejemplo, derecho o medicina) pueden sufrir mayor degradacion.
- El embedding no atado se mantiene fijo en Q4_K en las tres variantes, por lo que no se beneficia del planificador dinamico.
- La matriz de importancia registro 2.664 evaluaciones de chunk frente a las 2.649 previstas, con un 0,6 % de chunks contados dos veces en los limites de reanudacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base incorpora abliteration y QAD cuyos terminos heredados no se detallan en la informacion disponible.
- Los ficheros GGUF requieren un runtime con soporte de la arquitectura `nanbeige`; versiones antiguas de llama.cpp pueden no reconocerla.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/Nanbeige4.3-3B-Abliterated-Arete-QAD-DynamicMix-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete-QAD
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Herramientas de cuantizacion e imatrix: https://github.com/ggml-org/llama.cpp/tree/master/tools/quantize
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
