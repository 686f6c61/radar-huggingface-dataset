# Calebcalebcaleb777/Qwen3.8-Flash-Next-FP8

## Resumen

Qwen3.8-Flash-Next-FP8 es la version cuantizada en FP8 del modelo Qwen3.8-Flash-Next, un modelo multimodal (image-text-to-text) de tipo causal language model con vision encoder desarrollado por el equipo Qwen. Se trata de una preview experimental de la arquitectura que sustentara Qwen4, con un diseno hibrido que combina Gated DeltaNet (atencion lineal) y Qwen Sparse Attention (QSA) a nivel de micro-bloque, junto con Mixture-of-Experts, Gated Residual y N-gram Embedding.

El modelo cuenta con 125.000 millones de parametros en el language model (6.000 millones activados), mas 51.000 millones en n-gram embeddings y 4.000 millones en MTP (multi-token prediction), lo que da un total de aproximadamente 180.000 millones de parametros en los pesos. Su contexto nativo es de 262.144 tokens, extensible hasta 1.000.000. Esta version FP8 emplea cuantizacion fine-grained con tamano de bloque de 128 y, segun el autor, mantiene un rendimiento casi identico al modelo original.

La relevancia de esta ficha radica en que es una cuantizacion de terceros (subida por el usuario Calebcalebcaleb777, no por el equipo oficial de Qwen) de un modelo frontier experimental, con muy pocas descargas (20) y sin validacion de la comunidad. Es util para quienes necesitan desplegar el modelo en infraestructura con memoria limitada, pero debe tratarse con cautela por su procedencia no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con vision encoder; hibrida Gated DeltaNet + Qwen Sparse Attention (QSA), MoE, Gated Residual y N-gram Embedding |
| Parametros totales | ~180.000 millones (125B LM + 51B n-gram embedding + 4B MTP) |
| Parametros activos | 6.000 millones (10 expertos enrutados + 1 compartido) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | FP8 fine-grained con block size de 128 (version publicada); el modelo base admite otras |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura hibrida de 48 capas con layout 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)). El componente Gated DeltaNet emplea 48 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 24 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64, y un indexer MQA con 4 cabezas de query y 1 cabeza de key compartida, con un presupuesto de 512 bloques (2.048 tokens). El MoE tiene 512 expertos con 10 enrutados y 1 compartido por token, con dimension intermedia de experto 640. El Gated Residual cuenta con 4 ramas y rango de cuello de botella 320. La dimension oculta es 2560, el token embedding es de 248.320 (padded) y el n-gram embedding indexa 20 millones de bigramas/trigramas en la capa 2. Incluye una capa MTP entrenada con multi-steps.

El entrenamiento combina pre-training y post-training, con una receta que aplica Muon y AdamW a categorias de pesos especificas, elimina los warmups tradicionales de batch size (arrancando directamente en el tamano objetivo) y usa learning rates mayores guiados por scaling laws reajustadas. El modelo base Qwen3.8-Flash-Next es un preview experimental de la arquitectura Qwen4, por lo que no hay informacion publica sobre el numero de tokens de entrenamiento ni la composicion del dataset en la informacion disponible. Esta version FP8 no anade entrenamiento: es una cuantizacion post-entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en un modelo causal de gran escala con 6B parametros activos.
- Capacidad multimodal de vision: pipeline image-text-to-text con vision encoder, apto para tareas de imagen y texto combinados.
- Generacion de codigo y matematicas (capacidades esperables en la familia Qwen, aunque no hay benchmarks especificos en la informacion disponible).
- Soporte de tool calling / function calling: la version oficial Qwen3.8-Flash incluye herramientas integradas; el modelo base es compatible con flujos de agentes.
- Razonamiento multi-paso y cargas agenticas, favorecido por el contexto extensible a 1M tokens y la QSA que reduce la latencia en contexto largo.
- Capacidades multilingues: no disponibles en los metadatos del Hub.
- Modo thinking: no se menciona explicitamente en la informacion disponible.
- Multi-token prediction (MTP) integrado en la arquitectura, que puede habilitar decodificacion especulativa.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (262K nativos, hasta 1M) gracias a la QSA, que reduce la latencia en ventanas extensas, adecuado para historiales de cliente prolongados.
- Generacion de codigo en produccion: su compatibilidad con tool calling y su despliegue en vLLM/SGLang permiten integrarlo en pipelines de CI/CD para revision y generacion de codigo, aunque conviene validar la calidad de la cuantizacion FP8.
- Analisis de documentos extensos con imagenes: al ser image-text-to-text con vision encoder, puede procesar informes, capturas o diagramas junto a texto largo en una sola ventana.
- Agentes autonomos multi-paso: el contexto de 1M tokens y la arquitectura pensada para cargas agenticas lo hacen apto para tareas que requieren mantener estado y herramientas a lo largo de muchos pasos.
- Despliegue en infraestructura con memoria limitada: la cuantizacion FP8 reduce el footprint de ~180B parametros, permitiendo servir el modelo en GPUs con menos VRAM que la version BF16 completa.
- Investigacion sobre arquitecturas hibridas: util para equipos que quieran estudiar el comportamiento de Gated DeltaNet + QSA + MoE + Gated Residual + N-gram Embedding en un modelo open-weight.
- Procesamiento de bigramas/trigramas eficiente en memoria: el N-gram Embedding permite escalar parametros con menos computo y con posibilidad de offloading, interesante para aceleradores con memoria restringida.

