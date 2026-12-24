# FujitsuPolycom/Gemma-4-E2B-Jetson-Flare

## Resumen

Gemma-4-E2B-Jetson-Flare es un paquete de pesos y configuracion preparado por FujitsuPolycom para ejecutar el modelo multimodal `google/gemma-4-E2B-it-qat-q4_0-unquantized` (6befbaca7398) sobre el runtime Hyperflare (`flare`) de NVIDIA en placas NVIDIA Jetson Orin. No es un modelo entrenado desde cero: es una distribucion optimizada del Gemma 4 E2B instruct con cuantizacion W4A16 (cuantizacion consciente de cuantizacion, QAT), el codificador de vision Gemma 4 de 16 capas en BF16 y las tablas de embeddings por capa (PLE) de 2,19 GiB en FP8 descargadas a NVMe en lugar de residir en VRAM.

El objetivo es habilitar un modelo vision-lenguaje con contexto arquitectonico completo de 131.072 tokens en una Jetson Orin Nano de 8 GB (arquitectura SM87 / ga10b), un dispositivo donde el presupuesto de memoria es el cuello de botella principal. El paquete incluye un asistente de borrador especulativo MTP emparejado y ramas de despliegue para concurrencia 1 y 2, con un consumo fijo de 1,83-1,84 GiB de VRAM.

Es relevante ahora porque demuestra que un modelo multimodal con ventana de 131K puede caber en inferencia local de borde con cero intercambio a swap, apoyandose en offload de PLE a disco, kernels HMMA especificos para SM87 y decodificacion especulativa, aunando OCR, comprension de documentos largos e inferencia en tiempo real en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con atencion FlashAttention-2 y GQA; codificador de vision de 16 capas en BF16 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens maximo arquitectonico (pool KV de 233,5K-241,7K tokens con `--memory-limit -400M`) |
| Tipos de cuantizacion | W4A16 (QAT q4_0) para el modelo principal; BF16 para el codificador de vision; FP8 (E4M3, GLOBAL) para las tablas PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards de pesos del runtime Hyperflare (`flare`), descarga de ~3,88 GiB; cuantizacion W4A16 y PLE FP8 |
| Modelo base | google/gemma-4-E2B-it-qat-q4_0-unquantized |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,3 GB |
| Runtime requerido | `flare` CLI v0.5.1+ (stock, sin modificaciones), arm64 |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 E2B en su variante instruct sometida a QAT con cuantizacion q4_0, y este paquete la redistribuye con pesos W4A16 para el cuerpo del modelo y un codificador de vision Gemma 4 de 16 capas en BF16. La innovacion central del paquete es la gestion de memoria: las tablas de embeddings por capa (PLE) de 2,19 GiB se almacenan en FP8 con escala global (`FP8_E4M3_GLOBAL`) y se descargan de forma individualizada a NVMe mediante una `EngramTable` de plano unico, de modo que no ocupan VRAM. Los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

En el plano de kernels, la version v2 del paquete introduce mejoras especificas para SM87 con cero derrame de registros (`STACK:0`, `LOCAL:0`) en los 21 kernels: FlashAttention-2 con Tensor Cores HMMA para cabezas de dimension 256 y 512, FlashDecode con GQA Split-KV (3,6x-7,6x mas rapido en prefill en frio que v1), GEMM de prefill W4A16 fusionado con `cp.async` que elimina el buffer de descompresion BF16 de 24 MiB (ahorro de ~30 MiB de VRAM y +20K-24K tokens de KV), y decodificacion HMMA con agrupacion de 128B en memoria compartida (2,1x mas rapida en decode que v1). Tambien se integran kernels BF16 fusionados (rms_norm, residual + rms_norm + layer_scalar, qk_norm + RoPE, gelu_tanh * up, softcap_logits) y decodificacion especulativa mediante MTP (Multi-Token Prediction) con ventana W=1,2,4, profundidad D=3 y una tasa de aceptacion del 44,6%. El frontend de audio esta desactivado intencionadamente para mantener compatibilidad total con `flare` upstream sin modificar.

## Capacidades

- Generacion de texto y comprension de imagenes en un unico pipeline image-text-to-text (vision + texto).
- OCR sobre documentos: validado con 4/4 aciertos en pruebas de 4 cuadrantes (0,75 s, 77,5 tok/s).
- Contexto largo: pruebas de aguja en pajar (NIAH) superadas a 24,6K y 41,0K tokens, con pool KV que puede superar la ventana arquitectonica.
- Modo de razonamiento opcional: por defecto desactivado en Gemma 4; se activa con `"chat_template_kwargs": {"enable_thinking": true}`.
- Decodificacion especulativa MTP integrada para reducir la latencia de generacion.
- Concurrencia de servidor: la rama `c2` admite C=2 peticiones simultaneas con aislamiento verificado (2/2 PASS).
- API compatible con OpenAI (nombre de modelo servido: `Gemma-4-E2B`).
- Captura de pantalla de vision segun el modelo base Gemma 4 (no se detalla lista de tareas).
- No se documenta soporte explicito de tool calling, function calling ni flujos de agentes multi-paso en la informacion proporcionada; dado que el modelo base es instruct, la disponibilidad real de esas capacidades no esta confirmada para este paquete.
- Capacidades multilingues: no disponibles.

