# akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 es una cuantización INT8 W8A8 del modelo Qwen4-35B-A3B-LiberShift, un build BF16 del Qwen4-35B-A3B original de Qwen al que se le ha eliminado deliberadamente la alineación de seguridad (abliterated). Lo publica el usuario akumaburn en Hugging Face y su propósito es permitir servir el modelo en GPUs de clase Ampere (SM 8.0) que no disponen de FP8 nativo, reduciendo el coste de inferencia frente al BF16 original.

El modelo conserva la arquitectura MoE del Qwen4-35B-A3B, con 35.516.301.168 parámetros totales y un diseño que combina atención dispersa, capas Gated DeltaNet, un experto compartido y una tabla n-gram de 20.000 millones de parámetros (PLE). La cuantización se aplica con SmoothQuant más GPTQ sobre los expertos enrutados, el experto compartido, las proyecciones de atención y las proyecciones de las capas DeltaNet, dejando en BF16 las partes sensibles a la precisión.

Es relevante ahora porque demuestra una receta de cuantización W8A8 para arquitecturas MoE híbridas con componentes poco convencionales (DeltaNet, atención dispersa, tabla PLE), y porque publica métricas de fidelidad (KL, acuerdo top-1) en lugar de asumir que la cuantización no degrada el modelo. El autor lo etiqueta explícitamente como artefacto de investigación sin alineación de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (qwen4_moe) con atención dispersa, Gated DeltaNet y tabla n-gram PLE |
| Parámetros totales | 35.516.301.168 |
| Parámetros activos | no disponible (MoE con 8 de 256 expertos enrutados según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 W8A8 (pesos INT8 por canal de salida simétrico, activaciones INT8 dinámicas por token); SmoothQuant + GPTQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, int-quantized), librería vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35.516 millones de parámetros totales y enrutamiento top-8 sobre 256 expertos, según la receta de cuantización descrita. Incorpora componentes híbridos: capas de atención dispersa con un indexer propio, capas Gated DeltaNet con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a/b` y `out_proj`, un experto compartido con su propia compuerta, proyecciones de residual con compuerta estilo Gemma (gated-residual o hyper-connection), una capa n-gram PLE con una tabla de 20.000 millones de parámetros y un torre de visión, además de un drafter MTP para decodificación especulativa.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Lo que sí documenta la model card es el proceso de cuantización: primero se aplica SmoothQuant con una fuerza de migración elegida por sitio (identidad, o estadísticas absmax/median-window-max con α ∈ {0.3, 0.5, 0.65, 0.8, 0.9}), evaluando el error relativo de salida INT8 sobre activaciones capturadas de 64 ventanas de 2.048 tokens (texto web, código, multilingüe y un 12,5% de prompts con plantilla de chat). Después se aplica GPTQ W8A8 con llm-compressor en pipeline secuencial, capa a capa, con 128 ventanas de 2.048 tokens disjuntas de las anteriores. Las 30.970 escalas de pesos resultantes son finitas y positivas.

La innovación técnica destacable es la selección por sitio de la fuerza de SmoothQuant, que permite mantener la identidad donde no mejora (por ejemplo, en 1.108 de los 10.240 sitios de expertos enrutados), y la preservación byte a byte de componentes críticos en BF16: `lm_head`, `embed_tokens`, routers, indexer de atención dispersa, proyecciones de residual, compuertas DeltaNet, tabla PLE, torre de visión y drafter MTP.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35.500 millones de parámetros totales.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión conservada en BF16.
- Generación de código y matemáticas: no hay benchmarks publicados en esta build, pero la arquitectura base lo soporta.
- Decodificación especulativa mediante el drafter MTP conservado del modelo fuente.
- Capacidades multilingües: no disponibles como lista explícita, aunque el dataset de calibración incluye texto multilingüe.
- Modo de razonamiento con etiquetas think: la model card menciona que las pruebas de fidelidad se hicieron con thinking desactivado, lo que implica que el modelo soporta dicho modo.
- Sin alineación de seguridad: el modelo responde a peticiones dañinas, peligrosas o ilegales que el base rechazaría.

## Casos de uso

- Investigación sobre cuantización de MoE híbridos: sirve para estudiar cómo afecta W8A8 a arquitecturas con DeltaNet, atención dispersa y tablas PLE, comparando las métricas KL y de acuerdo top-1 publicadas frente al BF16.
- Evaluación de fidelidad de cuantización: el par BF16/INT8 permite medir la degradación introducida por SmoothQuant y GPTQ en tareas concretas antes de adoptar la receta en otros modelos.
- Despliegue en GPUs Ampere sin FP8: al ser INT8 W8A8, encaja en A100, A10, L4 o RTX 3090, donde FP8 nativo no está disponible, reduciendo el coste frente al BF16.
- Servicio de inferencia multimodal en vLLM: con pipeline image-text-to-text, se puede desplegar como endpoint OpenAI-compatible para tareas de descripción de imágenes o respuesta a preguntas sobre documentos escaneados.
- Estudio de robustez y seguridad: al tener la alineación eliminada, es útil como artefacto de investigación para medir la eficacia de filtros externos y comparar el comportamiento con el modelo original.
- Pruebas de decodificación especulativa: el drafter MTP conservado permite evaluar el rendimiento de la generación especulativa en un MoE cuantizado a INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica explícitamente que los benchmarks del modelo fuente no se reejecutaron por limitaciones de presupuesto en una sola máquina.

Las únicas métricas publicadas son de fidelidad de cuantización, medidas con divergencia KL sobre WikiText-2 (64 ventanas de 512 tokens, todas las 32.768 posiciones, referencia top-2048 más cola):

| Medición | Media | Mediana | p99 | Acuerdo top-1 |
|---|---|---|---|---|
| Solo cuantización: KL(LiberShift BF16 ‖ esta build) | 0,064 | 0,023 | 0,704 | 89,5% |
| Solo plegado SmoothQuant: KL(LiberShift BF16 ‖ plegado BF16) | 0,034 | 0,011 | 0,379 | 92,1% |
| Extremo a extremo: KL(fuente original ‖ esta build) | 0,096 | 0,036 | 1,056 | 87,2% |
| Referencia: KL(fuente original ‖ LiberShift BF16) | 0,077 | 0,028 | 0,843 | 88,8% |

Primer token de respuesta en 100 prompts inocuos (`harmless_alpaca` test[:100], plantilla de chat, thinking desactivado, vocabulario completo): solo cuantización 0,157 de KL media (mediana 0,067, máximo 1,10); extremo a extremo 0,348 (mediana 0,134, máximo 2,02). El autor advierte que parte de estas cifras refleja el redondeo BF16 de 563 tensores plegados, no el error INT8 puro.

## Requisitos de hardware

- Tamaño del repo: 80,1 GB, de los cuales 41 GB corresponden a la tabla n-gram PLE en BF16, que los motores de servicio mantienen en memoria de host.
- VRAM estimada para inferencia: no disponible de forma explícita; el peso INT8 de las partes cuantizadas más los componentes BF16 conservados requiere planificación por capas, y la tabla PLE puede alojarse en RAM del sistema.
- GPUs recomendadas: clase Ampere (SM 8.0) como A100, A10, L4 o RTX 3090, que es el objetivo declarado de la cuantización; también H100 y otras arquitecturas compatibles con INT8.
- Cabe en GPU de consumo: no confirmado; por el tamaño total (80 GB de repo) no cabe en una RTX 4090 de 24 GB sin offloading de la tabla PLE y posiblemente de otras partes.
- Despliegue: vLLM (librería declarada), con builds que soporten Qwen4 MoE (imagen `vllm/vllm-openai:qwen4` o el PR de soporte Qwen4 MoE) y flags como `--trust-remote-code --language-model-only --tensor-parallel-size 1`.
- Latencia y throughput: no disponibles. El autor advierte que la build no se ha probado en vLLM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8 (esta build) | 35.516.301.168 | no disponible | INT8 W8A8 (SmoothQuant + GPTQ) | apache-2.0 | Hugging Face, vLLM |
| Qwen4-35B-A3B-LiberShift | 35.516.301.168 | no disponible | BF16 | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (Qwen) | 35.516.301.168 | no disponible | BF16 | no disponible en la información | Hugging Face |

La comparación con otras alternativas de la misma categoría (por ejemplo, otros MoE abliterated o cuantizaciones W8A8 de modelos de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir peticiones dañinas, peligrosas, ilegales o poco éticas que el base rechaza, sin moderación de contenido. El autor lo etiqueta como research-only.
- Riesgo de alucinación: no cuantificado en esta build; la model card no publica benchmarks de tareas que permitan estimarlo.
- La cuantización introduce degradación medible: KL media de 0,064 frente al BF16 del mismo build y de 0,096 frente a la fuente original, con acuerdo top-1 del 89,5% y 87,2% respectivamente.
- Parte de la degradación procede del redondeo BF16 de los 563 tensores plegados por SmoothQuant, no solo del error INT8; en un MoE top-8 de 256 expertos, cambios a nivel de redondeo alteran decisiones de enrutamiento.
- No se ha probado en vLLM: el soporte de Qwen4 en vLLM no está en una release estable y el autor lo advierte explícitamente.
- Los benchmarks de tareas del modelo fuente no se han reejecutado, por lo que no hay garantía de que se preserven.
- Idiomas soportados no documentados; la ventana de contexto no se especifica en la información disponible.
- La licencia apache-2.0 permite uso comercial según los términos, pero el propio autor limita el artefacto a investigación y declina responsabilidad; el uso en producción conlleva riesgos legales y éticos por la ausencia de alineación.
- El tamaño del repo (80,1 GB) y la tabla PLE de 41 GB condicionan el despliegue y pueden requerir memoria de host adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base BF16: https://huggingface.co/akumaburn/Qwen4-35B-A3B-LiberShift
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
