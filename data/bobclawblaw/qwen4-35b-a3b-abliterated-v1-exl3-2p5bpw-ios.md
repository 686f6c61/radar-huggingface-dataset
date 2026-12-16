# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS es un checkpoint multimodal cuantizado de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos, publicado por el usuario BobClawblaw. El modelo base es Qwen/Qwen4-35B-A3B, y esta version ha sido modificada para eliminar los mecanismos de rechazo (abliteration) y comprimida con cuantizacion EXL3 de 2,5 bits por peso para su ejecucion 100% offline en dispositivos Apple con Metal 4 NAX.

La relevancia de esta ficha radica en su enfoque de despliegue extremo: el pack ocupa 31,66 GiB en disco pero el autor reporta ejecucion en un iPad Pro con M5 (16 GB de RAM) y un iPhone 17 Pro Max (12 GB), con velocidades de 21,3 tok/s en decodificacion en el iPad y 13,3 tok/s en el iPhone. Usa una arquitectura de streaming por bloques con tablas de embeddings en disco (`pread` sin VA) y expertos MoE cargados mediante LRU en GPU, lo que permite superar los limites de memoria de las aplicaciones con Apple Personal Team.

La ficha se basa exclusivamente en la informacion proporcionada por el autor; no se dispone de datos independientes sobre el modelo base Qwen4-35B-A3B ni de resultados de benchmarks estandar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con GDN, HC, QSA, shared expert y vision tower ViT; backbone MLX Affine Q4 g64 |
| Parametros totales | 35B (segun nombre del modelo; no verificado) |
| Parametros activos | 3B (segun nombre del modelo; no verificado) |
| Longitud de contexto | 64K BF16 KV (configuracion del harness); no se especifica la longitud nativa del modelo base |
| Tipos de cuantizacion | EXL3 2,5 bpw (expertos MoE), MLX Affine Q4 g64 (backbone), FP8 E4M3 (tabla PLE), BF16 (embeddings, vision tower) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 57 archivos, 31,66 GiB en disco |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, ademas de un shared expert. Esta version cuantizada mantiene el backbone en MLX Affine Q4 con grupo de 64 (485 matrices) y 408 tensores en BF16/F32, mientras que los expertos enrutados se comprimen a EXL3 de 2,5 bits por peso con calibracion Hessiana LDLQ (SNR de ~13,2 dB en gate/up y ~12,6 dB en down). La tabla de embeddings por capa (PLE) se almacena en FP8 E4M3 en 5 shards y se lee bajo demanda desde disco.

El pack integra tambien un vision tower BF16 (`model.visual.*`, 333 tensores) con streaming por bloques y 3D M-RoPE. El autor menciona que el backbone no incluye MTP (multi-token prediction). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La modificacion "abliterated" elimina los mecanismos de rechazo del modelo original, pero no se documenta la metodologia empleada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo thinking (etiquetas think), con velocidades reportadas de 119,7 tok/s (thinking off) y 125,2 tok/s (thinking on) en M5 Ultra.
- Vision multimodal: pipeline image-text-to-text, con 6/6 (100%) en la prueba de vision del harness.
- Tool calling y function calling: 5/5 en las pruebas de herramientas del harness.
- Salida estructurada: 18/18 en las pruebas de structured output.
- Razonamiento multi-paso y agentes: 9/10 en logica y 9/9 en seeded sampling.
- Ejecucion local offline en iOS/iPadOS mediante Metal 4 NAX.
- Soporte de contexto largo: prefill de 32K a 4.409,5 tok/s en frio (M5 Ultra).

## Casos de uso

- Asistente conversacional offline en iPhone/iPad: el modelo puede gestionar conversaciones multi-turno sin conexion gracias al streaming de embeddings y expertos desde disco, con 13,3 tok/s de decodificacion en iPhone 17 Pro Max y 21,3 tok/s en iPad Pro M5.
- Analisis de imagenes en movilidad: con el vision tower BF16 y 3D M-RoPE, puede describir o responder preguntas sobre fotos capturadas en el dispositivo, con prefill de 76,0 tok/s en iPad y 52,2 tok/s en iPhone.
- Automatizacion de agentes locales con tool calling: las pruebas 5/5 en herramientas indican que puede invocar funciones en apps nativas o scripts locales sin salida a red.
- Generacion de codigo asistida en entornos sin conexion: el modelo puede usarse en un iPad como entorno de desarrollo portatil para autocompletado o generacion de fragmentos, aprovechando el modo thinking para razonamiento.
- Procesamiento de documentos largos: con 64K de contexto KV en BF16 y prefill de 32K a 4.409,5 tok/s en M5 Ultra, es adecuado para resumir o extraer informacion de documentos extensos en local.
- Prototipado de pipelines multimodales en investigacion: el pack permite experimentar con un MoE de 35B en hardware de consumo Apple sin depender de la nube, util para evaluar abliteration y cuantizacion EXL3.
- Salida estructurada para integracion con APIs locales: el 18/18 en structured output lo hace apto para generar JSON validado en flujos de automatizacion on-device.

