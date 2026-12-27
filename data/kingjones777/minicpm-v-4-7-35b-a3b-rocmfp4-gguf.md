# kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF es una cuantizacion comunitaria en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario kingjones777 el 14 de octubre de 2026. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 34.659.889.792 parametros totales en sus pesos y 35B parametros nominales con 3B activos, orientado a tareas de vision-lenguaje y conversacion. La cuantizacion emplea el formato ROCmFP4, un formato de 4 bits disenado especificamente para GPU AMD, con 4,5 bits por peso y dos escalas por cada 32 pesos.

El interés practico de esta publicacion reside en que permite ejecutar un modelo multimodal de 35B en hardware AMD de consumo y gama profesional con memoria unificada, como el Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, donde el autor reporta 1768,3 tok/s de procesado de prompt y 67,93 tok/s de generacion. Se ofrecen dos variantes de cuantizacion (LEAN y LEAN-Q6K-trunk) de entre 19,84 y 20,17 GB, mas un drafter DSpark de 0,56 GB para decodificacion especulativa. La licencia es Apache 2.0 y la cuantizacion hereda los tags del modelo base MiniCPM-V con soporte de razonamiento con etiquetas think desactivable o activable por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base MiniCPM-V-4.7-35B-A3B; la model card del cuantizador incluye el tag qwen35moe y menciona capas recurrentes |
| Parametros totales | 34.659.889.792 (metadatos del Hub) |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 131.072 tokens (contexto cargado en la medicion del autor) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits por peso, dos escalas por 32 pesos), Q6_K (6,56 bits), Q8_0 en el drafter; routers en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Detalle de los ficheros publicados:

| Fichero | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4-LEAN.gguf | ROCmFP4 en expertos, atencion, capas recurrentes y expertos compartidos; Q6_K en cabeza de salida y embedding de entrada | 4,58 | 19,84 GB |
| MiniCPM-V-4.7-35B-A3B-ROCmFP4-LEAN-Q6K-trunk.gguf | ROCmFP4 en expertos y expertos compartidos; Q6_K en atencion, cabeza de salida, embedding y capas recurrentes | 4,65 | 20,17 GB |
| dspark-MiniCPM-V-4.7-35B-A3B-Q8_0.gguf | Q8_0, conversion del drafter F16 de openbmb | no aplica | 0,56 GB |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura transformer con mezcla de expertos que combina capas de atencion, capas recurrentes y expertos compartidos, segun la descripcion de las matrices que el autor indica haber dejado en ROCmFP4 o en Q6_K. Los routers de los expertos permanecen en FP32 en ambas variantes. La cuantizacion se realizo con la herramienta superroc-quant a partir de openbmb/MiniCPM-V-4.7-35B-A3B y se empaqueta en GGUF para el motor Super Roc, un motor de inferencia local para Strix Halo derivado de llama.cpp/ggml, y para el fork publico ROCmFPX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF o DPO ni el procedimiento de ajuste del modelo base. La model card del cuantizador no documenta ninguna innovacion de entrenamiento; la innovacion del paquete es la cuantizacion ROCmFP4 en si y el drafter DSpark para decodificacion especulativa, que solo funciona con Super Roc porque el loader draft-dflash del fork publico construye 58 tensores en lugar de los 62 presentes en el fichero.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento de imagenes y vision-lenguaje, heredado del modelo base MiniCPM-V.
- Razonamiento con modo de pensamiento opcional: el modo thinking se controla por peticion mediante chat_template_kwargs.enable_thinking; en la orden de ejemplo del autor arranca desactivado (--think off).
- Soporte de tool calling y function calling: el autor mide 7/8 llamadas correctas en modo requerido y 7/8 en modo automatico.
- Generacion de codigo: 68,2 tok/s en la media de dos prompts de codigo.
- Cache de prompt: en el segundo turno, 6962 de 6986 tokens de prompt se sirven desde cache.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad de endpoints: el tag endpoints_compatible del Hub indica que el repositorio puede servirse como endpoint conversacional.

## Casos de uso

