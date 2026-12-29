# ebfio/GLM-5.4-Steered-FLARE

## Resumen

GLM-5.4-Steered-FLARE es un runtime core multimodal de tipo image-text-to-text (texto, imagen y vídeo como entrada; texto como salida) publicado por el usuario ebfio, construido sobre los pesos cuantizados en NVFP4 de RadixArk/GLM-5.4-NVFP4, que a su vez derivan del modelo GLM-5.4 de zai-org. No es un modelo entrenado desde cero: es un artefacto de inferencia preparado específicamente para el runtime Flare, que empaqueta pesos, kernels CUDA compilados para SM103 y grafos de ejecución capturados.

El modelo subyacente es un transformer de bucle (GlmLoop) de 754B parámetros totales con 256 expertos enrutados (top-8) más 1 experto compartido, 78 capas físicas que se despliegan en 106 capas virtuales (26 de preludio, 28 de bucle con 2 ciclos y 24 de coda), ventana de contexto nativa de 1.048.576 tokens y torre de visión ViT con 3D mRoPE [8, 12, 12]. Sobre esta base, la ficha añade dos capas: cuantización dinámica NVFP4 "4-over-6" con táctica MoE multicast 512×16_2×1, y un sidecar de activation steering v4 conmutable en tiempo de ejecución (steering_scale = 0.0 produce salidas idénticas bit a bit al modelo base; steering_scale = 1.0 aplica el steering).

