# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS es una cuantizacion extrema y un empaquetado movil del modelo multimodal Qwen4-35B-A3B, desarrollado por el usuario BobClawblaw a partir del checkpoint base de Qwen. El objetivo es ejecutar un modelo MoE multimodal de gran tamano de forma nativa y local en dispositivos Apple con Metal 4, concretamente en iPhone 17 Pro Max (12 GB) y M5 iPad Pro (16 GB), empleando el runtime propio TensorFold.

El pack combina un backbone de texto cuantizado en MLX Affine Q4, expertos enrutados en EXL3 a 2,5 bits por peso, una tabla de embeddings por capa en FP8 y una torre de vision en BF16 que se carga bajo demanda. El resultado es un paquete de 31,66 GiB con 57 ficheros que mantiene el modelo multimodal operativo en memoria unificada mediante paginacion NVMe bajo demanda y una cache LRU de expertos en GPU.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de despliegue de MoE en el borde (edge) con presupuestos de memoria muy ajustados; por otro, ilustra el estado del arte en cuantizacion mixta (Q4 + EXL3 + FP8) y en el uso de las unidades tensor NAX de Metal 4. El modelo derivado esta marcado como "abliterated", es decir, con los rechazos del modelo base atenuados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con backbone hibrido GDN/HC/QSA y torre de vision ViT con 3D M-RoPE |
| Parametros totales | 26.930.821.011 (~26,9 mil millones, segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | ~3 mil millones (denominacion A3B del modelo base) |
| Longitud de contexto | 4096 tokens verificados en benchmarks de texto; 2048 en la prueba de vision multi-turno |
| Tipos de cuantizacion | MLX Affine Q4 g64 (backbone), EXL3 2,5 bpw (expertos), FP8 E4M3 (tabla PLE), BF16/F32 (embeddings y vision) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 34,0 GB (31,66 GiB en 57 ficheros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 40 capas y 256 expertos enrutados por capa, complementado con un experto compartido. El backbone de texto incorpora mecanismos denominados GDN, HC y QSA, ademas de un lm_head, y en este pack se excluye el modulo MTP (multi-token prediction). La parte multimodal anade una torre de vision ViT con 333 tensores y codificacion posicional 3D M-RoPE, lo que habilita la entrada image-text-to-text.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni si hubo fases de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este checkpoint no reside en el entrenamiento sino en el empaquetado para inferencia: cuantizacion mixta por tipo de tensor (Q4 para el backbone, EXL3 con calibracion Hessiana LDLQ para los expertos, FP8 para la tabla PLE), paginacion zero-VA mediante pread() sobre NVMe para los tensores que no caben en memoria, y una cache LRU compartida en Metal para los expertos enrutados. Los expertos reportan una relacion senal-ruido de aproximadamente 13,2 dB en las puertas gate/up y 12,6 dB en down tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno con continuacion de KV cache.
- Razonamiento y respuesta en ingles y chino.
- Comprension de imagenes y dialogo image-text-to-text mediante la torre de vision ViT.
- Tool calling y function calling, verificado en pruebas fisicas en iPhone 17 Pro Max.
- Ejecucion de agentes en local con razonamiento multi-paso (soporte de tool calling en dispositivo).
- Entrada de voz en dispositivo, segun las pruebas fisicas reportadas.
- Inferencia nativa en Metal 4 con shaders NAX compilados (8/8) en A19 Pro y M5.
- Modo "abliterated": los rechazos del modelo base estan atenuados, lo que cambia el comportamiento por defecto ante peticiones sensibles.

## Casos de uso

- Asistente personal offline en iPhone o iPad: el modelo se ejecuta integramente en el dispositivo con 2,5-3,3 GiB de RAM Metal, sin conexion, adecuado para privacidad y uso en movilidad.
- Analisis de imagenes en el dispositivo: la torre de vision se carga bajo demanda y procesa imagenes con 39,1 tok/s de prefill, util para lectura de documentos, tickets o capturas sin enviar datos a la nube.
- Agente local con tool calling: al soportar function calling verificado en hardware fisico, puede orquestar acciones sobre apps del sistema o APIs locales en flujos multi-paso.
- Transcripcion y dictado por voz en local: las pruebas reportan soporte de voz en dispositivo, aplicable a asistentes de accesibilidad o notas de reunion.
- Prototipado de investigacion en cuantizacion MoE: el pack sirve como banco de pruebas para estudiar el equilibrio entre tasa de acierto de cache LRU (55,8 % a 1 GiB, 75,2 % a 2 GiB) y velocidad de decodificacion.
- Demostraciones de inferencia multimodal en el borde: util para validar pipelines Metal 4 NAX y medir latencia real en A19 Pro y M5 sin infraestructura cloud.
- Evaluacion de modelos "abliterated" en entornos controlados: permite estudiar el efecto de la atenuacion de rechazos en tareas de red teaming o analisis de seguridad.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del propio autor sobre el runtime TensorFold, no benchmarks academicos estandar.

| Escenario | Hardware | RAM Metal pico | Cache LRU | Acierto en frio | Prefill | Decode |
|---|---|---:|---:|---:|---:|---:|
| Texto, ctx=4096 | macOS M5 Ultra | 3,31 GiB | 1,0 GiB (1089 slots) | 55,8 % | 29,5 tok/s | 16,2 tok/s |
| Texto, ctx=4096 | macOS M5 Ultra | 4,33 GiB | 2,0 GiB (2178 slots) | 75,2 % | no disponible | 17,4 tok/s |
| Vision multi-turno, ctx=2048 | macOS M5 Ultra | 3,16 GiB | 1,0 GiB | no disponible | 39,1 tok/s (vision) | 17,2 tok/s |
| Prueba fisica iOS | iPhone 17 Pro Max (A19 Pro) | 3,29 GiB techo, 2,50 GiB rampa segura | no disponible | no disponible | no disponible | no disponible |
| Prueba fisica iPadOS | M5 iPad Pro 13" | 4,99 GiB techo, 4,13 GiB rampa segura | ~2800 expertos | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: entre 2,5 y 3,3 GiB en el escenario de texto con cache de 1 GiB; hasta 4,33 GiB con cache de 2 GiB; techo practico de 2,50 GiB (iPhone 17 Pro Max) y 4,13 GiB (M5 iPad Pro) bajo firma Personal Team.
- GPU verificadas: Apple A19 Pro (applegpu_g18p, gen 18) en iPhone 17 Pro Max y Apple M5 (applegpu_g17g, gen 17) en iPad Pro; pruebas de host en macOS M5 Ultra.
- Requiere Metal 4 con unidades tensor NAX; se reportan 8/8 shaders Qwen4 NAX compilados en ambos dispositivos.
- Almacenamiento: 31,66 GiB en disco (57 ficheros); el acceso a PLE y embed_tokens se hace por pread() sobre NVMe, por lo que se recomienda almacenamiento rapido.
- No cabe en GPUs de consumo tradicionales tipo RTX 4090 por el formato MLX/Metal; el despliegue esta orientado a Apple Silicon.
- Opciones de despliegue: runtime TensorFold (libtensorfold_qwen4_ios.a precompilado o compilacion desde la rama feat/qwen4-ios-metal4), app TensorFoldQwen4.xcodeproj en Xcode. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 16,2-17,4 tok/s de decode y 29,5-39,1 tok/s de prefill en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1 EXL3 2,5 bpw iOS (este) | ~26,9 mil M totales, ~3 mil M activos | 4096 verificado | MLX/Metal 4, iOS/iPadOS | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~26,9 mil M totales, ~3 mil M activos | no disponible | safetensors, GPU convencional | Apache 2.0 | Hugging Face |
| Otros packs EXL3/MLX para Apple Silicon | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada; la comparativa se limita a parametros y formato.

## Limitaciones y advertencias

- Modelo "abliterated": la atenuacion de rechazos puede producir respuestas ante peticiones que el modelo base rechazaria; requiere filtros y politicas de uso adicionales en produccion.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad en la informacion disponible.
- Contexto verificado limitado a 4096 tokens (texto) y 2048 (vision multi-turno); no se garantiza un contexto mayor.
- Solo ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion EXL3 a 2,5 bpw y el backbone Q4 introducen perdida de calidad (SNR ~12,6-13,2 dB en expertos); no se aportan metricas de degradacion frente al modelo original.
- El rendimiento depende criticamente de la cache LRU y de la velocidad de NVMe; con cache de 1 GiB el acierto en frio es del 55,8 %, lo que penaliza la latencia.
- Requiere hardware Apple muy reciente (A19 Pro, M5) y Metal 4 con NAX; no es portable a otras plataformas.
- El repo tiene 0 descargas y 0 likes, creado y actualizado el mismo dia; no hay validacion independiente de las cifras del autor.
- La licencia Apache 2.0 del checkpoint derivado no exime de verificar las condiciones del modelo base Qwen4-35B-A3B.
- El techo de memoria bajo firma Personal Team (2,50-4,13 GiB) puede limitar la longitud de contexto y el numero de expertos cacheados en dispositivos reales.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime iOS: https://github.com/BobClawblaw/tensorfold-qwen4-ios
- TensorFold (rama Metal 4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-ios-metal4
