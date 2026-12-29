# babnpx/Hy4.1-flash

## Resumen
Hy4.1-flash es un modelo multimodal de tipo Mixture-of-Experts (MoE) publicado en Hugging Face bajo el identificador `babnpx/Hy4.1-flash`, con etiquetas y model card que lo vinculan a la familia Tencent Hunyuan ("Hy") y a la licencia `tencent-hy-license`. Acepta entradas de texto e imagen y genera texto, con una ventana de contexto declarada de hasta 1M tokens (1.048.576). El repositorio pesa 440,5 GB y los metadatos del Hub informan de 220.257.630.765 parámetros en los pesos completos, coherente con la cifra de 220B totales que cita la model card.

El modelo sigue una arquitectura MoE con un backbone de lenguaje de 42 capas (1 densa y 41 MoE), atención híbrida que intercala atención dispersa (IndexPool) y atención de ventana deslizante (SWA) en proporción 1:3, y un codificador visual adaptado de SigLIP2-So400m-Patch16-Res512 conectado mediante un proyector MLP. Según la model card, activa 11,3B parámetros de texto más 0,43B de visión por token, e incorpora 63,5B parámetros de "Engram" (representaciones de bigramas y trigramas recuperadas por hash) además de un drafter DFly2.1 de 0,85B para decodificación especulativa.

Su relevancia ahora es la combinación de contexto de 1M tokens, activación reducida (12B por token) y decodificación especulativa integrada, orientada a cargas de trabajo de agentes, desarrollo frontend y "computer use". Conviene señalar que el repositorio analizado es una réplica de terceros (`babnpx`) con 0 descargas y 0 likes en el momento de la consulta, y que la model card enlaza a los repositorios oficiales de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal; backbone de 42 capas (1 densa + 41 MoE), atención híbrida dispersa + sliding-window con MLA, iHC con 4 flujos residuales, Engram (N-gram embeddings) y ViT SigLIP2 |
| Parametros totales | 220,26B en metadatos del Hub (220B según la model card). Desglose: 155,5B backbone (sin Engram, ViT ni DFly2.1), 63,5B Engram, 0,43B ViT, 0,85B DFly2.1 |
| Parametros activos | 11,3B texto + 0,43B visión por token (12B por token según la introducción) |
| Longitud de contexto | 1.048.576 tokens (1M); SWA con ventana causal de 512 tokens y selección dispersa de hasta 2.048 tokens |
| Tipos de cuantizacion | No detallados en la model card; existe una versión GGUF enlazada (AngelSlim/Hy4.1-flash-GGUF). Precisiones concretas: no disponible |
| Idiomas soportados | No disponible (el campo de idiomas del Hub no informa de valores) |
| Licencia | Tencent Hy License (`license: other`, `tencent-hy-license`) |
| Formato de pesos | safetensors (librería transformers); GGUF disponible en repo de terceros |

Otras especificaciones de la model card:

| Parametro | Valor |
|---|---|
| Capas MoE / exhaustivas | 41 MoE + 1 densa |
| Expertos enrutados por capa | 512, con 16 activados por token + 1 experto compartido |
| Dimensión latente MoE | 1.536 (expert intermediate size 1.536) |
| FFN densa (intermediate size) | 13.824 |
| Hidden size | 3.072 |
| Vocabulario | 120.832 |
| Atención | MLA; 12 capas dispersas / 30 SWA; 32 cabezas (dispersa) y 64 (SWA) |
| RoPE base | 10.000.000 (dispersa) / 10.000 (SWA) |
| Codificación posicional multimodal | MRoPE intercalado |
| Vision encoder | 27 capas, hidden 1.152, intermediate 4.304, 16 cabezas, patch 16×16, pos. emb. 128×128, merging 2×2 |
| Engram | Bigramas y trigramas; capas 1, 11, 21, 31; 8 cabezas hash por orden; vocabulario hash 10,3M por cabeza; dim. 768 (8×96) |
| Drafter DFly2.1 | 5 capas, 0,85B, reutiliza KV cache e índices dispersos del modelo objetivo |

