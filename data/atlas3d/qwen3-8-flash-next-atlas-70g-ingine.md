# Atlas3D/Qwen3.8-Flash-Next-atlas-70g-ingine

## Resumen

Qwen3.8-Flash-Next-atlas-70g-ingine es una cuantizacion elastica del modelo de texto Qwen3.8-Flash-Next (177B parametros totales, arquitectura MoE de 48 capas con 512 expertos y top-10) publicada por Atlas3D para su motor de inferencia `atlas-ingine`. El checkpoint divide los pesos entre memoria de GPU (73,06 GB en 49 shards) y memoria de host (28,80 GB en 81 shards de Per-Layer Embeddings en NVFP4), de modo que el modelo puede ejecutarse en una sola GPU mediante una cache jerarquica de expertos (`TieredExpertCache`) o residir completo en VRAM en GPUs de 96 GB (`AllResident`).

La propuesta es relevante porque permite evaluar un modelo MoE de 177B en hardware de gama alta de consumo o de centro de datos antiguo: el autor reporta una ejecucion en una Tesla V100-PCIE-32GB (`sm_70`) con 4,43 GiB de pesos densos y 25,28 GiB de cache de expertos (9.819 slots). La asignacion de precision es NVFP4 para todos los expertos MoE, embeddings y salida, y FP8 para las capas densas.

El checkpoint es solo de texto (excluye vision `mmproj`), se distribuye bajo Qwen Community License 1.0 y requiere el motor `atlas-ingine` (rama `main`, backend `qwen4exp-cuda`, `INGINE_TP_SIZE=1`). La descarga supera los 100 GB, por lo que no es un modelo ligero pese a su compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 48 capas, 512 expertos, top-10, 4-way Hyper-Connections, Per-Layer Embeddings solo en host |
| Parametros totales | 177B (segun la model card; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma oficial; el ejemplo de servicio usa `--max-ctx 8192` |
| Tipos de cuantizacion | NVFP4 (expertos MoE, embeddings, salida y PLE), FP8 (capas densas); cuantizacion elastica |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors (130 shards: 49 de GPU + 81 `ple-*` de host) |

Datos adicionales del repositorio: tamano total 101.859.259.580 bytes (73.059.098.352 B de pesos GPU + 28.800.161.228 B de PLE en host); manifiesto `atlas_elastic_manifest.json` con SHA-256 `b8b0f6f7424251ada165cb4ed0a2da1ae4f2d1942195f0d413024a0fc6c3fca9`; `hf_quant_config.json` declara expertos, embeddings y salida en NVFP4, capas densas en FP8 y ninguna capa ATLAS3.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un transformer MoE de 177B parametros totales con 48 capas, 512 expertos por capa y enrutamiento top-10, mas 4-way Hyper-Connections. Incorpora Per-Layer Embeddings (PLE) con forma `320.001.536 x 160`, que en este checkpoint se mantienen exclusivamente en RAM de host o en archivos mapeados en memoria (0 GB de VRAM).

El proceso de cuantizacion parte del GGUF de Unsloth (`UD-Q6_K_XL`, revision `766911a6b7369840a91dbcd95f9f997acaab6cd6`), a su vez cuantizacion del modelo original de Qwen, y se convierte con `tools/quantize_elastic_qwen4exp.py`. No se han publicado datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. La innovacion tecnica destacable es la cuantizacion elastica con reparto GPU/host y la cache jerarquica de expertos del motor `atlas-ingine`, que permite cargar solo un subconjunto de expertos en VRAM.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.8-Flash-Next, no verificadas de forma independiente en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados en el repositorio).
- Vision: excluida explicitamente en este checkpoint (sin `mmproj`).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos MoE de 177B en una sola GPU: el checkpoint permite probar Qwen3.8-Flash-Next en una V100 de 32 GB mediante `TieredExpertCache`, sin necesidad de un cluster multi-GPU, lo que facilita comparativas de calidad frente al modelo original.
- Investigacion sobre cuantizacion elastica: el reparto NVFP4/FP8 y la separacion de PLE en host sirven para estudiar el impacto de la precision mixta en la perplejidad y la calidad de generacion.
- Servicio de texto en GPUs de 96 GB: con `AllResident` los 73,06 GB de pesos GPU caben completos en VRAM, habilitando inferencia de baja latencia con el backend `qwen4exp-cuda`.
- Prototipado de asistentes conversacionales: el tag `conversational` y el pipeline de generacion de texto permiten integrar el modelo en clientes compatibles con OpenAI a traves de `ingine-serve` en `127.0.0.1:8003`.
- Benchmarking de motores de inferencia: el par motor/checkpoint permite medir throughput y latencia de `atlas-ingine` frente a vLLM o llama.cpp con un modelo de gran tamano y precision mixta.
- Verificacion de integridad en pipelines de despliegue: el repositorio incluye `SHA256SUMS` con 141 archivos verificables, util para automatizar comprobaciones en CI antes de servir el modelo.
- Experimentacion con cache de expertos: el modo `TieredExpertCache` con 9.819 slots en 25,28 GiB permite estudiar politicas de eviction y su efecto en la latencia en GPUs de 24-32 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es una medicion del autor: 6,29 tok/s en una Tesla V100-PCIE-32GB (`sm_70`) con `TieredExpertCache`, sobre una pasada forward de ocho tokens generados con cache caliente tras un prompt de cinco tokens. La comparacion se hizo contra el mismo GGUF expandido a FP32. La precision frente a los pesos originales, la velocidad sostenida y el comportamiento en contexto largo quedan sin verificar.

