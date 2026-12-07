# iapp/OpenThai-SystemOne-MLX-8bit

## Resumen

OpenThai-SystemOne-MLX-8bit es la cuantizacion en 8 bits para Apple Silicon del modelo OpenThai-SystemOne v0.3, un modelo de decision de tipo "System One" desarrollado por iApp en el marco del proyecto OpenThai (anteriormente OpenThaiGPT). No es un modelo generativo: recibe un texto o un estado JSON y responde a preguntas tipadas sobre el (eleccion entre hasta 255 opciones, puntuacion ordinal o si/no) en un unico pase forward, devolviendo probabilidades calibradas. Esto lo situa en la categoria de clasificacion y extraccion estructurada, no en la de chat.

Arquitectonicamente es una torre de texto Qwen3.5 de 0,8B parametros (752.412.480 en total) con preentrenamiento continuado en tailandes, a la que se anade una cabeza de decision de 256 slots. En esta version MLX se cuantiza la torre completa, incluida la tabla de embeddings, en afines de 8 bits con grupo 64, mientras que la cabeza y las temperaturas por tipo de pregunta se mantienen en fp32.

Su relevancia practica es doble: por un lado demuestra que un modelo de 0,8B puede igualar el rendimiento de su version bf16 tras cuantizar (macro publica 74,2 frente a 74,3; macro tailandesa 80,0 frente a 80,1), y por otro ofrece latencias muy bajas en hardware de consumo Apple (unos 19 ms por decision de tres preguntas en 4 bits en un MacBook Pro M3 Max, frente a unos 150 ms del modelo PyTorch sobre MPS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (torre Qwen3.5-0.8B) con cabeza de decision de 256 slots |
| Parametros totales | 752.412.480 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit affine, group 64 (torre y embeddings); cabeza y temperaturas en fp32 |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), head.safetensors en fp32; tamano del repo 0,8 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B como torre de texto, sometida a preentrenamiento continuado en tailandes. Sobre los estados ocultos finales se aplica una cabeza de decision de 256 slots que transforma la representacion del texto y de la pregunta en una distribucion sobre opciones, con temperaturas especificas por tipo de pregunta para calibrar las probabilidades. No hay generacion autoregresiva: la respuesta se obtiene en un solo pase forward.

La cuantizacion MLX en 8 bits afecta a toda la torre, incluida la tabla de embeddings (MLX la cuantiza tambien), de modo que solo se perturba el estado oculto que lee la cabeza. La cabeza y las temperaturas permanecen en fp32, lo que explica que la degradacion frente al original bf16 sea marginal. La model card no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de indicar que se trata de un modelo bilingue th/en; tampoco se documenta el uso de RLHF o DPO. Esta version corresponde a la cuantizacion de v0.3 (commit `f3709948`).

## Capacidades

- Decision tipada en un solo pase: preguntas de tipo `choice` (hasta 255 opciones), `score` (puntuacion ordinal) y `noul` (si/no).
- Salida de probabilidades calibradas por opcion, no texto libre.
- Procesamiento de texto plano y de estados JSON como entrada.
- Clasificacion de sentimiento, relevancia, consistencia, implicacion textual, respuesta a preguntas y deteccion de toxicidad, segun los conjuntos de evaluacion publicados.
- Clasificacion de intenciones y etiquetado en tailandes e ingles.
- Soporte de tool calling evaluado mediante el conjunto xlam_tools (99,4 de exactitud en `choice`).
- No dispone de generacion de texto, razonamiento multi-paso, vision, audio ni modo thinking.
- No se documenta soporte de agentes mas alla del uso como clasificador dentro de un pipeline.

## Casos de uso

- Moderacion de contenido en tailandes: clasificar comentarios como toxicos o no toxicos (`noul`) con probabilidad calibrada, usando los resultados de civil_comments y aegis2 como referencia de fiabilidad.
- Analisis de sentimiento en resenas de restaurantes y comercios: el ejemplo de la model card evalua una resena tailandesa en positivo, negativo o neutro con una sola llamada.
- Enrutado de intenciones en asistentes conversacionales: clasificar la intencion del usuario entre un conjunto cerrado de opciones (hasta 255) antes de derivar a un flujo especifico, con la exactitud observada en massive_th (91,0) y banking77 (59,1).
- Extraccion de etiquetas estructuradas en pipelines de datos: dado un JSON de estado, responder preguntas de si/no o de eleccion para poblar campos sin generar texto, lo que simplifica la validacion y el parseo.
- Evaluacion de resumenes: puntuar consistencia y relevancia de resumenes generados mediante preguntas de tipo `score`, integrable en un pipeline de control de calidad.
- Clasificacion de implicacion textual (NLI) en ingles y tailandes: determinar la relacion entre premisa e hipotesis con las opciones de multinli y xnli_th.
- Prototipado local en Apple Silicon: ejecutar decisiones en tiempo real (del orden de milisegundos) en un portatil con chip M-series sin GPU dedicada, util para demos y pruebas de concepto.

## Benchmarks y rendimiento

Resultados de exactitud con un unico orden de opciones sobre los primeros 800 registros de cada conjunto, comparando la version bf16 original con esta cuantizacion MLX 8-bit.