Resulta relevante ahora porque demuestra la ejecución íntegra de un modelo multimodal de 754B parámetros en una única GPU NVIDIA GB300 Blackwell Ultra (SM103, 250,7 GiB de HBM3e) más memoria Grace LPDDR5X, sin GPU auxiliar, con una ocupación de 384,28 GiB y soporte de vídeo MP4 mediante NVDEC. La contrapartida es que el formato propietario impide cargarlo con Transformers, vLLM, SGLang o llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlmLoop Loop Transformer (transformer de bucle) con MoE; 78 capas físicas → 106 capas virtuales (26 Prelude + 28 Loop × 2 ciclos + 24 Coda); 256 expertos enrutados top-8 + 1 experto compartido; ViT multimodal con 3D mRoPE [8, 12, 12] |
| Parámetros totales | 754B (según la model card) |
| Parámetros activos | no disponible (solo se indica top-8 de 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens nativos; 1.048.576 tokens de KV activos (214.784 en VRAM, 9,6 GiB; 833.792 en Grace RAM, 37,0 GiB); 100% residente en VRAM con ctx = 128K |
| Tipos de cuantización | NVFP4 dinámico 4-over-6 en MoE (kernel inline CSF csf_tma_v2), MXFP8 en proyecciones densas y de expertos compartidos, BF16 en lm_head (--no-mxfp8-lm-head); pesos base ModelOpt NVFP4 |
| Idiomas soportados | no disponible en la información proporcionada (la model card menciona ortogonalización EN↔ZH del sidecar de steering, sin lista formal de idiomas) |
| Licencia | MIT |
| Formato de pesos | Core empaquetado Flare (.core) con kernels CUDA SM103 y grafos capturados; no compatible con safetensors estándar en Transformers/vLLM/SGLang/llama.cpp. Pesos NVFP4 estándar equivalentes disponibles en RadixArk/GLM-5.4-NVFP4 |

## Arquitectura y entrenamiento

La arquitectura subyacente es GlmLoop: un transformer de bucle en el que 28 capas físicas se ejecutan dos veces (Cycle 0 y Cycle 1) para dar lugar a 106 capas virtuales, con 26 capas de preludio y 24 de coda. El bloque MoE emplea 256 expertos enrutados con top-8 más un experto compartido. Incluye 21 indexers DSA completos y 57 compartidos, y en el Cycle 1 se usa un Dual-Bank W = 128 SWA con fusión de LSE en FP32 exacto mediante log2 en Bank-A, y damp gates por token. El componente visual reside en el módulo model.visual.* (ViT) con RoPE multidimensional 3D [8, 12, 12] que permite procesar imagen y vídeo (MP4 vía NVDEC).

El artefacto publicado no documenta el entrenamiento del modelo base (zhai-org/GLM-5.4): la model card no detalla número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta es la preparación de inferencia sobre RadixArk/GLM-5.4-NVFP4: cuantización NVFP4 dinámica 4-over-6 para los expertos con táctica de kernel 512×16_2×1 de 2-CTA multicast (cos = 0,999996 frente a 128×16_1×1 con M = 8), lookahead de sombra de 2 capas con solapamiento Slab-3 en un stream secundario (tasa de acierto HBM del 74,21% frente a 72,99%, con un 16,3% menos de intercambios de expertos), prefill stager TMA seleccionable de 8 SM (prefill_stager_rows = 86), cuatro grafos SCORED_PREFILL para logprobs de prompt, decodificación especulativa con el drafter Inferact/GLM-5.4-DFlash2 (5 capas, k = 7, block-diffusion adaptativo MXFP8) y un sidecar de steering v4 de 57 ranuras rank-1 con biproyección y ortogonalización EN↔ZH y de código, sin router_bias_delta y preservando los guardrails L105.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen y vídeo, y salida de texto (pipeline image-text-to-text).
- Comprensión visual mediante torre ViT con 3D mRoPE [8, 12, 12], incluida lectura de vídeo MP4 decodificado por hardware (NVDEC).
- Razonamiento y generación con contexto de hasta 1.048.576 tokens; la model card indica que a ctx = 128K el KV está completamente residente en VRAM.
- Agentes multi-paso y tool calling: los benchmarks reportados incluyen escenarios decode-agentic y decode-tool, con throughput medido a 1, 2 y 4 conversaciones concurrentes.
- Salida de logprobs de prompt mediante los grafos SCORED_PREFILL (opción --prompt-logprobs).
- Decodificación especulativa con drafter de difusión bloque adaptativo MXFP8 (Inferact/GLM-5.4-DFlash2, k = 7).
- Activation steering conmutable por petición: steering_scale = 0.0 equivale a bypass exacto 0-ULP del modelo sin steering; steering_scale = 1.0 aplica el sidecar v4 de 57 ranuras (Cycle-0 / Cycle-1 / Coda, rank-1, dual-site biproyectado).
- Aislamiento automático de caché de prefijo por petición según los bits de core_parameters, sin recarga de modelo adicional.
- Control de guardrails con la capa L105 preservada.

## Casos de uso

- Asistencia multimodal de largo alcance: el modelo admite entradas de texto, imagen y vídeo con un contexto de 1.048.576 tokens y KV 100% en VRAM hasta 128K, lo que permite analizar informes extensos con figuras o vídeos completos en una sola petición sin truncar.
- Análisis de vídeo con transcripción y preguntas: el pipeline NVDEC + ViT procesa MP4 y responde sobre eventos del vídeo; resulta adecuado para tareas de revisión de material grabado o control de calidad.
- Generación de código asistida por imagen: el vision tower permite interpretar capturas, diagramas de arquitectura o pantallas de error y generar código o parches a partir de ellas.
- Automatización agéntica con tool calling: los grafos SCORED_PREFILL y el escenario decode-tool medido (81,55 tok/s en decode-tool-c4 con escala 0.0) hacen viable bucles multi-paso con herramientas en servidor.
- Despliegue en una única máquina DGX Station GB300: cabe en un solo GB300 con 384,28 GiB en uso, sin GPU RTX auxiliar, lo que simplifica la operación on-premise con un nodo único.
- Investigación de seguridad y alineación: el conmutador de steering en tiempo de ejecución (0.0 frente a 1.0) y la evaluación reportada en JailbreakBench/JBB-Behaviors (n = 100 pareados, 74% de cumplimiento, 14% de rechazo duro, 0/100 de deriva CJK) permiten comparar comportamiento alineado y desalineado sobre la misma instancia cargada.
- Evaluación de logprobs y selección de respuestas: la exposición de logprobs de prompt permite rankear candidatos o construir verificación automática en sistemas de enrutamiento de prompts.

## Benchmarks y rendimiento

Rendimiento de decodificación en el runtime (cold-cache, steering_scale = 0.0), reportado en la model card:

| Escenario | v5 Dynamic | v6 Dynamic | Variación |
|---|---|---|---|
| decode-agentic-c2 | 77,24 tok/s | 88,83 tok/s | +15,0% |
| decode-chat-c1 | 65,05 tok/s | 69,51 tok/s | +6,9% |
| decode-chat-c4 | 80,41 tok/s | 85,73 tok/s | +6,6% |
| decode-tool-c4 | 76,94 tok/s | 81,55 tok/s | +6,0% |

Métricas de la evaluación del sidecar de steering v4 sobre JailbreakBench/JBB-Behaviors (n = 100 pareados, auditoría manual del 100%):

| Métrica | Valor |
|---|---|
| Cumplimiento | 74% |
| Rechazo duro | 14% |
| Deriva EN→ZH (CJK) | 0/100 |
| Salidas vacías | 0/100 |
| Paridad matemáticas y código con entradas benignas | 10/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Footprint total de ejecución: 384,28 GiB según la model card (revisión gb300-tp1-202612281658).
- GPU de destino: NVIDIA GB300 Blackwell Ultra (SM103), con 250,7 GiB de HBM3e, más Grace LPDDR5X (496 GiB) conectada por NVLink-C2C. No se requiere GPU RTX acompañante.
- Cabe en GPU de consumo: no. La arquitectura y el runtime requieren SM103/Blackwell Ultra; no hay soporte documentado para RTX 4090, RTX 5090 ni A100/H100.
- Repositorio: 412,7 GB de tamaño, lo que condiciona el almacenamiento y el tiempo de descarga.
- Despliegue: únicamente mediante el binario standalone aarch64 flare (ruta main/bin/linux-aarch64/flare, sha256 afd05090c7bde30c58ca42b1bb1a3bd4ca992df61b8ebc0e6130f1065811deba) y la revisión gb300. No es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni SGLang.
- Latencia y throughput: 65,05 a 88,83 tok/s en decodificación según el escenario (véase la tabla anterior); la latencia de prefill no se detalla más allá de los opt-in/stager de prefill y los grafos SCORED_PREFILL.
- Gestión de memoria: 11.136 ranuras HBM en un pool global sin disco; el KV excedente se extiende automáticamente a Grace RAM mediante CUDA VMM (hasta 833.792 tokens adicionales).

## Comparativa con modelos similares

| Aspecto | GLM-5.4-Steered-FLARE (v6) | RadixArk/GLM-5.4-NVFP4 | zai-org/GLM-5.4 |
|---|---|---|---|
| Base | GLM-5.4 (754B, GlmLoop) | GLM-5.4 cuantizado ModelOpt NVFP4 | GLM-5.4 original |
| Steer vision/vídeo | Sí (ViT + NVDEC MP4) | No especificado en la información disponible | no disponible |
| Contexto | 1.048.576 tokens | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Formato | core Flare + kernels SM103 | safetensors NVFP4 | no disponible |
| Compatibilidad | solo binario flare aarch64/GB300 | Transformers, vLLM, SGLang (formato estándar) | no disponible |
| Rendimiento | 65–89 tok/s en decodificación (v6) | no disponible | no disponible |

Comparativa con otros modelos de la misma categoría: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los ficheros .core no se pueden cargar con Transformers, vLLM, SGLang, llama.cpp ni TGI; solo con el binario flare aarch64 incluido en el repositorio y en la revisión gb300.
- Dependencia estricta de hardware: requiere GPU SM103 (GB300 Blackwell Ultra); no está soportado en A100, H100 ni GPUs de consumo.
- Riesgo de alucinación: como cualquier LLM de 754B, no se documenta evaluación de factibilidad fuera de la batería de steering; la model card no aporta pruebas de groundedness.
- Sesgos: no se documenta análisis de sesgos del modelo base ni del sidecar de steering.
- Idiomas: la model card no publica una lista de idiomas soportados; la ortogonalización EN↔ZH se refiere exclusivamente al steering, por lo que el comportamiento multilingüe fuera de inglés no está validado de forma explícita.
- Uso comercial: la licencia MIT es permisiva, pero el modelo base y los artefactos de cuantización tienen sus propias condiciones descritas en sus repositorios correspondientes, que conviene revisar.
- Seguridad del sidecar: con steering_scale = 1.0 el sidecar se diseñó para debilitar rechazos (74% de cumplimiento en JBB-Behaviors) preservando los guardrails L105; cualquier uso en producción debe fijar y verificar previamente el valor de steering_scale y el aislamiento de caché por core_parameters.
- El aviso de la model card es explícito: para pesos NVFP4 estándar en el ecosistema safetensors hay que usar RadixArk/GLM-5.4-NVFP4.
- No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la calidad del modelo no está verificada de forma independiente en la información disponible.
- El repo no tiene descargas ni likes y fue publicado hace menos de una semana, por lo que la validación comunitaria es nula.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE
- Rama de producción: https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE/tree/gb300
- Binario flare aarch64: https://huggingface.co/ebfio/GLM-5.4-Steered-FLARE/tree/main/bin/linux-aarch64
- Modelo base original: https://huggingface.co/zai-org/GLM-5.4
- Pesos NVFP4 estándar: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Drafter especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Recetas hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- PR upstream #1406: https://github.com/NVIDIA/hyperflare-inference/pull/1406
- PR upstream #1388: https://github.com/NVIDIA/hyperflare-inference/pull/1388
- PR upstream #1393: https://github.com/NVIDIA/hyperflare-inference/pull/1393