## Benchmarks y rendimiento

| Dispositivo / Entorno | Carga | Prefill | Decode | Memoria |
|---|---|---|---|---|
| M5 iPad Pro 13" (iPad17,4) | Texto (189 prompt / 260 gen) | 72,1 tok/s | 21,3 tok/s | 4,04 GiB Metal |
| M5 iPad Pro 13" | Foto multimodal (139 / 38) | 76,0 tok/s | 18,7 tok/s | 4,05 GiB Metal |
| iPhone 17 Pro Max (iPhone18,2) | Texto (189 / 115) | 44,6 tok/s | 13,3 tok/s | 2,59 GiB Metal |
| iPhone 17 Pro Max | Texto largo (27 / 442) | 28,2 tok/s | 12,7 tok/s | 2,60 GiB Metal |
| iPhone 17 Pro Max | Foto multimodal (136 / 123) | 52,2 tok/s | 12,0 tok/s | 2,61 GiB Metal |
| M5 Ultra (harness) | Logica thinking off / on | no disponible | 119,7 / 125,2 tok/s | no disponible |
| M5 Ultra (harness) | Vision | no disponible | 91,0 tok/s | no disponible |
| M5 Ultra (harness) | Prefill 32K en frio | 4.409,5 tok/s | no disponible | no disponible |

Resultados del `recipe-harness`: 9/10 en logica, 6/6 (100%) en vision, 18/18 en structured output, 5/5 en tools, 9/9 en seeded sampling, 143,4 tok/s en ruler decode. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM de GPU: el pack completo ocupa 31,66 GiB en disco, pero el autor reporta uso de GPU de ~4,04 GiB en iPad Pro M5 y ~2,61 GiB en iPhone 17 Pro Max gracias al streaming desde disco (zero-VA `pread`).
- GPU recomendadas: Apple M5 (iPad Pro 13"), Apple A19 Pro (iPhone 17 Pro Max), Apple M5 Ultra para el harness de calificacion.
- Cabe en GPU de consumo Apple: si, en iPad Pro M5 (16 GB) e iPhone 17 Pro Max (12 GB) bajo los limites de Apple Personal Team (4,99 GiB y 3,29 GiB respectivamente). No se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: TensorFold (v0.3.0, rama feat/qwen4-ios-metal4) y la app TensorFold Qwen4 iOS/iPadOS con descarga desde Hugging Face; tambien libreria MLX.
- Latencia y throughput: 21,3 tok/s decode en iPad M5; 13,3 tok/s en iPhone 17 Pro Max; 143,4 tok/s en M5 Ultra; prefill de 32K a 4.409,5 tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS | 35B totales / 3B activos (segun nombre) | 64K KV (harness) | 21,3 tok/s decode en iPad M5 | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated", lo que elimina los mecanismos de rechazo; esto puede producir respuestas inapropiadas o inseguras en produccion y debe evaluarse antes de desplegar.
- La cuantizacion EXL3 a 2,5 bpw y el backbone Q4 introducen perdida de precision; el autor reporta SNR de ~13,2 dB en expertos, pero no se comparan con el modelo base en benchmarks estandar.
- Solo soporta ingles y chino; no hay datos de rendimiento en castellano.
- Los parametros totales y activos provienen del nombre del modelo y no estan verificados.
- El despliegue esta orientado a Apple Silicon con Metal 4 NAX; no se documenta soporte para CUDA, vLLM, llama.cpp ni Ollama.
- El pack requiere streaming desde disco con `pread` y LRU en GPU, por lo que el rendimiento depende del almacenamiento NVMe y de los limites de memoria de Apple Personal Team.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones independientes.
- La licencia apache-2.0 permite uso comercial, pero la modificacion abliterated puede tener implicaciones legales o eticas que el usuario debe evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-2p5bpw-iOS
- Repositorio TensorFold Qwen4 iOS: https://github.com/BobClawblaw/tensorfold-qwen4-ios
- Repositorio TensorFold (rama qwen4-ios-metal4): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-ios-metal4
- Dossier quick del harness: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-144801-quick/
- Trazas de logica: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/
- Dossier de prefill 32K: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-2p5bpw-ios-m5/20261209-145126-prefill-32k/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