| Subconjunto | Original bf16 | MLX 8-bit | Delta |
|---|---|---|---|
| aegis2 (noul) | 83,2 | 83,2 | +0,0 |
| boolq (noul) | 79,7 | 79,3 | -0,3 |
| civil_comments (noul) | 79,0 | 79,0 | +0,0 |
| helpsteer2 (score) | 41,6 | 41,6 | +0,0 |
| massive-de-DE (choice) | 88,3 | 88,3 | +0,0 |
| massive-en-US (choice) | 88,3 | 88,3 | +0,0 |
| multinli (choice) | 89,0 | 88,6 | -0,3 |
| paws (noul) | 94,0 | 94,0 | +0,0 |
| pubmedqa (choice) | 64,0 | 64,0 | +0,0 |
| squad2 (noul) | 89,3 | 89,3 | +0,0 |
| summeval-consistency (score) | 75,0 | 75,7 | +0,7 |
| summeval-relevance (score) | 21,7 | 21,2 | -0,4 |
| vitaminc-dev (choice) | 72,5 | 72,0 | -0,5 |
| Macro, banco publico de 13 subconjuntos | 74,3 | 74,2 | -0,1 |
| banking77 (choice) | 59,1 | 59,1 | +0,0 |
| contrastive_th (choice) | 80,7 | 80,7 | +0,0 |
| contrastive_th (noul) | 83,5 | 83,5 | +0,0 |
| contrastive_th (score) | 78,6 | 76,8 | -1,8 |
| massive_th (choice) | 90,6 | 91,0 | +0,4 |
| prachathai (choice) | 98,3 | 98,3 | +0,0 |
| prachathai (noul) | 93,4 | 93,5 | +0,1 |
| sib200_th (choice) | 77,9 | 78,4 | +0,5 |
| wisesight (choice) | 48,9 | 49,0 | +0,1 |
| wongnai (score) | 64,5 | 64,8 | +0,2 |
| xlam_tools (choice) | 99,4 | 99,4 | +0,0 |
| xnli_th (choice) | 79,8 | 79,8 | +0,0 |
| xnli_th (noul) | 86,8 | 86,4 | -0,4 |
| Macro, conjuntos tailandeses | 80,1 | 80,0 | -0,1 |

En latencia, la model card reporta aproximadamente 19 ms por decision de tres preguntas en tailandes con la variante de 4 bits en un MacBook Pro M3 Max, frente a unos 150 ms del modelo PyTorch sobre MPS. No se aportan cifras de throughput para la variante de 8 bits.

## Requisitos de hardware

- VRAM o memoria unificada: el repo ocupa 0,8 GB, por lo que la inferencia requiere aproximadamente 1 GB de memoria unificada, mas el overhead del runtime MLX.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3 y M4, en versiones base, Pro, Max o Ultra). La model card cita mediciones en un MacBook Pro M3 Max.
- No esta pensado para GPU NVIDIA ni para CUDA; requiere MLX y mlx-lm.
- Despliegue: `mlx-lm` para la torre y el cliente incluido `openthai_systemone.mlx_client.MLXSystemOneClient` para aplicar la cabeza de decision sobre los estados ocultos finales. Dependencias: `mlx-lm`, `torch`, `transformers`, `safetensors` y `pydantic`.
- Latencia estimada: unos 19 ms por decision de tres preguntas en la variante de 4 bits sobre M3 Max; no se publica la cifra equivalente para 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai-SystemOne-MLX-8bit | 752 M | no disponible | Clasificacion y decision tipada, th/en | Apache-2.0 | Hugging Face, formato MLX |
| OpenThai-SystemOne (bf16) | 752 M | no disponible | Clasificacion y decision tipada, th/en | Apache-2.0 | Hugging Face, pesos bf16 |
| Qwen3.5-0.8B | no disponible | no disponible | Generacion de texto | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria (clasificadores tailandeses de proposito general) no esta disponible en la informacion proporcionada. El modelo base y la variante bf16 son los referentes directos mas cercanos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones multi-turno; solo responde preguntas tipadas.
- El rendimiento en algunos subconjuntos es bajo y debe tenerse en cuenta: summeval-relevance 21,2, helpsteer2 41,6, wisesight 49,0 y banking77 59,1.
- La evaluacion se limita a los primeros 800 registros de cada conjunto y a un unico orden de opciones, por lo que puede no reflejar el comportamiento con ordenes distintos o con distribuciones diferentes.
- El sesgo de las probabilidades depende de la calibracion por tipo de pregunta; no se documentan analisis de sesgo demografico o cultural.
- Riesgo de respuestas erroneas con alta confianza en dominios fuera de los conjuntos de evaluacion; conviene validar con datos propios.
- Soporte limitado a tailandes e ingles; el rendimiento en otros idiomas no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Dependencia exclusiva de Apple Silicon y MLX; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- La cuantizacion afecta a la torre y a los embeddings; la cabeza en fp32 debe cargarse junto con los pesos cuantizados para obtener resultados correctos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai-SystemOne-MLX-8bit
- Modelo base: https://huggingface.co/iapp/OpenThai-SystemOne
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