## Benchmarks y rendimiento

La model card incluye una seccion de "Benchmark Results" con una tabla HTML que no se ha podido extraer completa en la informacion proporcionada (solo aparece el encabezado y estilos CSS). Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible de forma legible. El autor afirma que "las metricas de rendimiento son casi identicas a las del modelo original" tras la cuantizacion FP8, pero no se aportan numeros concretos verificables en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~180B parametros totales, en FP8 se necesitan aproximadamente 180 GB solo para pesos, mas overhead de KV cache y activaciones. Con cuantizaciones adicionales (p. ej. GGUF Q4) podria reducirse a ~90-100 GB, aunque no se confirma soporte de GGUF en la informacion disponible.
- GPU recomendadas: configuraciones multi-GPU de clase datacenter como H100 (80 GB) x 4 o A100 (80 GB) x 4 para FP8; el modelo base en BF16 requeriria el doble de memoria.
- Cabe en consumer GPU: no, ni siquiera en RTX 4090 (24 GB) con la cuantizacion FP8 publicada; requeriria cuantizaciones mucho mas agresivas no confirmadas.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (segun la model card). No se menciona llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La QSA y la atencion lineal de Gated DeltaNet estan disenadas para reducir la latencia en contexto largo, pero no hay cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8 (este) | ~180B totales / 6B activos | 262K nativos, hasta 1M | qwen-community-1.0 | Hugging Face (cuantizacion de terceros) | Cuantizacion FP8 no oficial, 20 descargas |
| Qwen3.8-Flash-Next (base) | ~180B totales / 6B activos | 262K nativos, hasta 1M | qwen-community-1.0 | Hugging Face (oficial) | Version BF16 original del equipo Qwen |
| Qwen3.8-Flash (API) | no disponible | 1M por defecto | no disponible | Qwen Cloud (servicio gestionado) | Version de produccion con herramientas integradas |

No se dispone de datos de benchmarks comparativos ni de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Procedencia no oficial: la cuantizacion FP8 ha sido subida por un usuario de terceros (Calebcalebcaleb777), no por el equipo Qwen. No hay garantia de que los pesos cuantizados reproduzcan fielmente el modelo base.
- Validacion nula: solo 20 descargas y 0 likes en el Hub; no hay evidencia de comunidad que haya verificado la calidad de la cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en los metadatos; esto limita la planificacion de despliegues multilingues.
- Restricciones de licencia: licencia qwen-community-1.0 (etiquetada como "other"), que puede imponer condiciones especificas para uso comercial; es necesario revisar el archivo LICENSE antes de produccion.
- Modelo experimental: Qwen3.8-Flash-Next es un preview de la arquitectura Qwen4, por lo que su soporte y estabilidad a largo plazo no estan garantizados.
- Compatibilidad limitada: aunque la model card cita Transformers, vLLM, SGLang y TokenSpeed, no se confirma soporte en llama.cpp, Ollama ni otros runtimes populares.
- Contexto extensible a 1M: la extension mas alla de 262K puede requerir configuracion adicional y no se detalla en la informacion disponible.
- Requisitos de hardware muy altos: ~180 GB en FP8 hacen inviable el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/Calebcalebcaleb777/Qwen3.8-Flash-Next-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Blog oficial: https://qwen.ai/blog?id=qwen3.8-flash-next
- Technical report: https://github.com/QwenLM/Qwen3.8-Flash-Next/blob/main/tech_report.pdf
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen3.8-Flash Overview: https://www.qwencloud.com/models/qwen3.8-flash
