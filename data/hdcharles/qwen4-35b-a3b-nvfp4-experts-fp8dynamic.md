# HDCharles/Qwen4-35B-A3B-NVFP4-Experts-FP8Dynamic

## Resumen

Qwen4-35B-A3B-NVFP4-Experts-FP8Dynamic es una cuantizacion del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario HDCharles en Hugging Face y aplica una receta de cuantizacion mixta: los expertos enrutados del MoE se cuantizan a NVFP4 (4 bits) y el resto de capas lineales elegibles a FP8_DYNAMIC, dejando en BF16 los modulos criticos (lm_head, embeddings, normas, gate del experto compartido, hyper-connections, modulos visuales y MTP).

El modelo base tiene 40.717.134.483 parametros totales segun los safetensors del checkpoint, con 35B nominales en el nombre y 3B de parametros activos por token (de ahi el sufijo A3B). El objetivo de esta publicacion es reducir el peso en disco y la huella de memoria para inferencia en GPUs con soporte de FP4/FP8, manteniendo en alta precision las partes mas sensibles del modelo.

Es relevante ahora porque combina dos formatos de cuantizacion modernos (NVFP4 para los expertos y FP8 dinamico para el resto) en un unico checkpoint comprimido con compressed-tensors, lo que facilita su despliegue en stacks que ya soportan estos formatos. El repositorio ocupa 65,9 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoEForConditionalGeneration) |
| Parametros totales | 40.717.134.483 |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8_DYNAMIC (resto de lineales), BF16 (lm_head, embeddings, normas, gate del experto compartido, hyper-connections, visual, MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (comprimido con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts: cada capa MoE contiene expertos enrutados mas un experto compartido con su propia puerta (shared_expert_gate). El checkpoint incluye ademas modulos visuales y MTP (multi-token prediction), y el nombre del modelo base indica 35B de parametros nominales con 3B activos por token. Esta version no entrena el modelo: solo lo cuantiza.

La cuantizacion se hizo con LLM Compressor (PR #3554, commit 65d0bc0a) y GPTQModifier. Los expertos enrutados (patron `mlp.experts.\d+.(gate|up|down)_proj`) usan el preset NVFP4 con observador `imatrix_mse` (maxshrink 0.5556, expand 1.8, grid 200, norm 2.0) y activaciones con `static_minmax`. El resto de lineales elegibles usan FP8_DYNAMIC con `imatrix_mse` (maxshrink 0.95, grid 100, patience 5, norm 2.8, magnitude_normalization activada) y sin observador de activaciones. El calibrado uso el dataset `perfectblend` (split train[:512]), 256 muestras, longitud de secuencia 512, block_size 128, dampening_frac 0.01 y actorder static, con `moe_calibrate_all_experts=True`. Tras guardar, un script (`stitch_latest_mtp.py`) refresca los tensores MTP sin cuantizar desde la revision upstream e45bb952. No se aplica cuantizacion de KV-cache.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B).
- Capacidades de codigo y matematicas propias del modelo base.
- Procesamiento multimodal: el checkpoint conserva modulos visuales en BF16 y se carga con AutoProcessor, lo que indica soporte de entrada de imagenes.
- Multi-token prediction (MTP) conservado en BF16 para decodificacion especulativa.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Despliegue de inferencia en GPU con soporte nativo de FP4/FP8: el checkpoint reduce el peso a 65,9 GB y permite servir un MoE de 35B nominales con 3B activos en hardware Blackwell o GPUs con soporte de estos formatos, aprovechando la baja activacion por token.
- Servicio de chat y generacion de texto a gran escala: al mantener los expertos en 4 bits, el coste de memoria por peticion baja y se puede atender mayor concurrencia que con el modelo en BF16.
- Procesamiento de documentos con imagenes: los modulos visuales en BF16 permiten usar el modelo en tareas de comprension de imagen y texto sin perder precision en la torre visual.
- Decodificacion especulativa en produccion: los tensores MTP en BF16 permiten usar multi-token prediction para acelerar la generacion, util en entornos de baja latencia.
- Evaluacion de calidad de cuantizacion: sirve como referencia para comparar NVFP4 en expertos frente a otras recetas (por ejemplo, W4A16 o FP8 completo) sobre el mismo modelo base.
- Fine-tuning ligero posterior a la cuantizacion: al estar en formato compressed-tensors, se puede integrar en pipelines de LLM Compressor para recetas derivadas o ajustes de calibracion.
- Investigacion en eficiencia de MoE: el checkpoint permite medir el impacto de cuantizar solo los expertos y dejar el resto en FP8, un patron habitual para reducir el cuello de botella de memoria de los MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 65,9 GB; en FP4/FP8 la huella de pesos ronda esa cifra, mas overhead de activaciones y KV-cache. Para servir con comodidad se recomienda al menos 80 GB de VRAM, y 96-141 GB para margen de contexto largo y concurrencia.
- GPU recomendadas: NVIDIA Blackwell (B100/B200/RTX 50) por soporte nativo de NVFP4; GPUs Hopper (H100/H200) para FP8, aunque el soporte de NVFP4 puede requerir kernels especificos. A100 no soporta FP8 de forma nativa y requeriria emulacion.
- Cabe en consumer GPU: no en GPUs de 24 GB. Una RTX 5090 (32 GB) no es suficiente para los pesos completos; seria necesario offload a CPU o sharding multi-GPU.
- Opciones de despliegue: vLLM y TGI con soporte de compressed-tensors y formatos FP4/FP8; llama.cpp/Ollama requeririan conversion a GGUF, no incluida en este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~40,7B | 3B | no disponible | BF16 | Apache 2.0 |
| Qwen4-35B-A3B-NVFP4-Experts-FP8Dynamic (este) | ~40,7B | 3B | no disponible | NVFP4 + FP8_DYNAMIC | Apache 2.0 |
| Alternativas de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: la cuantizacion a 4 bits en expertos puede degradar calidad respecto al BF16, especialmente en tareas de razonamiento fino y codigo; no hay benchmarks publicados que cuantifiquen la perdida.
- Requiere hardware con soporte de NVFP4/FP8: en GPUs sin estos formatos el checkpoint puede no ser utilizable o requerir conversion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Riesgo de alucinacion: no evaluado para esta version cuantizada.
- Contexto e idiomas: no disponibles; conviene consultar la model card del modelo base Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el checkpoint cuantizado.
- El checkpoint no incluye cuantizacion de KV-cache, por lo que el ahorro de memoria se limita a los pesos.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- El script de cuantizacion depende de un PR concreto de LLM Compressor y de una revision upstream del MTP; la reproducibilidad exacta puede requerir esos commits.

## Enlaces

- Hugging Face: https://huggingface.co/HDCharles/Qwen4-35B-A3B-NVFP4-Experts-FP8Dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
