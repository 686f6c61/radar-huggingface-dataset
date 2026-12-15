# Jugan1996/Qwen3.5-122B-A10B-WarpBit-T1.5

## Resumen

Qwen3.5-122B-A10B-WarpBit-T1.5 es un checkpoint cuantizado del modelo MoE Qwen/Qwen3.5-122B-A10B, publicado por el usuario Jugan1996 y construido con el formato propietario WarpBit v0.6 (variante `warpbit_v6_moe_native`). El modelo original tiene 125B de parametros totales con 256 expertos enrutados y un peso en BF16 de 233,0 GiB; la cuantizacion lo reduce a 27,753 GiB, un factor de compresion de 8,4x, sin datos de calibracion ni destilacion posterior.

La relevancia de este checkpoint es de infraestructura: permite ejecutar un MoE de 125B en una unica GPU de centro de datos de 32-40 GB con cero offload a CPU, algo inviable con los pesos originales (que exigen 4-8 GPU de 80 GB). El autor reporta verificacion en vivo sobre una NVIDIA A100-SXM4-40GB con 27,78 GiB de VRAM residente y 66,33 s de carga en frio de los 4062 tensores.

La cuantizacion es agresiva en los expertos enrutados (1,50 bits por peso, SQNR de 8,872 dB) y mas conservadora en atencion, expertos compartidos y embeddings (WarpBit-H4, 4,125 bits por peso, SQNR de 19,861 dB). Routers, normas, Conv1D, gates y MTP se mantienen en BF16/FP32 sin perdida. El repo ocupa 29,8 GB y la licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 256 expertos enrutados (top-8) y 48 capas; etiqueta `qwen3_5_moe` |
| Parametros totales | 125B (segun la model card; el ID indica 122B) |
| Parametros activos | No disponible (el ID sugiere ~10B activos; no confirmado en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WarpBit v0.6 `warpbit_v6_moe_native`: expertos MoE a 1,50 b/w (F2-Chirp + gauge key vault de 384 bytes, kernel CUDA Viterbi `F2-FastReg-v3`); atencion, expertos compartidos y embeddings en WarpBit-H4 a 4,125 b/w; routers, normas, Conv1D, gates y MTP en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4062 tensores) con runtime WarpBit propio para CUDA y ROCm/HIP |
| Tamano del repo | 29,8 GB (pesos en GPU: 27,753 GiB) |
| Modelo base | Qwen/Qwen3.5-122B-A10B |
| SQNR declarado | 8,872 dB en expertos; 19,861 dB en capas densas H4-Chirp |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 48 capas, 256 expertos enrutados con enrutamiento top-8, expertos compartidos, Conv1D, gates y cabezas MTP (multi-token prediction). El checkpoint no se ha reentrenado: es una transformacion de pesos del modelo Qwen3.5-122B-A10B original, por lo que los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) son los del modelo base y no se detallan en la informacion proporcionada.

La innovacion tecnica reside en el esquema de cuantizacion WarpBit v0.6. Los expertos enrutados pasan por una pre-rotacion ortogonal `F2-Chirp` (Mod-01) y se almacenan con una boveda de claves gauge nativa de 384 bytes (Mod-02/12) que alimenta un kernel CUDA de decodificacion Viterbi `F2-FastReg-v3`; el payload resultante es de 1,50 bits por peso. Las capas densas (atencion, expertos compartidos, embeddings) usan WarpBit-H4 con la misma pre-rotacion a 4,125 bits por peso. El autor subraya que el proceso es 100% data-free: sin GPTQ, sin Cholesky LDLQ, sin datos de calibracion y sin destilacion KL posterior. El kernel MoE fusionado de 48 capas y 256 expertos top-8 mide 11,79 ms por token (0,2457 ms por capa, 67,2 GB/s) sobre A100-40GB.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-122B-A10B, aunque la cuantizacion a 1,50 b/w en expertos introduce una degradacion significativa (SQNR de 8,872 dB) cuya traduccion a calidad de salida no esta cuantificada en la informacion disponible.
- Generacion de codigo y matematicas: no disponible como capacidad verificada; depende del modelo base y de la perdida por cuantizacion.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada; el modelo base incluye cabezas MTP, que el checkpoint conserva en BF16/FP32.
- Capacidades multilingues: no disponible.
- Capacidades especiales: prediccion multi-token (MTP) preservada en precision completa; decodificacion de expertos mediante kernel Viterbi CUDA/ROCm; ejecucion en una sola GPU sin offload a CPU.

## Casos de uso

