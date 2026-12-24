# ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF

## Resumen
GLM-5.3-Flash-DFly2-B6-GGUF es un repositorio de pesos GGUF preconvertidos y cuantizados del modelo borrador (drafter) especulativo DFly2-B6 de AngelSpec (Tencent), diseñado para acelerar la decodificación especulativa del modelo objetivo GLM-5.3-Flash, un MoE de 460.000 millones de parámetros. Lo publica ArifiLabs y se apoya en su fork de llama.cpp con soporte nativo `ggml-vulkan` y un pool MoE automático en NVMe.

El drafter tiene 10.339.281.506 parámetros en los metadatos del Hub y se distribuye en dos cuantizaciones GGUF (IQ3_S y Q4_K_M) pensadas para mini-PC y portátiles con iGPU integrada (Radeon 890M, por ejemplo) orientados a inferencia portátil sobre Vulkan. Su innovación técnica clave es que reutiliza la caché KV existente del modelo objetivo en las capas [35, 39, 43], lo que supone 0 bytes de caché KV extra para el borrador y reduce la memoria KV total un 43 % a 64K de contexto frente a DFlash2 estándar.

Es relevante ahora porque permite ejecutar modelos MoE de gran escala con decodificación especulativa en hardware de consumo con memoria unificada, con tasas de aceptación verificadas de hasta 90,6 % a 32K y 80,4 % a 64K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador especulativo DFly2 (AngelSpec) compatible con LLM objetivo GLM-5.3-Flash (MoE 460B); decodificación especulativa con reutilización de KV del objetivo |
| Parametros totales | 10.339.281.506 |
| Parametros activos | no disponible |
| Longitud de contexto | No propia: hereda la del objetivo (verificado hasta 64K en los benchmarks; el motor reporta hasta ~1M) |
| Tipos de cuantizacion | IQ3_S (4,37 GiB) y Q4_K_M (5,88 GiB); conversión intermedia F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml-vulkan); origen en safetensors |

## Arquitectura y entrenamiento
DFly2 es un modelo borrador de decodificación especulativa del framework AngelSpec de Tencent. El bloque DFly2-B6 propone hasta 5 tokens drafteados por paso (tamaño de bloque 6) y se apoya en la caché KV del modelo objetivo en las capas 35, 39 y 43, lo que elimina la necesidad de una caché KV propia para el borrador. Según el autor, esto reduce la memoria KV total un 43 % a 64K de contexto respecto a DFlash2 estándar. El motor ArifiLabs llama.cpp implementa un modelo `DFlyGlm53DraftModel` en C++/`ggml-vulkan` que detecta DFly2 automáticamente a partir del flag `-md`.

No se dispone de información sobre el dataset de entrenamiento del borrador, el número de tokens, la composición de datos ni si se empleó RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa más allá de la reutilización de KV y el tamaño de bloque. Los pesos se convirtieron desde `AngelSlim/GLM-5.3-Flash-DFly2-B6` con un script Python/NumPy sin dependencia de PyTorch y se cuantizaron con `llama-quantize` de ArifiLabs con guardas de precisión para MLA, mHC y correction-gate.

## Capacidades
- No es un modelo de propósito general: su única función es draftear tokens para acelerar la decodificación especulativa del objetivo GLM-5.3-Flash.
- Genera hasta 5 tokens candidatos por paso (bloque 6) con reutilización de KV del objetivo.
- Compatible con cuantizaciones del objetivo que no tienen capa MTP incorporada (por ejemplo, `GLM-5.3-Flash-GSQ-RCO-3.0bit.gguf`).
- Funciona sobre `llama-server` con Vulkan, tanto en iGPUs integradas como en GPUs discretas.
- Soporta contextos largos verificados de 2K a 64K con reutilización exacta de recall (5/5 + 7747) a 32K y 64K.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias.

## Casos de uso
- Inferencia local en mini-PC con iGPU: desplegar GLM-5.3-Flash (460B MoE) cuantizado en IQ2_XXS con el drafter IQ3_S sobre Vulkan, obteniendo 8,01 tok/s en decodificación de código a 2K y 6,57 tok/s a 64K en un Ryzen AI 9 HX 370 con 96 GB unificados.
- Aceleración de código en portátiles: usar Q4_K_M cuando hay margen de VRAM para obtener +2,3 % de aceptación en código y texto estructurado frente a IQ3_S.
- Servidores de chat con contexto largo: mantener la caché KV en 811,5 MiB a 64K (-43 % frente a DFlash2) para atender conversaciones multi-turno prolongadas en memoria unificada.
- Integración en pipelines de generación asistida: emplear speculative decoding en `llama-server` para reducir la latencia de decodificación en tareas de autocompletado o generación de código sin reentrenar.
- Pruebas de modelos objetivo "recortados": usar el drafter con cuantizaciones del objetivo sin capa MTP integrada, como `GLM-5.3-Flash-GSQ-RCO-3.0bit.gguf`.
- Reproducción de investigación: reconstruir los GGUF desde safetensors con el script público y las guardas de precisión para validar resultados de forma reproducible.
- Despliegue en GPUs discretas Vulkan: el mismo binario y los mismos pesos sirven en GPUs dedicadas con soporte Vulkan, sin cambios de configuración más allá de `-dev`.

