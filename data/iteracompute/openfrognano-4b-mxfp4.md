# IteraCompute/OpenFrogNano-4B-MXFP4

## Resumen

OpenFrogNano-4B-MXFP4 es la cuantización en formato MXFP4 (compressed-tensors) del modelo multimodal Tiiny/OpenFrogNano-4B, publicada por IteraCompute. El modelo base es un Qwen3_5ForConditionalGeneration de 4B de parámetros con arquitectura híbrida de atención y codificador visual completo (model.visual.*), lo que lo convierte en un modelo image-text-to-text compacto orientado a edge AI.

La aportación de esta versión es reducir el peso de los pesos de 8,46 GiB (BF16) a 3,58 GiB (3,84 GB), un 57,7% menos, aplicando MXFP4 únicamente a 200 matrices lineales (1,76 GiB empaquetados), mientras mantiene 1,81 GiB de módulos sensibles (codificador visual, compuertas DeltaNet, embeddings y normalizaciones) en BF16/FP32 nativos. El objetivo es ejecutarlo en una GPU edge o portátil de 4-6 GB de VRAM con margen para el KV-cache.

Es relevante porque, según el autor, se trata de la primera cuantización MXFP4 en compressed-tensors de este modelo base (sin NVFP4/MXFP4/FP8 previas), con compatibilidad declarada con vLLM, además de formatos W4A4 para Blackwell y W4A16 Marlin para Ampere/Hopper. Licencia Apache-2.0 heredada del upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer híbrido con atención DeltaNet; codificador visual completo) |
| Parámetros totales | El autor indica "4B" en el nombre; recuento de parámetros no verificado |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (valor usado en la receta de vLLM; no confirmado en la model card) |
| Tipos de cuantización | MXFP4 (OCP MXFP4, E2M1, grupo 32, escala E8M0, búsqueda MSE de 3 candidatos; W4A4/W4A16); módulos sensibles en BF16/FP32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); 1 shard, 3,9 GB de tamaño de repo |

## Arquitectura y entrenamiento

El modelo base Tiiny/OpenFrogNano-4B es un Qwen3_5ForConditionalGeneration de 4B con arquitectura híbrida: atención con mecanismo DeltaNet (las compuertas in_proj_a/b, conv1d y A_log se mantienen en precisión nativa) y un codificador visual completo bajo model.visual.*. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

Esta variante de IteraCompute no reentrena el modelo: aplica una cuantización weight-only MXFP4 con compressed-tensors sobre 200 matrices lineales, dejando intactos 1,81 GiB de módulos sensibles en BF16/FP32. El proceso se verificó offline con un preflight de integridad: divisibilidad de grupos, formas de los tensores de escala, ausencia de NaN/Inf y SHA256SUMS. La reconstrucción de pesos medida contra Tiiny/OpenFrogNano-4B@6d2660ad arroja un SQNR medio de 18,974 dB (mínimo 18,64 dB; RMSE equivalente 11,25%) sobre 923 tensores de salida. No se declara decodificación especulativa ni técnicas de entrenamiento adicionales.

## Capacidades

- Generación de texto conversacional (pipeline text-generation y etiqueta conversational).
- Entrada imagen-texto: incluye codificador visual (image-text-to-text).
- Arquitectura híbrida de atención (DeltaNet) orientada a eficiencia en contextos largos.
- Multilingüe limitado: inglés y chino (en, zh).
- Compatible con despliegue en vLLM (compressed-tensors MXFP4).
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento con etiquetas think.
- No se documenta audio pese a que la model card menciona "vision/audio/state-gate/embedding" entre los módulos sensibles.

## Casos de uso

- Inferencia en portátil con GPU de 4-6 GB: el peso empaquetado de 3,58 GiB permite cargar el modelo en GPUs edge o integradas con VRAM dedicada, dejando espacio para KV-cache con --max-model-len 16384 como sugiere la receta de vLLM.
- Asistente multimodal local en escritorio: al conservar el codificador visual en BF16, el modelo puede alimentarse con capturas o imágenes junto a texto para tareas de descripción o consulta; encaja con el producto IteraBot Desktop que el autor distribuye para ejecución local-first.
- Procesamiento de documentos con imágenes en edge: clasificación o resumen de tickets, etiquetas o formularios escaneados en dispositivos con 4-6 GB, usando el formato W4A16 Marlin en Ampere/Hopper o W4A4 en Blackwell.
- Servicio de API de bajo coste: el servicio vLLM con --gpu-memory-utilization 0.90 permite servir el modelo en una sola GPU pequeña para prototipos y demos, alternativamente a la API de IteraCompute.
- Evaluación y benchmarking de cuantización MXFP4: útil para investigadores que quieran medir la degradación real de tareas frente al upstream BF16 (el autor recomienda evaluar en el hardware y workload objetivo).
- Chat bilingüe inglés-chino en entornos con recursos restringidos: soporte declarado para en y zh, adecuado para interfaces conversacionales en esos dos idiomas únicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la información disponible (el model-index del autor contiene una lista de resultados vacía). El único dato de rendimiento declarado por el autor es el SQNR de reconstrucción de pesos:

