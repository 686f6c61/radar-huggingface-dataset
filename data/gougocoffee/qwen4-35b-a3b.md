# gougocoffee/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo fundacional multimodal (lenguaje causal con codificador de visión) publicado en el Hub por el usuario gougocoffee, que redistribuye los pesos en formato Transformers del modelo post-entrenado de la serie abierta Qwen4. El modelo combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, a los que se suman 20.000 millones de parámetros en embeddings de n-gramas y 2.000 millones en un módulo de predicción multi-token (MTP).

Su rasgo más distintivo es una ventana de contexto nativa de 1.048.576 tokens, habilitada por la combinación de atención lineal y dispersa, con una huella de caché reducida. El modelo está orientado a tareas agénticas de horizonte largo, trabajo profesional con herramientas, generación de código y entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y eficiencia de tokens mediante razonamiento más conciso.

La relevancia actual radica en que se trata de la primera iteración abierta de la familia Qwen4 tras el lanzamiento de Qwen4-Max, publicada bajo licencia Apache 2.0 y con compatibilidad declarada con Transformers, vLLM, SGLang y TokenSpeed, lo que permite despliegue autoalojado en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con codificador de visión |
| Parametros totales | 35B (más 20B de embeddings de n-gramas y 2B de MTP; 56.823.261.843 en metadatos de pesos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); repositorio de 113,7 GB |

Detalles arquitectónicos adicionales: dimensión oculta de 2048, 248.320 tokens de embedding (con padding), 10.000.000 de n-gramas (bigramas y trigramas en la capa 2), 40 capas, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK (dimensión 128), Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimensión 256, RoPE 64, indexador MQA con 4 cabezas Q y 1 clave compartida de dimensión 128, presupuesto de 512 bloques o 2048 tokens), MoE con 256 expertos (8 enrutados + 1 compartido, dimensión intermedia 512) y residual con compuerta de 4 ramas y rango de cuello de botella 256.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4, que alterna bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Qwen Sparse Attention dentro de un patrón repetido de 10 segmentos de cuatro capas cada uno (tres bloques lineales seguidos de uno disperso). Cada bloque se acompaña de una capa MoE de 256 expertos con 8 expertos enrutados y uno compartido. La atención dispersa emplea un indexador MQA que selecciona un presupuesto de 512 bloques (2048 tokens) por consulta, lo que reduce el coste computacional en secuencias largas. La integración de embeddings de n-gramas (bigramas y trigramas en la capa 2) mejora la calidad sin incrementar el cómputo ni la memoria del acelerador.

El módulo MTP (predicción multi-token) consta de una capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. El modelo pasa por etapas de preentrenamiento y postentrenamiento. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en contexto de hasta 1.048.576 tokens.
- Comprensión de imágenes y texto (pipeline image-text-to-text, con codificador de visión integrado).
- Capacidades agénticas de horizonte largo: ejecución sostenida de tareas con múltiples pasos e interacción con herramientas.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con software y herramientas profesionales.
- Gestión de flujos de trabajo de conocimiento profesional (benchmark propio Work360).
- Eficiencia de tokens: razonamiento más breve y niveles de esfuerzo (effort levels) mejor separados, con menor número de rondas de interacción.
- Decodificación acelerada mediante el módulo MTP de 1 capa.
- Compatibilidad con herramientas de servicio como vLLM, SGLang y TokenSpeed, y con la API gestionada Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte explícito de tool calling o function calling: no detallado en la información disponible.

## Casos de uso