## Arquitectura y entrenamiento
La arquitectura es un transformer MoE multimodal con tres cambios destacados frente a Hy4 según la model card: (1) atención híbrida que intercala atención dispersa (IndexPool, con agrupación de selección de hasta 2.048 tokens) y atención de ventana deslizante de 512 tokens en un patrón de 2 capas dispersas seguidas de 10 bloques de (3 SWA → 1 dispersa); (2) LatentMoE, donde los expertos enrutados operan en un espacio latente de dimensión 1.536 y cada token activa 16 de 512 expertos más uno compartido; y (3) Engram, un mecanismo de N-gram embedding que añade representaciones aprendidas de bigramas y trigramas recuperadas mediante búsquedas hash multi-cabeza en las capas 1, 11, 21 y 31, con una tabla de embeddings de 63,4B parámetros.

El backbone usa Multi-head Latent Attention (MLA) con `q_lora_rank` 1.024 y `kv_lora_rank` 512, y conexiones residuales iHC (identity Hyper-Connections) con 4 flujos. La entrada visual la procesa un codificador adaptado de SigLIP2-So400m-Patch16-Res512 (27 capas) y se inyecta al backbone mediante un proyector MLP con merging de features 2×2. Además, se incluye un drafter DFly2.1 de 5 capas y 0,85B parámetros que reutiliza la KV cache y los índices dispersos del modelo objetivo para decodificación especulativa de coste constante en contexto largo.

Respecto a los datos de entrenamiento, la model card no detalla el número de tokens, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas de alineación; sí menciona la etiqueta `instruct`. Como señal cualitativa de preentrenamiento, se publica una gráfica de bits-per-byte (BPB) en validación interna de código y agentes (menos es mejor), pero sin valores numéricos extraíbles de la información proporcionada.

## Capacidades
- Generación de texto y modelado conversacional en modo instruct.
- Aceptación nativa de entradas de imagen junto a texto (pipeline `image-text-to-text`) con generación de texto como salida.
- Razonamiento, código y matemáticas: la model card destaca mejoras en "everyday knowledge work", desarrollo frontend y "computer use", aunque no cuantifica resultados por benchmark en el texto disponible.
- Contexto largo de hasta 1M tokens, con atención dispersa y SWA para controlar el coste.
- Decodificación especulativa con el drafter DFly2.1 integrado, reutilizando KV cache e índices dispersos.
- Soporte de tool calling / function calling: no consta de forma explícita en la información disponible.
- Capacidades de agente y razonamiento multi-paso: la model card menciona casos de "computer use" y agentes, sin detalle de protocolos.
- Multilingüismo: el Hub no declara idiomas y la model card solo ofrece versiones en inglés y chino; el soporte real por idioma no está documentado.
- Compatibilidad de endpoint (`endpoints_compatible`) y API compatible con OpenAI según la sección de quickstart de la model card.
- Modo "thinking" explícito o etiquetas think: no documentado en la información disponible.

## Casos de uso
- Desarrollo frontend asistido: el modelo acepta capturas de interfaz y texto, y la model card lo orienta a frontend; puede recibir una imagen de una pantalla y código del repositorio para generar propuestas de componentes o correcciones, lo que reduce el cambio de contexto entre diseño y código.
- Agentes de "computer use": con 1M de contexto y atención dispersa, puede mantener el historial de interacciones con interfaces durante tareas largas, y reutilizar el drafter DFly2.1 para reducir latencia en más de un hito de razonamiento.
- Análisis de documentos extensos con imágenes: informes, contratos o papers con figuras y tablas de decenas o cientos de páginas caben en la ventana de 1M tokens, permitiendo preguntas sobre el conjunto completo sin trocear manualmente.
- Asistente de conocimiento corporativo con capturas y texto: atención a ticket o chat con adjuntos de imágenes, respondiendo sobre manuales o procedimientos internos con contexto de conversación largo.
- Revisión de código en pipelines de CI/CD: puede procesar diffs, logs largos y diagramas o capturas de errores para resumir fallos y proponer parches; requiere orquestación propia de llamadas a herramientas, ya que el tool calling no está documentado.
- Generación de descripciones y metadatos de contenido visual: catalogación de imágenes con etiquetas y texto largo asociado, aprovechando la entrada multimodal y la ventana de contexto para describir lotes con instrucciones consistentes.
- Análisis de trazas de agente y post-mortem: volcar trazas de hasta 1M tokens de interacciones para resumir decisiones, detectar bucles y proponer mejoras en el prompt o en la política de herramientas.
- Evaluación comparativa de modelos internos: como referencia MoE de código abierto bajo licencia Tencent Hy, útil para contrastar calidad de generación multilingüe o de código en tareas internas antes de adoptar un despliegue propio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única referencia de rendimiento en la model card es una gráfica de bits-per-byte (BPB) en validación interna de código y agentes, orientada a preentrenamiento y sin valores numéricos en el texto extraído. No hay tablas de MMLU, HumanEval, GSM8K ni comparativas con modelos similares.

