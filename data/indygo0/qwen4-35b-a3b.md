# IndyGo0/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de arquitectura híbrida Mixture of Experts, desarrollado en el marco de la serie Qwen4. El repositorio lo publica el usuario IndyGo0 en Hugging Face bajo licencia Apache 2.0, con pesos en formato Transformers/safetensors y compatibilidad declarada con vLLM, SGLang y TokenSpeed. El modelo combina 35.000 millones de parámetros en el LM con 3.000 millones activados por token, más 20.000 millones de parámetros en embeddings n-gram y 2.000 millones en un módulo de Multi-Token Prediction (MTP), lo que sitúa el total del repositorio en unos 56,8 mil millones de parámetros.

La innovación principal es su arquitectura de atención híbrida: capas de Gated DeltaNet (atención lineal) intercaladas con capas de Qwen Sparse Attention con un presupuesto de 2048 tokens por consulta, lo que le permite alcanzar una ventana de contexto nativa de 1.048.576 tokens con una caché KV drásticamente reducida. Además incorpora embeddings de n-gram (bigramas y trigramas en la capa 2) para mejorar la calidad sin coste adicional de cómputo o memoria.

Es relevante ahora porque la model card lo posiciona específicamente para cargas agénticas de largo horizonte y eficiencia de tokens en tareas de conocimiento profesional, incluyendo generación de código para entregables visuales (frontend, modelado 3D, videojuegos). No obstante, el repositorio muestra 0 descargas y 0 likes, y la model card no está en castellano ni incluye cifras numéricas de benchmarks en el texto disponible (solo una imagen referenciada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida lineal + sparse attention (Gated DeltaNet + Qwen Sparse Attention) con Mixture of Experts |
| Parametros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido, de 256 expertos) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada (repo en safetensors; compatible con motores que soportan cuantización como vLLM/SGLang) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (Transformers) |

Detalles adicionales de arquitectura: 40 capas con layout `10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))`; dimensión oculta 2048; embedding de tokens 248.320 (padded); embedding n-gram de 10.000.000; Gated DeltaNet con 32 cabezas lineales de V y 16 de QK (dimensión 128); Qwen Sparse Attention con 16 cabezas Q y 2 KV (dimensión 256), dimensión RoPE 64, indexador MQA con 4 cabezas Q y 1 cabeza K compartida (dimensión 128), presupuesto de 512 bloques o 2048 tokens; Gated Residual de 4 ramas con rango de cuello de botella 256; MTP de 1 capa entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo es un causal language model con vision encoder, entrenado en dos fases (pre-training y post-training). Su bloque central sustituye la atención completa por una combinación de Gated DeltaNet —un mecanismo de atención lineal con 32 cabezas para V y 16 para QK— y Qwen Sparse Attention, que aplica selección de bloques mediante un indexador MQA con 4 cabezas de consulta y una cabeza de clave compartida, con un presupuesto fijo de 512 bloques (2048 tokens) por consulta. Cada subcapa de atención se acompaña de una capa MoE con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia 512. Sobre esta pila se aplica un Gated Residual de 4 ramas y rango 256.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO u otros métodos de alineación concretos; esos datos no están disponibles. Sí indica que la serie Qwen4 incorpora embeddings de n-gram (bigramas y trigramas en la capa 2, con 10 millones de entradas) para mejorar la calidad sin incrementar el cómputo ni la memoria del acelerador, y un módulo MTP de 1 capa entrenado con multi-steps que se actualizó el 2026/12/07 para mejorar la velocidad de generación sin cambiar los pesos principales. La model card menciona también que el objetivo de diseño es la eficiencia agéntica de gran horizonte y un menor coste de finalización de tareas mediante rondas más concisas y mejor separadas por nivel de esfuerzo ("thinking"). No se especifica el acceso al grader de pensamiento ni detalles más allá de las referencias textuales.

## Capacidades

- Generación de texto y razonamiento en tareas de conocimiento profesional y workflows agénticos de largo horizonte.
- Comprensión de imagen junto con texto: el pipeline declarado es `image-text-to-text`, con un vision encoder integrado.
- Capacidades multilingües: no disponibles en la información proporcionada; la model card no lista idiomas.
- Generación de código y entregables visuales: frontend, modelado 3D y desarrollo de videojuegos con herramientas y software profesionales (según la model card).
- Capacidades de agente y planificación multi-turno y multi-paso, orientadas a tareas sostenidas de larga duración.
- Integración con tool calling / function calling a través de la API oficial de Qwen Cloud, que ofrece herramientas integradas; el soporte exacto offline (en pesos locales) no está detallado en el texto disponible.
- Ventana de contexto de 1.048.576 tokens nativos para resúmenes, análisis de documentos extensos y sesiones agénticas largas.
- Módulo MTP para acelerar la generación (decodificación con predicción de múltiples tokens).
- Ahorro de caché KV gracias a la atención lineal + sparse, adecuado para despliegue en entornos con memoria limitada.

## Casos de uso

