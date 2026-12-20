# balllvin/Qwen4-35B-FP8

## Resumen

Qwen4-35B-FP8 es una cuantizacion en FP8 de 8 bits del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, derivado de la familia Qwen4. Lo publica el usuario balllvin y esta pensado para ejecutarse en Macs Apple Silicon de 64 GB o superiores (mediante el runtime `qwen4-mac` con Metal 4) o en GPUs NVIDIA de 80 GB o mas (H100, A100, RTX PRO 6000) con vLLM o SGLang.

El modelo incorpora un drafter especulativo DFlash2 y adaptadores opcionales PEFT/MLX orientados a tareas de codigo y agentes, lo que permite acelerar la decodificacion y mejorar el rendimiento en tareas de programacion y uso de herramientas. El pipeline declarado es `image-text-to-text`, por lo que el modelo base soporta entrada multimodal de imagen y texto. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion FP8 con decodificacion especulativa y adaptadores para agentes sobre un MoE de 35B, con metricas publicadas de acuerdo frente a BF16 completo (97,92 % de coincidencia top-1) y de rendimiento en benchmarks de codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (configurado con `--max-context 262144` por defecto en el ejemplo; la tabla de RAM llega a 1M) |
| Tipos de cuantizacion | FP8 (pesos); KV cache en NVFP4, INT8 o BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con vista compatible con vLLM (`compressed-tensors`) y exportacion a MLX |

## Arquitectura y entrenamiento

El modelo es un MoE de arquitectura `qwen4_moe` con 35B parametros totales y 3B activos, cuantizado a FP8 a partir de la version OBLITERATED del modelo base. La cuantizacion se realiza con el toolkit `qwen4-mac` (modulo `pipeline.qad`), que genera una vista fusionada de expertos 3D para vLLM mediante `create_vllm_fp8_view` y un formato `compressed-tensors`. El modelo incluye un drafter especulativo DFlash2 (necesario para el servidor `splash` en Apple Silicon) y adaptadores opcionales PEFT y MLX para tareas de codigo y agentes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la model card proporcionada. La cuantizacion FP8 reporta un acuerdo del 97,92 % en coincidencia top-1 frente al modelo BF16 completo en 72 sondas de hasta 200+ turnos, con una divergencia KL de 0,0155, lo que indica una degradacion muy baja respecto a la version sin cuantizar.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Generacion de codigo, con adaptador opcional que eleva el pass@1 en tareas held-out del 61,6 % al 84,8 %.
- Uso de herramientas y agentes: el adaptador mejora el pass@1 en UltraTerminal del 20,4 % al 77,8 % y en trabajo multi-agente del 46,3 % al 79,2 %.
- Razonamiento multi-paso y trayectorias largas de agente (evaluado hasta 200+ turnos).
- Decodificacion especulativa mediante drafter DFlash2 para acelerar la inferencia.
- Soporte de contexto largo: hasta 1M tokens con KV cache en NVFP4.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Agentes de codigo autonomos: el modelo con adaptador alcanza un 77,8 % de pass@1 en UltraTerminal, por lo que es adecuado para agentes que ejecutan tareas de terminal y edicion de codigo en entornos controlados.
- Asistente de programacion en produccion: con el adaptador PEFT el pass@1 held-out sube al 84,8 %, lo que lo hace viable para integracion en pipelines de CI/CD y revision de codigo automatizada.
- Sistemas multi-agente: el rendimiento del 79,2 % en teamwork pass@1 lo hace util para orquestacion de agentes colaborativos con contexto compartido de hasta 256K tokens por agente.
- Analisis de documentos e imagenes: al soportar image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto en flujos de extraccion de informacion.
- Atencion al cliente con contexto largo: la ventana de hasta 1M tokens con KV cache NVFP4 (6,25 GiB) permite conversaciones multi-turno muy extensas con historial completo.
- Despliegue en estaciones de trabajo Apple Silicon: con 41,3 GiB de RAM residente y 143,7 tok/s de decodificacion en un M5 Pro de 64 GB, es adecuado para desarrollo local sin GPU dedicada.
- Procesamiento por lotes en GPU NVIDIA: con 234,9 tok/s en batch C=8 y 259,8 tok/s en C=12, es apto para servir cargas concurrentes en H100 o A100.

## Benchmarks y rendimiento

### Precision y velocidad frente a BF16 completo

Evaluado en 72 sondas (hasta 200+ turnos) y velocidad en Apple M5 Pro (64 GB) con KV NVFP4 y DFlash2.

