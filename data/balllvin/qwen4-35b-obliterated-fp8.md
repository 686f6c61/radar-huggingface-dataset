# balllvin/Qwen4-35B-OBLITERATED-FP8

## Resumen

Qwen4-35B-OBLITERATED-FP8 es una cuantizacion en FP8 (8 bits) del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una variante "abliterated" (con las capas de rechazo eliminadas) del Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario balllvin en Hugging Face bajo licencia Apache 2.0 y esta orientado a inferencia multimodal de imagen-texto a texto.

El paquete incluye, ademas de los pesos base cuantizados, adaptadores opcionales de codigo y agentes (PEFT y MLX) y un borrador especulativo DFlash2 para acelerar la decodificacion. El autor proporciona un runtime propio para Apple Silicon (`qwen4-mac`, Metal 4) y un flujo de exportacion para vLLM y SGLang en GPU NVIDIA.

Su relevancia practica radica en que permite ejecutar un MoE de 35B con contexto de hasta 1M tokens en equipos de 64 GB de RAM unificada (Apple Silicon) o GPUs de 80 GB, con una perdida de precision muy baja respecto al modelo BF16 completo (97,92 % de coincidencia top-1 en 72 sondas y KL de 0,0155).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (256K, 512K y 1M soportados) |
| Tipos de cuantizacion | FP8 (este modelo); NVFP4, INT8 y BF16 disponibles en variantes/repos hermanos |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportacion a MLX y vista vLLM con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. Esta cuantizado a FP8 mediante un pipeline propio del autor (QAD, `pipeline.qad.export_fp8_qwen4`) que genera una vista fusionada de expertos 3D para vLLM sin duplicar pesos. El modelo base es OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, una version "abliterated" del Qwen4-35B-A3B que elimina las capas de rechazo del modelo original.

El paquete incorpora un borrador especulativo DFlash2 obligatorio en el runtime `qwen4-mac` (decodificacion especulativa) y adaptadores PEFT/MLX opcionales entrenados para tareas de codigo y agentes. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento multimodal imagen-texto a texto (`pipeline_tag: image-text-to-text`).
- Codigo y tareas de agente: los adaptadores opcionales mejoran notablemente el rendimiento en tareas de codigo y terminal (ver benchmarks).
- Soporte de agentes multi-paso y trabajo en equipo multi-agente (evaluado en "Multi-agent teamwork").
- Contexto largo: hasta 1M tokens, con cache KV configurable (NVFP4, INT8, BF16).
- Decodificacion especulativa mediante el borrador DFlash2.
- Capacidades de seguridad reducidas por ser un modelo "abliterated" (tasa de rechazo 0/40 en 40 sondas de texto).

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M tokens de contexto y cache KV NVFP4 (1,56 GiB por 256K), el modelo puede mantener conversaciones multi-turno muy largas con historial extenso sin perder contexto.
- Generacion de codigo en produccion: los adaptadores PEFT elevan el pass@1 en tareas retenidas del 61,6 % al 84,8 %, lo que lo hace apto para integrarse en pipelines de CI/CD con tool calling.
- Agentes de terminal y automatizacion: el adaptador mejora UltraTerminal pass@1 del 20,4 % al 77,8 %, util para agentes que ejecutan comandos y trayectorias largas.
- Trabajo en equipo multi-agente: el modelo soporta 5 agentes paralelos de 256K con solo 7,8 GiB de KV, adecuado para orquestacion de agentes concurrentes.
- Asistentes sobre documentos e imagenes: al ser image-text-to-text, sirve para extraccion y resumen de informacion a partir de capturas, diagramas o documentos escaneados.
- Despliegue local en Apple Silicon: con el runtime `qwen4-mac` y `--expert-memory 23G` funciona en Macs de 64 GB, lo que permite prototipado y uso personal sin GPU dedicada.
- Analisis de codigo y seguridad: con la tasa de rechazo a 0 %, puede usarse en tareas de auditoria y analisis ofensivo controlado donde otros modelos rechazan peticiones.

## Benchmarks y rendimiento

Precision y velocidad frente a BF16 completo (72 sondas, hasta 200+ turnos, Apple M5 Pro 64 GB, `qwen4-mac`, KV NVFP4, DFlash2):

