# MESHIVEAI/Qwen3.8-Flash-Next-NVFP4-W4A16

## Resumen

Qwen3.8-Flash-Next-NVFP4-W4A16 es una cuantizacion weight-only en NVFP4 de los expertos enrutados del modelo Qwen/Qwen3.8-Flash-Next, publicada por MESHIVEAI. El checkpoint original es un modelo multimodal image-text-to-text de aproximadamente 177.400 millones de parametros totales (segun los tensores safetensors del repo), con 48 capas de texto y una arquitectura MoE de 512 expertos por capa con enrutamiento top-10. La cuantizacion reduce el peso de los expertos de 336 GiB en BF16 a 169 GiB, manteniendo las activaciones en 16 bits.

El interes de esta ficha es practico: se trata de un checkpoint empaquetado para servir en hardware Blackwell con soporte de FP4 nativo, usando NVIDIA TensorRT Model Optimizer 0.46.0 y un esquema de calibracion sin datos (`algorithm: max`). El autor declara soporte en SGLang desde el primer dia para la arquitectura `qwen4_exp` y en vLLM a partir de la version 0.29.0.

La relevancia actual reside en que permite ejecutar un MoE de gran tamano con expertos en 4 bits sobre una unica GPU de 96 GB, siempre que se descargue a RAM de host la tabla PLE (per-layer embedding) de 97,7 GiB. El autor advierte explicitamente de que el serving no se ha validado de extremo a extremo, por lo que las cifras de rendimiento en produccion deben tratarse como pendientes de confirmacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion + Gated DeltaNet linear attention), indexador QSA, hyper-connections y cabecera MTP; torre de vision incluida |
| Parametros totales | 177.392.830.611 (segun safetensors); el autor indica que el recuento del sidebar subestima el total real por el empaquetado de tensores |
| Parametros activos | No disponible (top-10 de 512 expertos por capa, `moe_intermediate_size` 640) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 weight-only (4 bits, group size 16) con activaciones BF16 (W4A16); resto del modelo en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (`qwen-community-1.0`) |
| Formato de pesos | safetensors (transformers); tamano del repo 181,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 48 capas de texto con hidden size 2560 y 512 expertos por capa, enrutamiento top-10 y `moe_intermediate_size` de 640. Los expertos enrutados se almacenan como tensores 3-D fusionados (`mlp.experts.gate_up_proj` de forma `(512, 1280, 2560)` y `mlp.experts.down_proj` de forma `(512, 2560, 640)`) y suman 120,8B parametros, el 96,6% del modelo principal de aproximadamente 125B. Ademas de la atencion clasica, incorpora Gated DeltaNet (atencion lineal), un indexador QSA, expertos compartidos, routers, hyper-connections, una cabecera MTP y una torre de vision. Las tablas PLE (n-gram) son 128 shards de forma `(2500012, 160)`, es decir, 51,2B parametros o 97,7 GiB en BF16.

Esta publicacion no entrena el modelo: solo aplica cuantizacion. El proceso usa `modelopt` con `NVFP4_EXPERTS_ONLY_CFG`, modificado para desactivar los cuantizadores de entrada de los expertos y mantener las activaciones en 16 bits. La calibracion es data-free (`algorithm: max`). El checkpoint se carga con offload de accelerate para que `export_hf_checkpoint` use el escritor en streaming de modelopt, se aplica `mtq.compress` antes de la exportacion y las tablas PLE se excluyen y se restauran despues desde los shards originales. Todo el trabajo se ejecuto en un nodo con una RTX PRO 6000 Blackwell (96 GB) y 160 GB de RAM. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de vision mantenida en BF16.
- Razonamiento multi-paso y soporte de agentes, segun las capacidades del modelo base (no verificadas en esta cuantizacion).
- Tool calling y function calling: no confirmado en la informacion disponible para este checkpoint.
- Capacidades multilingues: no disponibles en la model card.
- Modo thinking: no confirmado; la model card no menciona etiquetas think para este checkpoint.
- Despliegue optimizado para FP4 en GPUs Blackwell mediante SGLang y vLLM.

## Casos de uso

