# Jugan1996/GLM-5.3-Flash-WarpBit-T1.5

## Resumen

GLM-5.3-Flash-WarpBit-T1.5 es un checkpoint cuantizado del modelo base `zai-org/GLM-5.3-Flash`, una arquitectura MoE de aproximadamente 328B parametros totales con 288 expertos enrutados, publicado por el usuario Jugan1996. El checkpoint aplica el formato de cuantizacion propietario WarpBit v0.6 (`warpbit_v6_moe_native`) para comprimir el modelo desde los 305,8 GiB en FP8 (o ~611 GiB en BF16) hasta 68,657 GiB, lo que supone una reduccion de 4,45x respecto a FP8 y ~8,9x respecto a BF16.

El objetivo declarado es permitir la ejecucion de un MoE de 328B en una unica GPU de centro de datos de 80 GB (A100/H100/H800), en una RTX PRO 6000 de 96 GB, en una AMD MI300X de 192 GB o en 2x Hygon DCU de 64 GB. La cuantizacion es "100% data-free, zero-distillation", es decir, no requiere datos de calibracion ni destilacion de un modelo profesor. El checkpoint se publica bajo licencia MIT y el runtime asociado (WarpBit) es open source.

La relevancia de esta ficha es limitada: el repositorio tiene 2 descargas y 0 likes, la model card no documenta el modelo base (solo el proceso de cuantizacion) y las metricas de calidad reportadas son SQNR de cuantizacion, no benchmarks de capacidades. Debe tratarse como un artefacto experimental de cuantizacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 288 expertos enrutados, capas 3-45) |
| Parametros totales | ~328B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 (`warpbit_v6_moe_native`): expertos MoE a 1,50 b/w (`F2-Chirp` + `Native64 Gauge Key Vault`), capas densas/atencion/shared experts/embeddings a 4,125 b/w (`WarpBit-H4`), routers/norms/Conv1D/gates/MTP en BF16/FP32 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato WarpBit; requiere runtime WarpBit) |
| Tamano del repo | 73,8 GB |
| Modelo base | zai-org/GLM-5.3-Flash |
| Hardware objetivo | A100/H100/H800 80 GB, RTX PRO 6000 96 GB, MI300X 192 GB, 2x Hygon DCU 64 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de ~328B parametros con 288 expertos enrutados distribuidos en las capas 3 a 45. La cuantizacion WarpBit v0.6 aplica esquemas distintos segun el tipo de capa: los expertos enrutados usan un esquema de 1,50 bits por peso (`F2-Chirp` con `384-Byte Native64 Gauge Key Vault` y decodificacion CUDA Viterbi `F2-FastReg-v3`), mientras que las capas densas (0-2), atencion, shared experts y embeddings usan `WarpBit-H4` a 4,125 bits por peso. Routers, normalizaciones, Conv1D, gates y MTP se mantienen en BF16/FP32 sin cuantizar.

El proceso es data-free y zero-distillation: no se emplean datasets de calibracion ni destilacion desde un modelo profesor. El autor reporta SQNR de 8,872 dB para los expertos y 19,872 dB para las capas densas H4-Chirp, y una prueba de sensibilidad forward en A100-40GB con cosine de SwiGLU de 0,817 (reduccion del 43% de MSE relativo frente al "cliff" de 1,00 bit). No se documenta en la informacion disponible el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), ni innovaciones de arquitectura del base mas alla del propio esquema WarpBit.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base GLM-5.3-Flash, no verificadas en este checkpoint.
- Codigo y matematicas: no disponible (no documentado para este checkpoint).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.
- MTP (multi-token prediction): presente en el checkpoint en BF16/FP32 sin cuantizar, segun la model card.

## Casos de uso

