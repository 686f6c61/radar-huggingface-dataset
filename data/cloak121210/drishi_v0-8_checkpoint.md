# Cloak121210/Drishi_v0.8_checkpoint

## Resumen

Drishi v0.8 es un checkpoint base experimental de un modelo de lenguaje disperso orientado a inferencia en el borde (edge-first), desarrollado por el usuario Cloak121210 y publicado bajo licencia Apache 2.0. Su rasgo diferencial es una arquitectura propietaria de "compute-address & load-on-demand": en lugar de ejecutar una FFN densa y ancha en cada token, el modelo enruta cada token mediante una brújula hash ligera hacia microbloques INT4 cargados bajo demanda, combinados con capas de atención MQA locales en INT8.

El checkpoint corresponde a la etapa Stage-1 de preentrenamiento con 750 millones de tokens, con ~207M de parametros totales almacenados y unos ~6,0M activos (aproximadamente 1,80M no-embedding), lo que lo situa en la categoria de modelos pequeños con activacion muy reducida. El repositorio incluye ademas el runtime C++ sin dependencias para ARM64 NEON y dos lineas base densas estilo Llama (Dense-6M y Dense-25M) entrenadas con el mismo corpus, semilla y particiones, para permitir una comparacion iso-datos reproducible.

Es relevante ahora porque documenta de forma abierta una comparacion controlada frente a baselines densos y mediciones reales de decodificacion en un movil Android (Qualcomm Snapdragon 6 Gen 4), alcanzando entre 850 y 1.148 tokens por segundo en su modo completo con un fichero de pesos de 107,60 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso con atencion MQA local, sparse attention y memoria load-on-demand (arquitectura custom "Drishi") |
| Parametros totales | ~207M |
| Parametros activos | ~6,0M totales activos; ~1,80M activos no-embedding (segun la model card) |
| Longitud de contexto | 1.024 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | Microbloques INT4 bajo demanda en la FFN; proyecciones de atencion en INT8; KV-cache de baja precision |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `.drishi` (107,60 MB) + `tokenizer_v08.json`; runtime C++ propio, no compatible con safetensors ni GGUF |
| Libreria | custom |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |
| Datos de entrenamiento | 750M tokens, 22.888 pasos, 32.768 tokens/paso, seed 12122026 |
| Fecha de publicacion | 2026-12-25 |

## Arquitectura y entrenamiento

Drishi v0.8 abandona la FFN densa convencional: cada token se enruta mediante una "brujula hash" ligera hacia microbloques INT4 que se cargan bajo demanda, lo que reduce drasticamente el numero de parametros activos por token (~1,80M no-embedding frente a los 2,17M de Dense-6M). La columna vertebral de atencion emplea capas MQA locales cuantizadas a INT8; segun la model card, subir las proyecciones de atencion a INT8 recupero 1,097 BPB respecto a cuantizaciones de menor precision y mejoro el rendimiento en ARM64 un 40% gracias a la residencia en cache L2. El modelo se distribuye con dos niveles de ejecucion: "Cutie" (completo) y "Lite" (rapido), que comparten un 40% del presupuesto de gradiente final de cooldown.

El preentrenamiento se realizo desde cero sobre un corpus de 750M tokens con enmascaramiento causal en fronteras de documento (`<eos>`), tasa de aprendizaje 1,2e-3 con decaimiento a 1,2e-4, 450 pasos de warmup y weight decay 0,05. La evaluacion se hizo sobre ventanas de validacion de cinco dominios (FineWeb, Cosmopedia, Code, Math y Wiki) con las mismas particiones que los baselines densos Dense-6M y Dense-25M. La model card no menciona fases de RLHF, DPO ni ajuste por instrucciones: se trata de un modelo base de completado puro.

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base de completado.
- Razonamiento y modelado de lenguaje medido mediante bits por byte (BPB) en cinco dominios: FineWeb, Cosmopedia, Code, Math y Wiki.
- Ejecucion en dispositivo (edge) mediante runtime C++ ARM64 NEON sin dependencias externas.
- Dos modos de inferencia con distinto coste de memoria: Cutie (completo) y Lite (rapido).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo base sin ajuste de instrucciones).
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: modo de razonamiento explicito, vision o audio: no disponible.

