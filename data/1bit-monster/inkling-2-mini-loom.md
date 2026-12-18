# 1bit-MONSTER/Inkling-2-Mini-loom

## Resumen

Inkling-2-Mini-loom es una tarjeta de formato Loom publicada por 1bit-MONSTER para ejecutar el modelo Inkling-2-Mini de Thinking Machines en GPU AMD mediante el motor hrx-loom. No es un modelo nuevo: es una reempaquetado de una cuantización GGUF UD-Q4_K_XL de unsloth, reorganizada para el layout mainline (`inkling2_loop`) del motor y acompañada de un drafter DSpark para decodificación especulativa. El modelo base tiene 26.000 millones de parámetros con arquitectura MoE con bucles (looped MoE) y licencia Apache-2.0.

La relevancia de esta ficha reside en que documenta una ruta de despliegue concreta para hardware AMD (Strix Halo, Radeon 8060S, gfx1151) con métricas medidas: 52-60 tok/s de decodificación con drafter, 2.085-2.094 tok/s de prefill a 16k tokens y un KLD medio de 0,004571 frente a una referencia bf16 de Hugging Face. La tarjeta es solo texto y está limitada al contexto que fija su preset, aunque el modelo base declara soporte de hasta 1M de tokens e entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), layout `inkling2_loop` |
| Parametros totales | 26 B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la tarjeta (el modelo base declara hasta 1M; la tarjeta está limitada al contexto del preset) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, 17.629.760.736 B); Q8_0 en capas 20-23; variantes Q5_K, Q4_K_M y mixta en el repo de cuants |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeto a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (layout mainline `inkling2_loop`) y tarjeta Loom (`model.json`) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un MoE con bucles de 26.000 millones de parámetros. La tarjeta Loom lee el archivo `Inkling-2-Mini-UD-Q4_K_XL.gguf` de unsloth (revisión `8078d149`) con el drafter `dspark-Inkling-2-Mini-Q8_0_Old.gguf` para decodificación especulativa. Respecto a la release r8 de loom-fun, la tarjeta introduce solo cambios de enlace: renombra 48 tensores de control de bucle (`loop_{attn,k,v,mlp}_*` a `loop_{q,k,v,ffn}_ctrl_*`) con bytes idénticos, y divide dos tensores globales de loop-query en 12 tensores `loop_msg_query` por bloque. No se modifican kernels ni datos.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada. La cuantización UD-Q4_K_XL proviene de unsloth y la versión nativa de la familia usa NVFP4 para expertos y MXFP8 para las capas 20-23; esta tarjeta concreta lee esas capas 20-23 desde el GGUF en Q8_0.

## Capacidades

- Generación de texto en modo chat.
- Decodificación especulativa mediante el drafter DSpark, con ganancia de throughput en respuestas cortas y largas.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredados del modelo base.
- Capacidad multimodal del modelo base (imagen de 40-4096 px por lado), aunque esta tarjeta es solo texto.
- Contexto largo del modelo base (hasta 1M de tokens según su model card), limitado en esta tarjeta al contexto del preset.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: la tarjeta está diseñada para `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`, ofreciendo 52-60 tok/s de decodificación y 2.085-2.094 tok/s de prefill a 16k tokens en un Ryzen AI Max+ 395 con Radeon 8060S.
- Chat interactivo de baja latencia: el drafter DSpark eleva el throughput a unos 91 tok/s en respuestas cortas, adecuado para asistentes conversacionales con turnos breves.
- Procesamiento de documentos largos: el prefill de ~2.000 tok/s a 16k permite digerir prompts extensos en pocos segundos, útil para resumen y extracción sobre contratos o informes.
- Evaluación de cuantizaciones: el repo incluye KLD medido para cada nivel (Q8_0, Q5_K, Q4_K_M, mixta), lo que permite elegir el compromiso calidad/velocidad con datos objetivos antes de desplegar.
- Integración en pipelines de CI/CD de modelos: la instalación vía `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch` facilita pruebas reproducibles de calidad (KLD frente a referencia bf16) en cada actualización.
- Servidor de inferencia en producción sobre hardware AMD: `loom-serve` expone el modelo con un preset de contexto controlado, apto para despliegues con VRAM unificada en APUs Strix Halo.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion con drafter | 52-60 tok/s (mediana 53,5 en tres respuestas greedy de 256 tokens) | Ryzen AI Max+ 395, Radeon 8060S, gfx1151, hrx-loom 0.3.0 |
| Decodificacion en respuestas cortas | ~91 tok/s | mismo entorno, prompt de gate engine#3158 |
| Prefill a 16k tokens | 2.085-2.094 tok/s | mismo entorno |
| KLD medio vs referencia bf16 HF | 0,004571 | misma tarjeta, sin kernels nativos |
| KLD medio (variante NVFP4-MXFP8 nativa) | 0,004583 | comparativa de la familia |
| Same top-1 (variante NVFP4-attention) | 95,07 % (KLD 0,018259) frente a 97,99 % (KLD 0,004583) en precision por defecto | engine#3333 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF UD-Q4_K_XL ocupa 17,63 GB; se necesita memoria unificada o VRAM suficiente para el archivo más el drafter Q8_0 y el pool fijo del motor.
- GPU objetivo: AMD Radeon 8060S (gfx1151) en Ryzen AI Max+ 395, con memoria unificada; no se documentan otras GPU en la información disponible.
- Compatibilidad con GPU consumer: sí, en APUs Strix Halo con memoria unificada; no hay datos para GPU NVIDIA.
- Despliegue: hrx-loom 0.3.0 (`loom-fetch`, `loom-serve` con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`). Para llama.cpp existe el repo de cuants, aunque la colocación de esta arquitectura en HRX no está completa (engine#3491).
- Latencia y throughput: 52-60 tok/s de decodificación con drafter y 2.085-2.094 tok/s de prefill a 16k en el entorno medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-loom (esta tarjeta) | 26 B MoE | preset de la tarjeta (base hasta 1M) | Apache-2.0 | Solo texto, lectura Q4_K_XL con Q8_0 en capas 20-23, KLD 0,004571 |
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26 B MoE | preset de la tarjeta | Apache-2.0 | Variante por defecto del motor, kernels nativos NVFP4/MXFP8, KLD 0,004583, 52-60 tok/s |
| Inkling-2-Mini-GGUF-quants | 26 B MoE | no disponible | Apache-2.0 | GGUF planos Q8_0, Q5_K, Q4_K_M y mixto para uso tipo llama.cpp |
| Inkling-2-Mini (base) | 26 B MoE | hasta 1M tokens | Apache-2.0 | Modelo original de Thinking Machines, con soporte de imagen |

## Limitaciones y advertencias

- Esta tarjeta es solo texto; no expone la entrada de imagen del modelo base.
- El contexto está limitado al del preset, no al 1M de tokens que declara el modelo base.
- El uso está sujeto a la Model Acceptable Use Policy de Thinking Machines, además de la licencia Apache-2.0.
- La cuantización UD-Q4_K_XL introduce pérdida de calidad medible (KLD 0,004571 frente a bf16); la variante NVFP4-attention empeora a KLD 0,018259 y 95,07 % de same top-1.
- La colocación de esta arquitectura en llama.cpp/HRX no está completa (engine#3491), por lo que el uso fuera de Loom puede no funcionar.
- Sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante nativa: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Repo de cuants: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Release r8 de loom-fun: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Repo del motor: https://github.com/ROCm/hrx-system
- Issue de gate: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue de colocación: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue de variante attention: https://github.com/1bit-MONSTER/engine/issues/3333
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
