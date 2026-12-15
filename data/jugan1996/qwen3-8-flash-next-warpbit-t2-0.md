# Jugan1996/Qwen3.8-Flash-Next-WarpBit-T2.0

## Resumen

Qwen3.8-Flash-Next-WarpBit-T2.0 es un checkpoint cuantizado del modelo Qwen/Qwen3.8-Flash-Next-FP8, publicado por el usuario Jugan1996 (asociado al proyecto WarpBit de Lishu-Technologies). Se trata de una cuantizacion nativa de un modelo MoE de aproximadamente 185B parametros totales con 512 expertos, disenada para reducir el peso en memoria GPU de 335,3 GiB en BF16 (172,8 GiB en FP8) a 36,266 GiB de pesos residentes en GPU, lo que supone una reduccion de VRAM de 9,25x.

La relevancia de este checkpoint radica en su enfoque de cuantizacion agresiva a 2,00 bits por peso en los expertos enrutados del MoE y 4,125 bits por peso en atencion, expertos compartidos y embeddings, combinado con un esquema de embeddings N-Gram por capa (PLE) que se ejecuta en CPU sin consumir VRAM. El objetivo declarado es desplegar un modelo de 185B parametros en una sola tarjeta (A100 40G, H100 80G, MI300X o DCU de 64G).

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 4,8 GB, lo que refleja que los pesos cuantizados se cargan en formato safetensors y que los shards PLE de 26,822 GiB se almacenan por separado para ejecucion en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 512 expertos, con atencion, expertos compartidos, embeddings N-Gram por capa (PLE) y MTP |
| Parametros totales | ~185B (segun la model card; modelo base Qwen3.8-Flash-Next-FP8) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.6 (`warpbit_v6_moe_native`): 2,00 b/w en expertos MoE enrutados (F2-Chirp + Native64 Gauge Key Vault); 4,125 b/w en atencion, expertos compartidos y embeddings (WarpBit-H4); 4 bits en shards PLE en CPU; BF16/FP32 sin perdida en routers, hyper-connections, norms, Conv1D y MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos GPU) + shards PLE en CPU (`ple_cpu_shards/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos y aproximadamente 185B parametros totales, segun la model card. El checkpoint WarpBit no es un modelo entrenado desde cero, sino una cuantizacion del modelo base Qwen/Qwen3.8-Flash-Next-FP8 mediante el formato propietario WarpBit v0.6. La cuantizacion se describe como "100% Data-Free, Zero-Distillation", es decir, sin datos de calibracion ni destilacion.

La innovacion tecnica principal es el esquema WarpBit v0.6: los expertos MoE enrutados se cuantizan a 2,00 bits por peso mediante Mod-01 F2-Chirp y Mod-02/12 con un "384-Byte Native64 Gauge Key Vault" y decodificacion CUDA Viterbi F2-FastReg-v3, con una relacion senal-ruido de cuantizacion (SQNR) de 11,834 dB. La atencion, los expertos compartidos y los embeddings se cuantizan a 4,125 b/w con WarpBit-H4 F2-Chirp (SQNR 19,894 dB). Los componentes sensibles (routers, hyper-connections, norms, Conv1D y MTP) se mantienen en BF16/FP32 sin perdida. Los embeddings N-Gram por capa (PLE) se almacenan en shards de 4 bits que se ejecutan en CPU (26,822 GiB en RAM o NVMe con QD=16 y POSIX_FADV_RANDOM), sin ocupar VRAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen3.8-Flash-Next, aunque no se detallan capacidades especificas en la model card).
- Soporte de arquitectura MoE con 512 expertos y expertos compartidos.
- MTP (Multi-Token Prediction) presente en el checkpoint, lo que sugiere capacidad de decodificacion especulativa o prediccion multi-token.
- Ejecucion en GPU NVIDIA (CUDA) y AMD (ROCm/HIP), con soporte declarado para vLLM.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Tool calling, function calling, agentes y vision: no disponible (no se mencionan en la model card).

## Casos de uso

- Despliegue de un modelo de 185B parametros en una sola GPU de 40-80 GB: gracias a la reduccion a 36,266 GiB de pesos GPU, es posible servir un MoE de gran escala en una A100 40G, H100 80G, MI300X o DCU de 64G, algo inviable con el modelo en BF16 o FP8.
- Inferencia en entornos con VRAM limitada: el esquema Zero-VRAM CPU-PLE permite delegar los embeddings N-Gram a CPU RAM o NVMe, liberando VRAM para los pesos del MoE y la cache KV.
- Investigacion en cuantizacion extrema de MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2,00 b/w en expertos enrutados con SQNR de 11,834 dB frente a 4,125 b/w en capas densas con SQNR de 19,894 dB.
- Evaluacion de runtime WarpBit: permite probar el runtime open source de Lishu-Technologies (compilacion con `warpbit build`, autodeteccion de CUDA o ROCm) en hardware NVIDIA, AMD o Hygon DCU.
- Servido con vLLM: el tag `vllm` indica compatibilidad con este motor de inferencia, adecuado para despliegues de produccion con batching continuo.
- Prototipado de modelos de razonamiento a gran escala en laboratorios con presupuesto de una sola tarjeta: al reducir 9,25x la VRAM frente a BF16, se facilita la experimentacion con un modelo de 185B en entornos academicos o de I+D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion (SQNR de 11,834 dB para expertos y 19,894 dB para capas densas) y de compresion (36,266 GiB de pesos GPU, 26,822 GiB de shards PLE en CPU, reduccion de 9,25x frente a BF16).

## Requisitos de hardware

- VRAM estimada para inferencia: 36,266 GiB de pesos residentes en GPU, mas cache KV y activaciones (no cuantificadas en la model card). Los shards PLE (26,822 GiB) se ejecutan en CPU RAM o NVMe y no consumen VRAM.
- GPU recomendadas segun la model card: NVIDIA A100 40G, NVIDIA H100 80G, AMD 55G / MI300X, Hygon DCU 64G.
- Cabe en consumer GPU: no disponible; los objetivos declarados son tarjetas de centro de datos de 40-80 GB, por lo que no se indica compatibilidad con GPUs de consumo.
- Opciones de despliegue: runtime WarpBit (repositorio Lishu-Technologies/WarpBit, con `warpbit build` y autodeteccion de CUDA o ROCm/HIP); vLLM (tag `vllm`); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-WarpBit-T2.0 | ~185B (512E MoE) | no disponible | Apache 2.0 | safetensors (WarpBit v0.6) + PLE CPU | Hugging Face (Jugan1996) |
| Qwen/Qwen3.8-Flash-Next-FP8 (modelo base) | ~185B (512E MoE) | no disponible | no disponible | FP8, 172,8 GiB | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next en BF16 | ~185B (512E MoE) | no disponible | no disponible | BF16, 335,3 GiB | no disponible |

La comparativa se limita al modelo base y su version BF16, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada. La diferencia clave es el tamano en disco y VRAM: 36,266 GiB GPU en WarpBit frente a 172,8 GiB en FP8 y 335,3 GiB en BF16.

## Limitaciones y advertencias

- La cuantizacion a 2,00 b/w en expertos enrutados con SQNR de 11,834 dB implica una perdida de fidelidad significativa frente al modelo base; no se han publicado evaluaciones de calidad (benchmarks) que cuantifiquen el impacto en tareas reales.
- El checkpoint depende del runtime WarpBit (repositorio de Lishu-Technologies); no es un formato estandar y requiere compilacion e instalacion especificas.
- Los shards PLE en CPU (26,822 GiB) exigen RAM o almacenamiento NVMe suficiente y anaden latencia por acceso a CPU; el rendimiento dependera del ancho de banda de memoria del sistema.
- No se especifican idiomas soportados, longitud de contexto ni capacidades de tool calling o vision, lo que limita la evaluacion de su idoneidad para casos de uso concretos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en 2026-12-15; se trata de un checkpoint reciente sin validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero el runtime WarpBit y el portal de licencias empresariales (github.lishudijun.com) pueden tener condiciones adicionales no detalladas.
- Riesgo de alucinacion y sesgos: no disponible (no se documentan en la model card).

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.8-Flash-Next-WarpBit-T2.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Portal y licencias empresariales: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
