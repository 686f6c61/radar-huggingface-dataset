# intel-ai/Qwen3.5-397B-A17B-NVFP4-E5M3-AutoRound

## Resumen

Qwen3.5-397B-A17B-NVFP4-E5M3-AutoRound es una versión cuantificada en NVFP4 con escalas de bloque UE5M3 del modelo multimodal Qwen/Qwen3.5-397B-A17B, producida por Intel con la herramienta auto-round (v0.18.0, receta RTN) y exportada en formato compressed-tensors (`nvfp4-e5m3-pack-quantized`). El modelo base es un MoE causal híbrido con codificador de visión de 397.000 millones de parámetros totales y 17.000 millones activos, con 60 capas y contexto nativo de 262.144 tokens.

La cuantificación reduce el checkpoint de 792 GB en BF16 a 234 GB, aplicando FP4 E2M1 con `group_size=16` únicamente a las proyecciones de los 512 expertos enrutados de las 60 capas (92.160 capas lineales); el resto del modelo permanece en BF16. La particularidad del formato es que las escalas de bloque se almacenan como UE5M3 (5 bits de exponente, 3 de mantisa, U8) sin escalas globales por tensor, lo que lo diferencia del NVFP4 estándar y exige el plugin `vllm-qdq-plugin` para servirse en vLLM.

