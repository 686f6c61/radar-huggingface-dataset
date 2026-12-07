# ji-farthing/Qwen3.8-27B-NVFP4_KS-GGUF

## Resumen

`ji-farthing/Qwen3.8-27B-NVFP4_KS-GGUF` es un repositorio de cuantizaciones GGUF alojado en Hugging Face por el usuario ji-farthing. A pesar del nombre, la model card lo describe explicitamente como un **archivo de artefactos de prueba** para los pull requests de [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp), no como un modelo distribuible. El autor lo marca como "archived", no mantenido y no recomendado para uso.

El repositorio no contiene un unico modelo, sino un conjunto de ficheros GGUF derivados de varios modelos base distintos (Qwen3-8B, Qwen3-30B-A3B, LFM2.5-8B-A1B, Inkling-2-Mini y Qwen4-35B-A3B), cuantizados en FP8 (E4M3) y NVFP4 para validar el rendimiento de kernels concretos de ik_llama.cpp. Por tanto, no es un modelo entrenado ni afinado, sino un banco de pruebas de cuantizacion.

El dato de parametros totales reportado por el Hub (8.467.856.832) corresponde a uno de los checkpoints base (Qwen3-8B) y no representa el repositorio completo, cuyo tamano es de 496,5 GB. Para uso real, el autor redirige a repositorios de release separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de cuantizaciones de varios modelos base) |
| Parametros totales | 8.467.856.832 (reportado por el Hub; corresponde a un checkpoint base, no al conjunto) |
| Parametros activos | No disponible (algunos base son MoE, p. ej. Qwen3-30B-A3B, pero el repo no consolida el dato) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 E4M3 (KS y B128), NVFP4_KS, Q4_K_M, Q6_K, Q5_0, BF16, F16, F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes `F8_E4M3_KS`, `F8_E4M3_B128`, `NVFP4_KS`, `Q4_K_M`) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado, sino artefactos de cuantizacion generados a partir de checkpoints FP8 publicados por terceros. Los ficheros incluidos son:

- `fp8/nvidia-Qwen3-8B-FP8-KS.gguf` (base: nvidia/Qwen3-8B-FP8), tipo `F8_E4M3_KS`.
- `fp8/Qwen-Qwen3-8B-FP8-B128.gguf` (base: Qwen/Qwen3-8B-FP8), tipo `F8_E4M3_B128`.
- `fp8/RedHatAI-Qwen3-30B-A3B-FP8-dynamic-KS.gguf` (base: RedHatAI/Qwen3-30B-A3B-FP8-dynamic).
- `fp8/Qwen-Qwen3-30B-A3B-FP8-B128.gguf` (base: Qwen/Qwen3-30B-A3B-FP8).
- `fp8/liodon-ai-LFM2.5-8B-A1B-FP8-KS.gguf` (base: liodon-ai/LFM2.5-8B-A1B-FP8).
- `inkling2/Inkling-2-Mini-NVFP4-FP8B128.gguf` (base: thinkingmachines/Inkling-2-Mini en `ed40e7d`), con expertos NVFP4_KS en capas 0-19 y F8_E4M3_B128 en capas 20-23.
- `qwen4/Qwen4-35B-A3B-Q4_K_M-plain-mainline-quantize.gguf` (base: Qwen/Qwen4-35B-A3B en `c06f0c1`), Q4_K_M sin imatrix.

La innovacion tecnica que se valida es la implementacion de kernels de cuantizacion (KS = "K-quant small block" o variantes propias de ik_llama.cpp, B128 = bloques de 128, NVFP4 = FP4 con escala por bloque) y la comparacion entre modos de ejecucion `-ub 512` (MMQ) y `-ub 8` (MMVQ) documentada en el PR #3101. El fichero Qwen4-35B-A3B incluye 912 tensores con distribucion Q4_K (468), Q6_K (85), BF16 (22), Q5_0 (1), F16 (1) y F32 (335), e incorpora proyecciones de atencion lineal (SSM), tensores de hiper-conexion y proyecciones MTP (`nextn.*`).

## Capacidades

- No aplica como modelo unico: las capacidades dependen del checkpoint base de cada fichero (Qwen3-8B, Qwen3-30B-A3B, LFM2.5-8B-A1B, Inkling-2-Mini, Qwen4-35B-A3B).
- Los ficheros son cargables por builds especificos de ik_llama.cpp; el autor advierte que builds posteriores pueden no cargarlos.
- No se documentan capacidades de tool calling, agentes, vision ni audio en este repositorio.
- No se documentan capacidades multilingues especificas.
- No se documenta modo thinking ni etiquetas think para estos artefactos.

## Casos de uso