- Asistente de vision en local para AMD: el modelo permite describir, clasificar y razonar sobre imagenes sin salir del equipo, y sus 19,84 GB en formato ROCmFP4 caben en GPUs con memoria unificada como el Ryzen AI Max+ 395 de 128 GB, con 1768,3 tok/s de procesado de prompt medidos para prompts de 1K.
- Atencion al cliente con contexto largo: la ventana de 131.072 tokens ya cargada en la medicion del autor permite mantener historiales muy extensos o inyectar manuales completos sin truncar; la cache de prompt de 6962/6986 tokens en el segundo turno reduce el coste de turnos sucesivos.
- Agente con llamadas a herramientas: la tasa reportada de 7/8 llamadas validas tanto en modo requerido como automatico sirve para flujos de agente sencillos, como consultar una API y formatear la respuesta, aunque la tasa de fallo debe gestionarse con reintentos.
- Revisión y generacion asistida de codigo: con 68,2 tok/s en prompts de codigo y el modo think activable, puede usarse como copiloto en local; el autor no publica metricas de correccion, por lo que conviene validar el codigo generado.
- Analisis documental con imagenes: facturas, historias clinicas o capturas de pantalla pueden procesarse en lotes en un entorno on-premise gracias a la ventana de 131K tokens y al formato GGUF con API compatible con endpoints.
- Despliegue en estacion de trabajo con GPU RDNA 3 o RDNA 4: aunque las velocidades solo estan medidas en gfx1151, el autor ofrece un build de vista previa para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, util para pruebas de sobremesa mediante Lemonade.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor publica mediciones de inferencia y de calidad por perplejidad:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 13 s |
| Procesado de prompt 1K | 1768,3 tok/s |
| Procesado de prompt 8K | 1842,4 tok/s |
| Generacion 1K | 67,93 tok/s |
| Generacion 8K | 62,48 tok/s |
| Generacion de codigo | 68,2 tok/s (media de 2 prompts) |
| Tool calls correctas (requerido / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Perplejidad ratio build A (LEAN) | 1,0317 [1,0274; 1,0360] |
| Perplejidad ratio build C (LEAN-Q6K-trunk) | 1,0130 [1,0091; 1,0169] |

Tamano de chunk, longitud de contexto en el calculo de perplejidad: n_ctx 512, 320 chunks sobre wiki.test.raw con llama-perplexity del fork ROCmFPX. Medido en Ryzen AI Max+ 395, 128 GB, Super Roc 0.20.0, una peticion a la vez, 23 de noviembre de 2026.

## Requisitos de hardware

- VRAM o memoria unificada: aproximadamente 20 GB para el fichero de pesos mas el overhead de KV cache; con contexto de 131.072 tokens el consumo supera los 20 GB, por lo que se recomienda un sistema con al menos 32-40 GB disponibles en memoria unificada o dedicada.
- GPU recomendadas: Ryzen AI Max+ 395 (gfx1151) es el objetivo principal y el unico con metricas publicadas. El autor ofrece una vista previa para RDNA 3 (gfx1100/1101/1102/1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Cabe en GPU de consumo: si, en GPUs AMD con 24 GB o mas en una sola inferencia con cuantizacion corta, o en iGPU de memoria unificada; no se soporta en GPUs NVIDIA con este formato ROCmFP4, que es especifico de AMD.
- Opciones de despliegue: Super Roc (superroc serve con API HTTP local), Lemonade (lemonade pull y lemonade chat), y de forma limitada el fork ROCmFPX de llama.cpp. El drafter DSpark solo funciona en Super Roc.
- Latencia y rendimiento: 67,93 tok/s de generacion a 1K de prompt decreciendo a 62,48 a 8K; build A decodifica entre 1,15 y 1,20 veces mas rapido que el Q4_K_M de referencia en Super Roc (66,53/63,36/60,73/56,61 tok/s a 1,6K/6,3K/13,4K/26,8K); build C es un 3,5-4,9 % mas lento que A en Super Roc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| Este paquete (MiniCPM-V-4.7-35B-A3B ROCmFP4) | 35B totales, 3B activos | 131.072 | GGUF ROCmFP4 | Apache 2.0 | Optimizado para AMD, 19,84-20,17 GB |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | 35B totales, 3B activos | no disponible | safetensors u otros | no disponible en esta informacion | Modelo original; los datos del cuantizador provienen de aqui |
| Q4_K_M de referencia (en fork ROCmFPX) | 35B totales | no disponible | GGUF Q4_K_M | no disponible | Build A iguala su velocidad con un 6 % menos de tamano; sin datos de perplejidad |
| Otros modelos multimodales open source de tamano similar | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para comparar directamente |

## Limitaciones y advertencias

- Formato especifico de AMD: ROCmFP4 solo se ejecuta con el motor Super Roc y builds de ROCmFPX para GPU AMD; no es portable a NVIDIA.
- El perfil de perplejidad del build LEAN (A) incumple el umbral de 1,02 fijado por el autor (1,0317, intervalo 1,0274-1,0360); solo el build LEAN-Q6K-trunk (C) pasa (1,0130, intervalo 1,0091-1,0169).
- El drafter DSpark de decodificacion especulativa no funciona en el fork publico ROCmFPX ni con el drafter F16 de openbmb por desajuste de tensores (62 esperados, 58 construidos); solo es util en Super Roc.
- Los tags del Hub pueden mostrar un tamano erroneo porque Hugging Face no reconoce aun los tipos de tensor ROCmFP4.
- No hay velocidades publicadas para GPUs RDNA 3, RDNA 3.5 ni RDNA 4 distintas de gfx1151; si la GPU tiene menos memoria que el modelo habra volcado de capas a memoria del sistema con caida de velocidad.
- La tasa de tool calling medida es del 87,5 %, lo que exige validacion y reintentos en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje y ausencia de datos de entrenamiento, sesgos y composicion del dataset.
- Los idiomas soportados no estan documentados en esta ficha; la licencia Apache 2.0 permite uso comercial con atribucion, pero el modelo base debe verificarse por separado.
- La cuantizacion es comunitaria y no ha sido publicada por openbmb; los datos de rendimiento corresponden a una sola maquina y a una peticion concurrente.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue para reportar problemas en otras GPU: https://github.com/kingjones30/superroc/issues/4
- Documentacion de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Proyecto ROCmFPX: https://github.com/charlie12345/ROCmFPX
