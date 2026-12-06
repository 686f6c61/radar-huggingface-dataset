# ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un conjunto de cuantizaciones GGUF no uniformes del modelo Qwen4-35B-A3B, un mixture-of-experts (MoE) disperso de 35.000 millones de parámetros (3.000 millones activos por token) desarrollado por Qwen. La cuantización la ha producido el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA), aplicando dos métodos propios: GSQ (Gumbel-Softmax Quantization) para la cuantización escalar de bajo bit y RCO (Riemannian Constrained Optimization) para asignar un tipo de cuantización distinto a cada tensor bajo una restricción exacta de tamano total.

El modelo base combina 40 capas con dos tipos de atención: 30 capas de Gated DeltaNet (atención lineal) y 10 de Qwen Sparse Attention, en un patrón repetido de tres capas lineales seguidas de una dispersa. Cada capa tiene 256 expertos enrutados (8 activos por token) más un experto compartido, y la ventana de contexto alcanza 1 millón de tokens. Adicionalmente incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros.

La relevancia de este repositorio es práctica: ofrece el modelo en cuatro tamanos que van de 2,75 a 3,50 bits por peso, con ficheros de 13,39 a 16,61 GB que caben en GPUs de consumo, manteniendo —según el autor— una calidad cercana a la del modelo sin cuantizar en benchmarks de razonamiento, conocimiento y código. Los pesos están en formato GGUF estándar y se ejecutan con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atención híbrida (Gated DeltaNet lineal + Qwen Sparse Attention) |
| Parametros totales | 35B (34,5B medidos para el bit-width; 20,48B según safetensors del repo) |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); asignación por tensor no uniforme |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 builds, cada uno en 2 ficheros); tabla n-gram en BF16 o Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un MoE disperso de 40 capas. Treinta de ellas usan Gated DeltaNet, una atención lineal con estado recurrente, y diez usan Qwen Sparse Attention; el patrón se repite en bloques de tres capas lineales seguidas de una dispersa. Cada capa contiene 256 expertos enrutados con 8 activos por token más un experto compartido, lo que da 3B parámetros activos sobre 35B totales. El modelo incluye además una tabla de embeddings n-gram de 20B parámetros que llama.cpp mantiene en memoria de sistema (no consume VRAM) y una capa MTP (multi-token prediction). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO en la información proporcionada.

La innovación de este repositorio es el pipeline de cuantización. GSQ aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits y manteniendo compatibilidad con formatos escalares como GGUF. RCO reparte los tipos de cuantización entre tensores bajo un presupuesto de tamano exacto, reformulando la restricción como una variedad riemanniana suave en el espacio de logits para optimizar directamente sobre la pérdida de la tarea. Como los expertos enrutados concentran 32,2B de los 34,5B pesos medidos, la búsqueda asigna precisión por capa (no por experto, algo que GGUF no puede expresar), por separado para las proyecciones gate/up y down. El embedding de tokens se mantiene en BF16 en todas las builds.

## Capacidades

- Generación de texto y razonamiento multi-paso, con ventana de contexto de hasta 1M tokens.
- Razonamiento matemático y conocimiento experto: el autor reporta evaluaciones en AIME25 y GPQA-Diamond.
- Generación de código: evaluado en LiveCodeBench v6.
- Modo de razonamiento extendido (thinking mode) implícito en el modelo base Qwen4, con etiquetas think.
- Predicción multi-token (capa MTP) integrada en la arquitectura.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles explícitamente; el contexto de 1M tokens y el modo de razonamiento lo hacen apto para flujos multi-paso.

## Casos de uso

- Despliegue en GPU de consumo: la build IQ2_S ocupa 11,88 GB en VRAM con `-ngl 99`, por lo que cabe en tarjetas de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) manteniendo un MoE de 35B con 3B activos.
- Asistente de código en local: con IQ3_S (15,11 GB en GPU) se puede integrar en editores o pipelines de CI/CD para generación y revisión de código, aprovechando la evaluación del autor en LiveCodeBench v6.
- Razonamiento matemático y analítico: adecuado para resolución de problemas tipo competición (AIME25) y preguntas de nivel experto (GPQA-Diamond) en entornos sin conexión.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar repositorios completos, expedientes o libros en una sola pasada, con la tabla n-gram en RAM de sistema para no consumir VRAM.
- Investigación en cuantización: los cuatro builds con distintos bpw permiten estudiar empíricamente la relación calidad-tamano de GSQ/RCO frente a cuantizaciones uniformes.
- Servicio de inferencia autoalojado: con llama.cpp se puede montar un endpoint de generación de texto en hardware modesto, dado el bajo número de parámetros activos (3B) por token.
- Experimentación con atención híbrida: útil para estudiar el comportamiento de Gated DeltaNet combinada con atención dispersa en tareas de contexto largo.

## Benchmarks y rendimiento

El autor publica gráficas comparativas del modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6, pero los valores numéricos no están incluidos en la información disponible. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada (con `-ngl 99`, según el autor): IQ2_S 11,88 GB; Q2_K_XL 12,96 GB; IQ3_XXS 14,03 GB; IQ3_S 15,11 GB. Hay que sumar 1,02 GB de embedding de tokens y el espacio de caché KV para el contexto elegido.
- La tabla n-gram (40,96 GB en BF16 o 21,76 GB en Q8_0) se carga en memoria de sistema, no en VRAM; conviene disponer de RAM suficiente.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_S con contexto amplio; RTX 4080/4070 Ti (16/12 GB) para IQ2_S o IQ3_XXS con contexto moderado; A100/H100 para contextos cercanos a 1M tokens o servicio concurrente.
- Cabe en GPU de consumo en todas las builds, con margen creciente según el tamano de VRAM.
- Despliegue: llama.cpp (soporte nativo de Qwen4), y por extensión entornos compatibles con GGUF como Ollama o LM Studio; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | Apache 2.0 | safetensors |
| Qwen4-35B-A3B GSQ-RCO IQ3_S | 35B | 3B | 1M | Apache 2.0 | GGUF 3,50 bpw |
| Qwen4-35B-A3B GSQ-RCO IQ2_S | 35B | 3B | 1M | Apache 2.0 | GGUF 2,75 bpw |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Las cuantizaciones de 2,75-3,50 bpw introducen degradación de calidad respecto al modelo base; el autor solo afirma que IQ3_XXS e IQ3_S son equivalentes "dentro del ruido", sin cifras publicadas.
- La asignación de precisión es por capa y por proyección, no por experto; GGUF no permite granularidad mayor, lo que limita la optimización fina.
- El despliegue requiere dos ficheros por build más la tabla n-gram; una configuración incorrecta de nombres o rutas impide la carga en llama.cpp.
- La tabla n-gram en BF16 ocupa 40,96 GB de RAM de sistema; en equipos con poca memoria hay que usar la versión Q8_0 (21,76 GB).
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el rendimiento en castellano antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que conviene revisar.
- El repositorio tiene 0 descargas en el momento de la consulta; es un artefacto reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- GitHub de DASLab: https://github.com/IST-DASLab