## Requisitos de hardware

- VRAM estimada: 73,06 GB de pesos en GPU para el modo `AllResident`; en modo `TieredExpertCache` el autor reporta 4,43 GiB de pesos densos + 25,28 GiB de cache de expertos (9.819 slots) en una V100 de 32 GB.
- GPU recomendadas: 96 GB (A100 80GB no cabe en `AllResident`; H100 80GB tampoco; se requiere una GPU de 96 GB como H200 o similar) para residencia completa; V100 32GB verificado con cache jerarquica; GPUs de 24 GB sin probar con este modelo.
- Cabe en consumer GPU: no en modo `AllResident`; el modo con cache en 24 GB (RTX 3090/4090) no ha sido probado por el autor.
- Almacenamiento y RAM de host: descarga de 101,86 GB en 130 shards; los 81 shards `ple-*` (28,80 GB) residen en RAM de host o mmap; el repositorio no indica RAM minima del sistema.
- Opciones de despliegue: `atlas-ingine` rama `main` con backend `qwen4exp-cuda` y `INGINE_TP_SIZE=1`; compilacion con CMake y Ninja (`-DCMAKE_CUDA_ARCHITECTURES="86;89;120a"` para Ampere/Ada/Hopper/Blackwell, preset `legacy-fp16` para Volta `sm_70` con CUDA 12.9). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,29 tok/s medidos en V100 32GB con cache caliente y 8 tokens generados; sin datos para otras GPUs.
- Sistema operativo: no especificado; los comandos asumen Bash, `hf`, GNU `sha256sum`, `grep`, Git, CMake, Ninja y toolchain CUDA de NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-Flash-Next-atlas-70g-ingine | 177B MoE (sin verificar) | no disponible (ejemplo 8K) | NVFP4 + FP8 elastica | Qwen Community 1.0 | HF, 149 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | 177B MoE | no disponible | original | Qwen Community 1.0 | HF |
| unsloth/Qwen3.8-Flash-Next-GGUF (`UD-Q6_K_XL`) | 177B MoE | no disponible | GGUF Q6_K_XL | Qwen Community 1.0 | HF |
| Atlas3D `atlas-56g` (mencionado en la model card) | no disponible | no disponible | variante mas agresiva | Qwen Community 1.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es agresiva (NVFP4 en todos los expertos, FP8 en densas) y la precision frente a los pesos originales no ha sido medida; la unica verificacion es una pasada forward de 8 tokens.
- El rendimiento sostenido y el comportamiento en contexto largo no estan verificados; el ejemplo de servicio con `--max-ctx 8192` se presenta como no verificado.
- El servicio HTTP directo solo se probo con `atlas-56g`, no con `atlas-70g`.
- El checkpoint excluye vision (`mmproj`); no es multimodal.
- Descarga superior a 100 GB (101,86 GB en 130 shards) y 28,80 GB de PLE en RAM de host; el repositorio no especifica RAM minima.
- El recuento de parametros de 177B no esta verificado por la plataforma; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Qwen Community License 1.0 impone restricciones de uso comercial que deben revisarse antes de produccion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para este checkpoint; se heredan los del modelo base.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue.
- Requiere compilar `atlas-ingine` y disponer de toolchain CUDA; la revision del motor usada en las mediciones no esta especificada.
- `SHA256SUMS` registra un `README.md` antiguo; la verificacion debe omitir esa entrada y esperar 141 archivos en estado OK.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-Flash-Next-atlas-70g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
