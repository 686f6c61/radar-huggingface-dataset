# Friday937/Molmo3-8B-NVFP4-MXFP8-Blackwell

## Resumen

Molmo3-8B-NVFP4-MXFP8-Blackwell es un checkpoint cuantizado del modelo multimodal allenai/Molmo3-8B (8.700 millones de parametros), publicado por el usuario Friday937. No es un modelo nuevo ni un fine-tuning: es una conversion de los pesos originales a un formato binario propietario denominado M3Q1, disenado exclusivamente para el motor de inferencia CUDA sin PyTorch mc070309/molmo3-cuda sobre GPUs NVIDIA Blackwell (arquitectura sm_120a, CUDA 12.8+). El objetivo es reducir los 34,8 GB de shards FP32 del modelo original a 5,5 GB y permitir su arranque completo en 5,48 GB de VRAM en unos 2,4 segundos.

La cuantizacion es hibrida: las capas lineales del LLM (36 capas derivadas de Qwen3-8B) se almacenan en NVFP4 con escalas de bloque VEC16_UE4M3 y escala global FP32; el vision encoder (25 capas SigLIP-2), el conector multimodal y las matrices de embedding y lm_head (152.000 entradas) se guardan en MXFP8 con escalas VEC32_UE8M0; y las normalizaciones, sesgos y cabezas de pointing y difusion de mascaras se mantienen en BF16 exacto. El resultado es un modelo capaz de ejecutar pointing sub-pixel, segmentacion por difusion laplaciana y estimacion de profundidad y normales 3D en GPUs de consumo con 8 GB de VRAM.