| Métrica | Upstream BF16 (Tiiny) | IteraCompute MXFP4 |
|---|---|---|
| Huella del artefacto (medida) | 8,46 GiB (9,08 GB) | 3,58 GiB (3,84 GB), -57,7% |
| Matrices lineales cuantizadas | Ninguna | 200 (1,76 GiB empaquetados) |
| Módulos protegidos en BF16/FP32 | Todo el modelo | 1,81 GiB |
| SQNR de reconstrucción | Referencia | 18,974 dB medio (mín. 18,64 dB; RMSE eq. 11,25%) |
| GPU mínima objetivo | Mayor VRAM | 1x GPU edge / portátil de 4-6 GB |

## Requisitos de hardware

- VRAM estimada: pesos empaquetados de 3,58 GiB (3,84 GB); a ello se suman activaciones y KV-cache. La receta de vLLM usa --max-model-len 16384 y --gpu-memory-utilization 0.90.
- GPU recomendadas: Blackwell para el perfil W4A4 nativo; Ampere/Hopper vía Marlin W4A16; el autor indica como objetivo una GPU edge o portátil de 4-6 GB.
- ¿Cabe en GPU consumer? Sí, según el autor, en GPUs consumer de 4-6 GB con margen para KV-cache.
- Opciones de despliegue: vLLM >= 0.8.5 (comando de ejemplo con compressed-tensors y transformers >= 4.53.0); soporte de AMD ROCm declarado; no se documenta llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/OpenFrogNano-4B-MXFP4 | 4B (familia Qwen3_5) | 16.384 tokens usados en la receta | MXFP4 compressed-tensors (W4A4/W4A16), BF16/FP32 en módulos sensibles | apache-2.0 | Hugging Face (0 descargas, 0 likes al consultar) |
| IteraCompute/OpenFrogNano-4B-NVFP4 | 4B | no disponible | NVFP4 | apache-2.0 (heredada) | Hugging Face |
| Tiiny/OpenFrogNano-4B (base) | 4B | no disponible | BF16 nativo, 8,46 GiB | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única medida publicada es el SQNR de reconstrucción del formato MXFP4.

## Limitaciones y advertencias

- No se declara ninguna evaluación de precisión de tareas frente al upstream BF16; el autor recomienda explícitamente evaluar en el hardware y workload objetivo antes de producción.
- La cuantización introduce un error de reconstrucción medible: SQNR medio 18,974 dB y RMSE equivalente del 11,25%.
- Idiomas limitados a inglés y chino; no se garantiza castellano.
- No hay evidencia de soporte de tool calling, agentes o razonamiento multi-paso, pese a que el tag de pipeline es text-generation.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado benchmarks de factualidad.
- La model card menciona módulos de audio entre los protegidos, pero la arquitectura declarada solo especifica codificador visual; no se documenta capacidad de audio real.
- Estado del repositorio muy incipiente (0 descargas y 0 likes en la información consultada) y nueva publicación; poca validación comunitaria.
- El recuento de parámetros del nombre (4B) no está verificado; no inferir VRAM a partir de él.
- La licencia Apache-2.0 es permisiva para uso comercial, pero el modelo base y los términos de los servicios del autor (API, tarifa de servicio del 8% en la pasarela de pago según la model card) son cuestión aparte.
- El stack de inferencia requiere versiones concretas de vLLM (>= 0.8.5), transformers (>= 4.53.0) y compressed-tensors; puede no funcionar en runtimes no compatibles con compressed-tensors.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/OpenFrogNano-4B-MXFP4
- Modelo base: https://huggingface.co/Tiiny/OpenFrogNano-4B
- Variante NVFP4: https://huggingface.co/IteraCompute/OpenFrogNano-4B-NVFP4
- Hub de IteraCompute: https://huggingface.co/IteraCompute
- Colección FP4/FP8 de IteraCompute: https://huggingface.co/IteraCompute/collections
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Plataforma de modelos IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Microsoft Store (IteraBot): https://apps.microsoft.com/detail/9MT45W3LQC6N