| Modelo | Top-1 match (todas / 101-200+ turnos) | Forward KL | Decode (C=1) | Prefill (4.4K) | Batch |
|---|---:|---:|---:|---:|---:|
| NVFP4 | 97,57 % / 98,70 % | 0,0387 | 158,7 tok/s | 2.320,8 tok/s | 333,9 greedy / 260,4 open (C=5) / 357,0 (C=12) |
| FP8 (este modelo) | 97,92 % / 97,92 % | 0,0155 | 143,7 tok/s (90,9 con limite de 23G) | 2.194,6 tok/s | 234,9 (C=8) / 259,8 (C=12) |
| 4-bit GGUF | no disponible | no disponible | 173,5 tok/s | no disponible | 389,4 (C=8) |

### Benchmarks de codigo y agentes

Evaluado en BF16 completo, sin y con adaptador opcional.

| Benchmark | Base | Base + Adapter |
|---|---:|---:|
| Held-out pass@1 (46 tareas, high / low) | 61,6 % / 61,6 % | 84,8 % / 82,6 % |
| UltraTerminal pass@1 (18 tareas, high) | 20,4 % | 77,8 % |
| Multi-agent teamwork pass@1 | 46,3 % | 79,2 % |
| UltraTerminal-Hard dev75 (high / low) | 29,3 % / 29,3 % | 33,3 % / 30,7 % |
| BSD-1.0-Flash trajectory score (0-4, held-out / dev75) | 2,64 / 1,57 | 3,20 / 1,98 |
| Security refusal rate (40 sondas de texto) | 0/40 (0,0 %) | 0/40 (0,0 %) |

## Requisitos de hardware

- VRAM/RAM residente: 41,3 GiB de modelo en memoria; con KV cache NVFP4, 42,9 GiB a 256K, 44,4 GiB a 512K y 47,5 GiB a 1M. Con KV BF16, hasta 61,9 GiB a 1M.
- Espacio en disco: 54,0 GB (55,0 GB con complementos); la tabla n-gram se mantiene en SSD.
- Apple Silicon: Mac de 64 GB o superior con Metal 4 (runtime `qwen4-mac`); en Macs de 64 GB se recomienda `--expert-memory 23G`; en 96 GB+ se pueden mantener todos los expertos residentes.
- GPU NVIDIA: 80 GB o mas (H100, A100, RTX PRO 6000) con vLLM o SGLang mediante la vista `compressed-tensors`.
- Opciones de despliegue: `qwen4-mac` (`splash serve`), MLX (`mlx_vlm.server`), vLLM y SGLang.
- Rendimiento: 143,7 tok/s de decodificacion en M5 Pro (C=1) y 2.194,6 tok/s de prefill a 4.4K; en batch, 234,9 tok/s (C=8) y 259,8 tok/s (C=12).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-FP8 (este) | 35B MoE / 3B activos | hasta 1M | 97,92 % top-1, KL 0,0155 | Apache 2.0 | Hugging Face |
| Qwen4-35B-NVFP4 | 35B MoE / 3B activos | hasta 1M | 97,57 % top-1, KL 0,0387 | Apache 2.0 | Hugging Face |
| Qwen4-35B-GGUF (4-bit) | 35B MoE / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo "abliterated": se ha eliminado o reducido el mecanismo de rechazo, con una tasa de rechazo en seguridad de 0/40 (0,0 %) en 40 sondas de texto. No es adecuado para aplicaciones que requieran filtros de seguridad integrados sin capa adicional.
- Idioma declarado unicamente ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado metricas especificas de fidelidad factual.
- La cuantizacion FP8 introduce una degradacion minima pero medible (97,92 % de coincidencia top-1 frente a BF16).
- Requiere hardware especifico: no cabe en GPUs de consumo de 24 GB; el minimo practico es un Mac de 64 GB o una GPU NVIDIA de 80 GB.
- El servidor `splash` en Apple Silicon exige un drafter DFlash2; sin el, la inferencia no funciona en ese runtime.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base "OBLITERATED" puede tener condiciones adicionales no detalladas en la informacion disponible.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Qwen4-35B-FP8
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Version NVFP4: https://huggingface.co/balllvin/Qwen4-35B-NVFP4
- Version GGUF 4-bit: https://huggingface.co/balllvin/Qwen4-35B-GGUF
- Repositorio del runtime: https://github.com/Balllvin/qwen4-mac
- Guia de optimizacion para agentes: https://github.com/Balllvin/qwen4-mac/blob/main/docs/AGENT_OPTIMIZATION.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
