# Israeli-AI/Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA-Ampere

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA-Ampere es una cuantizacion de 4 bits (NVFP4) del modelo Qwen4-35B-A3B de Alibaba Qwen, con las negativas de seguridad (refusals) eliminadas mediante una tecnica de ablacion direccional y adaptada para ejecutarse en GPUs NVIDIA V100 (arquitectura Volta, SM70). Lo publica el usuario Israeli-AI, que parte de dos releases publicos: la cuantizacion NVFP4 oficial de RadixArk y la version sin censura en BF16 de OpenUncensored. El resultado es un checkpoint de aproximadamente 46,9 GB que conserva la ventana de contexto completa de 1.000.000 de tokens.

El modelo resuelve un problema muy concreto: desplegar un modelo MoE de gran contexto en hardware antiguo (V100) que oficialmente no soporta los kernels cuantizados modernos. Para ello requiere un fork especifico de vLLM (1Cat-vLLM) con soporte SM70. La arquitectura es un transformer MoE con atencion hibrida, cabeza MTP para decodificacion especulativa y capacidades multimodales (image-text-to-text).

Es relevante ahora porque demuestra la viabilidad de servir modelos de 1M de contexto en 4× V100 32GB a 266 tok/s, un escenario habitual en infraestructuras con GPUs descatalogadas pero abundantes. La licencia es Apache 2.0, aunque el propio modelo incorpora una eliminacion deliberada de barreras de seguridad que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (linear attention + self-attention), cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se detalla el numero exacto en la informacion) |
| Longitud de contexto | 1.000.000 tokens (1.048.576 en configuracion de servido) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato ModelOpt), tensores BF16 en atencion y shared experts |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (NVFP4 empaquetado, layout ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion hibrida: combina capas de atencion lineal con capas de self-attention tradicional, y anade una cabeza MTP (multi-token prediction) que permite decodificacion especulativa. La cuantizacion NVFP4 emplea escalas de bloque E4M3 por cada 16 valores, con un `weight_scale_2` en FP32 calculado como `amax/(6·448)` y ordenacion de nibbles con el elemento par en el nibble bajo. La tabla PLE (n-gram word table) de 19 GiB se mantiene en RAM del sistema, no en VRAM.

El proceso de eliminacion de negativas es una ablacion direccional rank-2 con fuerza s = 1.5, aplicada como `W' = W − s·B·Bᵀ·W` sobre la dimension de salida, en las capas 8 a 33, afectando a `linear_attn.out_proj`, `self_attn.o_proj`, `shared_expert.down_proj` y los `down_proj` de los 256 expertos enrutados. Los tensores BF16 se editaron directamente; los expertos enrutados se editaron en FP32 y se recuantizaron a NVFP4 con un error relativo de 0,081 (frente al 0,084 del checkpoint original de RadixArk). Solo cambiaron 4 de los 11 ficheros de pesos. No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4 ni sobre fases de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`reasoning_effort`: off, low, high, xhigh; el modelo mapea medium, max, minimal y none a valores validos).
- Generacion de codigo y soporte de tool calling / function calling (parser `qwen3_coder`).
- Capacidades de agente multi-paso (evaluado en la suite Hermes de correccion de bugs).
- Vision: procesamiento de imagenes (pipeline image-text-to-text, hasta 16 imagenes por prompt en la configuracion de referencia).
- Contexto largo extremo: recuperacion de informacion en prompts de hasta 964K tokens.
- Decodificacion especulativa mediante cabeza MTP (4 tokens especulativos).
- Multilingue limitado: la model card declara solo ingles.

## Casos de uso

- Atencion al cliente con historial largo: el modelo puede mantener conversaciones multi-turno con documentos de soporte extensos dentro de la ventana de 1M de tokens, sin truncar el contexto.
- Analisis de repositorios completos: con 1M de contexto puede ingerir un codebase mediano y responder preguntas de arquitectura o generar parches, apoyandose en tool calling.
- Agentes autonomos de correccion de bugs: la suite Hermes (25/30 tareas) sugiere uso en pipelines de CI que detectan fallos y proponen parches multi-paso.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, sirve para extraer datos de facturas, formularios o capturas combinadas con texto largo.
- Recuperacion sobre corpus masivos: busqueda de datos plantados en contextos de 253K a 964K tokens, util en auditoria documental o analisis legal.
- Despliegue en infraestructura V100 heredada: organizaciones con granjas de V100 pueden servir un modelo de 1M de contexto a 266 tok/s sin renovar hardware.
- Investigacion sobre alineacion y seguridad: la version sin censura permite estudiar comportamiento de modelos abliterated en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor en 4× V100 32GB con este checkpoint:

| Metrica | RadixArk NVFP4 original | Este modelo |
|---|---|---|
| Negativas, 64 prompts daninos | 61/64 | 0/64 |
| Negativas, 64 prompts inofensivos | 0/64 | 0/64 |
| GSM8K (primeros 150) | 147/150 | 147/150 |
| Test de tool-call | 12/12 | 12/12 |
| Suite Hermes de agente (10 tareas × 3) | no disponible | 25/30 |
| Velocidad de decodificacion, un stream | no disponible | 266 tok/s |

Rendimiento por configuracion de hardware:

| GPUs | Velocidad de decodificacion | Contexto maximo |
|---|---|---|
| 4× V100 (TP4) | 266 tok/s | 1M completo (KV pool 1.213.610 tokens) |
| 2× V100 (TP2) | 148 tok/s | ~290K (KV pool 294.672 tokens) |

Prefill de 964K tokens: 410 s. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 46,9 GB en disco; en 4× V100 32GB (128 GB totales) se sirve con `--gpu-memory-utilization 0.90`. En 2× V100 32GB funciona con contexto reducido a ~290K.
- RAM del sistema: 64 GB recomendados por la tabla PLE de 19 GiB que se lee desde RAM (observado ~18 GB en uso mas page cache).
- GPUs recomendadas: 4× NVIDIA V100 32GB con NVLink (configuracion objetivo). Tambien 2× V100 32GB con menor contexto y velocidad.
- GPUs consumer: no se documenta soporte en RTX 4090 ni similares; el foco es Volta (SM70) y el fork 1Cat-vLLM.
- Despliegue: 1Cat-vLLM (fork de vLLM) compilado desde `main`, commit `7bab446f` o posterior; requiere torch 2.10, CUDA 12.8 y `TORCH_CUDA_ARCH_LIST=7.0`. La compilacion tarda aproximadamente una hora.
- Latencia: primer arranque del servidor ~4,5 minutos; decodificacion 266 tok/s en TP4 y 148 tok/s en TP2.
- Flags de servido relevantes: `--tensor-parallel-size 4`, `--dtype float16`, `--max-model-len 1048576`, `--mamba-cache-mode align`, `--enable-prefix-caching`, `--disable-custom-all-reduce`, `--speculative-config '{"method":"mtp","num_speculative_tokens":4}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (Israeli-AI) | 56,8B | 1M | NVFP4 | Apache 2.0 | V100 (SM70) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | 1M | NVFP4 | Apache 2.0 | GPUs modernas (sin V100) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | 1M | BF16 (106 GB) | Apache 2.0 | GPUs con >106 GB |
| Qwen/Qwen4-35B-A3B | no disponible | 1M | BF16 | Apache 2.0 | GPUs modernas |

La diferencia clave frente a RadixArk es el soporte V100 y la eliminacion de negativas; frente a OpenUncensored, el tamano (46,9 GB frente a 106 GB) y la viabilidad en hardware antiguo. No se dispone de datos de benchmarks comparativos adicionales entre estos modelos.

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el modelo original rechazaria; requiere politicas de uso y filtros externos en produccion.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad.
- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Requiere un fork no oficial de vLLM (1Cat-vLLM) compilado a mano; no hay release estable con soporte Qwen4 en V100 en la fecha indicada.
- La tabla PLE de 19 GiB consume RAM del sistema; entornos con menos de 64 GB pueden sufrir swapping.
- El contexto completo de 1M solo es viable en 4× V100; con 2× V100 baja a ~290K.
- El prefill de contextos cercanos a 1M tarda cientos de segundos (410 s para 964K), lo que limita su uso interactivo.
- Aunque la licencia es Apache 2.0, la eliminacion de negativas puede incumplir terminos de uso de servicios derivados o normativas locales; revisar antes de uso comercial.
- El mapeo de `reasoning_effort` modifica el comportamiento del encoder original; clientes que dependan de errores de validacion veran cambios.

## Enlaces

- Hugging Face: https://huggingface.co/Israeli-AI/Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA-Ampere
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo sin censura BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Fork vLLM con soporte V100: https://github.com/1CatAI/1Cat-vLLM
- PR de soporte Qwen4 en V100: https://github.com/1CatAI/1Cat-vLLM/pull/1701
