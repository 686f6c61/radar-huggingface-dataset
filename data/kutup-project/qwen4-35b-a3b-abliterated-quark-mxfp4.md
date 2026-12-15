# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-abliterated-Quark-MXFP4 es una cuantización híbrida del modelo MoE Qwen4-35B-A3B, publicada por kutup-project. Concretamente, parte de la variante abliterated de OrcaRouter (orcarouter/Qwen4-35B-A3B-abliterated), un derivado de Qwen/Qwen4-35B-A3B al que se le han eliminado los mecanismos de rechazo (refusal removal). El modelo resultante combina expertos MoE cuantizados en OCP MXFP4 (fp4, per_group, group_size=32, escalas e8m0) con proyecciones de atención, embeddings n-gram por capa (PLE), router, torre de visión y cabeza de salida mantenidos en BF16 exacto.

La ficha técnica del autor indica que está optimizado para servir contexto largo en GPUs AMD RDNA4 (gfx1201), en configuraciones de 1 o 2 Radeon AI PRO R9700, mediante el runtime kutup-inference. El repositorio ocupa 66,2 GB en disco, de los cuales unos 25,1 GB corresponden a pesos cargados en VRAM y aproximadamente 41 GB a shards PLE descargados a RAM de host. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de visión.

Su relevancia radica en mostrar una estrategia de cuantización selectiva: se comprime agresivamente la parte MoE (donde está el grueso de los parámetros) mientras se preservan en BF16 las capas sensibles a la precisión (atención, PLE, router, visión), lo que permite reducir el footprint en GPU sin degradar tanto el rendimiento factual y de código como haría una cuantización uniforme.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas GatedDeltaNet (atención lineal) + 10 capas Qwen Sparse Attention (QSA), con Per-Layer N-gram Embeddings (PLE) y HyperConnection mixers |
| Parametros totales | 40.654.219.923 (~40,65 B) segun metadatos del Hub |
| Parametros activos | ~3B (denominacion A3B; no se detalla el reparto exacto en la model card) |
| Longitud de contexto | No disponible (la model card menciona soporte de contexto largo y un ejemplo con KV_MEM=15500000000 y CHUNK=4096, sin cifra oficial de tokens) |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, scale_format=e8m0) en expertos MoE; BF16 exacto en atención, PLE, router, gates, torre de visión, lm_head y embed_tokens |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (hereda los términos de orcarouter/Qwen4-35B-A3B-abliterated) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida poco convencional: 40 capas en total, de las cuales 30 son GatedDeltaNet (atención lineal con puertas de decaimiento y beta, más convolución 1D) y 10 son Qwen Sparse Attention (QSA, con un indexer index_qk_proj). Cada capa MoE contiene 256 expertos enrutados más 1 experto compartido, y el modelo incorpora Per-Layer N-gram Embeddings (PLE) repartidos en 128 shards, además de HyperConnection mixers y una torre de visión (model.visual.*). También aparece un módulo mtp.* (multi-token prediction).

Esta variante concreta no ha sido entrenada desde cero: es una cuantización de orcarouter/Qwen4-35B-A3B-abliterated, que a su vez es un derivado abliterated de Qwen/Qwen4-35B-A3B. La cuantización aplica MXFP4 estático a los pesos de los expertos MoE y activaciones dinámicas, manteniendo en BF16 exacto las proyecciones de atención (self_attn y linear_attn), las puertas GDN (in_proj_a, in_proj_b, conv1d), el indexer QSA, los mixers HyperConnection, el router y las puertas del experto compartido, la torre de visión, mtp, lm_head y embed_tokens. Los 128 shards PLE se mantienen en BF16 y se descargan a RAM de host (~41 GB). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de ~40,65 B de parámetros totales con ~3 B activos por token.
- Procesamiento multimodal image-text-to-text: conserva la torre de visión (model.visual.*) en BF16 exacto.
- Atención de contexto largo: la combinación de GatedDeltaNet (lineal) y Qwen Sparse Attention está pensada para servir ventanas extensas con coste reducido; el runtime de referencia permite configurar KV_MEM y CHUNK.
- Capacidad de código y matemáticas heredada del modelo base Qwen4 (no se publican benchmarks específicos en esta ficha).
- Multi-token prediction (mtp.*) presente en el modelo, útil para decodificación especulativa si el runtime lo aprovecha.
- Variante abliterated: se han eliminado los mecanismos de rechazo del modelo original, por lo que responde a solicitudes que el modelo base rechazaría.
- Soporte de tool calling y agentes: no se documenta explícitamente en la model card; debe verificarse contra la documentación del modelo base Qwen4-35B-A3B.
- Idiomas: no disponible.

## Casos de uso

