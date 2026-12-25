# Lmoore78/Hy4.1-flash

## Resumen
Hy4.1-flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado originalmente por Tencent Hunyuan y redistribuido en el Hub por el usuario Lmoore78. El modelo tiene 220.257.630.765 parámetros totales según los metadatos del Hub (aproximadamente 220B, de los cuales 64B corresponden a los parámetros Engram); activa únicamente unos 12B por token (11,3B de texto y 0,43B de visión). La arquitectura consta de un backbone lingüístico de 42 capas (1 capa densa y 41 capas MoE) y un encoder visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado mediante un proyector MLP. Acepta texto e imágenes como entrada y genera texto. La ventana de contexto indicada en la model card es de 1M tokens (1.048.576), lo que lo sitúa entre los modelos multimodales de contexto más largo de la categoría abierta. Es relevante para desarrolladores porque combina un tamaño total grande con un coste de activación bajo (12B por token activo), lo que permite un despliegue más económico que un modelo denso de 220B sin perder capacidad. La identidad de la arquitectura y el etiquetado de la model card apuntan a un modelo de la familia Hy4.1 de Tencent.

Modelo multimodal de texto e imagen con backbone MoE de 42 capas, atención híbrida (Span] más ventana deslizante), LatentMoE y N-gram Embedding (Engram), además de un drafter integrado DFly2.1 de 0,85B para decodificación especulativa. El pipeline asignado es `image-text-to-text` (entrada imagen-texto, salida texto) y se sirve con la librería `transformers`.

La licencia declarada es `tencent-hy-license` (licencia personalizada de Tencent), que no es una licencia open source estándar; conviene revisarla antes de cualquier uso comercial o redistribución. El repositorio ocupa 440,5 GB, por lo que el despliegue requiere infraestructura de VRAM o almacenamiento considerable. El modelo se distribuye como instrucción/conversacional, orientado a tareas de conocimiento general, desarrollo frontend y "computer use" según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con backbone de 42 capas (1 densa + 41 MoE), atención híbrida (atención dispersa + ventana deslizante), LatentMoE y N-gram Embedding (Engram) |
| Parametros totales | 220.257.630.765 (≈220B según metadatos del Hub); desglose de la model card: 155,5B sin Engram/ViT/DFly2.1, 63,5B Engram, 0,43B ViT, 0,85B DFly2.1 |
| Parametros activos | 11,3B (texto) + 0,43B (visión) por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible en la información proporcionada (se menciona un repositorio GGUF externo, pero no se detallan formatos) |
| Idiomas soportados | No disponible (no se especifican en los metadatos) |
| Licencia | tencent-hy-license (licencia personalizada de Tencent) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El backbone lingüístico tiene 42 capas: una capa densa y 41 capas MoE, con tamaño oculto de 3.072 y vocabulario de 120.832 tokens. Las conexiones residuales usan iHC (identity Hyper-Connections) con 4 flujos. La atención se organiza en un patrón híbrido: 2 capas de atención dispersa seguidas de 10 bloques con 3 capas de ventana deslizante y 1 capa dispersa; en total hay 12 capas dispersas y 30 de ventana deslizante. La atención emplea Multi-head Latent Attention (MLA) con q_lora_rank de 1.024 y kv_lora_rank de 512, y codificación posicional MRoPE intercalada. La selección de contexto dispersa alcanza hasta 2.048 tokens mediante selección a nivel de grupo; la ventana deslizante es de 512 tokens (511 previos más el actual).

En las capas MoE hay 512 expertos enrutados por capa, 1 experto compartido y 16 expertos enrutados activados por token; los expertos operan en un espacio latente de 1.536 dimensiones. El N-gram Embedding (Engram) añade representaciones de bigramas y trigramas recuperadas mediante búsquedas hash multi-cabeza: se insertan en las capas 1, 11, 21 y 31, con 8 cabezas hash por orden, vocabulario hash de 10,3M por cabeza y dimensión de 768 por orden (8 cabezas × 96). La tabla de embedding Engram suma 63,4B de parámetros. El encoder visual tiene 27 capas, tamaño oculto 1.152, tamaño intermedio 4.304 y 16 cabezas de atención, con parches de 16×16 y fusión de features 2×2. Además, el modelo incluye un drafter DFly2.1 de 5 capas y 0,85B de parámetros que reutiliza la KV cache y los índices dispersos del modelo objetivo para decodificación especulativa.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card menciona gráficos (BPB de validación interna en código y agentes) pero no los valores numéricos.

## Capacidades
- Generación de texto e imágenes como entrada (pipeline image-text-to-text): admite instrucciones con imágenes y devuelve texto.
- Razonamiento multimodal y conversacional multi-turno.
- Ventana de contexto de hasta 1M tokens, orientada a tareas de contexto largo.
- Capacidad de "computer use" según la model card (sección Key Improvements).
- Desarrollo frontend y conocimiento general ("everyday knowledge work").
- Decodificación especulativa integrada mediante el drafter DFly2.1 (0,85B) para reducir latencia en contexto largo.
- Soporte de despliegue con API compatible OpenAI, vLLM y SGLang según las secciones de Quickstart y Deployment.
- Ajuste fino (sección Finetuning en la model card).
- No se documenta explícitamente soporte de tool calling/función calling, agentes multi-paso ni un modo de razonamiento con etiquetas think; no disponible en la información proporcionada.