- Agentes de automatización de knowledge work: el modelo puede mantener sesiones agénticas de largo horizonte gracias a su ventana de 1 millón de tokens y a la caché KV reducida de la arquitectura híbrida, lo que permite seguir el estado de tareas complejas durante muchas iteraciones sin perder contexto.
- Asistente de programación para frontend, modelado 3D y videojuegos: la model card indica específicamente mejoras en entregables visuales y creativos con herramientas y software del sector, lo que lo hace apto para copilotos de IDE con generación de componentes UI, shaders, scripts de motor o pipelines 3D.
- Análisis de documentos muy extensos (informes industriales, contratos, manuales): con 1.048.576 tokens de contexto y atención sparse de 2048 tokens por consulta, permite resumir y responder preguntas sobre corpus de decenas de miles de líneas sin troceado agresivo.
- Atención al cliente automatizada multi-turno: la combinación de contexto largo y bajo coste de caché permite mantener historiales de conversación muy largos con menor huella de memoria, reduciendo el coste por usuario en producción.
- Revisión de código en pipelines de CI/CD: dado el foco en agentes de largo horizonte y código, puede encajar en revisiones de pull requests con múltiples archivos y contexto extendido, usando tool calling para consultar el repositorio o ejecutar análisis estáticos.
- Automatización de procesos de negocio con herramientas (AutomationBench-AA aparece en la lista de benchmarks que referencia la model card): el modelo está orientado a flujos que combinan navegación de herramientas, extracción de información y ejecución de acciones encadenadas.
- Trabajo técnico con imágenes y texto (capturas de interfaz, diagramas, pantallas de software): al ser un modelo image-text-to-text, puede describir o corregir interfaces de usuario, interpretar diagramas de arquitectura o extraer datos de capturas de pantalla, un caso común en soporte técnico y QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información proporcionada. La model card referencia una imagen externa (`score.png`) con resultados y una nota al pie que menciona las siguientes evaluaciones: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA (citadas de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de la serie Qwen) y ChartoGraphy (con min_pixels 4096×32×32). Sin embargo, en el texto disponible no aparecen los valores numéricos de ninguna de ellas, por lo que no se incluyen cifras comparativas para no inventar datos.

## Requisitos de hardware

- Modelo con 56,8 mil millones de parámetros totales (incluyendo 20B de embeddings n-gram y 2B de MTP) y 3B activos por token. El tamaño del repo en el Hub es de 113,7 GB en safetensors, presumiblemente en precisión BF16/FP16 de los pesos principales.
- VRAM estimada para inferencia: no disponible como cifra confirmada en la información. Como referencia de cálculo, cargar los ~56,8B parámetros en BF16 requiere del orden de 110-120 GB de VRAM; en cuantización de 8 bits alrededor de 57 GB, y en 4 bits unos 30-35 GB aproximadamente. Estas estimaciones son cálculos a partir del tamaño de pesos y no están publicadas por el autor.
- GPU recomendadas: no disponibles de forma explícita. Con base en el tamaño, un despliegue en BF16 requeriría nodos multi-GPU (por ejemplo H100/H200 80 GB o A100 80 GB); una cuantización a 4 bits podría caber en configuraciones de una o dos GPU de 24-48 GB, aunque no está verificado por el autor.
- Cabe en GPU de consumo: en 4 bits podría ser viable en RTX 4090 (24 GB) con una configuración apretada o en dos GPU; no está confirmado en la información proporcionada.
- Opciones de despliegue: la model card recomienda SGLang, vLLM y TokenSpeed para producción y alto throughput; los archivos son compatibles con Transformers. No se menciona soporte de llama.cpp, Ollama ni TGI en el texto disponible.
- Latencia y throughput: no disponibles. La model card indica únicamente que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.
- Hay una nota de actualización de 2026/12/07 sobre el módulo MTP que mejora la velocidad de generación sin alterar los pesos principales.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables en la misma categoría (Qwen4 MoE con activación de ~3B, contexto de 1M y multimodalidad). No se incluyen alternativas concretas para no inventar cifras. Comparativa: no disponible.

| Modelo | Parametros | Contexto | Multimodal | Licencia | disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 56,8B totales / 3B activos | 1.048.576 | Sí (imagen-texto) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Repositorio sin tracción verificada: 0 descargas y 0 likes en el momento de la ficha; conviene contrastar los pesos con el repositorio oficial de la serie Qwen antes de usarlo en producción.
- La model card no declara los idiomas soportados ni el número de tokens de entrenamiento ni el origen del dataset, por lo que el soporte multilingüe, en particular para castellano, no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; un modelo de esta naturaleza en tareas abiertas y de razonamiento largo presenta riesgo habitual de confabulación, pero no hay datos publicados.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución; sin embargo, debe respetarse la documentación del proyecto y las condiciones de los modelos base si los pesos derivan de otro modelo.
- La model card no detalla límites de uso en cuanto a contenido sensible, aplicaciones médicas, legales o financieras; conviene aplicar filtros externos en producción.
- La ventana de contexto de 1.048.576 tokens es nominalmente nativa, pero el comportamiento real de la atención sparse en el extremo de la ventana no está documentado en la información disponible.
- La model card menciona disponibilidad de una API gestionada (Qwen Cloud) con herramientas integradas; el soporte de tool calling en despliegue local no está detallado, por lo que debe verificarse antes de planes basados en function calling.
- El repo ocupa 113,7 GB y los pesos en safetensors implican costes altos de almacenamiento, transferencia y memoria; para entornos modestos será necesario cuantizar, aunque el autor no documenta métodos de cuantización.
- Los recursos en la model card apuntan a “Qwen4-Max” y a la serie Qwen4 en general; los resultados que puedan corresponder a otros modelos de la familia no son necesariamente atribuibles a este repositorio de 35B-A3B.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IndyGo0/Qwen4-35B-A3B
- Servicio oficial de API (mencionado en la model card): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Cookbook de SGLang para Qwen4-35B-A3B (enlace truncado en la model card): https://docs.sglang.io/cookb
- SGLang: https://www.sglang.io/
- Artificial Analysis (fuente de varios benchmarks citados): https://artificialanalysis.ai/
- Mercor / APEX-Agents (leaderboard citado): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de resultados de benchmarks referenciada: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