- Servicio de contexto largo en GPUs AMD RDNA4: el modelo está calibrado para 1 o 2 Radeon AI PRO R9700 (gfx1201) con kutup-inference; permite desplegar un MoE de ~40 B con ~25,1 GB de pesos en VRAM y ~41 GB de PLE en RAM de host, adecuado para entornos con 64-128 GB de RAM y GPUs de 32 GB.
- Procesamiento de documentos extensos con visión: al conservar la torre de visión y una arquitectura de atención híbrida, puede usarse para extraer información de PDFs escaneados, informes con tablas e imágenes acompañadas de texto largo.
- Investigación sobre cuantización selectiva: sirve como referencia reproducible para estudiar el impacto de MXFP4 en expertos MoE frente a mantener atención y PLE en BF16, comparando con las variantes FP8Attn-BF16PLE y FP8Attn-FP8PLE de la misma serie.
- Evaluación de modelos abliterated: útil para estudiar el efecto de la eliminación de rechazos en tareas de seguridad, red teaming y análisis de sesgos, siempre con capas de moderación adicionales en producción.
- Generación de código en pipelines internos: el modelo base Qwen4 está orientado a código; esta variante cuantizada permite ejecutarlo en hardware AMD con menor huella de VRAM, aunque la fidelidad de código debe validarse empíricamente frente a la variante FP8Attn-BF16PLE.
- Asistentes conversacionales multi-turno con contexto largo: la atención lineal GatedDeltaNet reduce el coste de memoria KV en conversaciones extensas, lo que facilita mantener historiales largos en un solo servidor.
- Despliegue en clústeres con tensor parallelism: el script serve.sh admite TP=2 entre dos R9700, útil para servir el modelo con mayor throughput en un nodo de dos GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numéricas frente al modelo base o a las otras variantes de la serie.

## Requisitos de hardware

- VRAM estimada para pesos: ~25,1 GB para esta variante (BF16 exacto en atención y PLE); ~23,9 GB para las variantes FP8Attn-BF16PLE y FP8Attn-FP8PLE.
- RAM de host: ~41,0 GB para los 128 shards PLE en BF16; el tamaño total en disco del repo es de 66,2 GB. Las variantes alternativas reducen el footprint en disco a 64,9 GB (FP8Attn-BF16PLE) y 44,4 GB (FP8Attn-FP8PLE).
- GPU recomendadas: AMD Radeon AI PRO R9700 (RDNA4, gfx1201), en configuración de 1 o 2 unidades con TP=2. No se documenta soporte para NVIDIA (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: no se confirma; el modelo está orientado a GPUs profesionales AMD RDNA4 con al menos 32 GB de VRAM por unidad y un host con 64-128 GB de RAM.
- Opciones de despliegue: kutup-project/kutup-inference (script serve.sh con variables MODEL, KV_MEM y CHUNK). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4 (esta ficha) | ~40,65 B totales, ~3 B activos | No disponible | MXFP4 en MoE + BF16 en atención y PLE | Apache 2.0 | ~25,1 GB VRAM, 66,2 GB disco, 41 GB RAM host |
| kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE | ~40,65 B totales | No disponible | MXFP4 en MoE + FP8 en atención + BF16 en PLE | Apache 2.0 | ~23,9 GB VRAM, 64,9 GB disco; requiere ≥128 GB RAM |
| kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE | ~40,65 B totales | No disponible | MXFP4 en MoE + FP8 en atención y PLE | Apache 2.0 | ~23,9 GB VRAM, 44,4 GB disco; para hosts de 64 GB RAM |
| orcarouter/Qwen4-35B-A3B-abliterated | ~40,65 B totales | No disponible | BF16 (modelo sin cuantizar) | Apache 2.0 | Modelo base de esta cuantización; mayor huella de VRAM |
| Qwen/Qwen4-35B-A3B | ~40,65 B totales | No disponible | BF16 | Apache 2.0 | Modelo original con mecanismos de rechazo intactos |

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaría. La propia model card recomienda añadir capas de moderación y seguridad para cualquier despliegue en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta cuantización; la cuantización MXFP4 de los expertos puede introducir degradación adicional frente al modelo en BF16.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe sin verificar el modelo base.
- Longitud de contexto: no se documenta una cifra oficial de tokens; el ejemplo de configuración (KV_MEM=15500000000, CHUNK=4096) sugiere ventanas amplias, pero debe validarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero hereda los términos y avisos de orcarouter/Qwen4-35B-A3B-abliterated, que deben revisarse.
- Dependencia de hardware y runtime: el modelo está optimizado para AMD RDNA4 (gfx1201) y kutup-inference; no se documenta compatibilidad con stacks NVIDIA ni con vLLM, llama.cpp u Ollama.
- Requisito de RAM de host elevado (~41 GB solo para PLE), lo que limita su despliegue en máquinas con menos de 64 GB de RAM.
- Sin benchmarks publicados: no hay evidencia numérica en la información disponible sobre la pérdida de calidad respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8Attn-BF16PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE
- Variante FP8Attn-FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE
- Runtime de inferencia: https://github.com/kutup-project/kutup-inference
