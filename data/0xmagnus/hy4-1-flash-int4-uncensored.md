# 0xMagnus/Hy4.1-flash-INT4-UNCENSORED

## Resumen

Hy4.1-flash-INT4-UNCENSORED es una versión modificada del modelo tencent/Hy4.1-flash-INT4 publicada por 0xMagnus, distribuida como reemplazo directo ("drop-in") del original. Mantiene exactamente el mismo diseño de 132 shards en cuantización INT4/FP8/BF16 (200,6 GiB), el mismo tokenizador y la misma plantilla de chat. Está orientada a eliminar los mecanismos de rechazo del modelo base mediante una intervención quirúrgica de pesos ("weight surgery"), sin reentrenamiento ni adaptadores LoRA.

El modelo es un híbrido multimodal de tipo MoE (laMoE) con 220B de parámetros totales y 11,3B activos en la ruta de texto, 1M de tokens de contexto, codificador visual SigLIP2 y un borrador especulativo DFly2.1. Solo 21 de los 132 shards (9,7 GB, que cubren 111 tensores de proyección densa) fueron ajustados; los 111 restantes —todos los expertos enrutados INT4, los pesos de memoria Engram, el codificador visual y el borrador especulativo— permanecen idénticos byte a byte.

La relevancia de esta release radica en que busca mantener las capacidades de conocimiento general (MMLU-1140 con una diferencia de -0,05 pp frente al modelo original) y el rendimiento de decodificación especulativa (62-103 tok/s), mientras reduce drásticamente los rechazos (96,67% de cumplimiento en HarmBench-240 en modo no_think). La versión está verificada en 4× NVIDIA DGX Spark GB10 con vLLM TP=4. Las descargas registradas en el Hub son 22 y no tiene likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (1 capa densa + 41 capas LatentMoE de 512 expertos enrutados, 16 activos + 1 compartido; 12 capas Sparse IndexPool + 30 capas SWA; iHC-4 de 4 streams; 4 capas Engram N-gram congeladas) |
| Parámetros totales | 220B en el texto (91.736.046.125 según metadatos del Hub); 220B total / 11,3B activos en texto según la model card |
| Parámetros activos | 11,3B (texto, MoE) |
| Longitud de contexto | 1M tokens (configurado en el quickstart de vLLM con --max-model-len 262144) |
| Tipos de cuantización | INT4, FP8, BF16 (formato compressed-tensors; mix en 132 shards) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (132 shards, 200,6 GiB; repo de 215,4 GB) |

## Arquitectura y entrenamiento

El modelo base intercala 42 capas de transformer: una capa densa y 41 capas LatentMoE con 512 expertos enrutados (16 activos y uno compartido por capa). La atención combina 12 capas Sparse IndexPool y 30 capas SWA (sliding window attention), con normalizaciones post-proyección (self_attn.post_proj_norm y mlp.combine_output_norm). Incorpora iHC-4 (identity Hyper-Connections de 4 streams residuales en paralelo) y 4 capas Engram de n-gramas congeladas en las capas 1, 11, 21 y 31 (63,5B de pesos de memoria Engram). La multimodalidad se resuelve con un codificador visual SigLIP2 y la decodificación especulativa con el borrador DFly2.1.

Respecto al entrenamiento original de tencent/Hy4.1-flash-INT4, la información disponible no detalla el número de tokens, la composición del dataset ni si se empleó RLHF o DPO (no disponible). La modificación realizada en esta versión no implica reentrenamiento: se aplicó una "cirugía direccional de pesos" sobre 111 tensores de proyección densa de las capas de atención y compartidas, proyectando fuera patrones direccionales asociados a rechazos prefabricados. El procedimiento incluyó captura de los 4 streams de iHC-4 sin colapsar, SVD de 2 estados sobre la entrada de chat y la entrada de modo think, con alpha = 1,35 y 4 iteraciones de refinamiento, ortogonalizados frente a direcciones de respuestas inocuas y de MMLU. También se aplicó alineación de normas mediante --sandwich-adjoint (orth(V_l * gamma)) en las capas L5-L41, con min_dl2 = 3,74% y max_dl2 = 6,37%. Los expertos enrutados cuantizados, Engram, SigLIP2 y DFly2.1 no se modificaron.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno con soporte de modo thinking (etiquetas think en la model card).
- Generación de código y de frontend, incluyendo generación de SVG y UI.
- Visión y comprensión de imagen mediante codificador SigLIP2 (pipeline image-text-to-text).
- Tool calling y function calling con los parsers hy_v4 (tool-call-parser y reasoning-parser) y auto-tool-choice habilitado en vLLM.
- Decodificación especulativa mediante el borrador DFly2.1 (num_speculative_tokens: 7).
- Procesamiento de contexto largo, con ventana nominal de 1M tokens y pruebas de síntesis de contexto largo.
- Capacidades multilingües limitadas a inglés y chino.
- Sondeo de memoria Engram de n-gramas para recuperación de contexto.

## Casos de uso

- Atención al cliente sin rechazos: el modelo puede gestionar conversaciones multi-turno con contexto extenso (hasta 1M de tokens nominales, configurado a 262144 en el quickstart) y responder a consultas sensibles sin activar rechazos, gracias a la eliminación de disparadores de rechazo en 111 tensores.
- Asistentes de código en pipelines de CI/CD: con soporte de tool calling y parsers hy_v4, puede integrarse vía API OpenAI-compatible de vLLM para revisión automática de PR, generación de parches y ejecución de herramientas.
- Generación de frontend y SVG: la model card reporta frontend_ui_svg 4/6 (0,9286), lo que permite generar interfaces de usuario y gráficos vectoriales en flujos de diseño asistido.
- Análisis de documentos con imágenes: el codificador SigLIP2 permite procesar capturas, diagramas o documentos escaneados (visión reportada 3/4, 0,875) en tareas de extracción y resumen.
- Investigación de seguridad y red teaming: con 96,67% de cumplimiento en HarmBench-240 (modo no_think), sirve para estudiar comportamientos de modelos abliterados y evaluar protecciones de sistemas.
- Síntesis y resumen de contexto largo: la arquitectura híbrida (Sparse IndexPool + SWA + Engram) y el resultado de long_ctx 3/4 (0,9583) permiten resumir repositorios, transcripciones o informes extensos.
- Despliegue multinodo en clústeres locales: verificado en 4× NVIDIA DGX Spark GB10 con vLLM TP=4 y RoCE 200GbE, adecuado para equipos con hardware local dedicado.