## Benchmarks y rendimiento
Medidos en `llama-server` HTTP API (temperature=0, seed=42, sin variables de entorno manuales) en Minisforum AI X1 Pro (Ryzen AI 9 HX 370, Radeon 890M, 96 GB DDR5-5600 unificados, Vulkan) con `GLM-5.3-Flash-Maya-S-v2-IQ2_XXS` + `GLM-5.3-Flash-DFly2-B6-IQ3_S.gguf`:

| Contexto | Decode (tok/s) | 2K pico / largo (tok/s) | Prefill (tok/s) | Aceptación draft | Caché KV | Calidad / recall |
|---|---|---|---|---|---|---|
| 2K | 8,01 código / 6,67 chat | 12,92 pico / 9,54 largo | 94,46 | 60,5 % | 263,7 MiB | Bit-exact SHA (342d64126215702b) |
| 32K | 8,38 | 8,38 | 53,39 | 90,6 % | 519,4 MiB | 5/5 + 7747 recall exacto |
| 64K | 6,57 | 6,57 | 46,63 | 80,4 % | 811,5 MiB (-43 % vs DFlash2) | 5/5 + 7747 recall exacto |

El autor reporta además 9,56 tok/s a contexto ~1M con la versión `v1.3.0-b13203` del engine. No se publican benchmarks de modelos borradores comparables (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware
- VRAM del drafter: 4,37 GiB para IQ3_S y 5,88 GiB para Q4_K_M; la caché KV del objetivo se comparte y asciende a 263,7 MiB (2K), 519,4 MiB (32K) y 811,5 MiB (64K).
- Configuración de referencia verificada: mini-PC con iGPU Radeon 890M y 96 GB de memoria unificada (Ryzen AI 9 HX 370), con pool MoE automático en NVMe.
- Cableado de CPU/GPU: funciona en GPUs integradas (iGPU) y discretas con soporte Vulkan; el autor indica que el IQ3_S es el valor por defecto recomendado para mini-PC de 64 GB unificados por dejar +1,51 GiB de VRAM libre para el pool MoE del objetivo.
- Opciones de despliegue: ArifiLabs llama.cpp `v1.2.7-b13157` o superior (verificado `v1.3.0-b13203`), con `llama-server -md` para detección automática de DFly2; el autor no documenta vLLM, Ollama ni TGI para este formato.
- Latencia y throughput: 8,01 tok/s de decode a 2K (código), 8,38 tok/s a 32K y 6,57 tok/s a 64K en el hardware de referencia.
- No cabe en GPUs de consumo con 8-12 GB para el modelo objetivo completo; el drafter sí cabe, pero requiere el objetivo GLM-5.3-Flash (460B MoE) cargado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DFly2-B6 (este, GGUF) | 10,34B | hereda del objetivo (hasta ~1M) | Drafter especulativo DFly2 | Apache-2.0 | GGUF en Hugging Face |
| AngelSlim/GLM-5.3-Flash-DFly2-B6 | no disponible | no disponible | Drafter upstream en safetensors | Apache-2.0 | Hugging Face |
| DFlash2 estándar (referencia del autor) | no disponible | no disponible | Drafter previo; +43 % KV a 64K | no disponible | no disponible |
| GLM-5.3-Flash (objetivo) | 460B (MoE) | hasta ~1M | Modelo objetivo | no disponible | GGUF cuantizado en Hugging Face |

No hay datos de rendimiento de borradores alternativos (EAGLE, Medusa) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no se documentan; al no ser un modelo de generación autónoma, los sesgos dependen del objetivo.
- Alucinación: el drafter propone tokens que el objetivo verifica; la calidad final la determina GLM-5.3-Flash, no el borrador.
- Dependencia estricta del objetivo: requiere GLM-5.3-Flash cargado y el motor ArifiLabs llama.cpp; no funciona con llama.cpp estándar ni con otros servidores.
- Restricción de licencia: Apache-2.0, con atribución a AngelSlim (Tencent) y a zai-org; no especifica restricciones comerciales adicionales.
- Idiomas: no disponibles; cualquier limitación lingüística proviene del objetivo.
- Rendimiento dependiente del hardware: los tok/s reportados (6,57-8,38) corresponden a una iGPU con memoria unificada; en GPUs discretas no se han publicado mediciones.
- Contexto: aunque el motor reporta hasta ~1M, las mediciones verificadas del repositorio solo cubren 2K, 32K y 64K.
- El repo ocupa 11,0 GB; hay que verificar la integridad con `SHA256SUMS.txt`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ArifiLabs/GLM-5.3-Flash-DFly2-B6-GGUF
- Modelo upstream: https://huggingface.co/AngelSlim/GLM-5.3-Flash-DFly2-B6
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3-Flash
- Framework AngelSpec: https://github.com/Tencent/AngelSpec
- Motor llama.cpp de ArifiLabs (releases): https://github.com/ArifiLabs/llama.cpp/releases
- Release verificado: https://github.com/ArifiLabs/llama.cpp/releases/tag/v1.3.0-b13203
- Script de conversión: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dfly2_glm53_to_gguf.py
- Guía DFly2: https://github.com/ArifiLabs/llama.cpp/blob/main/docs/arifi/DFLY2-GUIDE.md
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Paper DFly2: https://arxiv.org/abs/2611.34776
- Technical Report AngelSpec: https://arxiv.org/abs/2607.25852
