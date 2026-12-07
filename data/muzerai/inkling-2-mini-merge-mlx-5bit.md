# muzerai/Inkling-2-Mini-Merge-MLX-5bit

## Resumen

Inkling-2-Mini-Merge-MLX-5bit es una cuantizacion en formato MLX affine de 5 bits de un checkpoint multimodal experimental obtenido mediante fusion de modelos (model merging). Lo publica el usuario muzerai (jaycall) y parte de dos checkpoints upstream: thinkingmachines/Inkling-2-Mini como modelo base y Jackrong/Inkling-2-Mini-DSFlash como donante. No se trata de un modelo entrenado desde cero, sino de una interpolacion lineal protegida de pesos entre ambos, seguida de una conversion a MLX para inferencia en Apple Silicon.

El modelo resuelve un caso de uso muy concreto: permitir ejecutar un modelo multimodal de aproximadamente 26.400 millones de parametros en hardware Apple (M1 Max de 64 GiB en las pruebas del autor) mediante cuantizacion de 5 bits con grupo de 64. La arquitectura subyacente es un transformer con mezcla de expertos (MoE) en bucle (looped MoE), con soporte de entrada texto e imagen. El checkpoint empaquetado ocupa 18,61 GB en disco.

Es relevante ahora por dos motivos: primero, porque demuestra un flujo reproducible de fusion de modelos sobre arquitecturas MoE con bucles, una tecnica poco documentada en la practica; segundo, porque la evaluacion publicada es honesta y acotada (32 diagnosticos fijos), sin reclamar superioridad general. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) en bucle (looped MoE), multimodal (texto e imagen) |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5 bits, group size 64; parametros de vision y otros no cuantizados permanecen en coma flotante; 5,643 bits efectivos por peso incluyendo almacenamiento de precision mixta |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); BF16 de referencia disponible en el maestro; pesos del drafter MTP no incluidos |
| Tamano del repositorio | 18,61 GB (decimal) |
| Libreria | mlx (mlx-vlm 0.8.3) |
| Modelo base | muzerai/Inkling-2-Mini-Merge (relacion: quantized) |

## Arquitectura y entrenamiento

El checkpoint es el resultado de una fusion de modelos, no de un entrenamiento. La receta aplica, para cada grupo de parametros seleccionado, la interpolacion lineal W_g = W_base,g + 0,5 · (W_donante,g − W_base,g), decodificando los pesos originales a FP32 y restaurando el dtype de salida. Solo se interpolan los pesos de expertos enrutados y determinadas proyecciones de atencion y convolucion corta. De los 1.116 tensores de salida, 280 se seleccionan para interpolacion y 836 se protegen: vision, routers, controladores de bucle, queries, gates, normalizacion, escalas de clipping, embeddings y cabeza de salida se conservan intactos del modelo base. La estructura de bucle compartida no se modifica.

El coeficiente 50:50 es fijo: no se optimiza de forma adaptativa por bucle, experto o tarea. Los checkpoints de origen publicados en NVFP4/MXFP8 no permiten recuperar informacion anterior a la cuantizacion. La cuantizacion final a MLX 5 bits se hizo directamente desde el maestro BF16 con mlx-vlm 0.8.3. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base, por lo que esa informacion figura como no disponible.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento aritmetico basico y evaluacion de expresiones Python (validado en los diagnosticos del autor).
- Razonamiento logico elemental e instrucciones de formato estricto.
- Entrada de imagen (image-text-to-text): identificacion de color en una prueba sintetica; el propio autor advierte que una sola pregunta no establece calidad amplia de vision u OCR.
- Capacidad de seguir instrucciones con restricciones de formato de salida (mayusculas, respuestas de una sola linea, etc.).
- Modo de pensamiento (thinking) configurable: las pruebas se hicieron con thinking effort 0; la model card menciona etiquetas think en el ecosistema del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el principal caso realista es ejecutar un modelo de ~26,4 mil millones de parametros en un M1 Max de 64 GiB usando MLX, sin GPU dedicada, gracias a la cuantizacion de 5 bits y a los 18,61 GB en disco.
- Prototipado de asistentes conversacionales bilingues coreano-ingles: el modelo esta validado en ambos idiomas y puede gestionar dialogos multi-turno, aunque la longitud de contexto no esta documentada y conviene verificarla antes de disenar el producto.
- Experimentacion con fusion de modelos: sirve como referencia reproducible para investigar merging sobre arquitecturas MoE con bucles, con receta a nivel de tensor (merge_recipe.json) y trazabilidad de revisiones (provenance.json).
- Evaluacion de tecnicas de cuantizacion: permite comparar el comportamiento BF16 frente a MLX 5 bits sobre el mismo conjunto fijo de 32 diagnosticos, con resultados publicados y correcciones de revision incluidas.
- Pruebas de razonamiento aritmetico y logico acotado: util en pipelines de validacion interna donde se necesiten respuestas deterministas (decodificacion greedy, semilla 42) sobre tareas de calculo y evaluacion de expresiones.
- Demos multimodales ligeras: para prototipos de descripcion de imagen o identificacion simple de atributos visuales en local; no apto para OCR o analisis visual de produccion segun las propias advertencias del autor.
- Investigacion academica sobre modelos experimentales: el checkpoint esta etiquetado como experimental y su evaluacion esta documentada de forma transparente, lo que lo hace util como sujeto de estudio mas que como componente de produccion.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 32 diagnosticos fijos de texto (aritmetica, evaluacion de expresiones Python, logica, coreano y seguimiento de instrucciones), decodificacion greedy, semilla 42, limite de 256 tokens, thinking effort 0, en Apple M1 Max de 64 GiB:

