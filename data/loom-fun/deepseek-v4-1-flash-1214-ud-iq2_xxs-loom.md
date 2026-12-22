# loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) creado por el usuario loom-fun para ejecutar el checkpoint GGUF cuantizado `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (variante `UD-IQ2_XXS`, 6 shards) sobre hardware AMD, concretamente el Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151) con 192 GB de memoria unificada.

No se trata de un modelo nuevo ni de un fine-tune: los pesos son los del GGUF original sin modificar. El aporte del paquete es el runtime y los presets de inferencia optimizados para iGPU AMD (ROCm), con decodificacion especulativa acoplada Gumbel-Max mediante un drafter DSpark Q8_0, y soporte de contexto de 256K y 1M tokens.

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de gran tamano cuantizado a IQ2_XXS en una APU con memoria unificada de 192 GB usando el runtime `hrx-loom 0.3.0`, algo que no es posible con GPUs de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo base; el modelo usa capas MoE, inferido por los kernels de prefill MoE mencionados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (presets `igpu-dspark`, `igpu-dt140`, `igpu-gumbel-ar`); 1.048.576 tokens (preset `igpu-dt140-1m`) |
| Tipos de cuantizacion | UD-IQ2_XXS (backbone GGUF, 6 shards); drafter DSpark en Q8_0; kernels de prefill mencionados para IQ2_XXS, IQ2_XS, IQ1_S y Q2_K |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards `DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-00001-of-00006.gguf` a `00006`) + drafter `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf`; empaquetado en formato Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, RLHF/DPO ni innovaciones del modelo original. Lo unico deducible del texto es que el modelo emplea capas MoE (los kernels de prefill citados son "IQ2_XXS, IQ2_XS, IQ1_S, and Q2_K MoE WMMA kernels") y que soporta KV cache en FP4/FP8 en los presets AR.

El componente tecnico destacable de este paquete es el runtime de inferencia, no el modelo: decodificacion especulativa acoplada Gumbel-Max con un drafter DSpark Q8_0 (`draft_depth=5`), kernels WMMA para cuantizaciones de muy baja precision (IQ2_XXS, IQ2_XS, IQ1_S, Q2_K) en MoE, kernels de prefill denso Q8_0 y BF16, y verificacion multi-token en lote para denso y MoE. Los presets `igpu-dspark` y `igpu-gumbel-ar` estan emparejados como referencia de decodificacion especulativa frente a AR pura.

## Capacidades

- Generacion de texto autoregresiva (presets `igpu-dt140` y `igpu-dt140-1m`).
- Decodificacion especulativa acoplada Gumbel-Max con drafter DSpark Q8_0 (`igpu-dspark`, `draft_depth=5`).
- Contexto largo: 262.144 tokens en los presets estandar y 1.048.576 tokens en `igpu-dt140-1m`, con verificacion de recuperacion tipo needle a 999.989 tokens.
- KV cache en FP4/FP8 en los presets AR (`igpu-dt140`, `igpu-dt140-1m`).
- Capacidad multimodal de imagen: anunciada para una actualizacion posterior (preset `igpu-vision`), no disponible en esta release.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de contexto largo en APU AMD: ejecutar prompts de hasta 256K tokens (o 1M en `igpu-dt140-1m`) sobre un Ryzen AI Max+ 495 con 192 GB de memoria unificada, sin GPU dedicada. Es el escenario principal para el que se construyo el paquete.
- Analisis de documentos extensos: con 1.048.576 tokens de contexto nativo y verificacion de recuperacion a ~1M tokens, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada.
- Servidor de texto local con `loom-serve`: exponer un endpoint de generacion de texto en la propia maquina mediante `loom-serve --preset=igpu-dspark` o `igpu-dt140`, con `max_tokens` por defecto de 16.384.
- Evaluacion comparativa de decodificacion especulativa: los presets `igpu-dspark` (draft_depth=5) e `igpu-gumbel-ar` (draft_depth=0) estan emparejados para medir la ganancia de la decodificacion especulativa Gumbel-Max frente a AR pura sobre el mismo modelo y hardware.
- Experimentacion con cuantizaciones extremas: el paquete sirve para probar en produccion local un backbone en IQ2_XXS (2 bits por peso aproximadamente) con kernels WMMA especificos para MoE, midiendo el impacto en calidad y velocidad.
- Integracion en pipelines de investigacion sobre ROCm: al requerir `hrx-loom 0.3.0` de PyPI y usar `amdgpu://` como dispositivo, encaja en entornos de investigacion que ya trabajan con el stack ROCm en APUs gfx1151.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151), 192 GB de memoria unificada, `hrx-loom 0.3.0`, perfil de energia performance, `prefill_capacity=4096`, `rows=1`, C1, cold prefill (caches de prefijo y sesion desactivadas).