Es relevante porque demuestra que un modelo multimodal de 8,7B con capacidades de percepcion 3D puede ejecutarse en una RTX 5060 Laptop con 65-68 tok/s de decodificacion y un TTFT multimodal de 182 ms, algo impensable con el checkpoint original en FP32. La contrapartida es que el formato M3Q1 no es compatible con transformers, llama.cpp, vLLM ni GGUF: solo funciona con el motor del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal: LLM de 36 capas (derivado de Qwen3-8B) + ViT SigLIP-2 de 25 capas + conector + cabezas de pointing, difusion de mascaras y profundidad/normales 3D |
| Parametros totales | 8.700 millones (8,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (KV cache BF16 de 576 MB: 36 capas x 8 cabezas KV x 128) |
| Tipos de cuantizacion | Hibrida: NVFP4 (CUDA_R_4F_E2M1) en lineales del LLM, MXFP8 (CUDA_R_8F_E4M3) en ViT/conector/embeddings, BF16 exacto en normas, sesgos y cabezas |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Binario propietario M3Q1 (`molmo3_8b_nvfp4.m3q`, 5.481,2 MB), no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una conversion de pesos del modelo base allenai/Molmo3-8B. La arquitectura subyacente combina un transformer decoder de 36 capas con 8 cabezas KV (herencia de Qwen3-8B) para el lenguaje, un vision transformer SigLIP-2 de 25 capas con procesamiento de 5 crops por imagen, y un conector que proyecta los tokens visuales al espacio del LLM. Sobre esa base, Molmo3 anade cabezas especificas para pointing de tres niveles (sub-pixel), difusion de mascaras en dos pasos con operador laplaciano y prediccion de profundidad metrica y normales de superficie.

La innovacion de este checkpoint es puramente de inferencia: el formato M3Q1 actua como arena de GPU de copia cero, con kernels PTX especificos para Blackwell (`mma.sync.aligned.m16n8k16` en Tensor Cores para FlashAttention, GEMV W4A16 con `uint4` para NVFP4). El motor aplica FlashAttention bidireccional por bloques en el prefill y causal en la decodificacion, y usa CUDA Graphs para reducir el overhead de lanzamiento. No se documentan datos de entrenamiento, tokens vistos ni procesos de RLHF/DPO en la informacion disponible, ya que corresponden al modelo base y no se reproducen en esta model card.

## Capacidades

- Generacion de texto e instrucciones multimodales imagen-texto (pipeline image-text-to-text).
- Pointing nativo de tres niveles con precision sub-pixel (error reportado de 0,7-1,1 px respecto a BF16).
- Segmentacion de instancias mediante difusion de mascaras laplaciana en dos pasos, sin necesidad de SAM ni modelos auxiliares.
- Estimacion de profundidad metrica y normales de superficie 3D a partir de una imagen.
- Procesamiento de 5 crops por imagen en el vision encoder (25 capas SigLIP-2).
- Razonamiento visual y respuesta conversacional multi-turno dentro de la ventana de 4096 tokens.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Robótica de manipulacion con grounding visual: el modelo devuelve coordenadas sub-pixel de objetos ("point to the red apple") con error inferior a 1,1 px, lo que permite alimentar controladores de brazo roboticos que necesitan localizaciones precisas en el frame de la camara.
- Segmentacion en pipelines de vision industrial: la difusion laplaciana en dos pasos genera mascaras limpias de instancias sin depender de SAM, integrable en cadenas de inspeccion de calidad sobre GPUs de consumo.
- Percepcion 3D para navegacion de drones o robots moviles: la salida de profundidad metrica y normales permite construir mapas de obstaculos a partir de una unica imagen monocula, con latencia de 182 ms de TTFT en una RTX 5060 Laptop.
- Asistencia a personas con discapacidad visual: el modelo puede describir escenas y localizar objetos concretos ("point to the mug and tell me how far it is") combinando pointing, segmentacion y distancia en una sola llamada.
- Prototipado rapido en estaciones de trabajo con 8 GB de VRAM: al arrancar en 2,4 segundos y ocupar 5,48 GB, permite iterar sobre demos multimodales en portatiles con GPU Blackwell sin necesidad de A100/H100.
- Anotacion semiautomatica de datasets: generacion de puntos y mascaras para pre-etiquetar imagenes en tareas de deteccion y segmentacion, reduciendo el coste de anotacion manual.
- Analisis de escenas en retail o logistica: localizacion y medicion de distancia de productos en estanterias a partir de fotos, con salida estructurada de puntos y profundidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la ejecucion en una NVIDIA GeForce RTX 5060 Laptop GPU (26 SMs, 8 GB GDDR7). No se comparan con el modelo base en otros benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor | Notas |
|---|---|---|
| Cold boot (.m3q a VRAM) | 2,35-2,45 s | Carga de copia cero en arena Blackwell |
| Vision (5 crops, 25L SigLIP-2 + conector) | 77,8 ms | FlashAttention PTX en Tensor Cores |
| Prefill LLM (762 tokens, 36L NVFP4) | 104,3 ms | ~7.300 tok/s |
| TTFT multimodal (imagen a primer token) | 182,1 ms | Extremo a extremo con 5 crops |
| Decodificacion (CUDA Graph, GEMV W4A16) | 65-68,5 tok/s | ~312 GB/s efectivos (81% del pico de 384 GB/s) |
| Precision NVFP4 vs BF16 | CosSim 0,9910-0,9955 | Pointing sub-pixel 0,7-1,1 px, mascaras limpias |

## Requisitos de hardware

- VRAM para inferencia: 5,48 GB de pesos + 576 MB de KV cache BF16 a 4K de contexto, lo que situa el pico en torno a 6,1 GB.
- GPU recomendadas: cualquier NVIDIA Blackwell con sm_120a (RTX 50 series, B100/B200). El checkpoint esta compilado para sm_120a y no funciona en arquitecturas anteriores (Ampere, Ada, Hopper) sin recompilar kernels.
- Cabe en GPUs de consumo: si, verificado en RTX 5060 Laptop con 8 GB GDDR7. Tambien deberia caber en RTX 5060 Ti, 5070, 5070 Ti, 5080 y 5090.
- Opciones de despliegue: exclusivamente el motor mc070309/molmo3-cuda (zero PyTorch, CMake + Ninja, CUDA 12.8+ / 13.x). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: TTFT multimodal de 182 ms, decodificacion de 65-68,5 tok/s, prefill a ~7.300 tok/s en RTX 5060 Laptop.
- Almacenamiento: 5,8 GB de repositorio (5.481,2 MB del binario M3Q1 mas configuracion y tokenizer).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---|---|---|---|
| Molmo3-8B-NVFP4-MXFP8-Blackwell (este) | 8,7B | 4096 | M3Q1 (NVFP4+MXFP8+BF16) | Apache-2.0 | Solo molmo3-cuda en Blackwell sm_120a |
| allenai/Molmo3-8B (base) | 8,7B | No disponible | Safetensors FP32 (~34,8 GB) | Apache-2.0 | transformers y ecosistema estandar |
| Versiones GGUF de Molmo3-8B | 8,7B | No disponible | GGUF (Q4_K_M, Q8_0, etc.) | Apache-2.0 | llama.cpp, Ollama, LM Studio |

La comparativa con modelos de la misma categoria (Qwen2.5-VL-7B, InternVL2.5-8B, Llama-3.2-11B-Vision) no esta disponible en la informacion proporcionada. La diferencia clave frente al base y a las versiones GGUF es el binario M3Q1: solo este checkpoint ofrece el arranque en 2,4 s y la ejecucion en 5,48 GB de VRAM con kernels NVFP4 nativos de Blackwell, a cambio de perder portabilidad.

## Limitaciones y advertencias

- Formato no estandar: el binario M3Q1 no es safetensors ni GGUF. No se puede cargar con transformers, vLLM, llama.cpp, Ollama ni TGI. Depende exclusivamente del motor mc070309/molmo3-cuda.
- Atadura a hardware: requiere GPU NVIDIA Blackwell con sm_120a y CUDA 12.8+ / 13.x. No funciona en Ampere, Ada ni Hopper sin recompilar los kernels PTX.
- Perdida de precision: la cuantizacion NVFP4 introduce una similitud coseno de 0,9910-0,9955 frente a BF16. Aunque el pointing se mantiene en 0,7-1,1 px, tareas que requieran precision numerica estricta pueden degradarse.
- Contexto limitado: 4096 tokens, inferior a los 32K-128K habituales en modelos multimodales de 2025-2026. A 4K el KV cache ya consume 576 MB.
- Idiomas no documentados: la model card no especifica que lenguas soporta el modelo base; no se puede asumir un rendimiento multilingue sin validacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion para este checkpoint ni para el base en la informacion disponible.
- Sesgos: no documentados en la model card. Al heredarse del base allenai/Molmo3-8B, aplican los sesgos de su dataset de entrenamiento, no descritos aqui.
- Licencia Apache-2.0: permite uso comercial, pero el autor del checkpoint no ofrece garantias sobre el binario M3Q1 ni sobre el motor de inferencia, que son contribuciones independientes de terceros.
- Madurez: el repositorio tiene 1 descarga y 0 likes en el momento de la ficha; es un artefacto experimental, no un checkpoint validado en produccion.
- Dependencia de un unico mantenedor: tanto el formato M3Q1 como el motor molmo3-cuda los mantiene el usuario mc070309, sin gobernanza de Ai2.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Friday937/Molmo3-8B-NVFP4-MXFP8-Blackwell
- Modelo base: https://huggingface.co/allenai/Molmo3-8B
- Motor de inferencia: https://github.com/mc070309/molmo3-cuda
- Kernels Blackwell: https://github.com/mc070309/blackwell-kernels
