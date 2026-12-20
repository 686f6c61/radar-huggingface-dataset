# 1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF cuantizado en UD-Q4_K_XL de Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con vision y capacidad de decodificacion especulativa mediante un cabezal MTP (multi-token prediction). Lo publica el usuario 1bit-MONSTER como re-host del paquete original de AMD (loom-fun), re-apuntando el checkpoint al commit `252c8a4e` de unsloth, que incorpora un cabezal MTP reentrenado.

El modelo resuelve la ejecucion eficiente de un MoE de 35B parametros totales con aproximadamente 3B parametros activos sobre hardware AMD Ryzen AI Max+ 395 "Strix Halo" (GPU integrada con memoria unificada), empleando decodificacion especulativa y kernels optimizados para ROCm. Es relevante porque demuestra inferencia local de un modelo multimodal de gran tamano en un SoC de consumo, con throughput medido frente a llama.cpp en el mismo host.

La ficha se centra en los datos disponibles del paquete Loom y su model card; los detalles de entrenamiento y benchmarks del modelo base Qwen4-35B-A3B no estan incluidos en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con cabezal MTP para decodificacion especulativa; multimodal (image-text-to-text) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | 1 048 576 tokens (admitidos en la prueba de context admission: 1 048 487) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF, sharded en 2 ficheros) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 35B parametros totales con 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de ~3B pese a la capacidad total. Incluye un cabezal MTP (multi-token prediction) que actua como drafter para decodificacion especulativa: la revision fijada (`252c8a4e`, "Update MTP weights (1207)") reentrena este cabezal, elevando la tasa de aceptacion de tokens propuestos del 69 % al 78 % segun las mediciones del paquete. Tambien soporta entrada de imagen (pipeline image-text-to-text) y un modo de razonamiento opcional controlable via `enable_thinking`.

El paquete Loom no modifica los pesos: reutiliza byte a byte los programas, kernels y tokenizador de la tarjeta original de AMD, cambiando solo `model.json` (re-apuntado al checkpoint de unsloth), la documentacion y los numeros de re-gate. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (`enable_thinking` en el chat template).
- Procesamiento de imagen y texto (image-text-to-text, gate de vision superado).
- Decodificacion especulativa con cabezal MTP integrado (78 % de tokens propuestos aceptados).
- Contexto largo de hasta 1 048 576 tokens (admitidos 1 048 487 en la prueba).
- Servidor compatible con API OpenAI (`/v1/chat/completions`) via `loom-serve`.
- Multi-stream: 4 streams concurrentes con throughput agregado de 193,8 tok/s con drafting activado (medicion sobre checkpoint anterior).
- Soporte de agentes y tool calling: no confirmado explicitamente en la informacion disponible, aunque el gate incluye pruebas "agent" y "agent_think_off".

## Casos de uso

- Asistente local con vision en un PC Strix Halo: el paquete permite servir el modelo con `loom-serve` y atender peticiones de chat con imagenes mediante la API OpenAI-compatible, aprovechando la memoria unificada del SoC sin GPU dedicada.
- Procesamiento de documentos largos: con ~1M tokens de contexto admitidos y prefill de 2826-3147 tok/s en documentos de 1k-2k tokens, es adecuado para resumen y analisis de documentos extensos en local.
- Desarrollo de agentes con razonamiento controlable: el modo `enable_thinking` permite activar o desactivar la cadena de razonamiento por peticion, util para pipelines donde la latencia importa.
- Servicio multi-usuario en un solo host: con 4 streams concurrentes y ~194 tok/s agregados (drafting activo), puede atender un pequeno equipo de desarrollo con peticiones simultaneas.
- Evaluacion de decodificacion especulativa: el paquete incluye gates de consistencia frente a llama.cpp (6/24 coincidencia exacta en greedy, mediana de 40 tokens coincidentes), sirviendo como banco de pruebas para tecnicas de drafting.
- Despliegue en entornos ROCm/AMD: para equipos que requieren inferencia local sin dependencias CUDA, el stack Loom ofrece kernels nativos para gfx1151 (Strix Halo).

## Benchmarks y rendimiento

