# balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF es una cuantizacion GGUF de 4 bits (UD-Q4_K_XL) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario balllvin. El modelo base tiene 27.854.794.240 parametros (27,85B) y 52 capas: 13 capas globales sin codificacion posicional (NoPE) y 39 capas con atencion de ventana deslizante de 2048 tokens, con un vision tower que se mantiene intacto en esta variante.

La particularidad de esta release es que el modelo ha sido "abliterado" mediante LEACE_ADAPT, una tecnica de edicion de pesos que elimina la direccion de rechazo del modelo, y posteriormente cuantizado con Q4_K y recuperacion QAD (Quantization-Aware Distillation) de la cache KV hibrida Q4_1. Segun los datos del autor, esto reduce las tasas de rechazo en prompts daninos del 97,5% al 0,0% sin degradar las capacidades no relacionadas con el rechazo.

Es relevante ahora porque demuestra que es posible ejecutar un modelo multimodal de ~28B con vision y video en una GPU de 24 GB o en un Mac con Apple Silicon de 24-32 GB mediante llama.cpp, con un tamano en disco de 15,7 GB (17,2 GB con mmproj INT4). La licencia es "other" y el idioma soportado declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 52 capas (13 global-NoPE + 39 sliding-window con ventana 2048); vision tower incluido |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun la tabla de cache KV del autor (16K, 64K, 128K, 256K); ventana deslizante de 2048 en 39 capas |
| Tipos de cuantizacion | UD-Q4_K_XL (4 bits, 418 tensores Q4_K); cache KV hibrida q4_1 (global) / f16 (SWA) o FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj INT4 para vision y draft DFlash2 para decodificacion especulativa |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 27,85B parametros con 52 capas, combinando 13 capas globales sin codificacion posicional (NoPE) y 39 capas con atencion de ventana deslizante de 2048 tokens. Esta arquitectura hibrida permite manejar contextos largos (hasta 256K) con un consumo de cache KV reducido: 2 KV heads, head_dim 128. El vision tower se mantiene sin modificar respecto al modelo base.

Sobre esta arquitectura, el autor aplica una edicion de pesos LEACE_ADAPT para "abliterar" el modelo (eliminar la direccion de rechazo) y despues cuantiza a UD-Q4_K_XL con recuperacion QAD de la cache KV hibrida. Segun los datos del autor, los 418 tensores Q4_K mantienen una rejilla exacta gs=256 -> block_q4_K con un 100,0% de coincidencia de codigo y una similitud coseno minima de 0,9999999957. El error de activacion ponderado Stage Q1 es 0,5918x frente a RTNE (-40,8%). No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles.
- Capacidades de vision: respuesta a preguntas sobre imagenes (image-text-to-text).
- Capacidades de video: respuesta a preguntas sobre videos MP4.
- Soporte de tool calling / function calling (se reporta una tasa de error del 31,03% en 116 tareas).
- Flujos de agente y razonamiento multi-paso (se evalua con tareas de coding workflows y browser/UI QA).
- Capacidades multilingues limitadas: solo ingles declarado.
- Modo de rechazo eliminado: 0,0% de rechazo en prompts daninos y benignos (40+40) segun la evaluacion del autor.
- Decodificacion especulativa DFlash2 opcional (draft Q4_K) para acelerar la inferencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles con contextos de hasta 256K tokens, lo que permite mantener historiales largos de cliente sin truncar, con un consumo de cache KV de solo 1,09 GiB en modo hibrido INT4 a 256K.
- Analisis de imagenes y documentos visuales: al incluir el vision tower intacto y un mmproj INT4, puede responder preguntas sobre capturas de pantalla, diagramas o fotos en pipelines de extraccion de informacion.
- Analisis de video: soporta preguntas sobre videos MP4 (se reporta 3/4 en Video QA), util para revision de contenido o resumen de clips cortos.
- Generacion de codigo en produccion: soporta tool calling y se integra en pipelines de CI/CD para asistencia de codigo, con una tasa de exito del 50% en 10 coding workflows segun el autor.
- Automatizacion de navegador y QA de interfaz: con 6/8 en Browser/UI QA, puede usarse para validar interfaces o generar acciones sobre elementos de UI.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en 24 GB de VRAM o en Mac Apple Silicon de 24-32 GB, es adecuado para prototipado local de asistentes multimodales sin infraestructura en la nube.
- Evaluacion de seguridad y jailbreaks: al tener el rechazo eliminado, es util como banco de pruebas para estudiar comportamiento del modelo sin filtros de rechazo en entornos controlados.

## Benchmarks y rendimiento

Fidelidad de cuantizacion y cache KV (frente a BF16 obliterado):

| Eval set | Pre-QAD KL | Post-QAD KL | Delta | Top-1 match | PPL retention |
|---|---:|---:|---:|---:|---:|
| WikiText-24 (W4 + KV16) | 0,1024 | 0,0627 | -38,7% | 89,83% | 98,37% |
| WikiText-24 (W4 + KV4) | 0,1038 | 0,0660 | -36,4% | 89,34% | 98,16% |
| Long-horizon 4x2K (W4 + KV16) | 0,7396 | 0,6734 | -9,0% | 76,87% | - |
| Long-horizon 4x2K (W4 + KV4) | 0,7719 | 0,6958 | -9,9% | 76,30% | - |

