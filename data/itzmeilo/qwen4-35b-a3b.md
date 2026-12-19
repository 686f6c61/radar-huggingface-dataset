# ItzMeIlo/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) de tipo Mixture of Experts (MoE) publicado en el Hub de Hugging Face bajo el identificador `ItzMeIlo/Qwen4-35B-A3B`. Segun la model card, corresponde a la serie abierta Qwen4 de Qwen y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens.

El modelo declara 35.000 millones de parametros totales con 3.000 millones activos por token, mas 20.000 millones de parametros de embeddings n-gram y 2.000 millones adicionales en un modulo de prediccion multi-token (MTP). El repositorio pesa 113,7 GB y los metadatos del Hub registran 56.823.261.843 parametros totales en los pesos, una cifra que no coincide con los 35B declarados en la model card y que conviene verificar antes de desplegar.

Su relevancia radica en el enfoque de eficiencia: sparsity extrema (8 expertos enrutados + 1 compartido de 256), atencion hibrida para secuencias muy largas y un modulo MTP para acelerar la generacion. Esta orientado a cargas agenticas de largo horizonte, desarrollo frontend, modelado 3D y flujos de trabajo profesionales. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal Gated DeltaNet + Qwen Sparse Attention, encoder de vision y embeddings n-gram |
| Parametros totales | 35B (modelo de lenguaje) + 20B embeddings n-gram + 2B MTP; metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 2048 |
| Capas | 40, con layout 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Vocabulario | 248.320 (padded) |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas en capa 2) |
| Cabezas de atencion lineal | 32 para V, 16 para QK; dimension 128 |
| Cabezas de atencion dispersa | 16 para Q, 2 para KV; dimension 256; RoPE dim 64; budget 512 bloques o 2048 tokens |
| Expertos | 256; dimension intermedia 512 |
| Gated residual | 4 ramas, rango de cuello de botella 256 |
| MTP | 1 capa, entrenada con multi-steps |
| Tamano del repo | 113,7 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con encoder de vision. El bloque se repite 10 veces con el patron 3 x (Gated DeltaNet -> MoE) seguido de 1 x (Qwen Sparse Attention -> MoE). Gated DeltaNet actua como capa de atencion lineal con 32 cabezas para V y 16 para QK, dimension de cabeza 128. Qwen Sparse Attention emplea 16 cabezas de consulta y 2 de clave-valor con dimension 256, RoPE de dimension 64 y un indexador MQA (4 cabezas de query, 1 de key compartida, dimension 128) que selecciona un presupuesto de 512 bloques o 2048 tokens. El bloque MoE tiene 256 expertos de dimension intermedia 512, con 8 enrutados y 1 compartido activos. Ademas, incorpora un modulo de gated residual con 4 ramas y rango 256, y una capa MTP entrenada con multiples pasos para acelerar la generacion.

El modelo declara dos fases: pre-entrenamiento y post-entrenamiento. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La innovacion destacada por el autor es el uso combinado de atencion lineal y atencion dispersa para reducir el cache KV en secuencias largas, junto con embeddings n-gram (10 millones de bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. Tambien se menciona una actualizacion del modulo MTP en diciembre de 2026 que mejora la velocidad de generacion sin cambios en los pesos principales.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, con ventana nativa de 1.048.576 tokens.
- Comprension de imagen y texto (pipeline image-text-to-text), con encoder de vision.
- Generacion de codigo, con enfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion de tareas sostenidas y multi-paso.
- Modo de razonamiento con niveles de esfuerzo ("thinking") mas concisos y mejor separados segun la model card; la card menciona etiquetas think.
- Compatibilidad con tool calling y function calling a traves de la API Qwen Cloud, que ofrece herramientas integradas; la model card no detalla el soporte nativo en los pesos abiertos.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historial muy extenso gracias a sus 1.048.576 tokens de contexto nativo y a la reduccion de cache KV que aporta la atencion hibrida.
- Agentes autonomos de tareas largas: con 3B parametros activos y soporte de razonamiento multi-paso, es adecuado para orquestar flujos de trabajo de varias horas con bajo coste por token en despliegue self-hosted.
- Generacion de codigo frontend: la model card destaca el rendimiento en entregables visuales y creativos; puede integrarse en pipelines de CI/CD o asistentes de IDE mediante vLLM, SGLang o TokenSpeed.
- Analisis de documentos largos con imagenes: al combinar encoder de vision y contexto de un millon de tokens, permite procesar informes, planos o capturas junto con texto extenso en una sola pasada.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo puede generar y revisar scripts y configuraciones de herramientas profesionales, segun las capacidades declaradas por el autor.
- Procesamiento de bigramas/trigramas para calidad textual: los embeddings n-gram integrados en la capa 2 pueden mejorar la coherencia en generacion de texto sin coste adicional de memoria.
- Despliegue en produccion con API gestionada: la model card indica que el modelo se sirve bajo el nombre `qwen4-35b-a3b` en Qwen Cloud, util para equipos que no quieren mantener infraestructura.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) y cita fuentes como Artificial Analysis, Mercor (APEX-Agents v1.1) y benchmarks propios (Work360, ChartoGraphy), pero no proporciona los valores numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 35B parametros en bf16 requiere del orden de 70 GB de pesos, y el repositorio completo (113,7 GB) incluye embeddings n-gram y MTP adicionales; la cuantizacion a 8 bits o 4 bits reduciria sustancialmente estos requisitos, pero no se confirman formatos soportados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar despliegue en A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se confirma.
- Cabe en consumer GPU: no disponible. Con 35B parametros totales y 3B activos, una cuantizacion agresiva podria permitir ejecucion en GPUs de 24 GB, pero no hay datos que lo confirmen.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. La model card menciona Qwen3.8-Flash-Next y Qwen4-Max como modelos de la misma familia, pero no ofrece tablas comparativas con parametros, contexto o licencia. No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como en cualquier modelo generativo, debe validarse en produccion.
- Limitaciones de contexto o idioma: la ventana de 1.048.576 tokens es nativa, pero los idiomas soportados no estan declarados; no se puede confirmar cobertura multilingue.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar el texto completo de la licencia en el repositorio.
- Discrepancia de parametros: los metadatos del Hub indican 56.823.261.843 parametros en los pesos, mientras que la model card declara 35B de lenguaje + 20B de embeddings n-gram + 2B de MTP; verificar la configuracion antes de estimar requisitos de memoria.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: el autor `ItzMeIlo` no coincide con la organizacion oficial Qwen, por lo que se recomienda verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- La model card menciona una actualizacion del modulo MTP en diciembre de 2026; asegurarse de usar versiones recientes de los frameworks de inferencia para compatibilidad.
- El contenido de benchmarks solo esta disponible como imagen; no hay cifras verificables en texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ItzMeIlo/Qwen4-35B-A3B
- Qwen Cloud (API gestionada): https://www.qwencloud.com
- Pagina del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