- **Agentes autónomos de larga duración**: el modelo puede mantener tareas de múltiples pasos durante horas o días gracias a su contexto de 1M tokens y a su entrenamiento orientado a horizonte largo, lo que reduce la pérdida de estado intermedio en flujos complejos.
- **Asistentes de programación con contexto de repositorio completo**: con 1.048.576 tokens nativos, el modelo puede cargar ficheros, diffs y documentación de un proyecto extenso en una sola ventana, lo que resulta útil para refactorizaciones o revisiones de código a gran escala.
- **Generación de interfaces y entregables visuales**: su codificador de visión y su entrenamiento en frontend permiten iterar sobre capturas de pantalla y mockups para producir código de interfaz, modelos 3D o prototipos de videojuegos.
- **Automatización de flujos de conocimiento profesional**: el benchmark Work360 indica entrenamiento específico en tareas de industria y oficina, aplicable a generación de informes, análisis documental y extracción de datos sobre corpus extensos.
- **Servicio de inferencia gestionado o autoalojado de alto rendimiento**: con 3B parámetros activos, el modelo puede servirse con SGLang, vLLM o TokenSpeed en una infraestructura moderada, lo que lo hace adecuado para backends de aplicaciones con tráfico concurrente.
- **Análisis multimodal de documentos**: combinando el pipeline image-text-to-text y el contexto largo, es posible procesar informes con figuras, tablas e imágenes junto a su texto asociado en una única consulta.
- **Investigación en decodificación especulativa**: el módulo MTP permite experimentar con decodificación multi-token y comparar latencias frente a generación autorregresiva estándar.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360, ChartoGraphy), pero los valores numéricos no están presentes en la información textual proporcionada. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible; los datos existen únicamente en la imagen `https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png`, no transcrita en el texto. Las fuentes citadas por el autor son Artificial Analysis, el leaderboard de Mercor y el benchmark interno Work360.

## Requisitos de hardware

- **Tamaño del repositorio**: 113,7 GB en safetensors; almacenar los pesos requiere al menos ese espacio en disco.
- **VRAM para inferencia**: el modelo tiene 35B parámetros en el LM más 20B en embeddings de n-gramas y 2B en MTP; no se dispone de cifras oficiales de VRAM por cuantización en la información proporcionada. Como referencia, en BF16 el reparto completo superaría los 56 GB, y en cuantizaciones de 4 bits podría situarse en torno a 35-45 GB, aunque este cálculo no está confirmado por la documentación.
- **GPU recomendadas**: no especificadas en la información disponible. Por el tamaño descrito, el despliegue en producción se plantea sobre aceleradores de memoria amplia (clase A100/H100 o similares), aunque la información no lo confirma.
- **¿Cabe en GPU de consumo?**: no disponible; con 3B parámetros activos la computación es reducida, pero los pesos totales y las tablas de embeddings hacen improbable su ejecución completa en GPUs de consumo sin cuantización agresiva u offloading.
- **Opciones de despliegue**: Hugging Face Transformers, vLLM, SGLang y TokenSpeed. La model card también menciona la API gestionada Qwen Cloud.
- **Latencia y throughput**: la model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar versiones recientes. El módulo MTP se actualizó para mejorar la velocidad de generación. No se publican cifras concretas de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos (+20B n-gram +2B MTP) | 1.048.576 | Apache 2.0 | Hugging Face (este repo) y Qwen Cloud | Multimodal, MoE híbrido lineal + disperso |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen.ai | Flagship de la serie, más disperso, orientado a agentes de horizonte largo |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Generación anterior; la comunidad ya adoptó la arquitectura Qwen4 a partir de él |
| Otros modelos de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de suficientes datos en la información proporcionada para establecer comparativas numéricas frente a alternativas de la competencia.

## Limitaciones y advertencias

- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada; la distribución y composición del dataset de entrenamiento no están disponibles.
- **Alucinación**: no se aportan evaluaciones específicas de tasa de alucinación; como en cualquier LM de este tipo, existe riesgo en tareas de conocimiento factual sin verificación externa.
- **Idiomas**: la lista de idiomas soportados no está disponible; no se garantiza cobertura multilingüe.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución, con las condiciones habituales de atribución y aviso de cambios.
- **Repositorio no oficial**: el ID es `gougocoffee/Qwen4-35B-A3B` y el autor figura como «gougocoffee», no como la organización Qwen. La model card incluye referencias a Qwen Cloud y a qwen.ai, pero conviene verificar la procedencia de los pesos antes de desplegarlos en producción.
- **Madurez del repositorio**: 0 descargas y 0 likes en el momento del análisis, creado y actualizado el 30 de diciembre de 2026; no hay evidencia pública de validación comunitaria.
- **Cuantizaciones**: no se listan formatos GGUF ni cuantizaciones oficiales; el despliegue en hardware limitado puede requerir conversión manual.
- **Rendimiento dependiente del framework**: la propia model card advierte de que la eficiencia varía mucho entre frameworks y exige versiones recientes para un funcionamiento correcto.
- **Datos de benchmarks ilegibles**: los resultados numéricos están sólo en una imagen externa y no se han transcrito, por lo que no se pueden citar cifras verificables.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/gougocoffee/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookbook
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