## Casos de uso

- OCR en dispositivos de borde: procesar tickets, facturas o formularios en una Jetson Orin Nano sin acceso a la nube. La validacion de 4/4 en OCR y los 0,75 s por imagen lo hacen apto para lineas de inspeccion o escaneo en campo donde la conectividad es limitada.
- Analisis de documentos tecnicos largos: con una ventana de 131K tokens y un pool KV de hasta 241,7K, el modelo puede resumir manuales, informes de ingenieria o expedientes completos en una sola pasada, evitando chunking y perdida de referencias cruzadas.
- Asistencia en inspeccion visual industrial: la rama `ga10b` con C=1 permite que un operario solicite descripciones de piezas fotografiadas y preguntas de seguimiento, con un prefill de ~1.533 tok/s y ~60,7 tok/s de decode, adecuado para interaccion conversacional casi en tiempo real.
- Servidor local de preguntas y respuestas sobre corpus privados: desplegar el modelo con API OpenAI y `--embedding-table-storage ram` en AGX Orin de 32/64 GB para escenarios sensibles a la privacidad donde los datos no pueden salir de la instalacion.
- Copiloto en vehiculos o sistemas embebidos: con 1,83 GiB de VRAM fija y cero uso de swap, el modelo deja margen en el SoC para otros procesos, lo que permite integrarlo en un vehiculo o robot junto con la pila de percepcion.
- Generacion de contenido multimodal en offload a disco: el PLE de 2,19 GiB en NVMe hace viable ejecutar el modelo en placas de 8 GB; util para prototipado de aplicaciones de vision sobre ASIL o entornos de pruebas sin acceso a GPU de datacenter.
- Procesamiento por lotes en tiempo real con concurrencia: la rama `c2` con 78,1 tok/s agregados y aislamiento verificado sirve para atender dos usuarios o dos flujos de camara simultaneos en una unica Orin Nano.
- Revision de codigo y asistencia tecnica en entornos OT: aunque no hay validacion publicada de HumanEval para este paquete, el modelo base instruct permite autocompletado y explicacion de fragmentos de codigo en estaciones aisladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se reportan metricas de rendimiento de inferencia medidas en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, NVMe local, `jetson-orin-slim`, `--memory-limit -400M`, `cached_tokens=0`, `VmSwap = 0 kB`).

| Metrica | `ga10b` (C=1) | `c2` (C=2) |
|---|---|---|
| Tiempo de arranque | 7,2-7,7 s | 7,2-7,7 s |
| VRAM fija / PLE en NVMe | 1,83 GiB / 2,19 GiB | 1,84 GiB / 2,19 GiB |
| Pool KV (`-400M` / `-200M` / `0.95`) | 241,7K / 245,8K / 266,2K | 233,5K / 245,8K / 266,2K |
| Prefill en frio (2,1K / 8,4K / 16,8K) | 1.532,6 / 1.305,4 / 1.043,6 tok/s | 1.530,5 / 1.304,4 / 1.043,0 tok/s |
| Decode C=1 (8 prompts, T=1,0) | 52,6-60,7 tok/s (mediana 55,2-57,7; pico 76,1) | 61,0 tok/s (mediana 57,2; pico 83,7) |
| Decode concurrente C=2 | — | 78,1 tok/s agregados (38,3 + 40,9; aislamiento 2/2 PASS) |
| Aceptacion MTP | 44,6% (W=1,2,4, D=3) | 44,6% (W=1,2,4, D=3) |

Resultados de validacion funcional:

| Prueba | `ga10b` | `c2` |
|---|---|---|
| OCR de 4 cuadrantes | 4/4, 0,75 s, 77,5 tok/s | 4/4, 0,74 s |
| `vision_test` | 0,66 s, 90,2 tok/s | no disponible |
| NIAH 24,6K | PASS, 857 tok/s de prefill | PASS |
| NIAH 41,0K | PASS, 641 tok/s de prefill | PASS |

## Requisitos de hardware