## Requisitos de hardware
- VRAM estimada: con 220B parámetros totales y pesos en safetensors, la memoria bruta a punto flotante es de aproximadamente 440 GB en BF16, lo que exige nodos con 4-8 aceleradores de 80 GB. El repositorio del Hub ocupa 440,5 GB, en línea con esa estimación.
- La activación reducida (12B por token) rebaja la carga de cómputo y de activaciones, pero no la memoria de pesos. El drafter DFly2.1 añade 0,85B parámetros, un coste pequeño en memoria adicional.
- GPU recomendadas para BF16: H100/H200 de 80 o 141 GB en configuración multi-GPU (4-8 tarjetas en tensor parallel), preferiblemente con interconexión NVLink. A100 de 80 GB también sería viable en clúster con paralelismo suficiente.
- En consumer GPU: un modelo de este tamaño no cabe en RTX 4090 de 24 GB ni en GPUs de gama alta de 32-48 GB salvo con cuantizaciones agresivas y offload a CPU o disco; el resultado de rendimiento no está documentado. Existe GGUF en el repo `AngelSlim/Hy4.1-flash-GGUF`, pero no se especifican niveles de cuantización ni requisitos de memoria para GGUF.
- Opciones de despliegue: la model card documenta Transformers, API compatible con OpenAI, vLLM, SGLang, DFly2.1 para decodificación especulativa y una sección propia de cuantización. No se confirma soporte para llama.cpp ni Ollama más allá de la existencia de GGUF de terceros.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con DFly2.1 se describe como de coste constante en contexto largo, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Hy4.1-flash (repositorio `babnpx`) | 220B totales / 12B activos | 1M | Tencent Hy License | Réplica de terceros, 0 descargas |
| Hy4 (predecesor citado en la model card) | No detallado | No detallado | No detallado | Citado como referencia de comparación |
| Hy4.1-flash (oficial Tencent) | Mismas cifras | 1M | Tencent Hy License | Repo oficial enlazado en la model card |

No hay datos públicos en la información extraída para comparar con Qwen3-MoE, DeepSeek o similares, por lo que la comparativa con modelos de otros proveedores es no disponible.

## Limitaciones y advertencias
- El repositorio analizado es un mirror de terceros (`babnpx`) con 0 descargas y 0 likes; para uso en producción conviene descargar desde el repositorio oficial de Tencent enlazado en la model card, que también aporta el enlace a la licencia completa.
- La licencia Tencent Hy License no es una licencia open source estándar (campo `license: other`), por lo que las restricciones de uso comercial, redistribución y derivados deben verificarse en el texto de la licencia antes de desplegar en producto.
- El tamaño de 440 GB hace inviable su uso en infraestructura doméstica o en una única GPU; los costes de inferencia y almacenamiento son altos frente a modelos de 7B-70B.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad ni de tasa de alucinación; en tareas de resumen o análisis sobre contextos de 1M tokens, la atención dispersa puede perder información relevante de zonas no seleccionadas.
- Contexto de 1M tokens con SWA de 512 y selección dispersa de hasta 2.048 tokens: el modelo puede no atender igual de bien detalles lejanos en el contexto, sin benchmarks que cuantifiquen el fenómeno.
- Idiomas: no están declarados en los metadatos; la model card solo ofrece inglés y chino, así que no hay garantía documentada de calidad en castellano.
- Tool calling y modo de razonamiento explícito no están documentados; los pipelines que dependan de estas funciones requieren implementación y evaluación propias.
- No hay benchmarks públicos disponibles para estimar calidad en MMLU, código o matemáticas.
- La cuantización del GGUF de terceros no ha sido evaluada en la información disponible; el impacto en calidad y velocidad es desconocido.
- Fecha de creación y actualización del repositorio: 2026-12-29; al ser una publicación reciente y sin descargas, la comunidad no ha validado su comportamiento en producción.

## Enlaces
- Repositorio analizado: https://huggingface.co/babnpx/Hy4.1-flash
- Repositorio oficial en Tencent: https://huggingface.co/tencent/Hy4.1-flash
- Licencia oficial: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Web oficial del modelo: https://hy.tencent.ai/research/hy4-flash
- GitHub: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- GGUF (terceros): https://huggingface.co/AngelSlim/Hy4.1-flash-GGUF
- Model card en chino: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
