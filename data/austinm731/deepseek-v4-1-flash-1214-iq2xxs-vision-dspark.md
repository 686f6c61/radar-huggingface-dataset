# AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark

## Resumen

DeepSeek-V4.1-Flash-1214 (IQ2_XXS + Vision BF16 + DSpark IQ4_NL) es una cuantizacion agresiva empaquetada en un unico contenedor `.rad` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario AustinM731. El objetivo es ejecutar un modelo MoE de gran escala con capacidad multimodal (image-text-to-text) en hardware AMD RDNA4/ROCm, algo que el checkpoint original en FP8 no permite por requisitos de VRAM.

La conversion aplica cuantizacion `IQ2_XXS` con pesos de imatrix a los expertos enrutados (40 capas x 384 expertos, ~130,5 GiB), mantiene la torre de vision en BF16/F32, y anade un drafter DSpark de bloques de 5 tokens (capas 40-42) en `IQ4_NL` para decodificacion especulativa, mas una tabla Engram en `IQ4_NL` (103 GiB) que se transmite desde NVMe. El contenedor ocupa 259,46 GiB (278.594.080.768 bytes) y requiere el motor radiance 2.10.1 o superior.

Es relevante porque demuestra que un modelo MoE de esta magnitud puede servir con latencias de decodificacion competitivas (108,6 tok/s combinados en single-stream en 4x Radeon AI PRO R9700) mediante cuantizacion extrema y decodificacion especulativa, aunque con requisitos de almacenamiento y configuracion muy especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, 40 capas x 384 expertos; capas 40-42 del drafter DSpark) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (la configuracion de referencia usa `max-model-len: 524288`) |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), IQ4_NL (drafter DSpark y tabla Engram), q6_K / q5_K (tronco de atencion, expertos compartidos, embeddings, LM head), BF16/F32 (torre de vision, routers, normas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor propietario `.rad` (motor radiance); no se distribuye en safetensors ni GGUF |
| Tamano del contenedor | 259,46 GiB (278.594.080.768 bytes) |
| SHA-256 | `26f141295a1a387bde1f340619dc26e6404c0cc6e61185e49bf347f25c065bcd` |
| Motor requerido | radiance >= 2.9.0 (recomendado `stilldeadcode/radiance:2.10.1+`) |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` (rev `1589ebaad349c28fa53ee02584ff0b48c1728522`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de DeepSeek con 40 capas y 384 expertos enrutados por capa, mas expertos compartidos. Sobre esa arquitectura, esta publicacion introduce dos componentes adicionales: un drafter DSpark de bloques de 5 tokens en las capas 40-42 (3 capas densas con 128 expertos enrutados en `IQ4_NL`) y una tabla Engram en las capas 1 y 14 (`per_layer_token_embd.weight`, 103 GiB en `IQ4_NL`, con `ngram-placement: disk` para transmision desde NVMe sin ocupar VRAM ni RAM).

La cuantizacion usa una matriz de calibracion imatrix de `Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF`, fusionada con `imatrix_merge.py` para 160 entradas `gate_up` en las capas 0-39. Los expertos enrutados se cuantizan de forma uniforme a `iq2_xxs` (mejorando las 54 reglas `iq1_s` de la receta `deepseek41-ud-iq1s.recipe`), mientras que el tronco de atencion mantiene `q6_K` en las capas 0-26 y `q5_K` en las 27-39. La torre de vision y el alineador 3x3 se conservan en BF16/F32, con `v.patch.weight` rellenado con ceros de `[1024, 588]` a `[1024, 592]`. Los routers, normas, indexadores y mHC se mantienen en BF16/F32, incluidos los 43 `glm_router.correction_vl` en f32 para el enrutado multimodal. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imagenes mediante torre de vision en BF16 con alineador 3x3.
- Decodificacion especulativa mediante drafter DSpark de bloques de 5 tokens (capas 40-42).
- Razonamiento multi-paso y tareas de codigo, matematicas, edicion de ficheros, JSON y resumen (categorias evaluadas en BetterBench).
- Capacidad de contexto largo: la configuracion de referencia usa `max-model-len: 524288` tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de gran escala en hardware AMD RDNA4: el contenedor `.rad` permite ejecutar el modelo en 4x Radeon AI PRO R9700 (128 GiB VRAM) con TP4 y `expert_tiered`, algo inviable con el checkpoint FP8 original.
- Generacion de codigo y edicion de ficheros en pipelines de desarrollo: la decodificacion especulativa DSpark eleva el rendimiento a 117,9 tok/s en `code` y 128,6 tok/s en `file_edit` en single-stream, adecuado para asistentes de programacion interactivos.
- Generacion estructurada de JSON: con 138,7 tok/s en la categoria `json` (la mejora mas alta, +93,4% frente a sin especulacion), es util para extraccion de datos y salidas estructuradas en produccion.
- Razonamiento matematico asistido: 112,5 tok/s en `math` con DSpark k=5, con TTFT p50 de 104 ms en single-stream, apto para tutoria o resolucion interactiva de problemas.
- Procesamiento de documentos largos con imagenes: la ventana de 524.288 tokens y la torre de vision permiten analizar informes extensos con figuras, aunque el prefill a 64K tarda ~20 s (2.348,2 tok/s) en la configuracion medida.
- Resumen de documentos extensos: 117,7 tok/s en `summarization` y prefill de 2.818,2 tok/s a 2K tokens, adecuado para resumenes de informes o actas.
- Evaluacion de agentes de edicion de codigo (SWE-bench Verified): la model card incluye una comprobacion de sanidad sobre un subconjunto de 50 tareas con el agente `pi`, aunque los resultados completos no estan disponibles en la informacion proporcionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye mediciones de rendimiento (throughput) con BetterBench 0.6.1 en 4x AMD Radeon AI PRO R9700 (TP4, `expert_tiered`, KV en fp8, `max-model-len: 524288`, `ngram-placement: disk`, `vision-tower-placement: ram`):

Single-stream (batch = 1), DSpark k=5 (radiance 2.10.1) frente a baseline sin especulacion (k=0, 2.9.0):

| Categoria | Sin especulacion (k=0) | DSpark k=5 | Mejora |
|---|---:|---:|---:|
| chat | 71,4 t/s | 88,9 t/s | +24,5% |
| code | 71,4 t/s | 117,9 t/s | +65,1% |
| file_edit | 71,7 t/s | 128,6 t/s | +79,4% |
| json | 71,7 t/s | 138,7 t/s | +93,4% |
| math | 71,7 t/s | 112,5 t/s | +56,9% |
| prose | 72,1 t/s | 75,3 t/s | +4,4% |
| reasoning | 72,2 t/s | 82,4 t/s | +14,1% |
| summarization | 71,5 t/s | 117,7 t/s | +64,6% |
| Combinado (ponderado) | 71,8 t/s | 108,6 t/s | +51,3% |

TTFT p50 single-stream: 104 ms (frente a 119 ms en 2.9.0). Update p99 combinado: 34,8 ms.

Barrido de concurrencia (48 peticiones por nivel):

| Nivel | Agregado k=0 | Agregado DSpark k=5 | Por peticion k=0 (med) | Por peticion DSpark k=5 (med) |
|---:|---:|---:|---:|---:|
| c1 | 69,6 t/s | 97,0 t/s | 71,4 t/s | 114,5 t/s |
| c2 | 110,5 t/s | 126,0 t/s | 56,7 t/s | 75,4 t/s |
| c4 | 159,9 t/s | 128,9 t/s | 41,9 t/s | 36,0 t/s |
| c8 | 155,8 t/s | 210,1 t/s | 40,8 t/s | 30,0 t/s |

Nota: el nivel c8 se midio con `max-num-seqs: 8` antes de detectar un bug de TP4 en radiance 2.10.1 por el que los pasos con `T` en `(32, max_num_seqs * (1 + max_spec)]` omiten el all-reduce del MoE; hasta que se corrija, se recomienda `max-num-seqs: 5` en TP4 con k=5.

Prefill (cache fria, radiance 2.10.1, k=5):

| Profundidad objetivo | Tokens de prompt (med) | PP mediana | TTFT p50 | Mejora vs 2.9.0 |
|---:|---:|---:|---:|---:|
| 2K | 1.538 | 2.818,2 t/s | 553,0 ms | +5,0% |
| 8K | 5.956 | 2.587,0 t/s | 2.312,1 ms | +7,0% |
| 16K | 11.809 | 2.472,1 t/s | 4.779,8 ms | +3,3% |
| 32K | 23.538 | 2.457,8 t/s | 9.591,0 ms | +6,0% |
| 64K | 47.080 | 2.348,2 t/s | 20.028,4 ms | +4,5% |

SWE-bench Verified: la model card menciona una comprobacion de sanidad sobre un subconjunto de 50 tareas con el agente `pi`, pero los resultados numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM: la configuracion de referencia usa 4x AMD Radeon AI PRO R9700 (128 GiB VRAM en total) con TP4 y `expert_tiered`. El contenedor ocupa 259,46 GiB en disco; los expertos enrutados (~130,5 GiB) se reparten entre GPUs y la tabla Engram (103 GiB) se transmite desde NVMe con 0 GiB de VRAM/RAM.
- RAM de host: 107 GiB en la configuracion medida, con `host-pool-mib: 61440`.
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, ROCm). No hay datos para NVIDIA ni para GPUs de consumo; no cabe en una GPU consumer por el tamano del contenedor.
- Almacenamiento: ~260 GiB para el contenedor `.rad`, mas espacio para la tabla Engram si no se transmite por disco.
- Opciones de despliegue: exclusivamente el motor radiance (`stilldeadcode/radiance:2.10.1+`, imagen Docker). No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: 108,6 tok/s combinados en single-stream (k=5) y TTFT p50 de 104 ms en 4x R9700; prefill de 2.818,2 t/s a 2K y 2.348,2 t/s a 64K.
- Plantilla de chat: se incluye `deepseek-v4.1-flash-1214.jinja` (compatible con minja) para radiance 2.9.0 o para montaje explicito con `override-chat-template`; radiance 2.10.0+ ya integra el soporte de Jinja `**kwargs` y `dict.update()`.

## Comparativa con modelos similares

No se dispone de datos de otros contenedores comparables en la informacion proporcionada. La comparativa mas directa es frente al checkpoint base y a la receta GGUF de referencia:

| Modelo | Formato | Tamano | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark | `.rad` | 259,46 GiB | IQ2_XXS + IQ4_NL + q6_K/q5_K + BF16 vision | MIT | radiance (ROCm/RDNA4) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | checkpoint original | no disponible | FP8 | no disponible | no disponible |
| Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF | GGUF | no disponible | imatrix GGUF (incluye `iq1_s`) | no disponible | llama.cpp y derivados |

## Limitaciones y advertencias

- Cuantizacion extrema: los expertos enrutados en `iq2_xxs` (~2 bits) implican perdida de calidad frente al modelo base; no se publican evaluaciones de calidad (perplejidad, benchmarks) para cuantificar la degradacion.
- Dependencia total del motor radiance y de hardware AMD RDNA4/ROCm; no es portable a vLLM, llama.cpp ni Ollama.
- Bug conocido de TP4 en radiance 2.10.1: los pasos con `T` en `(32, max_num_seqs * (1 + max_spec)]` omiten el all-reduce del MoE; hasta el arreglo, limitar `max-num-seqs: 5` con k=5 en TP4.
- Requiere ~260 GiB de disco y transmision de la tabla Engram desde NVMe (`ngram-placement: disk`), lo que introduce dependencia de la latencia del almacenamiento.
- La torre de vision se coloca en RAM (`vision-tower-placement: ram`), con el coste de memoria de host asociado (107 GiB en la configuracion medida).
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base.
- Licencia MIT declarada en el repositorio, pero la licencia del modelo base no se detalla en la informacion proporcionada; verificar antes de uso comercial.
- El rendimiento cae en concurrencia alta en la configuracion medida (c4: 128,9 t/s agregados frente a 159,9 t/s sin especulacion), por lo que DSpark no siempre mejora el throughput agregado.
- Publicacion de terceros (AustinM731) sobre el modelo de DeepSeek; no es una release oficial del desarrollador original.

## Enlaces

- Hugging Face: https://huggingface.co/AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Imagen Docker de radiance: `stilldeadcode/radiance:2.10.1+`
- Imatrix de calibracion: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- BetterBench: https://github.com/GGZ14/BetterBench
- Plantilla de chat incluida: `deepseek-v4.1-flash-1214.jinja` (en el repositorio del modelo)
