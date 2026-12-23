# jnjn/Qwen4-35B-NVFP4-Spark

## Resumen

Qwen4-35B-NVFP4-Spark es una derivacion del checkpoint `nvidia/Qwen4-35B-NVFP4` publicada por el usuario jnjn, orientada a servir el modelo Qwen4-35B-A3B (un MoE multimodal de Qwen con vision, video y razonamiento) de forma nativa en vLLM sobre NVIDIA DGX Spark (GB10, SM121a). No es un modelo nuevo: es una re-cuantizacion con una receta mixta NVFP4/MXFP8/BF16 identica a la del proyecto hermano `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4`, pensada para minimizar la huella de memoria unificada (UMA) del Spark y habilitar el contexto completo de 1M tokens.

El objetivo declarado es equilibrar capacidad logica y velocidad en un dispositivo de memoria compartida: decodificacion de un solo flujo de ~100 tok/s, soporte nativo de KV-cache en NVFP4, decodificacion especulativa DFlash2 y MTP, y un rendimiento medido de 85,86 % en GPQA Diamond con `frequency_penalty=0.01`. El repositorio ocupa 46,7 GB en safetensors y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque muestra una ruta practica para ejecutar un MoE de 35B con vision y contexto de 1M en hardware Blackwell de consumo/estacion de trabajo, con recetas de cuantizacion reproducibles y verificadas tensor a tensor frente al checkpoint original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE Qwen4 (`qwen4_moe`) con atencion QSA, capas GDN y torre de vision; incluye modulo MTP |
| Parametros totales | No disponible (el nombre indica 35B en el modelo base; el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre del base indica A3B, ~3B activos; no verificado) |
| Longitud de contexto | 1M tokens (objetivo declarado de la derivacion) |
| Tipos de cuantizacion | Mixta: NVFP4 W4A4 (expertos MoE enrutados), NVFP4 W4A16 (lm_head, GDN out_proj, MLP de vision), MXFP8 E4M3 grupo 32 (GDN in_proj_qkv/in_proj_z, QSA q/k/v/o + indexer, shared experts gate/up/down, atencion y merger de vision), FP8-E4M3 (tabla PLE/Engram), BF16 (embeddings, norms, conv1d, router, MTP no-experto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (413 entradas cuantizadas + 176 modulos ignorados en `config.json`, esquema modelopt MIXED_PRECISION) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de la familia Qwen4 (`qwen4_moe`) con 40 capas de expertos enrutados (40 x 256 expertos), capas GDN (atención lineal/gated delta) en 30 capas, atención QSA con indexer en 10 capas, torre de vision con merger y una tabla PLE/Engram de 128 shards. El checkpoint incluye un modulo MTP (multi-token prediction) para decodificacion especulativa y es compatible con un draft model DFlash2 externo.

Esta derivacion no entrena el modelo: re-cuantiza los pesos de `nvidia/Qwen4-35B-NVFP4` con la receta del proyecto SU v0.5. Los expertos enrutados y la tabla PLE/Engram se reutilizan literalmente del release de NVIDIA; el resto de modulos cuantizados se re-cuantizan con la receta SU y se verifican forma a forma (127.667 claves, 0 discrepancias). En v0.2 el modulo MTP se sustituye por el de SU v0.5, cuantizado a partir de los pesos BF16 oficiales de `Qwen/Qwen4-35B-A3B` (commit `e45bb95`), con un error absoluto medio de dequantizacion de ~0,0024 frente al BF16 oficial. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento (etiquetas think) segun los tags del modelo.
- Vision-lenguaje: pipeline `image-text-to-text`, con torre de vision cuantizada en MXFP8/NVFP4.
- Comprension de video (tag `video`).
- Tool calling / function calling (tag `tool-calling`).
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens.
- Decodificacion especulativa mediante MTP integrado y mediante draft model DFlash2 (`jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim`).
- KV-cache nativo en NVFP4 en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio local en DGX Spark: el modelo esta optimizado para vLLM nativo en GB10 con `--gpu-memory-utilization 0.35`, lo que permite ejecutar un MoE multimodal de 35B en memoria unificada compartida con el sistema operativo y otros procesos.
- Analisis de documentos largos: con 1M tokens de contexto se pueden procesar contratos, informes o bases de codigo completas en una sola pasada sin troceado ni recuperacion externa.
- Revision de codigo y generacion asistida: el soporte de tool calling y razonamiento multi-paso permite integrarlo en pipelines de CI/CD como revisor o generador de parches con acceso a herramientas.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones multi-turno donde el usuario adjunta capturas, facturas o fotos de producto.
- Analisis de video para vigilancia o catalogacion: el tag `video` y la torre de vision permiten describir, etiquetar o resumir clips en flujos automatizados.
- Agentes de investigacion con contexto largo: combinando tool calling y 1M de contexto puede mantener el estado de tareas largas con muchas llamadas a herramientas.
- Evaluacion cientifica y tecnica: el rendimiento medido en GPQA Diamond (85,86 %) lo hace adecuado para preguntas de nivel posgrado en ciencias, con `frequency_penalty=0.01` como ajuste recomendado.
- Despliegue con decodificacion especulativa: usando el draft model DFlash2 o el modulo MTP se reduce la latencia en generaciones largas, util en asistentes interactivos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 85,86 % | `frequency_penalty=0.01` (mejor brazo del barrido de penalizaciones) |
| GPQA Diamond | 85,35 % | `repetition_penalty=1.12` (segundo mejor de la familia rep) |
| GPQA Diamond | 82,6 % (media) | rondas previas con `repetition_penalty=1.1` |
| GPQA Diamond (base NVIDIA) | 82,32 % | `nvidia/Qwen4-35B-NVFP4` con `repetition_penalty=1.0` |
| Throughput de decodificacion | ~100 tok/s | un solo flujo, DGX Spark |
| Aceptacion MTP | 58,6 % acumulada (ventanas dominadas por generacion larga); 74,4 % (ventanas de salida corta); longitud media aceptada 2,1-2,6 de 3 | `method: mtp`, spec=2 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM/UMA estimada: no disponible de forma explicita; el repo pesa 46,7 GB en safetensors y la receta recomienda `--gpu-memory-utilization 0.35` en DGX Spark, lo que sugiere un presupuesto de memoria unificada de aproximadamente 45 GB para pesos, KV-cache y buffers.
- GPU objetivo: NVIDIA DGX Spark (GB10, SM121a, arquitectura Blackwell). Los formatos NVFP4 y MXFP8 requieren hardware Blackwell para ejecutarse de forma nativa.
- GPU consumer: no se indica compatibilidad con RTX 4090 u otras GPU consumer; NVFP4 no es nativo en Ada.
- Despliegue: vLLM nightly nativo con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.35` y `frequency_penalty=0.01`. Para DFlash2 se requiere el plugin `qwen4-dflash-plugin` del repositorio de GitHub del autor (`pip install -e plugin/`); en vLLM dev617+ hay que anadir `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`.
- Throughput: ~100 tok/s en decodificacion de un solo flujo en DGX Spark.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-NVFP4-Spark | 35B (nombre; no verificado) | 1M | GPQA Diamond 85,86 % | Apache 2.0 | Hugging Face, vLLM |
| nvidia/Qwen4-35B-NVFP4 | 35B (nombre; no verificado) | no disponible | GPQA Diamond 82,32 % | no disponible en la informacion | Hugging Face |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 (SU v0.5) | 35B (nombre; no verificado) | no disponible | MTP: 56-60 % aceptacion en generacion larga, ~86 % en salida corta | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (nombre; no verificado) | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es una re-cuantizacion de terceros, no un modelo oficial de NVIDIA ni de Qwen; la calidad depende de la receta de cuantizacion y de la verificacion del autor.
- La cuantizacion NVFP4/MXFP8 introduce ruido (error medio de dequantizacion ~0,0024 en el modulo MTP); puede degradar tareas sensibles a precision numerica.
- Requiere hardware Blackwell (SM121a); no es portable a GPU sin soporte nativo de FP4.
- El plugin DFlash2 es obligatorio para el modo especulativo con draft model; sin el, vLLM falla con "arch not found".
- Las versiones recientes de vLLM (dev617+) exigen `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` para el draft; sin ese flag el arranque falla.
- El ajuste de penalizacion afecta notablemente al rendimiento (82,6 % a 85,86 % en GPQA Diamond segun el parametro); hay que fijarlo explicitamente en produccion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos habituales de un modelo de lenguaje grande.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- El recuento de parametros no esta verificado; no deben inferirse tamanos de pesos o VRAM a partir del nombre.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `nvidia/Qwen4-35B-NVFP4` y de `Qwen/Qwen4-35B-A3B`.
- El modelo se actualizo por ultima vez el 2026-12-22; los benchmarks se midieron en v0.1 y el autor indica que se mantienen en v0.2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Proyecto hermano (SU v0.5): https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Draft model DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo oficial Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub con scripts y recetas: https://github.com/sunshinejnjn/qwen4-sm121a-native