- VRAM: 1,83 GiB fijos en `ga10b` y 1,84 GiB en `c2`, mas el pool KV configurable (241,7K tokens de pool con `--memory-limit -400M`). El PLE de 2,19 GiB reside en disco, no en VRAM.
- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b, modo Super 25W con imagen `jetson-orin-slim` de 7.940 MiB de MemTotal recomendada); tambien funciona en Jetson AGX Orin de 32 GB y 64 GB con JetPack stock, donde se puede usar `--embedding-table-storage ram`.
- No esta pensado para GPU de escritorio o datacenter: los kernels son especificos de SM87 y el runtime `flare-linux-arm64` es para arm64. No se proporciona informacion sobre RTX 4090, A100 o H100.
- Opciones de despliegue: `flare` CLI de NVIDIA (v0.5.1+, commit 651d2b764989 o posterior), con API compatible OpenAI y ramas `@ga10b` y `@c2`. No se documentan alternativas como vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Almacenamiento: es necesario un SSD NVMe local (descarga de ~3,88 GiB) porque las lecturas de PLE se hacen desde disco a razon de 2,19 GiB de tablas.
- Latencia y throughput: prefill de 1.532,6 tok/s a 2,1K tokens, 1.305,4 tok/s a 8,4K y 1.043,6 tok/s a 16,8K; decode de 52,6-60,7 tok/s en C=1 y 78,1 tok/s agregados en C=2.
- Recomendacion de operacion: ejecutar `sync && echo 3 > /proc/sys/vm/drop_caches` antes de arrancar y usar `--memory-limit -400M --embedding-table-storage disk --embedding-table-cache-size 0` para alcanzar el punto dulce de 0 MiB de swap.
- Compatibilidad de software: Ubuntu 24.04 / JetPack 7.2.2, con los paquetes `libibverbs1` e `ibverbs-providers`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Gemma-4-E2B-Jetson-Flare (este paquete) | No disponible | 131.072 tokens | Pesos Hyperflare W4A16 + PLE FP8 en disco | Apache 2.0 | Jetson Orin (SM87) con `flare` |
| google/gemma-4-E2B-it-qat-q4_0-unquantized | No disponible | No disponible | Pesos sin cuantizar del modelo base | Apache 2.0 (segun el paquete derivado) | GPU general con frameworks habituales |
| Gemma 4 E2B no modificado en Jetson Orin Nano 8 GB | No disponible | Limitado por la VRAM disponible | Requiere cuantizacion y offload no resueltos en el paquete base | Apache 2.0 | Requiere integracion manual |
| Modelos vision-lenguaje de ~2B en orin | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo: el paquete Jetson-Flare anade el runtime optimizado para SM87, el offload de PLE a NVMe y el borrador especulativo MTP, que no estan presentes en el modelo base. No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento acoplado al hardware: los numeros publicados corresponden a Jetson Orin Nano Super en modo 25W, con `jetson-orin-slim` y `flare` stock; en otras configuraciones (por ejemplo AGX Orin o mayor consumo) pueden variar y no se reportan.
- Dependencia de NVMe: el PLE de 2,19 GiB se lee de disco; usar almacenamiento lento o compartido degradara el decode y puede provocar swap. El paquete advierte de que debe ejecutarse con caches de pagina limpias.
- Frontend de audio desactivado intencionadamente para mantener compatibilidad con `flare` upstream: no se puede esperar procesamiento de audio, pese a que el modelo base sea multimodal.
- Modo de razonamiento desactivado por defecto: sin pasar `"chat_template_kwargs": {"enable_thinking": true}`, las trazas de razonamiento no se generan.
- Capacidades de tool calling, agentes y multilingues no documentadas en la informacion disponible; conviene validarlas antes de usarlas en produccion.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, no se reportan evaluaciones de fiabilidad o alucinacion especificas para este paquete.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del paquete.
- Idiomas soportados: no disponibles; la ficha del paquete no lista idiomas.
- Licencia: Apache 2.0 en la metadata del paquete, pero el modelo base es Gemma 4 de Google, cuya licencia original debe revisarse antes de un uso comercial, ya que la informacion proporcionada no aclara la relacion entre ambas.
- Etiquetas think: el modelo base usa etiquetas think en modo de razonamiento; en este paquete el modo esta desactivado por defecto.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 20 de diciembre de 2026) sin validacion comunitaria extendida.
- No se documenta soporte para GPU de escritorio o datacenter; no debe asumirse que los pesos funcionen en otras plataformas sin adaptacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FujitsuPolycom/Gemma-4-E2B-Jetson-Flare
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Runtime Hyperflare de NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Descarga de release de `flare`: https://github.com/NVIDIA/hyperflare-inference/releases/latest/download/flare-linux-arm64.tgz
- Imagen `jetson-orin-slim`: https://github.com/local-inference-lab/jetson-orin-slim
- API OpenAI en `flare`: el README del paquete incluye ejemplos con `curl http://127.0.0.1:...` y el nombre de modelo servido `Gemma-4-E2B` (la URL concreta de ejemplo no esta completa en el extracto).