El interés inmediato para el blog radica en que permite desplegar un modelo de 397B en 8 GPU con memoria de 85 GB (RTX 6000D, sm120) mediante tensor parallelism 8, algo inviable con el checkpoint BF16. Su licencia Apache 2.0 y la disponibilidad de la receta de cuantización abierta facilitan la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model híbrido MoE con codificador de visión (Qwen3.5: 45 capas Gated DeltaNet / linear_attention + 15 capas Gated Attention / full_attention, atención completa cada 4 capas) |
| Parametros totales | 397.000 millones (modelo base) |
| Parametros activos | 17.000 millones |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings=262144`) |
| Tipos de cuantizacion | NVFP4_E5M3 (pesos y activaciones FP4 E2M1, `group_size=16`, escalas de bloque UE5M3 en U8, sin escalas globales); caché KV estática en FP8 E4M3; resto del modelo en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (48 shards + `model_extra_tensors.safetensors`, 187.154 tensores, 234 GB); esquema compressed-tensors `nvfp4-e5m3-pack-quantized` |
| Dim. oculta / cabezas | 4096 / 32 cabezas de atención, 2 KV heads, head dim 256 |
| Vocabulario | 248.320 tokens |
| Expertos MoE | 512 expertos enrutados, top-10 routing, `moe_intermediate_size=1024`, experto compartido con `intermediate_size=1024` |
| Capas MTP | 1 capa MTP (tensores en `model_extra_tensors.safetensors`) |
| Torre de vision | 27 capas (mantenida en BF16) |
| Alcance de la cuantizacion | 92.160 capas Linear: `mlp.experts.{0..511}.{gate_proj,up_proj,down_proj}` en las 60 capas del decoder |

## Arquitectura y entrenamiento

El modelo base combina atención lineal (Gated DeltaNet) en 45 de las 60 capas con atención completa de tipo Gated Attention cada cuarta capa (15 capas), lo que reduce el coste cuadrático del contexto largo mientras preserva capacidad de recuperación en atención completa. El bloque MoE utiliza 512 expertos enrutados con routing top-10, tamaño intermedio por experto de 1024 y un experto compartido de 1024, sobre una dimensión oculta de 4096 y vocabulario de 248.320 tokens. Incorpora además una capa MTP (multi-token prediction) y una torre de visión de 27 capas, por lo que el pipeline declarado es `image-text-to-text`.

Sobre el modelo base, Intel aplica cuantización NVFP4 mediante auto-round 0.18.0 con receta RTN (round-to-nearest), usando `--disable_model_free`, y exporta el resultado en compressed-tensors con formato `nvfp4-e5m3-pack-quantized`. El ámbito replicado es el de nvidia/Qwen3.5-397B-A17B-NVFP4: solo se cuantizan las proyecciones de los expertos enrutados, mientras quedan en BF16 `lm_head`, `embed_tokens`, la torre de visión, los módulos de atención lineal, las proyecciones de atención completa, el experto compartido, el router, las normas y los tensores de la capa MTP. Las activaciones se cuantizan dinámicamente con escalas locales por grupo (`input_activations.dynamic="local"`, observer `minmax`), y la caché KV se fija a FP8 E4M3 estático por tensor con `k_scale`/`v_scale` FP32 en las 15 capas de atención completa. No se dispone de detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 262.144 tokens nativos.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de visión de 27 capas en BF16.
- Razonamiento multi-paso y despliegue en modo agente (soporte declarado en la model card mediante laatención lineal y el contexto largo; el soporte explícito de tool/function calling no se detalla en la información disponible).
- Codificación y matemáticas: no se proporcionan benchmarks ni evaluaciones que confirmen el rendimiento en estas tareas.
- Capacidad multimodal con formato conversacional (`conversational`).
- Capa MTP para decodificación especulativa / predicción multi-token.
- Despliegue compatible con transformers y con endpoints (tag `endpoints_compatible`).
- Idiomas: no disponibles (la model card no lista idiomas soportados).

## Casos de uso

- Atención al cliente automatizada y agentes conversacionales: el contexto nativo de 262.144 tokens permite mantener historiales multi-turno extensos con documentos adjuntos, y la cuantización NVFP4 reduce el coste por usuario servido frente al checkpoint BF16.
- Análisis de documentos extensos y elaboración de informes largos: la combinación de atención lineal en 45 capas y atención completa cada 4 capas gestiona entradas de hasta 262k tokens sin el coste cuadrático completo, adecuado para contratos, expedientes o bases de conocimiento completas.
- Análisis de imagen y texto combinados: el codificador de visión permite extraer información de capturas, figuras o PDF renderizado y responder preguntas sobre ellos en el mismo modelo, evitando pipelines separados de OCR + LLM.
- Despliegue de un modelo MoE de 397B en clúster retail de 8 GPU: el checkpoint de 234 GB cabe en 8 × NVIDIA RTX 6000D de 85 GB con tensor parallelism 8, lo que habilita pruebas de concepto de modelos de escala frontier en instalaciones sin A100/H100.
- Generación de código asistida en entornos de desarrollo: el tamaño de 17B parámetros activos por token mantiene un coste de inferencia contenido por llamada, aunque no hay benchmarks públicos que confirmen rendimiento en código en la información disponible.
- Evaluación de técnicas de cuantización en investigación: el formato NVFP4_E5M3 con escalas UE5M3 sin escalas globales supone un caso de estudio reproducible (auto-round + compressed-tensors + vllm-qdq-plugin) para medir impacto de cuantización frente al BF16 original.
- Sistemas de recuperación aumentada (RAG) de gran escala: la ventana de 262k tokens permite insertar muchos fragmentos recuperados sin descomponer artificialmente el contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 234 GB en disco (48 shards + tensores extra). Para inferencia en BF16 completo del modelo base se necesitarían ~792 GB, por lo que la cuantización NVFP4-E5M3 es necesaria para desplegar en hardware de consumo o retail.
- Hardware de referencia de la model card: 8 × NVIDIA RTX 6000D (85.651 MiB por GPU, compute capability 12.0 / sm120) con tensor parallelism 8. La model card indica que las rutas CuTe del plugin vllm-qdq-plugin requieren `nvidia-cutlass-dsl>=4.6.0`.
- Cabe en GPU consumer: no en una sola GPU; en un nodo de 8 GPU de gama retail con ~80 GB por GPU, sí (según la configuración probada).
- Opciones de despliegue: vLLM (obligatorio `vllm-qdq-plugin`, versión 0.35.0rc1.dev1011+g0a35d3d8c en el entorno probado) con backend FlashInfer (`VLLM_ATTENTION_BACKEND=FLASHINFER`, `VLLM_FLASHINFER_DISABLE_Q_QUANTIZATION=1`), `--kv-cache-dtype fp8`, `--tensor-parallel-size 8`, `--max-model-len 131072`, `--gpu-memory-utilization 0.9`. transformers 5.27.1 y compressed-tensors 0.20.1 en el entorno probado. No se menciona soporte probado en llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible (la model card no publica cifras; solo indica la configuración de despliegue).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato cuantizado | Notas |
|---|---|---|---|---|---|
| intel-ai/Qwen3.5-397B-A17B-NVFP4-E5M3-AutoRound | 397B totales / 17B activos | 262.144 | Apache 2.0 | NVFP4 E2M1 + escalas UE5M3, grupo 16; KV FP8 | Cuantizado por Intel con auto-round (RTN), 234 GB |
| nvidia/Qwen3.5-397B-A17B-NVFP4 | 397B / 17B activos | 262.144 | Apache 2.0 (heredada del base) | NVFP4 estándar | Mismo ámbito de cuantización (solo expertos enrutados); escalas distintas |
| Qwen/Qwen3.5-397B-A17B (base BF16) | 397B / 17B activos | 262.144 | Apache 2.0 | BF16 | 792 GB, 94 shards; referencia sin cuantizar |

No se dispone de datos de benchmarks para construir una comparativa de rendimiento entre los tres.

## Limitaciones y advertencias

- Stock vLLM no reconoce `nvfp4-e5m3-pack-quantized`: es obligatorio instalar y habilitar `vllm-qdq-plugin` (desde `benchmark/vllm-qdq-plugin` en intel/neural-compressor) y no bloquear plugins con `VLLM_PLUGINS=""`.
- El formato NVFP4_E5M3 no tiene `weight_global_scale` ni `input_global_scale`; no es intercambiable con checkpoints NVFP4 estándar y puede no funcionar con kernels/rutas de vLLM preparadas para NVFP4 estándar.
- Solo se cuantizan las proyecciones de los expertos enrutados; el resto del modelo permanece en BF16, por lo que el ahorro de memoria es parcial y la cuantización no reduce el coste de las capas de atención ni de la torre de visión.
- El checkpoint sigue siendo de 234 GB: requiere memoria distribuida en varios nodos o 8 GPU de gama alta; no es ejecutable en una única GPU consumer (por ejemplo, RTX 4090).
- Riesgo de degradación de calidad por cuantización FP4 con escalas UE5M3: la model card no aporta benchmarks que cuantifiquen la pérdida de precisión frente al BF16; conviene evaluar en tareas propias antes de producción.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala: no se ha publicado información al respecto para esta versión cuantizada.
- Idioma de soporte: no disponible; no conviene asumir cobertura específica del español sin verificación.
- Licencia: Apache 2.0, con la recomendación de seguir la licencia del modelo original (que en la información disponible figura igualmente como Apache 2.0); los términos exactos de auto-round y de los datos de entrenamiento del base no se detallan en la información proporcionada.
- Entorno probado muy concreto (vLLM 0.35.0rc1.dev1011+g0a35d3d8c, PyTorch 2.14.0+cu130, transformers 5.27.1, compressed-tensors 0.20.1, sm120): otras combinaciones o generaciones anteriores de GPU pueden no soportar el plugin.
- La model card está truncada en la sección de salida de carga de vLLM (solo se muestran las primeras líneas del log de las 60 capas MoE); no se dispone de información de verificación completa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/intel-ai/Qwen3.5-397B-A17B-NVFP4-E5M3-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B
- Versión NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.5-397B-A17B-NVFP4
- Repositorio auto-round (Intel): https://github.com/intel/auto-round
- Repositorio neural-compressor (fuente de `vllm-qdq-plugin`): https://github.com/intel/neural-compressor
- Paper de referencia del método (arXiv 2309.05516): https://arxiv.org/abs/2309.05516