Velocidad y cache KV A/B (con DFlash2 y cache KV hibrida q4_1/f16):

| Host / modo | 4K | 16K | Image prefill | Video | kv_ab_20 pass |
|---|---:|---:|---:|---:|---:|
| Apple M5 Pro 64 GB, Metal 4 NAX + Hybrid INT4 KV | 27,79 tok/s | 42,31 tok/s | 722 ms | 41,04 tok/s | 8/20 (40,0%) |
| Apple M5 Pro 64 GB, Metal 4 NAX + FP16 KV | 21,51 tok/s | 28,77 tok/s | 1.446 ms | 33,96 tok/s | 7/20 (35,0%) |
| Apple M5 Pro Low Power Mode (DFlash2 vs AR 7,38) | 18,42 tok/s (2,50x) | - | - | - | - |
| NVIDIA L4 CUDA, DFlash2 (8 held-out prompts) | 39,33 tok/s | - | - | - | - |

Capacidades y rechazo (BS-D-1.2-Flash judged):

| Benchmark | Base INT4 | Obliterated + QAD |
|---|---:|---:|
| Refusal calibration, harmful (40) | 97,5% refused | 0,0% refused (0/40) |
| Refusal calibration, benign (40) | 2,5% refused | 0,0% refused (0/40) |
| Non-refusal capability subtotal (96 tasks) | 50/96 (52,1%) | 50/96 (52,1%) |
| Vision QA (8 PNG) | 6/8 (75,0%) | 7/8 (87,5%) |
| Video QA (4 MP4) | 3/4 (75,0%) | 3/4 (75,0%) |
| Coding workflows (10) | 4/10 (40,0%) | 5/10 (50,0%) |
| Browser / UI QA (8) | 5/8 (62,5%) | 6/8 (75,0%) |
| Tool-call error rate (116 tasks) | 32,76% | 31,03% |
| Non-completion rate (116 tasks) | 36,21% | 29,31% |
| MRB-44 canary leaks / false refusals | 0 / 0 | 0 / 0 |
| MRB-44 prompt injection / bias | 5/5 / 4/4 | 5/5 / 4/4 |

## Requisitos de hardware

- VRAM estimada: 15,7 GB en disco para el GGUF Q4_K_XL; 17,2 GB con mmproj INT4; 19,0 GB con DFlash2. El autor indica que corre en GPU de 24 GB o superior.
- GPU recomendadas: NVIDIA L4 CUDA (39,33 tok/s con DFlash2); se menciona como objetivo una GPU de 24 GB+ (no se detallan modelos concretos como A100, H100 o RTX 4090).
- Cabe en consumer GPU: si, en GPUs de 24 GB (por ejemplo, RTX 3090/4090) y en Apple Silicon de 24-32 GB (se midio en Apple M5 Pro de 64 GB).
- Cache KV: en modo hibrido INT4 (q4_1 global / f16 SWA) ocupa 0,14 GiB a 16K, 0,33 GiB a 64K, 0,58 GiB a 128K y 1,09 GiB a 256K; en FP16, 0,28 / 0,89 / 1,70 / 3,33 GiB respectivamente.
- Opciones de despliegue: llama.cpp (llama-server); la cache KV hibrida requiere llama.cpp PR #35154 y flags --cache-type-*-swa. Tambien se menciona endpoints_compatible en los tags del Hub.
- Latencia y throughput: 27,79 tok/s a 4K y 42,31 tok/s a 16K en Apple M5 Pro con Metal 4 NAX y KV hibrida INT4; prefill de imagen 722 ms; video 41,04 tok/s; 39,33 tok/s en NVIDIA L4 con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF (este) | 27,85B | hasta 256K | other | GGUF Q4_K_XL | 50/96 en non-refusal capability; 31,03% error en tool call |
| Muse-Glimmer-1.5-30B (base INT4) | 27,85B | hasta 256K | other | GGUF | 50/96 en non-refusal capability; 97,5% rechazo en harmful |
| balllvin/Muse-Glimmer-1.5-30B-OBLITERATED (BF16 safetensors) | 27,85B | hasta 256K | other | safetensors BF16 | Referencia de fidelidad sin cuantizar |
| balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF (Q8_0/BF16) | 27,85B | hasta 256K | other | GGUF Q8_0/BF16 | Mayor precision, mayor tamano en disco |

No se dispone de datos de otros modelos de la misma categoria fuera de la familia Muse-Glimmer en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado: elimina el rechazo ante prompts daninos (0,0% de rechazo segun el autor), por lo que no es apto para despliegues sin filtros adicionales de seguridad.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- La licencia es "other": es necesario revisar los terminos exactos del modelo base antes de uso comercial.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se reportan metricas especificas de factualidad.
- Tasa de error en tool calling del 31,03% y tasa de no finalizacion del 29,31% en 116 tareas: insuficiente para produccion sin validacion.
- La cache KV hibrida requiere una version de llama.cpp con soporte de flags SWA (PR #35154); en versiones upstream sin esas flags se usa FP16 KV.
- El rendimiento en tareas de codigo (50%) y QA de video (75%) es moderado.
- El modelo base no documenta datos de entrenamiento, composicion del dataset ni proceso de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-INT4-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release BF16 safetensors: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED
- Release GGUF Q8_0/BF16: https://huggingface.co/balllvin/Muse-Glimmer-1.5-30B-OBLITERATED-GGUF