| Modelo | Contenido correcto / total | Precision | Correcto + formato solicitado |
|---|---|---|---|
| Base Inkling-2-Mini, BF16 decodificado | 28/32 | 87,5% | 21/32 |
| Donante Inkling-2-Mini-DSFlash, BF16 decodificado | 27/32 | 84,4% | 23/32 |
| Maestro fusionado BF16 | 28/32 | 87,5% | 23/32 |
| Inkling-2-Mini-Merge-MLX-5bit | 28/32 | 87,5% | 23/32 |

Prueba de imagen sintetica de este formato: 1/1 contenido correcto, 1/1 formato estricto. El autor advierte que son diagnosticos pequenos y personalizados, no un benchmark amplio, y que no establecen superioridad general. La inferencia BF16 de referencia uso llama.cpp y la inferencia MLX uso mlx-vlm; las diferencias entre formatos combinan efectos de precision y de backend. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio: 18,61 GB de pesos empaquetados en MLX 5 bits; el BF16 de referencia requiere bastante mas y fue probado en un Mac de 64 GiB.
- Hardware probado: Apple M1 Max con 64 GiB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas de forma nativa por este formato MLX; el autor indica que BF16 y MLX requieren Apple Silicon y dependencias MLX fijadas.
- Cabe en consumer GPU: no en el formato publicado; el formato es especifico de Apple Silicon.
- Despliegue: mlx-vlm 0.8.3 con Python 3.12 y requirements-text.txt; la referencia BF16 uso llama.cpp. vLLM, TGI u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge-MLX-5bit | ~26,4 mil millones | no disponible | 28/32 contenido, 23/32 formato (32 diagnosticos) | Apache 2.0 | Hugging Face, formato MLX |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 28/32 contenido, 21/32 formato | no disponible en la informacion | Hugging Face |
| Jackrong/Inkling-2-Mini-DSFlash (donante) | no disponible | no disponible | 27/32 contenido, 23/32 formato | no disponible en la informacion | Hugging Face |
| muzerai/Inkling-2-Mini-Merge (maestro BF16) | no disponible | no disponible | 28/32 contenido, 23/32 formato | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos externos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y como linea base lineal protegida, no como un algoritmo LAAM optimizado.
- Coeficiente de fusion fijo 50:50, sin optimizacion adaptativa por bucle, experto o tarea.
- La decodificacion de checkpoints NVFP4/MXFP8 de origen no recupera informacion previa a la cuantizacion.
- La compatibilidad tensorial y los valores finitos no garantizan mejor comportamiento del modelo.
- Evaluacion acotada: 32 diagnosticos deterministas con thinking desactivado no permiten establecer capacidad general, seguridad ni tasas de alucinacion.
- Vision preservada pero no optimizada: los ejemplos de imagen no se usaron para ajustar los coeficientes de fusion; las comprobaciones visuales son pruebas de humo posteriores a la fusion.
- Idiomas limitados a coreano e ingles; no hay soporte documentado de castellano.
- Longitud de contexto no documentada: riesgo para despliegues con conversaciones largas.
- Formato exclusivo para Apple Silicon (MLX); no es portable a GPU NVIDIA sin reconversion.
- Riesgo de alucinacion y sesgos: no cuantificados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el autor solicita cortesia de atribucion a jaycall (muzerai); esta peticion no anade condiciones a la licencia.
- Pesos del drafter MTP no incluidos, lo que impide decodificacion especulativa tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit
- Modelo base (maestro BF16): https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Checkpoint base upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Metodo y limitaciones (METHOD.md): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/METHOD.md
- Receta a nivel de tensor (merge_recipe.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/merge_recipe.json
- Procedencia (provenance.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/provenance.json
- Resultados revisados (evaluation-reviewed.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/evaluation-reviewed.json
- Comparacion BF16 (comparison-bf16.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/comparison-bf16.json
- Resultados multimodales (multimodal-test-results.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/multimodal-test-results.json
- Suite fija de evaluacion (evaluation-suite.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/evaluation-suite.json
- Licencia Apache 2.0: https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit/blob/main/LICENSE
