# AstoriasAI/GLM-5.4-Uncensored-MXFP4-FP8

## Resumen

GLM-5.4-Uncensored-MXFP4-FP8 es una cuantización mixta de precisión (MXFP4 para expertos enrutados y FP8 por canal para proyecciones densas) del modelo multimodal zai-org/GLM-5.4, publicada por AstoriasAI. Se trata de una variante "uncensored/abliterated" que elimina la censura del modelo base mediante la modificación de 29 tensores concretos (20 de `self_attn.o_proj` y 9 de `mlp.shared_experts.down_proj`), preservados en FP8 de alta precisión para no degradar la calidad.

El modelo base emplea la arquitectura `GlmLoopForConditionalGeneration`, un transformer MoE con 78 capas físicas más una capa borrador NextN/MTP integrada (106 slots efectivos de bucle), 256 expertos enrutados por capa MoE, codificador de visión multimodal y una longitud de contexto nativa de 1M tokens. La cuantización reduce el checkpoint de 780,22 GB a 412,50 GB (un 47,1 % menos), lo que permite desplegarlo en 4× AMD MI355X a ~103 GB por GPU con tensor parallelism 4.

Es relevante ahora porque combina contexto de 1M tokens, capacidades multimodales (image-text-to-text), decodificación especulativa integrada (NextN/MTP) y compatibilidad con motores de inferencia de producción como vLLM y SGLang, además de soporte ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (`GlmLoopForConditionalGeneration`), 78 capas físicas + 1 capa NextN/MTP (106 slots efectivos), 256 expertos enrutados por capa MoE, MLA attention, DSA sparse indexers, codificador de visión |
| Parametros totales | No disponible en la información proporcionada (se citan 734,44B en expertos enrutados MXFP4 y 16,79B en lineales FP8, sin total explícito) |
| Parametros activos | No disponible |
| Longitud de contexto | 1M tokens (nativa) |
| Tipos de cuantizacion | MXFP4 (E2M1 packed uint8 + escalas UE8M0 por bloque de 32), Per-Channel FP8 (`float8_e4m3fn` + `weight_scale` FP32 por canal), BF16/FP32 sin tocar en 892 tensores |
| Idiomas soportados | en, zh |
| Licencia | other (`glm-5.4`, heredada de zai-org/GLM-5.4) |
| Formato de pesos | safetensors (282 shards, 412,50 GB / 384,17 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de bucle (loop): 78 capas físicas más una capa NextN/MTP integrada que suma 106 slots efectivos. Cada capa MoE contiene 256 expertos enrutados. Incorpora MLA (Multi-head Latent Attention), DSA sparse indexers y un codificador de visión de 24 capas (`model.visual.*`). La cuantización se aplica en dos niveles: los 58.368 projections de expertos enrutados (76 capas MoE L3..L77 más L78 MTP × 256 expertos × gate/up/down) pasan a MXFP4 mediante conversión directa OCP MXFP8 → MXFP4 (`mse_opt`), con búsqueda de exponente óptimo por bloque de 32; las 676 proyecciones lineales no enrutadas (MLPs densos L0..2, MLA q/kv/o, DSA indexers y todos los `shared_experts`) pasan a FP8 por canal. Los 892 tensores restantes (torre de visión, `embed_tokens`, `lm_head`, norms, router gates, `e_score_correction_bias` y los 4 tensores damp-gate del bucle) se conservan byte a byte en BF16/FP32.

La conversión evita la materialización intermedia en BF16 y preserva los 29 tensores abliterated fuera de FP4 en FP8 por canal, con una similitud coseno mínima de 0,999577 y media de 0,999662 respecto al original. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) gracias al codificador de visión de 24 capas.
- Razonamiento de contexto largo: ventana nativa de 1M tokens.
- Decodificación especulativa integrada mediante la capa NextN/MTP (L78), y compatibilidad con el borrador externo Inferact/GLM-5.4-DFlash2 (5 capas, 96q/12kv, head_dim 64, block size 8, hidden taps [82, 88, 94, 100, 106]).
- Variante "uncensored/abliterated": elimina mecanismos de rechazo del modelo base mediante la modificación de 29 tensores de atención y expertos compartidos.
- Soporte de despliegue en vLLM, SGLang y ROCm (MI355X), con endpoints compatibles.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Atención al cliente multilingüe en inglés y chino: la ventana de 1M tokens permite mantener historiales de conversación extensos y documentos de referencia sin truncar, con menor coste de memoria gracias a la cuantización MXFP4/FP8.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite procesar capturas, diagramas o páginas escaneadas junto a texto largo en un único contexto de hasta 1M tokens.
- Generación de código y asistencia técnica en entornos sin restricciones de contenido: la variante abliterated evita rechazos en dominios sensibles (seguridad, análisis de vulnerabilidades, contenido para adultos legítimo) donde el modelo base podría negarse.
- Investigación en seguridad y red-teaming de IA: útil para estudiar comportamientos sin censura y evaluar riesgos de modelos abliterated en condiciones controladas.
- Despliegue en clústeres AMD MI355X con ROCm: la cuantización reduce el peso a ~103 GB por GPU con TP4, lo que permite servir el modelo en 4 aceleradores con vLLM o SGLang.
- Inferencia de baja latencia con decodificación especulativa: combinando la capa NextN/MTP integrada o el borrador DFlash2 se acelera la generación en cargas de producción con contexto largo.
- Procesamiento de corpus extensos en chino e inglés: resumen, extracción de entidades y clasificación sobre documentos de cientos de miles de tokens en una sola pasada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~103 GB por GPU con tensor parallelism 4 en 4× MI355X (checkpoint total de 412,50 GB / 384,17 GiB). No se proporcionan cifras para otras configuraciones de TP ni para cuantizaciones adicionales.
- GPU recomendadas: 4× AMD MI355X (configuración de referencia con ROCm). No se documentan configuraciones para NVIDIA A100, H100 ni RTX 4090.
- No cabe en GPU consumer: el tamaño del checkpoint (412,50 GB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM, SGLang, ROCm (MI355X); librería `transformers`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Se indica compatibilidad con decodificación especulativa (NextN/MTP y DFlash2) que debería mejorar el throughput, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-Uncensored-MXFP4-FP8 (este) | No disponible (734,44B en expertos MXFP4 + 16,79B FP8) | 1M | Sí (image-text-to-text) | other (glm-5.4) | Hugging Face, 0 descargas, 0 likes |
| zai-org/GLM-5.4 (base) | No disponible | 1M | Sí | other (glm-5.4) | Hugging Face (modelo base oficial) |
| Inferact/GLM-5.4-DFlash2 | No disponible (borrador especulativo, 5 capas) | No disponible | No disponible | No disponible | Hugging Face (borrador para decodificación especulativa) |

No se dispone de datos de benchmarks ni de parámetros totales para establecer una comparación cuantitativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La variante es "uncensored/abliterated": elimina los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin filtros. No es apta para despliegues orientados al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la cuantización MXFP4 en expertos enrutados introduce error numérico adicional (cosine_sim mínimo 0,999577 en tensores abliterated, sin métricas para el resto).
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Restricciones de licencia: hereda la licencia `glm-5.4` de zai-org/GLM-5.4 (categoría "other"); es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El checkpoint (412,50 GB) requiere hardware de gama alta (4× MI355X documentado); no es desplegable en GPU de consumo.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni evidencia de estabilidad en producción.
- La información disponible no documenta soporte de tool calling, function calling ni agentes multi-paso, por lo que no debe asumirse en pipelines que lo requieran.
- Fecha de creación del repositorio: 2026-12-23; actualizado el mismo día.

## Enlaces

- Hugging Face: https://huggingface.co/AstoriasAI/GLM-5.4-Uncensored-MXFP4-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Borrador especulativo: https://huggingface.co/Inferact/GLM-5.4-DFlash2
- Licencia: archivo LICENSE en el repositorio de Hugging Face
