# ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE

## Resumen

Qwen4-35B-A3B-AWQ-W4A16-FP8PLE es una cuantizacion comunitaria, no oficial, del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario ldd19 en Hugging Face el 19 de diciembre de 2026. Se trata de una arquitectura MoE (mixture of experts) multimodal de tipo image-text-to-text, con 35.000 millones de parametros totales y 3.000 millones activos por token segun la nomenclatura del modelo base. El checkpoint reduce el peso en disco de 113,7 GB en BF16 a 45,4 GB combinando cuantizacion int4 AWQ en los expertos MoE enrutados y una tabla PLE (per-layer embedding) en FP8 e4m3.

El problema que resuelve es el despliegue de un modelo MoE multimodal de gran tamano en hardware de consumo: con dos GPU de 20 GB (por ejemplo, RTX 3080 de 20 GB) y tensor parallelism 2 es posible servir el modelo con hasta 163.840 tokens de contexto en SGLang. El checkpoint mantiene en BF16 la atencion, la torre de vision y la capa MTP, por lo que conserva las capacidades multimodales y de razonamiento del original.

Su relevancia actual radica en que demuestra que la cuantizacion agresiva de expertos MoE combinada con FP8 en la tabla PLE apenas degrada el rendimiento frente al BF16 en benchmarks de razonamiento cientifico, vision y contexto largo, y en algunos casos lo mejora ligeramente (SciCode-Verified v2.4, IFBench). El repositorio acumula 80 descargas y no tiene likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con torre de vision, capa MTP y tabla PLE; segun model card del autor, atencion, vision tower y MTP en BF16 |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base; recuento sin verificar) |
| Longitud de contexto | Hasta 163.840 tokens en la configuracion de SGLang documentada; 32.768 en el ejemplo de vLLM |
| Tipos de cuantizacion | AWQ W4A16 (int4 simetrico, group size 128) en expertos MoE enrutados; FP8 e4m3 en la tabla PLE; BF16 en el resto; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors, libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 35B parametros totales y 3B activos, e incluye una torre de vision y una capa MTP (multi-token prediction). Esta version cuantizada de ldd19 aplica AWQ-style activation-aware calibration con int4 simetrico y group size 128 a los expertos MoE enrutados, y comprime la tabla PLE (per-layer embedding) a FP8 e4m3, pasando de 41 GB a 20,5 GB. Atencion, torre de vision y capa MTP se mantienen en BF16 identicas al modelo base. La tabla PLE se mantiene en memoria del host, no en la GPU, durante la inferencia.

La calibracion se realizo con 512 secuencias de 2.048 tokens: un 40 % documentos de UltraChat y un 60 % trazas de razonamiento generadas por una version int4 de este mismo modelo sobre prompts de GSM8K (split de entrenamiento), MBPP y UltraChat. El autor no detalla el numero total de tokens de entrenamiento del modelo base original, datos de RLHF/DPO ni innovaciones adicionales mas alla de las mencionadas.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (reasoning effort `xhigh`, parser `qwen4`).
- Razonamiento cientifico y de matematicas (platforma SciCode-Verified, GPQA Diamond).
- Razonamiento sobre documentos largos y tareas multi-needle (LongBench v2, MRCR 8 needles).
- Capacidades multimodales image-text-to-text: MMMU-Pro standard y vision.
- Seguimiento de instrucciones con IFBench.
- Generacion de codigo y trazas de razonamiento sobre prompts de MBPP en la calibracion; consumo de prompts en contextos de hasta 131.072 tokens nuevos por generacion segun la evaluacion.
- Soporte de razonamiento multi-paso; no se documenta tool calling ni function calling de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- **Servicio de razonamiento en dos GPU de 20 GB**: desplegar el modelo con SGLang en dos RTX 3080 20 GB con `--tp-size 2` y contexto de hasta 163.840 tokens, obteniendo aproximadamente 122 tokens de salida por segundo con un usuario y 1.733 con 64 usuarios en el benchmark del autor. Apropiado porque el checkpoint cabe en el presupuesto de VRAM y mantiene calidad cercana al BF16.
- **Analisis de imagenes y documentos**: pipeline image-text-to-text para MMMU-Pro (standard y vision), donde el checkpoint obtiene 76,1 y 74,3 puntos respectivamente, estadisticamente equivalentes al BF16 (76,6 y 74,9). Adecuado para tareas de vision y razonamiento documental en produccion con hardware modesto.
- **Razonamiento sobre contexto largo**: analisis de codigo, contratos o informes de hasta 131.072 tokens generados, con LongBench v2 de 66,0 y MRCR 8 needles de 97,7. Idoneo porque la ventana de contexto configurada en SGLang alcanza 163.840 tokens y la caida en benchmarks de contexto largo es marginal.
- **Asistentes de investigacion cientifica**: evaluaciones SciCode-Verified v2.4 con 75,4 pasos correctos y 55,5 problemas completos, superiores al BF16 (71,3 y 51,6). Util para validacion de codigo cientifico y derivacion de soluciones paso a paso en entornos de laboratorio.
- **Razonamiento matemático y de preguntas abiertas**: GPQA Diamond 87,5 frente a 87,8 del BF16, con razonamiento xhigh y hasta 131.072 tokens nuevos. Apto para sistemas de respuesta técnica con presupuesto de latencia limitado a dos GPU de 20 GB.
- **Generacion de codigo asistida**: prompts tipo MBPP y necesidad de trazas de razonamiento; el modelo está calibrado con trazas de MBPP y trata prompts de codigo con el parser de razonamiento `qwen4`. No hay datos especificos de HumanEval en la informacion disponible.
- **Evaluacion de modelos cuantizados**: este checkpoint sirve como referencia de cuantizacion comunitaria frente a NVFP4 de NVIDIA (46,9 GB) para equipos que necesiten desplegar Qwen4-35B-A3B en clusters de GPU consumer o A100 sin acceso a formats NVFP4.