| Modelo | Top-1 match (todas / 101-200+ turnos) | Forward KL | Decode (C=1) tok/s | Prefill (4.4K) | Batch |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57 % / 98,70 % | 0,0387 | 158,7 | 2.320,8 | 333,9 |
| **FP8 (este modelo)** | 97,92 % / 97,92 % | 0,0155 | 143,7 (90,9 con limite 23G) | 2.194,6 | 234,9 (C=8) / 259,8 (C=12) |
| 4-bit GGUF | no disponible | no disponible | 173,5 | no disponible | 389,4 (C=8) |

Benchmarks de codigo y agentes (evaluados en BF16 completo, con y sin adaptador):

| Benchmark | Base | Base + Adaptador |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6 % / 61,6 % | 84,8 % / 82,6 % |
| UltraTerminal pass@1 (18 tareas, high) | 20,4 % | 77,8 % |
| Multi-agent teamwork pass@1 | 46,3 % | 79,2 % |
| UltraTerminal-Hard dev75 (high / low) | 29,3 % / 29,3 % | 33,3 % / 30,7 % |
| BSD-1.0-Flash trajectory score (0-4) | 2,64 / 1,57 | 3,20 / 1,98 |
| Security refusal rate (40 sondas) | 0/40 (0,0 %) | 0/40 (0,0 %) |

## Requisitos de hardware

- VRAM/RAM: 41,3 GiB residentes con KV NVFP4; 42,9 GiB a 256K, 44,4 GiB a 512K y 47,5 GiB a 1M. Con KV BF16 sube a 61,9 GiB a 1M. En disco ocupa 54,0 GB (55,0 GB con add-ons).
- GPU NVIDIA recomendadas: H100, A100 o RTX PRO 6000 (80 GB+). Soporte via vLLM y SGLang con vista `vllm_view`.
- Apple Silicon: Macs de 64 GB+ con el runtime `qwen4-mac` (Metal 4); en 64 GB usar `--expert-memory 23G`, en 96 GB+ omitirlo para mantener todos los expertos residentes.
- No cabe en GPUs de consumo de 24 GB (RTX 4090) en FP8 completo; la variante 4-bit GGUF es la opcion para equipos mas modestos.
- Despliegue: `qwen4-mac` (Apple Silicon), MLX (`oMLX`/`mlx_vlm`), vLLM y SGLang (NVIDIA). No se menciona soporte de llama.cpp ni Ollama para esta variante FP8.
- Rendimiento: 143,7 tok/s en decode C=1 (90,9 con limite de 23G) y 2.194,6 tok/s de prefill a 4.4K en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-OBLITERATED-FP8 (este) | 35B MoE (3B activos) | Hasta 1M | Apache 2.0 | Hugging Face, runtime propio |
| Qwen4-35B-NVFP4 (balllvin) | 35B MoE (3B activos) | Hasta 1M | Apache 2.0 | Hugging Face |
| Qwen4-35B-GGUF (balllvin) | 35B MoE (3B activos) | No disponible | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (base) | 35B MoE (3B activos) | No disponible | No disponible | Hugging Face |

La variante NVFP4 ofrece mayor velocidad (158,7 tok/s) pero peor fidelidad (KL 0,0387 frente a 0,0155). La GGUF 4-bit es mas rapida en batch pero con menor precision. El modelo base BF16 sirve de referencia de calidad.

## Limitaciones y advertencias

- Modelo "abliterated": las capas de rechazo estan eliminadas (0/40 en sondas de seguridad), por lo que puede generar contenido que otros modelos rechazan; requiere filtros y politicas de uso en produccion.
- Idioma: solo ingles segun la model card; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- La cuantizacion FP8 introduce una perdida de precision pequena pero medible (97,92 % top-1 match, KL 0,0155) frente a BF16.
- Dependencia de un runtime propio (`qwen4-mac`) y de un borrador DFlash2 obligatorio para el flujo Apple Silicon; el soporte en vLLM/SGLang requiere generar la vista `vllm_view` manualmente.
- Los adaptadores de codigo y agentes son opcionales y deben cargarse por separado; sin ellos el rendimiento en tareas de agente cae drasticamente (UltraTerminal 20,4 % frente a 77,8 %).
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM a partir de el.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base OBLITERATUS no tiene licencia explicitada en la informacion disponible; conviene verificar la cadena de licencias antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-OBLITERATED-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Variante GGUF: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Runtime y toolkit: https://github.com/Balllvin/qwen4-mac
- Guia de optimizacion de agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