## Casos de uso

- Inferencia local en moviles Android: el modelo ejecuta decodificacion a 850-1.148 tokens/s en un Snapdragon 6 Gen 4 con 4 hilos y un fichero de pesos de 107,60 MB, lo que permite prototipos de generacion de texto completamente offline en telefono.
- Investigacion en arquitecturas dispersas y load-on-demand: el repositorio incluye baselines densos iso-datos (Dense-6M y Dense-25M) y scripts de entrenamiento, util para reproducir y auditar el efecto de la dispersion frente a modelos densos con el mismo corpus y semilla.
- Estudio de cuantizacion mixta INT4/INT8 en edge: las mediciones publicadas (5.323 KB/token en Cutie, 1.618 KB/token en Lite) permiten analizar el impacto de la precision en trafico de memoria y throughput en ARM64.
- Benchmarking de sistemas en dispositivos de bajo consumo: los datos de latencia (0,87-1,17 ms/token) sirven como referencia para comparar runtimes de inferencia en movil.
- Base para experimentos de escalado y destilacion: al ser un checkpoint Stage-1 de 750M tokens, puede emplearse como punto de partida para preentrenamiento continuado o para probar tecnicas de reduccion del coste del LM Head (identificado como cuello de botella principal).
- Educacion y divulgacion sobre modelos dispersos: documenta de forma transparente las limitaciones de un modelo base sin ajuste de instrucciones, incluida la aparicion de alucinaciones y bucles aritmeticos en preguntas y respuestas no guiadas.

## Benchmarks y rendimiento

Resultados iso-datos a 750M tokens, expresados en bits por byte (BPB, menor es mejor):

| Modelo | Parametros totales | Activos (no-emb) | Agg BPB | FineWeb | Cosmopedia | Code | Math | Wiki |
|---|---|---|---|---|---|---|---|---|
| Dense-6M (Llama GQA/RoPE/SwiGLU) | 6,36M | 6,36M (2,17M) | 1,2352 | 1,387 | 0,990 | 1,170 | 1,408 | 1,441 |
| Drishi v0.8 (Cutie) | ~207M | ~6,0M (~1,80M) | 1,2071 | 1,367 | 0,952 | 1,147 | 1,372 | 1,414 |
| Dense-25M (Llama GQA/RoPE/SwiGLU) | 24,71M | 24,71M (16,33M) | 1,0813 | 1,245 | 0,830 | 0,996 | 1,235 | 1,276 |

Rendimiento en dispositivo (OPPO K13 5G, Snapdragon 6 Gen 4, 4 hilos, Termux ARM64 NEON):

| Modo | Velocidad de decodificacion | Latencia | Lectura de RAM por token | Desglose (sp / hd / at / kv) |
|---|---|---|---|---|
| Cutie (completo) | ~850-1.148 tok/s | 0,87-1,17 ms/tok | ~5.323 KB/tok | sp=816,0 · hd=4.128,0 · at=322,5 · kv=56,7+ |
| Lite (rapido) | ~1.112+ tok/s | 0,90 ms/tok | ~1.618 KB/tok | sp=102,0 · hd=1.064,5 · at=322,5 · kv=129,2+ |

Segun la model card, el LM Head denso de 16.384 x 256 concentra 4.128 KB/token (aproximadamente el 77,5% del trafico total de memoria en modo Cutie), y se identifica como principal cuello de botella para la version v0.9. La interpolacion log-lineal entre Dense-6M y Dense-25M situa a Drishi v0.8 en unos ~3,13M de parametros densos efectivos no-embedding.