- Inferencia de un MoE de 125B en una sola GPU de 40 GB: el checkpoint ocupa 27,753 GiB de pesos y 27,847 GiB de pico en A100-SXM4-40GB, con unos 12,2 GiB de margen para KV cache. Es el escenario principal: servir el modelo sin paralelismo tensorial ni offload.
- Despliegue en hardware no NVIDIA: el runtime incluye compilacion HIP (`csrc/build_hip.sh`) y el autor declara compatibilidad con AMD MI300X (55 GB, ~27 GiB de margen), Hygon DCU de 64 GB (~36 GiB de margen) y Huawei Ascend de 32 GB (~4,2 GiB de margen). Util para entornos con restricciones de suministro de GPU NVIDIA.
- Prototipado e investigacion con presupuesto de memoria reducido: permite experimentar con un MoE de 256 expertos y top-8 en una unica tarjeta, algo imposible con los 233,0 GiB en BF16.
- Evaluacion de tecnicas de cuantizacion extrema: el checkpoint sirve como referencia reproducible de un esquema data-free a 1,50 b/w con metricas publicadas (SQNR, tiempo de carga, latencia del kernel MoE) para comparar contra GPTQ, AWQ o tecnicas con calibracion.
- Servicio de generacion de texto de baja concurrencia: con 11,79 ms por token en el kernel MoE y margen de KV cache de ~12 GiB en A100-40GB, es adecuado para cargas interactivas de un solo usuario o pocas sesiones simultaneas.
- Validacion de infraestructura CUDA/ROCm: el repo de 4062 tensores y la carga en frio de 66,33 s sin NaN/Inf permiten probar pipelines de carga de checkpoints cuantizados y kernels personalizados antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas proporcionadas son de hardware y de fidelidad de la cuantizacion:

| Metrica | Valor medido |
|---|---|
| Tamano original en BF16 | 233,0 GiB |
| Pesos WarpBit en GPU (T1.5) | 27,753 GiB (reduccion de 8,4x) |
| VRAM residente / pico en A100-40GB | 27,78 GiB / 27,847 GiB (sin offload a CPU) |
| Tiempo de carga en frio de todos los shards | 66,33 s (4062 tensores, 0 NaN/Inf) |
| Kernel MoE fusionado 48L 256E top-8 (`F2-FastReg-v3`) | 11,79 ms/token (0,2457 ms/capa, 67,2 GB/s) |
| SQNR de expertos / SQNR denso H4-Chirp | 8,872 dB / 19,861 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: 27,753 GiB de pesos; 27,847 GiB de pico medido en A100-40GB. El margen restante se destina a KV cache, cuyo tamano por token no esta disponible en la informacion proporcionada.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (verificado en vivo), A100 80GB, H100, L40S 48GB; AMD MI300X y AMD 55GB Developer; Hygon DCU 64GB HBM2e; Huawei Ascend 32GB HBM.
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU consumer; con 27,753 GiB de pesos no cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) ni en 32 GB consumer sin offload, y el runtime WarpBit documentado apunta a CUDA/ROCm de centro de datos.
- Opciones de despliegue: runtime WarpBit (clonar `https://github.com/Lishu-Technologies/WarpBit`, `pip install --no-build-isolation -e .`, `warpbit build` con autodeteccion de CUDA o ROCm/HIP). El tag `vllm` aparece en el repo, pero no se detalla la integracion con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 11,79 ms/token para el kernel MoE fusionado en A100-40GB; no se proporciona throughput agregado ni latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-WarpBit-T1.5 | 125B totales, MoE 256E top-8 | No disponible | SQNR 8,872 dB (expertos), 11,79 ms/token en kernel MoE | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-122B-A10B (BF16) | 125B totales, MoE 256E top-8 | No disponible | Sin cuantizar; 233,0 GiB | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas cuantizadas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros checkpoints cuantizados comparables ni sus metricas.

## Limitaciones y advertencias

- La cuantizacion de los expertos a 1,50 b/w con SQNR de 8,872 dB es muy agresiva; no hay evaluaciones de calidad de salida (perplejidad, benchmarks) que cuantifiquen el impacto real en generacion, razonamiento o codigo.
- El checkpoint tiene 0 descargas y 0 likes, se creo y actualizo en diciembre de 2026 y no cuenta con validacion independiente de la comunidad.
- El formato WarpBit v0.6 es propietario y requiere un runtime propio; no es compatible con cargadores estandar de safetensors, vLLM, llama.cpp u Ollama sin adaptacion.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor menciona "Portal & Enterprise Licensing" en su web; conviene revisar los terminos del runtime WarpBit antes de un uso comercial.
- El margen de KV cache en Ascend 32GB es de solo ~4,2 GiB, lo que limita la longitud de contexto y la concurrencia en esa plataforma.
- Riesgo de alucinacion y sesgos: no disponible; dependen del modelo base y de la perdida por cuantizacion, sin datos publicados.
- Idiomas soportados y longitud de contexto no estan declarados en la informacion disponible, lo que impide planificar despliegues multilingues o de contexto largo.
- El rendimiento de 11,79 ms/token corresponde solo al kernel MoE fusionado; no incluye atencion, embeddings ni muestreo, por lo que la latencia extremo a extremo sera mayor.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-122B-A10B-WarpBit-T1.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Portal y licencias enterprise: https://github.lishudijun.com
- Contacto: founder@lishudijun.com