- Verificacion de resultados de PR: investigadores que quieran reproducir las mediciones de los PR #2918, #2919, #2967 y #3101 de ik_llama.cpp pueden descargar los ficheros exactos y comparar throughput y perplejidad con sus propios builds.
- Desarrollo de kernels de cuantizacion: sirve como banco de pruebas para validar implementaciones de FP8 E4M3 con escalas por bloque (KS) frente a B128 en GPUs con soporte FP8.
- Evaluacion de NVFP4 en modelos MoE: el fichero Inkling-2-Mini permite medir el impacto de cuantizar expertos a NVFP4 en capas iniciales manteniendo FP8 en las finales.
- Benchmarking de MMQ frente a MMVQ: el fichero Qwen4-35B-A3B Q4_K_M reproduce la diferencia entre `-ub 512` y `-ub 8` reportada en el PR #3101, util para ajustar parametros de ejecucion.
- Auditoria de recetas de cuantizacion: la model card documenta el comando exacto `llama-quantize ... Q4_K_M 20` y la version del conversor, lo que permite reproducir la receta paso a paso.
- Analisis de distribucion de tipos de tensor: los 912 tensores del Qwen4-35B-A3B con sus tipos (Q4_K, Q6_K, BF16, etc.) permiten estudiar que capas se mantienen en mayor precision y por que.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia los PR de ik_llama.cpp donde se midieron estos ficheros, sin incluir tablas de resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del fichero. Los ficheros FP8 de modelos de 8B rondarian los 8-9 GB; los de 30B-A3B MoE, en torno a 30 GB en FP8; el Qwen4-35B-A3B en Q4_K_M, aproximadamente 20-22 GB.
- GPU recomendadas: no especificadas en la model card. Por los tipos de cuantizacion (FP8, NVFP4), se requieren GPUs con soporte nativo de FP8/FP4 (familia Hopper o Blackwell) para aprovechar los kernels; en otras GPUs la decuantizacion puede degradar el rendimiento.
- Cabe en GPU consumer: los ficheros de 8B en FP8 si caben en GPUs de 12-16 GB; los de 30B-35B requieren 24 GB o mas y, en la practica, configuraciones multi-GPU o memoria unificada.
- Opciones de despliegue: exclusivamente ik_llama.cpp (builds concretos); no se garantiza compatibilidad con llama.cpp mainline, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo comparable con alternativas de la misma categoria, sino un archivo de artefactos de prueba. Para uso real, el autor remite a los repositorios de release:

| Repositorio de release | Modelo base |
|---|---|
| ji-farthing/Qwen3.8-27B-ik-llama-GGUF | Qwen3.8-27B |
| ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF | Qwen3.8-Flash-Next |
| ji-farthing/Inkling-2-Mini-ik-llama-GGUF | Inkling-2-Mini |
| ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF | Qwen4-35B-A3B |

## Limitaciones y advertencias

- Repositorio archivado: el autor indica explicitamente que no se mantiene y no se recomienda su uso.
- Compatibilidad fragil: builds posteriores de ik_llama.cpp pueden no cargar los ficheros.
- No es un modelo unico: mezcla checkpoints base distintos bajo un mismo repo, lo que complica su uso como sustituto directo.
- El dato de parametros del Hub (8,47B) no representa el conjunto del repositorio (496,5 GB) y puede inducir a error.
- Requiere builds especificos de ik_llama.cpp; no hay garantia de funcionamiento en otras herramientas.
- Riesgo de alucinacion y sesgos: no evaluables en este repositorio; dependen de cada modelo base.
- Licencia Apache 2.0 declarada, pero al tratarse de artefactos derivados conviene verificar la licencia de cada checkpoint base (Qwen, NVIDIA, Red Hat, Thinking Machines, liodon-ai) antes de uso comercial.
- No usar en produccion: el propio autor lo desaconseja.

## Enlaces

- Repositorio: https://huggingface.co/ji-farthing/Qwen3.8-27B-NVFP4_KS-GGUF
- Repositorio de release Qwen3.8-27B: https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF
- Repositorio de release Qwen3.8-Flash-Next: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- Repositorio de release Inkling-2-Mini: https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Repositorio de release Qwen4-35B-A3B: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2918: https://github.com/ikawrakow/ik_llama.cpp/pull/2918
- PR #2919: https://github.com/ikawrakow/ik_llama.cpp/pull/2919
- PR #2967: https://github.com/ikawrakow/ik_llama.cpp/pull/2967
- PR #3101: https://github.com/ikawrakow/ik_llama.cpp/pull/3101
- PR #3083: https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- Commit del conversor: https://github.com/joelfarthing/ik_llama.cpp/commit/3c7e4ae5f0b19f6d287ed608f3fbff6b444ceec4
- Commit de llama-quantize: https://github.com/ggml-org/llama.cpp/commit/72a780e6a
- Modelo base nvidia/Qwen3-8B-FP8: https://huggingface.co/nvidia/Qwen3-8B-FP8
- Modelo base Qwen/Qwen3-8B-FP8: https://huggingface.co/Qwen/Qwen3-8B-FP8
- Modelo base RedHatAI/Qwen3-30B-A3B-FP8-dynamic: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-FP8-dynamic
- Modelo base Qwen/Qwen3-30B-A3B-FP8: https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8
- Modelo base liodon-ai/LFM2.5-8B-A1B-FP8: https://huggingface.co/liodon-ai/LFM2.5-8B-A1B-FP8
- Modelo base thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