- Investigacion en cuantizacion de MoE de gran escala: el checkpoint sirve como referencia reproducible para evaluar el esquema WarpBit v0.6 sobre un MoE de 328B, comparando SQNR y cosine de SwiGLU frente a otros esquemas de baja precision.
- Despliegue en una unica GPU de 80 GB: al ocupar 68,657 GiB, permite cargar un MoE de ~328B en una A100/H100/H800 de 80 GB, escenario inviable con el modelo en FP8 (305,8 GiB).
- Pruebas de inferencia en AMD MI300X o Hygon DCU: el runtime WarpBit declara soporte CUDA y ROCm/HIP, lo que habilita validar el checkpoint en aceleradores no NVIDIA.
- Evaluacion de impacto de la cuantizacion en calidad: util para medir la degradacion real (perplejidad, benchmarks) frente al modelo base `zai-org/GLM-5.3-Flash` en FP8 o BF16.
- Prototipado de pipelines con vLLM: el tag `vllm` sugiere integracion con ese servidor, aunque no se documenta el grado de soporte.
- Benchmarking de latencia y throughput en hardware consumer de gama alta: con 68,657 GiB no cabe en RTX 4090 (24 GB) ni en consumer estandar; solo en RTX PRO 6000 96 GB o configuraciones multi-GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas reportadas son de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano original FP8 / BF16 | 305,8 GiB / ~611 GiB |
| Tamano WarpBit (T1.5) | 68,657 GiB |
| Ratio de compresion | 4,45x vs FP8 / ~8,9x vs BF16 |
| SQNR expertos | 8,872 dB |
| SQNR capas densas H4-Chirp | 19,872 dB |
| SwiGLU Forward Cosine (A100-40GB) | 0,817 |
| Reduccion de MSE relativo | 43% vs cliff de 1,00 bit |

## Requisitos de hardware

- VRAM estimada para inferencia: 68,657 GiB de pesos en GPU, mas overhead de activaciones y KV cache no documentado.
- GPU recomendadas: NVIDIA A100/H100/H800 80 GB, RTX PRO 6000 96 GB, AMD MI300X 192 GB, 2x Hygon DCU 64 GB.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en GPUs consumer estandar; solo en RTX PRO 6000 96 GB.
- Opciones de despliegue: runtime WarpBit (repositorio `Lishu-Technologies/WarpBit`, instalacion via `pip install --no-build-isolation -e .` y `warpbit build` con autodeteccion CUDA/ROCm). El tag `vllm` aparece en el repo, pero no se documenta el procedimiento de integracion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-WarpBit-T1.5 | ~328B MoE (68,657 GiB cuantizado) | no disponible | MIT | Hugging Face (2 descargas) |
| zai-org/GLM-5.3-Flash (base) | ~328B MoE (305,8 GiB FP8) | no disponible | no disponible | Hugging Face |
| Alternativas de cuantizacion MoE de baja precision | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de benchmarks para comparar calidad frente a otros esquemas de cuantizacion (GPTQ, AWQ, FP8 nativo) ni frente a otros MoE de tamano similar.

## Limitaciones y advertencias

- SQNR de expertos muy bajo (8,872 dB) y cosine de SwiGLU de 0,817: la calidad de generacion puede degradarse de forma significativa respecto al modelo base; no hay benchmarks que lo confirmen o desmientan.
- Requiere un runtime propietario (WarpBit) para cargar los pesos; no es un checkpoint estandar safetensors cargable directamente por transformers, vLLM o llama.cpp sin el runtime.
- Repositorio con 2 descargas y 0 likes: sin validacion comunitaria, sin issues ni discusion documentada.
- Model card centrada en la cuantizacion; no documenta contexto, idiomas, capacidades ni datos de entrenamiento del modelo base.
- Licencia MIT declarada, pero el modelo base `zai-org/GLM-5.3-Flash` tiene su propia licencia no documentada aqui; verificar antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Hardware objetivo restringido a GPUs de centro de datos; no apto para consumer estandar.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/GLM-5.3-Flash-WarpBit-T1.5
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Portal y licencias enterprise: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