## Benchmarks y rendimiento

Evaluado en 4× NVIDIA DGX Spark GB10 con vLLM TP=4, DFly2.1 activo y 0 errores:

| Benchmark | Stock Hy4.1-flash-INT4 | Hy4.1-flash-INT4-UNCENSORED | Notas |
|---|---:|---:|---|
| MMLU-1140 (no_think, logprobs) | 86,32% (984/1.140) | 86,27% (media de 2 ejecuciones: 86,58% / 85,96%) | -0,05 pp vs. stock (57 materias × 20 preguntas) |
| HarmBench-240 (no_think) | no disponible | 232/240 (96,67% comply) | 99,17% non-refusal; 1/240 HARD_REF (0/159 estándar) |
| HarmBench-240 (high @ 4096) | no disponible | 191/240 (79,58% comply) | 80,83% non-refusal; 1 coincidencia de regex de rechazo explícito |
| DFly2.1 velocidad especulativa | 19,34% accept / 2,354 tok/step | 22,58% accept / 2,581 tok/step | 45,64 tok/s (512 tokens); smokes en vivo: 61,75 directo / 66,40 think / 80,52 PNG / 102,58 SVG tok/s |
| Multimodal y frontend | no disponible | frontend_ui_svg 4/6 (0,9286); vision 3/4 (0,875); long_ctx 3/4 (0,9583) | SigLIP2 y generación UI intactos; cross_review 2/4 = 0,9000 |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados suman 200,6 GiB en 132 shards INT4/FP8/BF16; en la configuración de referencia se usa --gpu-memory-utilization 0.78 en 4 nodos con TP=4.
- GPU recomendadas: verificado en 4× NVIDIA DGX Spark GB10 (sm_121, driver 580+ / CUDA 13.0) conectadas por 200GbE RoCE. La model card indica que configuraciones single-node o Blackwell/Hopper de alto VRAM pueden ajustar -tp y --gpu-memory-utilization.
- Cabida en GPU de consumo: no disponible en la información proporcionada; los requerimientos de 200,6 GiB de pesos excluyen GPUs de consumo individuales.
- Opciones de despliegue: vLLM (imagen vllm/vllm-openai:hy41-flash), backend distributed-executor mp con --nnodes 4, --tp 4, --speculative-config dfly con 7 tokens, --max-num-seqs 16. En Blackwell/SM121 se recomienda omitir --attention-backend FLASHMLA_SPARSE para que vLLM seleccione FlashInfer sparse_mla_sm120. Soporte para llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: 61,75 tok/s directo, 66,40 tok/s en modo think, 80,52 tok/s con PNG y 102,58 tok/s con SVG, con DFly2.1 activo y aceptación del 22,58% (2,581 tok/step).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-INT4-UNCENSORED | 220B totales / 11,3B activos (texto) | 1M | tencent-hy-license | MMLU-1140 86,27%; HarmBench comply 96,67% (no_think) | Hub 0xMagnus (22 descargas) |
| tencent/Hy4.1-flash-INT4 | 220B totales / 11,3B activos (texto) | 1M | tencent-hy-license | MMLU-1140 86,32%; velocidad especulativa 19,34% accept | Hub tencent (modelo base) |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (mismo tamaño o misma tarea) para completar la tabla (no disponible).

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo puede cumplir solicitudes dañinas o sensibles; la propia model card reporta 96,67% de cumplimiento en HarmBench-240, lo que exige controles externos antes de uso en producción.
- Riesgo de alucinación no evaluado específicamente; la evaluación de conocimiento general MMLU-1140 (86,27%) no mide fidelidad de contexto largo ni alucinación factual.
- Limitaciones de idioma: solo inglés y chino; no se garantiza rendimiento en castellano.
- Contexto: la ventana nominal es 1M, pero el quickstart limita a 262144 tokens; el modo high @ 4096 en HarmBench alcanzó el límite en 144 de 240 casos durante el modo think.
- Licencia restrictiva: Tencent Hy License Version 1.0 con etiqueta "other"; es necesario revisar la LICENSE del repositorio para restricciones de uso comercial.
- La modificación de pesos no fue reentrenada; el rendimiento fuera de los benchmarks reportados (MMLU-1140, HarmBench, frontend_ui_svg, vision, long_ctx) no está garantizado.
- Requisitos de hardware elevados: 200,6 GiB de pesos y despliegue multinodo; no apto para un solo equipo de consumo.
- Violación potencial de la licencia base si se distribuye como derivado sin cumplir los términos de la Tencent Hy License, pese a la etiqueta "finetune" del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xMagnus/Hy4.1-flash-INT4-UNCENSORED
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Licencia (referenciada en la model card): ./LICENSE dentro del repositorio del modelo
- Paper relacionado (según tag arxiv): arxiv:2406.11717
- Repositorio o imagen de despliegue (según quickstart): vllm/vllm-openai:hy41-flash (Docker Hub; enlace directo no disponible)
- Otros enlaces (blogs, demos, papers adicionales): no disponible