Mediciones del re-gate del 2026-12-08 sobre el checkpoint `252c8a4e` (Strix Halo, llama.cpp b1399 build 13012):

| Metrica | llama.cpp b1399 | Loom | Margen |
|---|---:|---:|---:|
| Decode tok/s, prompt corto | 41,1 | 79,2 | +93 % |
| Decode tok/s, contexto 2k | 38,6 | 83,0 | +115 % |
| Prefill tok/s, documento 1k | 837,2 | 2826,1 | +238 % |
| Prefill tok/s, documento 2k | 856,4 | 3147,1 | +267 % |
| Tokens propuestos aceptados (speculative) | — | 78 % (1927 propuestas) | — |
| Compare gate, 24 prompts greedy vs llama.cpp | — | 6/24 coincidencia exacta, mediana 40 tokens | PASS |
| Context admission | — | 1 048 487 de 1 048 576 | PASS |

Sesion anterior (2026-12-04, checkpoint `facdd82c`, cabezal MTP previo, no aplicable a los bytes actuales):

| Metrica | llama.cpp | Loom | Margen |
|---|---:|---:|---:|
| Decode tok/s, prompt corto | 51,4 | 103,1 | +91 % |
| Decode tok/s, contexto 32k | 42,4 | — | — |
| Prefill tok/s, documento 2k | 1100,8 | 3326,6 | +202 % |
| Prefill tok/s, documento 32k | 960,2 | 3306,0 | +244 % |
| 4 streams, agregado (drafting on) | n/a | 193,8 | — |
| Tokens propuestos aceptados | — | 69 % | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el checkpoint es UD-Q4_K_XL de un modelo de 35B parametros; el repo indica un tamano de 0,0 GB (posiblemente por no estar materializado), por lo que la huella exacta no esta disponible. Un Q4 de 35B ocupa tipicamente ~18-20 GB, compatible con los 32 GB o mas de memoria unificada del Strix Halo.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (memoria unificada, gfx1151), donde se genero y midio el paquete.
- AMD Radeon AI PRO R9700 (gfx1201, 32 GB): explicitamente no soportada a fecha de 3 de diciembre de 2026; los kernels RDNA4 estan en desarrollo.
- Consumer GPU NVIDIA: no disponible; el paquete es especifico de Loom/ROCm.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve` (preset `vision-mtp`); comparativa de referencia con llama.cpp b1399.
- Rendimiento: decode 79-83 tok/s (prompt corto y 2k), prefill 2826-3147 tok/s (1k-2k), con `completion_spin_ns=4294967295` activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-loom (este) | 35B totales / 3B activos | 1 048 576 | Apache 2.0 | Paquete Loom para Strix Halo |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF generico, multiplataforma |
| loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom (original AMD) | 35B / 3B activos | 1 048 576 | Apache 2.0 | Paquete Loom con MTP previo (69 % aceptacion) |

No se dispone de datos de benchmarks estandar para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Paquete especifico de hardware: solo validado en AMD Strix Halo (gfx1151); R9700 y otras GPU ROCm no estan soportadas todavia.
- Dependencia de una herramienta concreta: requiere `hrx-loom` 0.3.0 y el ecosistema Loom; no es un GGUF directamente usable en llama.cpp sin extraer el checkpoint.
- Re-host no verificado de forma independiente: los numeros de rendimiento provienen del propio autor del paquete; el host de pruebas es compartido, por lo que conviene leer las ratios y no los valores absolutos.
- Consistencia imperfecta frente a llama.cpp: solo 6 de 24 prompts greedy coinciden exactamente (divergencia maxima 0,62), relevante si se exige reproducibilidad bit a bit.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican los riesgos habituales de modelos generativos.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el paquete hereda las condiciones del checkpoint base de unsloth.
- El modo de razonamiento (`enable_thinking`) debe desactivarse explicitamente en el chat template si se busca baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tarjeta original AMD (loom-fun): https://huggingface.co/loom-fun/Qwen4-35B-A3B-UD-Q4_K_XL-loom
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Issue de re-gate: https://github.com/1bit-MONSTER/engine/issues/4018
