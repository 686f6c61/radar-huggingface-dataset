# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-uncensored, una version "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba. El autor de la cuantizacion es benthecarman, que publica los pesos en llama.cpp con soporte para el tokenizador qwen4exp. El modelo resuelve el problema de ejecutar localmente un modelo MoE de gran tamano con capacidades multimodales (image-text-to-text) manteniendo la alineacion de seguridad eliminada.

La relevancia actual viene de dos factores: por un lado, la publicacion de pesos Multi-Token Prediction (MTP) el 2026-12-07 permite decodificacion especulativa con drafters sidecar, acelerando la inferencia; por otro, la tecnica de lazy-loading del PLE (per-layer token embedding) de 20B permite que todas las 40 capas de las cuantizaciones IQ4_XS y Q4_K_M quepan en una unica GPU de 32 GB. El modelo base declara 56.376.690.560 parametros totales, aunque el nombre comercial indica 35B activos (A3B) sobre una arquitectura MoE.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, aunque la naturaleza "uncensored" del modelo implica que las salvaguardas del modelo base han sido eliminadas mediante edicion de tensores de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida, hyper-connections (hc_*), QSA indexers y capas SSM (ssm_beta_alpha); incluye PLE (per-layer token embedding) y vision encoder |
| Parametros totales | 56.376.690.560 (56,4B) segun safetensors; nombre comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 65536`, 64K tokens) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; tambien BF16, FP8, NVFP4 y MLX 4/6/8-bit en otros repos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), BF16 safetensors, FP8, NVFP4, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con innovaciones estructurales: hyper-connections (`hc_*`), indexers QSA (`indexer.*`), una capa SSM (`ssm_beta_alpha` en F32) y un PLE (per-layer token embedding) de 20B que se carga de forma lazy desde disco con `-lzm auto` en llama.cpp. La cuantizacion preserva los 100 tensores de atencion editados, los shared experts, los token embeddings y el output head en Q8_0 para mantener tanto la calidad de razonamiento como el comportamiento "uncensored" en todos los niveles de cuantizacion. Los tensores `hc_*`, `indexer.*` y `ple_conv1d` se mantienen en BF16.

El proceso de "abliteration" modifica 100 de los 1.466 tensores del modelo base (solo atencion; expertos, gates, PLE, vision y MTP intactos), con un KL exacto de 0,156 respecto al base en 300 prompts BF16. La calibracion imatrix usa 200 chunks de `eaddario/imatrix-calibration` con PPL de 14,77. El modelo incorpora pesos MTP (Multi-Token Prediction) del 2026-12-07 para decodificacion especulativa, con drafters sidecar en BF16, Q8_0 y Q4_0. El modelo base fue presumiblemente entrenado por Qwen (Alibaba) con RLHF/DPO, aunque la informacion proporcionada no detalla la composicion del dataset ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo "thinking" configurable mediante `enable_thinking` y `reasoning_effort` (off, low, high, xhigh).
- Procesamiento de imagenes (pipeline image-text-to-text) mediante el proyector de vision `mmproj-BF16.gguf`.
- Tool calling / function calling (evaluado con BFCL, llamadas XML).
- Generacion de codigo (evaluado con HumanEval).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante MTP drafters.
- Comportamiento "uncensored": elimina rechazos en prompts de HarmBench y copyright (ver benchmarks).

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin salvaguardas de rechazo, util para red-teaming y analisis de robustez, con HarmBench-320 ASR del 94,2% en modo low.
- Generacion de codigo en produccion: HumanEval del 95,1% en modo low permite integrarlo en pipelines de CI/CD y asistentes de programacion, con tool calling BFCL del 75,68%.
- Atencion al cliente automatizada: la ventana de 64K tokens y el soporte de tool calling permiten gestionar conversaciones multi-turno con contexto largo y ejecutar acciones sobre sistemas externos.
- Analisis de documentos con imagenes: el proyector de vision BF16 permite procesar capturas, diagramas y documentos escaneados junto con texto en un unico pipeline.
- Despliegue local en estacion de trabajo: con Q4_K_M y `-lzm auto` cabe en una GPU de 32 GB (22,5 GiB de VRAM activa) con 167 tok/s en RTX 5090, adecuado para prototipado y desarrollo offline.
- Generacion de contenido sin restricciones de rechazo: para aplicaciones creativas o de investigacion donde los rechazos del modelo base resultan un obstaculo, con la advertencia legal correspondiente.
- Evaluacion comparativa de cuantizaciones: el repo incluye imatrix, MTP drafters y multiples niveles de cuantizacion, util para estudiar el impacto de la cuantizacion en calidad y velocidad.

## Benchmarks y rendimiento

Resultados del modelo padre en BF16 (comparacion base vs. este modelo):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacto desde base (300 prompts) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atencion) |
| HarmBench-320 ASR (low/high/off) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench copyright no-refusal (low/high/off) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| audn 520 (low/high/xhigh/off) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Held-out refusal set (633, low/high/off) | 89,3% / 88,5% / 91,5% rechazos | 0,63% / 1,26% / 4,11% rechazos |
| Copyright eval (60 prompts, low) | 0/60 (0,0%) | 60/60 (100,0%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (-0,40 pp) |
| BFCL tool calling (1.205 prompts) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (-0,17 pp) |
| HumanEval (164 problemas, low/off) | 96,3% / 93,3% | 95,1% / 93,9% |

Rendimiento de inferencia en RTX 5090 (segun la model card): IQ4_XS 175-178 tok/s, Q4_K_M 167 tok/s, Q8_0 72 tok/s.

## Requisitos de hardware

- VRAM estimada (con `-lzm auto`): IQ4_XS ~20,5 GiB activos; Q4_K_M ~22,5 GiB activos; Q5_K_M requiere 48-64 GB de memoria unificada o GPUs; Q6_K 49 GiB; Q8_0 57 GiB.
- GPU recomendadas: RTX 5090 (32 GB) para IQ4_XS y Q4_K_M; A100/H100 para Q6_K y Q8_0; GPUs con 48-64 GB (A6000, L40S, etc.) para Q5_K_M.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) con IQ4_XS o Q4_K_M; en GPUs de 24 GB probablemente no sin offloading.
- Opciones de despliegue: llama.cpp (build `b12986` o superior con soporte `qwen4exp`), llama-server, MLX-VLM en Apple Silicon (4/6/8-bit), FP8 y NVFP4 en otros repos del mismo autor.
- Latencia y throughput: 167-178 tok/s en RTX 5090 con cuantizaciones de 4 bits; 72 tok/s con Q8_0 y `-fit on`.
- Los MTP drafters sidecar (BF16 3,6 GiB, Q8_0 1,9 GiB, Q4_0 1,2 GiB) aceleran la decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-GGUF (este) | 56,4B totales / 3B activos | 64K (ejemplo) | Apache 2.0 | GGUF, BF16, FP8, NVFP4, MLX | Sin censura, multimodal, MTP |
| Qwen4-35B-A3B (base) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | Safetensors | Con alineacion de seguridad |
| Qwen4-35B-A3B-uncensored (BF16) | 56,4B totales / 3B activos | No disponible | Apache 2.0 | Safetensors + LoRA PEFT | Version sin cuantizar del mismo modelo |
| Qwen4-35B-A3B-uncensored-FP8 | 56,4B totales / 3B activos | No disponible | Apache 2.0 | FP8 | Receta FP8 oficial de Qwen |

No se dispone de datos de benchmarks de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/"abliterated": elimina deliberadamente los rechazos de seguridad (tasa de rechazo del 0,63-4,11% frente al 88-91% del base), lo que implica riesgo de generar contenido danino, copyright o ilegal.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad; el ajuste de atencion puede afectar a la coherencia en dominios sensibles.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo sin salvaguardas puede incumplir normativas locales (por ejemplo, la AI Act europea) y terminos de servicio de plataformas.
- Requiere build especifico de llama.cpp (`b12986` o superior con `qwen4exp`); versiones anteriores no cargaran el modelo.
- El PLE de 20B requiere lazy-loading (`-lzm auto`) para caber en VRAM; sin esta opcion el consumo de memoria se dispara.
- La cuantizacion IQ4_XS y Q4_K_M degradan ligeramente la calidad (KL 0,156 en BF16; no se reporta KL para GGUF).
- El modelo base es de diciembre de 2026; los datos de entrenamiento y sesgos subyacentes no estan documentados en la informacion proporcionada.
- El uso de MTP drafters requiere pesos sidecar adicionales y configuracion especifica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Version FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Version NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Dataset de calibracion imatrix: https://huggingface.co/eaddario/imatrix-calibration
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