- Serving de un MoE de gran tamano en una unica GPU Blackwell de 96 GB: con la tabla PLE descargada a RAM de host (`VLLM_PLE_CPU_OFFLOAD=1` o `cpu_offload=true` en `--engram-config`), los pesos en GPU bajan a unos 60 GiB, lo que permite levantar el modelo en un solo nodo sin tensor parallelism.
- Experimentacion con cuantizacion NVFP4 en produccion: util para equipos que evaluan el impacto de W4A16 sobre expertos MoE frente a BF16, comparando calidad y throughput en tareas reales antes de adoptar FP4 de forma general.
- Inferencia multimodal en entornos con presupuesto de VRAM ajustado: la torre de vision permanece en BF16, por lo que tareas de image-text-to-text conservan precision en la parte visual mientras los expertos de texto ocupan menos memoria.
- Despliegue en la nube por minutos: el checkpoint se genero en un Meshive GPU Pod con una RTX PRO 6000 Blackwell, un patron replicable para trabajos de cuantizacion o inferencia puntual sin adquirir hardware.
- Pipelines de evaluacion comparativa de checkpoints cuantizados: al estar en formato transformers/safetensors con soporte en vLLM y SGLang, se puede integrar en arneses de benchmark existentes para medir perplejidad y calidad frente al BF16.
- Prototipado de asistentes conversacionales de contexto largo: adecuado si se confirma la ventana de contexto del modelo base, con la salvedad de que el autor no ha validado el serving de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni cifras de latencia o throughput, y el autor indica explicitamente que las configuraciones medidas (GPU, tensor-parallel size, `max-model-len` alcanzable y flags necesarios) se publicaran cuando se hayan ejecutado.

## Requisitos de hardware

- VRAM estimada: 169 GiB de pesos cuantizados en total, pero con la tabla PLE (97,7 GiB) descargada a RAM de host los pesos en GPU quedan en aproximadamente 60 GiB.
- RAM de host: al menos 97,7 GiB para alojar las tablas PLE; el proceso de cuantizacion original se ejecuto con 160 GB de RAM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) o superior; el checkpoint se produjo en una de ellas. No se han validado otras configuraciones.
- GPU de consumo: no cabe en GPUs consumer de 24 o 32 GB por el volumen de pesos, incluso con PLE fuera de GPU.
- Opciones de despliegue: SGLang (soporte day-0 de `qwen4_exp`) y vLLM desde v0.29.0 para la arquitectura; vLLM v0.30.0 anade el offload UVA de la tabla PLE. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de validacion por el autor.
- Almacenamiento: 181,2 GB de repo, con pesos de 169 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MESHIVEAI/Qwen3.8-Flash-Next-NVFP4-W4A16 | 177,4B totales | No disponible | NVFP4 W4A16 (expertos) | Qwen Community 1.0 | Hugging Face, SGLang, vLLM >= 0.29.0 |
| Qwen/Qwen3.8-Flash-Next (base) | ~125B principal + 51,2B PLE | No disponible | BF16 (336 GiB) | Qwen Community 1.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Qwen Community 1.0 | No disponible |

No se dispone de datos de rendimiento comparado entre estas variantes, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Serving no validado: el autor afirma explicitamente que no ha probado el checkpoint de extremo a extremo; las configuraciones de GPU, tensor parallelism y longitud de contexto maxima estan pendientes de publicacion.
- Calibracion data-free: el esquema `algorithm: max` sin datos de calibracion puede degradar la calidad frente a una calibracion con muestras representativas; no se aportan metricas de perplejidad ni de calidad.
- Requisito de offload de PLE: sin descargar la tabla de 97,7 GiB a RAM de host no cabe en una GPU de 96 GB; esto anade dependencia de ancho de banda PCIe y de RAM del sistema.
- Recuento de parametros confuso: el valor del sidebar (177,4B) deriva de tensores empaquetados y, segun el autor, subestima el total real; conviene no usarlo como referencia de tamano efectivo.
- Idiomas no declarados: la model card no especifica cobertura linguistica, lo que impide garantizar calidad multilingue.
- Riesgo de alucinacion y sesgos: no documentados para este checkpoint; se heredan los del modelo base, sin evaluacion publicada.
- Licencia: Qwen Community License 1.0, no es una licencia de codigo abierto permisiva; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- Dependencia de versiones concretas: vLLM >= 0.29.0 y vLLM 0.30.0 para el offload UVA; versiones anteriores no soportan la arquitectura `qwen4_exp`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MESHIVEAI/Qwen3.8-Flash-Next-NVFP4-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pull request de soporte en vLLM: https://github.com/vllm-project/vllm/pull/53896
- Pull request de offload UVA de PLE en vLLM: https://github.com/vllm-project/vllm/pull/54371
- Meshive GPU Pods: https://meshive.ai/pods?utm_source=huggingface&utm_medium=model_card&utm_campaign=Qwen3.8-Flash-Next-NVFP4-W4A16
