# Kaulaai/kaula-hilo-31m

## Resumen
Kaula Hilo (31M) es un modelo de lenguaje de 31,08 millones de parametros unicos (31.328.833 segun los metadatos del Hub) desarrollado por Kaula, en colaboracion con Common Compute, y entrenado desde cero en Apple MLX sobre un unico Mac Studio. Se distribuye como artefacto de investigacion reproducible orientado a demostrar escalado de profundidad por token (adaptive depth) y decodificacion adaptativa con cache KV de coste constante O(1) en Apple Silicon. Su arquitectura no apila capas fijas: un nucleo GQA de dos subcapas se ejecuta en bucle entre 1 y 12 pasadas por token, y un router de parada sin horizonte decide cuantas pasadas dedicar a cada token.

El modelo se entrena con 532,48 millones de tokens mediante un curriculo por etapas con decaimiento WSD, seguido de SFT multidominio, consolidacion por Sleep KL, RL verificable (RLVR) y calibracion del router. Con 8 pasadas, los parametros efectivos activos alcanzan 155,0M. Su ventana de contexto es de solo 512 tokens y su vocabulario es un SentencePiece BPE de 16k entradas; el unico idioma declarado es ingles.

Es relevante ahora como referencia abierta y pequena para estudiar mecanismos de computo adaptativo por token, curvas de profundidad y despliegue nativo en MLX, no como asistente de proposito general. El propio autor lo posiciona como prueba de concepto previa a su siguiente modelo, Kaula Kilo-1 (364M, Fully Dynamic Layer Graph).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con profundidad adaptativa (nucleo GQA de 2 subcapas en bucle, 50% RoPE / 50% NoPE, router de parada sin horizonte) |
| Parametros totales | 31.08M unicos (31.328.833 en metadatos del Hub); 155.0M efectivos activos a 8 pasadas |
| Parametros activos | 155.0M efectivos a 8 pasadas; variable por token segun pasadas (1p-12p) |
| Longitud de contexto | 512 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16, aproximadamente 62 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 0.1 GB |

## Arquitectura y entrenamiento
La arquitectura es un transformer recurrente de profundidad adaptativa. En lugar de ejecutar cada token por una pila fija de capas, el modelo repite un nucleo compacto de dos subcapas con atencion GQA: dimension de modelo d=768, 12 cabezas de consulta y 4 cabezas KV, con atencion hibrida al 50% mediante RoPE y 50% sin codificacion posicional (NoPE). Entre pasadas aplica una sobrescritura de estado con compuerta (gated cross-pass state overwrite) y mantiene una cache KV plana cuyo coste es O(1) respecto al numero de pasadas, lo que permite repetir el bucle sin crecimiento de memoria por pasada.

Un router de parada sin horizonte decide por token cuantas pasadas ejecutar (de 1 a 12) antes de salir, de modo que el coste de computo se adapta a la dificultad estimada del token. El entrenamiento parte de cero en Apple MLX con 532,48 millones de tokens bajo un curriculo por etapas (etapas 1 a 4: dialogo simple, educativo, matematicas y codigo) y decaimiento WSD. El post-entrenamiento incluye SFT multidominio, consolidacion Sleep KL, RL con recompensas verificables (RLVR) y calibracion del router. El vocabulario es un SentencePiece BPE de 16k entradas.

## Capacidades
- Generacion de texto autoregresiva en ingles con ventana de 512 tokens y vocabulario BPE de 16k.
- Razonamiento multi-paso en formatos verificables, evaluado con una suite propia de 48 problemas con respuesta exacta.
- Computo adaptativo por token: el router decide entre 1 y 12 pasadas, con modos comparables de profundidad fija (--fixed_passes) y umbral de parada (--halt_threshold).
- Inspeccion de profundidad en tiempo real mediante modo X-Ray en color (1-2 pasadas, 3-6 pasadas, 7-12 pasadas).
- Ejecucion nativa en Apple MLX con script unico autosuficiente (run_mlx.py) y modo chat interactivo.
- No dispone de tool calling, capacidades de vision, audio, agentes generales ni multilingueismo segun la informacion disponible.

## Casos de uso
- Investigacion sobre profundidad adaptativa: permite comparar directamente profundidad fija (1, 8 pasadas) frente a parada adaptativa con umbrales configurables sobre los mismos pesos de 31M, util para estudiar relaciones entre pasadas y perdida de validacion.
- Experimentos academicos de computo condicional: el nucleo recurrente de 2 subcapas con router permite analizar por token donde se concentra el gasto de computo, con coste bajo y sin dependencias de GPU.
- Prototipado en Apple Silicon: el despliegue se reduce a instalar mlx, sentencepiece, numpy y huggingface_hub, lo que lo hace adecuado para pruebas en Mac Studio o portatiles M1 con 16 GiB sin infraestructura cloud.
- Pruebas de decodificacion con cache KV O(1): sirve para validar implementaciones de cache constante en bucle de pasadas y medir throughput incremental (B=1) antes de escalar a modelos mayores.
- Validacion de tecnicas de post-entrenamiento: la combinacion de SFT multidominio, Sleep KL, RLVR y calibracion de router permite reproducir esas etapas en un modelo de 31M sobre tareas aritmeticas y de codigo cortas.
- Evaluacion de formatos de problema acotados: tareas aritmeticas encadenadas o instrucciones paso a paso dentro de 512 tokens, con expectativa de fallos fuera de los formatos entrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica perdida de entropia cruzada de validacion por profundidad sobre un checkpoint de preentrenamiento:

| Conjunto de validacion | 1p | 2p | 4p | 8p | 12p | Ganancia 1p -> 8p |
|---|---:|---:|---:|---:|---:|---:|
| Stage 1 (dialogo simple) | 2.6460 | 2.3077 | 2.1510 | 2.0853 | 2.0885 | -0.5607 nats |
| Stage 3 (educativo) | 4.3226 | 4.0208 | 3.8447 | 3.7648 | 3.7674 | -0.5578 nats |
| Stage 4 (matematicas y codigo) | 3.3518 | 2.9942 | 2.8058 | 2.7066 | 2.7122 | -0.6452 nats |
| WikiText-103 OOD | 5.0572 | 4.7694 | 4.5526 | 4.4373 | 4.4372 | -0.6199 nats |

Y sobre una suite propia de 48 problemas de razonamiento multi-paso verificable (post-entrenamiento rlvr_v2, MLX nativo, B=1, cache KV incremental O(1), Mac Studio):

| Modo | Exact Match (48 items) | Media de pasadas por token | Throughput (Mac Studio) |
|---|---|---:|---:|
| Fijo 8p | 70.8% (34/48) | 8.00p | 291.3 tok/s |
| Router adaptativo (thr=0.80) | 75.0% (36/48) | 1.35p | 1,005.2 tok/s |

El autor informa ademas de ~113 tok/s con ~3.0 pasadas medias y ~0.25 GiB de RAM total en un MacBook Pro M1 de 16 GiB.

## Requisitos de hardware
- VRAM/RAM estimada: aproximadamente 0.25 GiB de RAM total medida en un MacBook Pro M1 de 16 GiB con el modo adaptativo; pesos en bfloat16 de aproximadamente 62 MB y repositorio de 0.1 GB.
- GPU recomendadas: el unico backend publicado es MLX nativo para Apple Silicon (Mac Studio y Apple M1 segun el autor). No se documentan rutas CUDA ni ROCm.
- Cabe en GPU de consumo: si, en Apple Silicon de gama consumer (M1 con 16 GiB verificado por el autor). No hay datos de ejecucion en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: script run_mlx.py del repositorio, con dependencias mlx, sentencepiece, numpy y huggingface_hub; descarga mediante hf download. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 291.3 tok/s con 8 pasadas fijas y 1,005.2 tok/s con router adaptativo en Mac Studio (B=1); ~113 tok/s y ~3.0 pasadas medias en MacBook Pro M1 de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaula Hilo 31M | 31.08M unicos; 155.0M efectivos a 8p | 512 | Transformer recurrente con profundidad adaptativa y cache KV O(1), MLX | Apache 2.0 | Hugging Face, Kaulaai/kaula-hilo-31m |
| Kaula Kilo-1 (anunciado) | 364M, Fully Dynamic Layer Graph | No disponible | Grafo de capas totalmente dinamico | No disponible | Anunciado como siguiente modelo del autor; sin repositorio en la informacion disponible |
| Alternativas de 30-40M en ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye datos comparativos con otros modelos de la misma categoria, por lo que no es posible establecer comparaciones numericas fiables de parametros, contexto, rendimiento, licencia y disponibilidad frente a alternativas.

## Limitaciones y advertencias
- 31M de parametros es muy poco: el autor lo declara explicitamente una prueba de concepto de mecanicas de profundidad adaptativa y no un asistente de proposito general.
- Ventana de contexto de 512 tokens (max_seq_len de entrenamiento), lo que descarta tareas de contexto largo.
- Vocabulario limitado (16k BPE) y un unico idioma (ingles); no hay capacidades multilingues.
- Alucinacion y perdida de digitos fuera de los formatos de entrenamiento: el autor advierte de fallos en trivia abierta y matematicas no formateadas.
- Rendimiento no eval-able contra benchmarks estandar: solo hay perdida de validacion y una suite propia de 48 items, de tamano reducido.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial, pero la utilidad practica del modelo es de investigacion.
- Produccion: solo hay backend MLX para Apple Silicon; no se documentan vLLM, llama.cpp, Ollama ni TGI, ni cuantizaciones GGUF.
- 0 descargas y 0 likes en el Hub, con fecha de creacion y actualizacion 2026-12-30: modelo de aparicion muy reciente, sin validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/Kaulaai/kaula-hilo-31m
- Laboratorio y playground: https://kaula.ai
- Inferencia distribuida en Apple Silicon: https://commoncompute.ai
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
