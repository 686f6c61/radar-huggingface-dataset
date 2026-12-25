# fawefaweffd/Qwen4-35B-A3B

## Resumen
Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura MoE dispersa de la familia Qwen4, desarrollado por el equipo Qwen (Alibaba). Combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en una disposición híbrida de 40 capas, con 35 000 millones de parámetros totales y 3 000 millones activos por token, más 20 000 millones adicionales en embeddings n-gram y 2 000 millones en un módulo MTP. Su ventana de contexto nativa alcanza 1 048 576 tokens.

El modelo está orientado a tareas agénticas de largo horizonte (automatización, uso de herramientas, desarrollo de software y entregables visuales como frontend, modelado 3D o videojuegos), con énfasis declarado en eficiencia de tokens y coste por tarea. Su lógica MoE (256 expertos, 8 enrutados más 1 compartido) permite inferencia barata pese al tamaño total.

El repositorio analizado es `fawefaweffd/Qwen4-35B-A3B`, con 0 descargas y 0 likes, licencia Apache 2.0 y pipeline `image-text-to-text`. Existe una versión servida oficialmente por Qwen Cloud bajo el nombre `qwen4-35b-a3b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)); encoder de visión |
| Parametros totales | 35B en el LM (3B activos) + 20B en embeddings n-gram + 2B en MTP; 56 823 261 843 en metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1 048 576 tokens (nativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

Otras especificaciones relevantes:

- Dimensión oculta: 2048
- Token embedding: 248320 (padded)
- N-gram embedding: 10 000 000 (bigramas/trigramas en la capa 2)
- Número de capas: 40
- Gated DeltaNet: 32 cabezas lineales para V, 16 para QK, dimensión de cabeza 128
- Qwen Sparse Attention: 16 cabezas Q, 2 KV, dimensión 256, RoPE de 64, indexador MQA de 4 cabezas Q y 1 compartida de 128, presupuesto de 512 bloques o 2048 tokens
- MoE: 256 expertos, dimensión intermedia de experto 512
- Gated Residual: 4 ramas, rango de cuello de botella 256
- MTP: 1 capa entrenada con múltiples pasos

## Arquitectura y entrenamiento
El modelo emplea un layout repetitivo de 10 bloques, cada uno con tres sub-bloques de Gated DeltaNet seguidos de MoE y uno de Qwen Sparse Attention seguido de MoE. La combinación de atención lineal y atención dispersa reduce de forma drástica la huella de caché KV y acelera la inferencia en secuencias largas, lo que hace viable una ventana de 1M tokens. Los embeddings n-gram (bigramas y trigramas de 10 M de entradas en la capa 2) mejoran la calidad sin incrementar el coste computacional ni la memoria del acelerador.

El modelo fue preentrenado y postentrenado en formato Transformers. Se actualizó el módulo Multi-Token Prediction (MTP, 1 capa entrenada con múltiples pasos) el 7 de diciembre de 2026 para mejorar la velocidad de generación, sin cambios en los pesos principales. El modelo está postentrenado para uso agéntico y de herramientas, con un modo de "thinking" cuyos niveles de esfuerzo están diferenciados según la documentación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra técnica de alineamiento.

## Capacidades
- Generación de texto y razonamiento multilingüe en inglés y español/otros idiomas (idiomas explícitos no disponibles).
- Comprensión de imágenes y contexto visual (pipeline `image-text-to-text`): la ventana de 1M tokens admite documentos largos con imágenes.
- Agentes de largo horizonte y tareas de múltiples pasos con uso de herramientas.
- Tool calling y function calling, además de herramientas nativas en la API oficial.
- Generación de código, incluidos entregables visuales (frontend, 3D, videojuegos).
- Capacidades de documentos extensos y razonamiento de largo alcance gracias a la ventana de 1M.
- Modo de pensamiento con niveles de esfuerzo diferenciados.
- Decodificación especulativa implícita a través del módulo MTP.

## Casos de uso
- Asistentes de investigación y análisis documental: procesar libros, informes o expedientes completos hasta 1M tokens en una sola llamada, con imágenes incrustadas, sin necesidad de troceado.
- Automatización de flujos de trabajo agénticos: agentes que ejecutan tareas de varias rondas (consultar herramientas, escribir y verificar código, navegar, crear archivos) con un coste por tarea reducido gracias a los 3B parámetros activos.
- Generación de código de producción: integración en pipelines de CI/CD como asistente de revisiones de pull requests, generación de tests o parches, usando tool calling y razonamiento de contexto largo sobre el repositorio.
- Desarrollo de interfaces y creativos visuales: generación de código frontend, prototipos HTML/CSS/JS y activos 3D o de videojuegos a partir de especificaciones y referencias visuales.
- Atención al cliente con contexto extendido: conversaciones multi-turno con historial y documentación adjunta (facturas, contratos, capturas) dentro de un único contexto largo.
- Análisis de documentos escaneados y multimodales: extracción estructurada de datos a partir de imágenes de informes, formularios o diagramas técnicos.
- Despliegue local y autoalojado: servir el modelo en infraestructura propia con vLLM, SGLang o TokenSpeed para privacidad y control de costes, aprovechando la eficiencia de la arquitectura dispersa.

## Benchmarks y rendimiento
La model card referencia una imagen de resultados (`score.png`) que no es analizable como tabla en la información disponible. Los benchmarks mencionados en la documentación son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. No se han publicado resultados numéricos de benchmarks en la información proporcionada; no se inventan cifras.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 56 823 261 843 parámetros en el Hub, la inferencia en bf16 requiere del orden de 110 GB de pesos, por lo que no cabe en GPUs de consumo sin cuantización y/o carga de expertos bajo demanda. Con cuantización agresiva y explotación del MoE (3B activos), el requisito real de memoria activa puede ser sensiblemente inferior, pero la información no aporta cifras concretas.
- GPU recomendadas: no disponibles en la documentación. La ventana de 1M tokens y los frameworks recomendados (SGLang, vLLM, TokenSpeed) sugieren despliegues en GPU de centro de datos.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (113,7 GB) impide cargarlo completo en una GPU de consumo sin técnicas de descarga y cuantización.
- Frameworks de despliegue: Transformers, vLLM, SGLang, TokenSpeed, API de Qwen Cloud. También figuran `endpoints_compatible` en los tags.
- Latencia y throughput: mejoran respecto a la generación previa gracias al módulo MTP actualizado; no hay cifras publicadas.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada para realizar una tabla con cifras. Como referencia cualitativa, el propio autor cita Qwen4-Max (modelo insignia ultra-disperso de la familia Qwen4) y Qwen3.8-Flash-Next (predecesor de la arquitectura Qwen4); no se han publicado comparativas numéricas verificables en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B totales / 3B activos | 1M | Apache 2.0 | Repo HF + Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog Qwen (flagship) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Referenciado por el autor |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinación: no se han publicado tasas de error ni evaluaciones de fidelidad; como cualquier LM, puede generar afirmaciones incorrectas, especialmente en tareas de razonamiento de múltiples pasos.
- Idiomas: no se declaran los idiomas soportados de forma explícita; conviene validar el rendimiento en español antes de producción.
- Sesgos: no se documentan sesgos conocidos, pero los modelos entrenados con datos web heredan sesgos; se recomienda auditoría propia.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales de uso responsable en la documentación disponible.
- Contexto: aunque anuncia 1M tokens nativos, la calidad real en secuencias extremadamente largas no está documentada numéricamente.
- Repositorio: 0 descargas y 0 likes; se trata de una copia comunitaria sin verificación del propietario. Conviene verificar integridad de pesos y procedencia antes de uso en producción.
- Despliegue: el tamaño de 113,7 GB y la dependencia de las últimas versiones de los frameworks (vLLM, SGLang, TokenSpeed) implican importantes requisitos de infraestructura y riesgo de incompatibilidades con versiones antiguas.
- El módulo MTP actualizado cambia el comportamiento de generación; pruebas de calidad son recomendables tras la actualización.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/fawefaweffd/Qwen4-35B-A3B
- Qwen Cloud (servicio API oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la model card)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