## Benchmarks y rendimiento

Scores en %, mayor es mejor. Muestreo: temperature 1.0, top_p 0.95, top_k 20, reasoning effort xhigh, hasta 131.072 tokens nuevos.

| Benchmark | Runs | BF16 | Este modelo | NVFP4 (NVIDIA) |
|---|---|---|---|---|
| Tamano de los pesos | | 113,7 GB | 45,4 GB | 46,9 GB |
| GPQA Diamond | 8 | 87,8 | 87,5 | 86,7 |
| IFBench (prompt, loose) | 2 | 51,9 | 57,7 | 52,6 |
| SciCode-Verified v2.4, steps | 2 | 71,3 | 75,4 | 75,8 |
| SciCode-Verified v2.4, whole problems | 2 | 51,6 | 55,5 | 64,8 |
| MMMU-Pro, standard (10 options) | 1 | 76,6 | 76,1 | 76,6 |
| MMMU-Pro, vision | 1 | 74,9 | 74,3 | 74,2 |
| LongBench v2 | 1 | 65,8 | 66,0 | 67,6 |
| MRCR, 8 needles | 1 | 97,6 | 97,7 | 98,0 |

Rendimiento en dos RTX 3080 20 GB, tensor parallel 2, SGLang con parches no integrados, contexto 32K, aproximadamente 1K tokens in y 1K tokens out:

| Metrica | Este modelo | NVFP4 |
|---|---|---|
| Output tok/s, 1 usuario | 122 | 119 |
| Output tok/s, 64 usuarios | 1.733 | 1.685 |
| KV cache, tokens | 395.200 | 347.392 |

## Requisitos de hardware

- **Peso en disco**: 45,4 GB en safetensors (frente a 113,7 GB del BF16).
- **VRAM estimada**: el autor indica que funciona en dos GPU de 20 GB (40 GB totales) con tensor parallelism 2; el peso de 45,4 GB excede 40 GB, por lo que el checkpoint depende de offload de la tabla PLE a memoria del host y de la configuracion exacta de SGLang/vLLM documentada.
- **GPU recomendadas**: RTX 3080 20 GB en TP=2 (hardware de referencia del autor); A100 y GPUs posteriores a RTX 40 necesitan el PR de SGLang para leer la tabla FP8; no se documenta soporte en single-GPU.
- **Cabe en GPU consumer**: si, en configuracion TP=2 con dos RTX 3080 20 GB; en una sola GPU de 24 GB probablemente no, pues el checkpoin pesa 45,4 GB.
- **Opciones de despliegue**: vLLM (main 2026-12-04 con commit 98c7ff9739, soporte Qwen4 en vLLM 0.36.0) y SGLang (main con PR #48759 para GPUs anteriores a RTX 40 y PR #54686 ya integrado). No se documenta llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: 122 tok/s con 1 usuario y 1.733 tok/s con 64 usuarios en SGLang, TP=2, contexto 32K, entrada y salida de 1K tokens.
- **Variables de entorno relevantes**: `NCCL_P2P_DISABLE=1`, `--disable-custom-all-reduce`, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para evitar OOM con imagenes grandes en tarjetas de 20 GB.

## Comparativa con modelos similares

| Modelo | Peso | Cuantizacion | Contexto | Licencia | Nota |
|---|---|---|---|---|---|
| ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE | 45,4 GB | AWQ int4 + FP8 PLE | hasta 163.840 (SGLang) | Apache-2.0 | Cuantizacion comunitaria; mejor IFBench y KV cache que NVFP4 |
| nvidia/Qwen4-35B-A3B-NVFP4 | 46,9 GB | NVFP4 | no disponible en la fuente | no disponible en la fuente | Mejor SciCode whole problems (64,8 vs 55,5) y LongBench v2 |
| Qwen/Qwen4-35B-A3B (BF16) | 113,7 GB | BF16 | no disponible en la fuente | Apache-2.0 | Referencia de calidad; mayor huella y menor IFBench (51,9 vs 57,7) |

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen; es una cuantizacion comunitaria con 80 descargas y 0 likes en el momento de la consulta, sin auditoria externa mas alla de los benchmarks del autor.
- Los benchmarks se han ejecutado con implementaciones de SGLang y vLLM con parches no integrados en main (PR #48759) y sobre versiones concretas (vLLM main 2026-12-04, SGLang main 8e9a3b5a0b); la reproducibilidad en versiones estables puede verse afectada.
- SciCode-Verified en problemas completos es peor que NVFP4 (55,5 frente a 64,8); en IFBench el modelo supera al BF16, pero el conjunto de datos de calibracion puede introducir sesgos hacia trazas de razonamiento sobre GSM8K y MBPP.
- El checkpoint usa offload de la tabla PLE a memoria del host, lo que anade dependencia de memoria de CPU y puede afectar latencia real frente a benchmarks sinteticos.
- La longitud de contexto practica depende de la configuracion del servidor (32.768 en vLLM, 163.840 en SGLang) y del tamaño del KV cache (395.200 tokens en TP=2 con 40 GB de VRAM).
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no documentados en la model card; no asumir multilingue sin validacion.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar la del base para condiciones de uso comercial en contexto regulatorio.

## Enlaces

- Hugging Face: https://huggingface.co/ldd19/Qwen4-35B-A3B-AWQ-W4A16-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- PR de SGLang para lectura de la tabla FP8 en GPUs anteriores a RTX 40: https://github.com/sgl-project/sglang/pull/48759