Decodificacion especulativa (`igpu-dspark`, `draft_depth=5`, `temperature=1.0`, `top_p=1.0`, 128 tokens de salida):

| Tokens de prompt | Preset | Prefill tok/s | Decode tok/s | Runs |
|---:|---|---:|---:|---:|
| 2.065 | `igpu-dspark` | 1147,1 (1144,6-1150,8) | 28,72 (28,69-32,40) | 3 |
| 8.206 | `igpu-dspark` | 1341,6 (1339,1-1344,0) | 30,24 (29,50-30,98) | 2 |
| 32.782 | `igpu-dspark` | 1448,2 | 31,76 | 1 |
| 65.550 | `igpu-dspark` | 1447,9 (1447,6-1448,3) | 31,56 (28,59-36,49) | 3 |
| 131.086 | `igpu-dspark` | 1405,1 | 29,48 | 1 |
| 255.014 | `igpu-dspark` | 1320,9 | 28,32 | 1 |

AR pura (`igpu-dt140` / `igpu-dt140-1m`, `draft_depth=0`): la model card incluye una tabla adicional, pero el contenido proporcionado esta truncado (solo se alcanza a ver la primera fila con 2.05x tokens de prompt), por lo que no se reproducen sus cifras. Se menciona que `igpu-dt140` se midio a 2.052 y 6.148 tokens y `igpu-dt140-1m` a 999.989 tokens (fila de recuperacion needle con 11 tokens de salida, sin cifra de decode).

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151) con 192 GB de memoria unificada. No hay soporte documentado para otras GPUs ni para CUDA.
- Memoria unificada libre necesaria antes del arranque (para preservar >= 8 GiB de headroom del sistema): >= 177 GiB para `igpu-dspark` (153,29 GiB de backbone residente + 7,43 GiB de drafter Q8_0 + KV/workspace de 256K; huella pico ~168,6 GiB) y >= 170 GiB para los presets AR (`igpu-dt140`, `igpu-dt140-1m`, `igpu-gumbel-ar`; huella pico ~160,4 GiB).
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el backbone residente ocupa 153,29 GiB.
- Despliegue: runtime `hrx-loom 0.3.0` desde PyPI (`pip install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch` y servicio con `loom-serve --device=amdgpu://... --preset=...`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: la primera peticion tras arrancar el servidor carga los pesos y compila los kernels, con ~75-80 s hasta el primer token. Las peticiones posteriores no se ven afectadas.
- Throughput medido (ver tabla de benchmarks): prefill entre ~1147 y ~1448 tok/s; decode entre ~28,3 y ~31,8 tok/s con `igpu-dspark` en prompts de 2K a 255K tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables (ni el modelo base DeepSeek-V4.1-Flash-1214 sin empaquetar, ni otras cuantizaciones del mismo checkpoint, ni alternativas de la misma categoria) con parametros, contexto, rendimiento o licencia que permitan una comparacion rigurosa. El unico punto de comparacion interno son los propios presets del paquete (`igpu-dspark` frente a `igpu-gumbel-ar` y `igpu-dt140`), ya recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- Dependencia de hardware muy especifica: solo esta documentado para AMD Ryzen AI Max+ 495 "Gorgon Halo" (gfx1151) con 192 GB de memoria unificada; no hay garantia de funcionamiento en otras APUs o GPUs AMD.
- Requisito de memoria extrema: >= 177 GiB libres para el preset por defecto; en la practica el sistema debe estar practicamente dedicado a la inferencia.
- Cuantizacion muy agresiva (UD-IQ2_XXS, ~2 bits por peso): cabe esperar degradacion de calidad frente al modelo en precision completa, aunque la model card no publica evaluaciones de calidad que la cuantifiquen.
- La model card no documenta sesgos, tasas de alucinacion, idiomas soportados ni comportamiento en contextos distintos del texto en ingles (idioma no disponible en los metadatos).
- Capacidad de vision anunciada pero no incluida en esta release (preset `igpu-vision` pendiente).
- El paquete es un empaquetado de terceros (loom-fun) de un GGUF de unsloth; la licencia MIT declarada aplica al paquete, pero no se detalla en la informacion disponible si existen restricciones adicionales heredadas del modelo base.
- Arranque lento en la primera peticion (~75-80 s) por carga de pesos y compilacion de kernels.
- La documentacion de rendimiento esta parcialmente truncada en la informacion proporcionada (tabla AR incompleta), lo que impide verificar las cifras de AR pura.

## Enlaces

- Hugging Face (paquete Loom): https://huggingface.co/loom-fun/DeepSeek-V4.1-Flash-1214-UD-IQ2_XXS-loom
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Documentacion de Loom: https://loom-fun.github.io/loom-dev/
- Repositorio loom-skills: https://github.com/loom-fun/loom-skills
- Runtime en PyPI: `pip install "hrx-loom[hf]==0.3.0"` (no se proporciona URL directa en la informacion disponible)