## Requisitos de hardware

- Huella de pesos: fichero cuantizado de 107,60 MB (`drishi_v08_stage1.drishi`), ejecutable con runtime propio; no hay versiones GGUF ni safetensors.
- VRAM/RAM: no se publican cifras de VRAM; el trafico medido es de ~5.323 KB por token en modo Cutie y ~1.618 KB por token en modo Lite sobre memoria del sistema, no GPU.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU ARM64 NEON.
- Compatibilidad con GPU de consumo: no disponible; el runtime distribuido es C++ ARM64 NEON para Termux/Android, no orientado a CUDA.
- Opciones de despliegue: runtime C++ propio `drishi_v4.cpp` para ARM64/NEON; vLLM, llama.cpp, Ollama y TGI no son compatibles con el formato propietario `.drishi`.
- Latencia y throughput: 850-1.148 tok/s en modo Cutie (0,87-1,17 ms/token) y 1.112+ tok/s en modo Lite (0,90 ms/token) en Snapdragon 6 Gen 4 con 4 hilos.
- Dispositivo de referencia medido: OPPO K13 5G con Qualcomm Snapdragon 6 Gen 4, bajo Termux.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Agg BPB (750M tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Drishi v0.8 (Cutie) | ~207M | ~6,0M (~1,80M no-emb) | 1.024 | 1,2071 | Apache 2.0 | HF + runtime C++ ARM64 |
| Dense-6M (Llama GQA/RoPE/SwiGLU) | 6,36M | 6,36M (2,17M no-emb) | 1.024 | 1,2352 | No disponible | Incluido en el repo como baseline |
| Dense-25M (Llama GQA/RoPE/SwiGLU) | 24,71M | 24,71M (16,33M no-emb) | 1.024 | 1,0813 | No disponible | Incluido en el repo como baseline |

No hay datos publicados frente a modelos de terceros de la misma categoria; la unica comparativa disponible es la ofrecida por el autor contra sus propios baselines densos iso-datos.

## Limitaciones y advertencias

- Es un modelo base de completado puro, no un asistente conversacional ajustado por instrucciones; no debe usarse como chatbot sin ajuste posterior.
- La model card documenta alucinaciones factuales y bucles aritmeticos en modo greedy en preguntas y respuestas no guiadas, comportamiento verificado en los logs de benchmark.
- Entrenado con solo 750M tokens y ~3,6 tokens por parametro almacenado, lo que la propia model card califica como infraentrenamiento severo.
- Unico idioma soportado: ingles.
- Ventana de contexto de 1.024 tokens, insuficiente para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia; el runtime y el formato de pesos son propietarios y no cuentan con ecosistema de herramientas estandar.
- Caracter experimental: la version v0.9 anunciada cambiara el LM Head, la KV-cache y el ancho de la columna vertebral, por lo que la API y los formatos pueden romperse.
- El descriptor de la seccion "Quickstart" indica que no hay guia de inicio rapido disponible en el momento de la publicacion.
- El modelo se situa por detras de Dense-25M en todos los dominios (1,2071 frente a 1,0813 de BPB agregado): no es el mejor checkpoint del propio repositorio en calidad de modelado, sino en coste de computo activo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint
- Model card (README del repositorio, incluye benchmarks y estructura): https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint/blob/main/README.md
- Fichero de pesos `drishi_v08_stage1.drishi` (107,60 MB): https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint/tree/main/weights
- Tokenizer `tokenizer_v08.json`: https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint/tree/main/weights
- Runtime C++ `drishi_v4.cpp`: https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint/tree/main/runtime
- Logs de benchmark `drishi-v08-dense-baselines.log.txt`: https://huggingface.co/Cloak121210/Drishi_v0.8_checkpoint/tree/main/benchmarks
- Perfil del autor: https://huggingface.co/Cloak121210
- Paper, blog o demo adicionales: no disponible