## Casos de uso
- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos de productos junto con texto y mantener conversaciones con contexto muy largo gracias a su ventana de 1M tokens, lo que permite incluir el historial completo o documentación de referencia sin truncar.
- Desarrollo frontend asistido: la model card destaca mejoras en desarrollo frontend; un desarrollador puede pedirle que analice una captura de una interfaz y genere o corrija código HTML/CSS/JS, integrándolo en un flujo de revisión.
- Análisis de documentación técnica extensa: con 1M de tokens de contexto se pueden cargar manuales, repositorios o informes completos y hacer preguntas cruzadas sobre ellos, útil para investigación y soporte interno.
- Automatización de tareas de escritorio ("computer use"): el modelo recibe capturas de pantalla y devuelve instrucciones o acciones de texto; puede servir como motor de agente de automatización en pipelines controlados.
- Extracción de información de imágenes y documentos: extraer texto, tablas o datos estructurados de capturas, formularios o diagramas y devolverlos en JSON, aprovechando el encoder visual SigLIP2 adaptado.
- Asistente de código con soporte visual: revisar diagramas de arquitectura o capturas de errores y proponer parches de código; encaja en herramientas internas de revisión de código.
- Generación de contenido con contexto largo: redactar resúmenes o análisis de corpus extensos (transcripciones, logs) en una sola pasada sin particionado.
- Evaluación en investigación: por su arquitectura híbrida (atención dispersa + ventana deslizante, LatentMoE, Engram), es un objeto de estudio para quienes investigan MoE y atención eficiente a larga distancia.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona una gráfica de bits-per-byte (BPB) en validación interna de código y agentes, pero no se incluyen los valores ni comparativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no se especifica en la información. Con 220B parámetros totales y pesos en safetensors, el repositorio ocupa 440,5 GB; en BF16 la inferencia completa requeriría del orden de 440 GB o más de VRAM/almacenamiento, aunque el coste de activación es de 12B por token.
- GPU recomendadas: no se indican en la model card. Por tamaño total, el despliegue completo no encaja en GPUs de consumo; encaja en configuraciones multi-GPU tipo H100/A100. No se confirma compatibilidad con RTX 4090 en este documento.
- Cabe en consumer GPU: no disponible para el modelo completo en alta precisión. Existe un repositorio GGUF externo (AngelSlim/Hy4.1-flash-GGUF) que sugiere cuantización para despliegue más ligero, pero no se detallan tamaños ni el modelo mínimo de GPU.
- Opciones de despliegue: transformers, API compatible con OpenAI, vLLM y SGLang (según la model card). También se referencia GGUF.
- Latencia y throughput estimados: no disponibles. La model card indica que el drafter DFly2.1 reduce el coste de la decodificación especulativa en contexto largo.

## Comparativa con modelos similares
No hay datos de rendimiento ni alternativas directamente comparables en la información proporcionada; se indica "no disponible" para la comparación de benchmarks con modelos de la misma categoría.

| Modelo | Parametros | Activos | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Hy4.1-flash (esta ficha) | 220B (incl. 64B Engram) | 12B | 1M | tencent-hy-license | No disponible |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Licencia personalizada: la licencia tencent-hy-license no es una licencia open source estándar; es necesario revisar sus términos antes de uso comercial o redistribución (enlace en la model card).
- Idiomas: no se especifican los idiomas soportados; no se garantiza calidad fuera del ámbito del modelo original.
- Riesgo de alucinación: no se documentan evaluaciones de fiabilidad ni tasas de alucinación; el modelo es un instruct/conversacional de propósito general, por lo que conviene validar salidas en producción.
- Sesgos: no se documentan análisis de sesgos.
- Contexto: aunque la ventana es de 1M tokens, la atención dispersa selecciona hasta 2.048 tokens y la ventana deslizante es de 512 tokens; la atención efectiva sobre el contexto largo no equivale a atención completa, y la calidad en los extremos del contexto no está documentada.
- Despliegue: el tamaño del repo (440,5 GB) exige infraestructura de almacenamiento y VRAM importante; los requisitos mínimos no están documentados.
- Modelo redistribuido: el repositorio Lmoore78/Hy4.1-flash es una copia de un modelo Tencent (la model card apunta a https://huggingface.co/tencent/Hy4.1-flash como fuente del modelo y la licencia); la procedencia y vigencia de la distribución de terceros conviene verificarlas.
- Sin benchmarks públicos en la información disponible: no hay evidencia numérica para comparar con otros modelos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Lmoore78/Hy4.1-flash
- Repositorio de referencia Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Web oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- GGUF (repositorio externo): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
