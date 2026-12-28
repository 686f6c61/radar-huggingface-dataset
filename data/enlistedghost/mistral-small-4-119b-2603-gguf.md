# EnlistedGhost/Mistral-Small-4-119B-2603-GGUF

## Resumen

Mistral-Small-4-119B-2603-GGUF es la conversión a formato GGUF del modelo mistralai/Mistral-Small-4-119B-2603, realizada por el usuario EnlistedGhost. Se trata de un modelo Mixture-of-Experts (MoE) multimodal con 118.972.826.624 parámetros totales (aproximadamente 119B), de los cuales solo una fracción se activa por token (la nomenclatura de los archivos indica "A6B", es decir, del orden de 6B parámetros activos, aunque este dato no se detalla explícitamente en la información proporcionada). El modelo combina capacidades de texto, razonamiento, agentes y visión, con soporte declarado para 24 idiomas.

El principal valor de esta ficha radica en que el repositorio ofrece quants GGUF de alta calidad derivados de una base F16 correctamente dequantizada desde el checkpoint original en FP8 E4M3. El autor documenta explícitamente el problema de las conversiones previas que aplicaban un cast directo de FP8 a FP16 sin multiplicar por los factores estáticos `_scale_inv` (incluidos los `experts.*_scale_inv` en 3D), lo que degradaba la magnitud de los tensores y la calidad de salida. Esta versión corrige ese defecto y ofrece cinco niveles de cuantización (de Q2_K_L a Q6_K_L) más un proyector multimodal F16 para visión.

Es relevante ahora porque permite ejecutar un MoE multimodal de 119B en hardware con VRAM limitada mediante llama.cpp u Ollama, con shards que van de ~48 GiB (Q2_K_L) a ~118 GiB (Q6_K_L), y porque conserva arquitectura MLA (atención multi-cabeza latente) con cuantización selectiva de capas críticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral4 (MoE): 128 expertos enrutados, 4 activos, 1 experto compartido; expert_weights_scale = 1.0; expert_weights_norm = true; yarn_log_multiplier = 0.1; MLA con cuello de botella de 256 dimensiones |
| Parametros totales | 118.972.826.624 (~119B) |
| Parametros activos | No se indica cifra explícita; la nomenclatura "A6B" sugiere del orden de ~6B activos, dato no confirmado en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: GH2TS-Q2_K_L (~3.40 BPW), GH3TS-Q3_K_XL (~4.21 BPW), GH4TS-Q4_K_XL (~5.22 BPW), GH5TS-Q5_K_XL (~6.27 BPW), GH5TS-Q6_K_L (~7.99 BPW); proyector mmproj en F16; base convertida a F16 (~16.0026 BPW) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp build b12981), con proyector multimodal separado mmproj en F16 |

## Arquitectura y entrenamiento

La arquitectura es `mistral4` con patrón Mixture-of-Experts: 128 expertos enrutados con 4 activos por token más un experto compartido. El modelo usa atención multi-cabeza latente (MLA) con un cuello de botella de 256 dimensiones, motivo por el cual el autor recomienda mantener la caché KV sin cuantizar (-ctk f16 -ctv f16). También incorpora escalado YaRN (yarn_log_multiplier = 0.1) para extensión de contexto y una torre de visión (`model.vision_tower`) más un proyector multimodal (`model.multi_modal_projector`) en BF16 nativo.

El checkpoint original se distribuye en FP8 E4M3 con escalas estáticas `_scale_inv`. La conversión a GGUF de este repositorio se realizó en dos fases mediante el script `Rescale_Dequantize_MistralAI.py`: primero multiplica cada tensor FP8 por su `_scale_inv` en float32 antes de convertir a F16 (dejando intactos vision_tower, multi_modal_projector y lm_head en BF16), y después exporta 35 shards de ~9 GB (~238 GB en total) eliminando metadatos `quantization_config` y claves `*_scale` / `*_scale_inv` antes de ejecutar `convert_hf_to_gguf.py`. En las cuantizaciones se mantienen las normas y puertas de enrutado (`ffn_gate_inp`) en F32; en GH3TS-Q3_K_XL los 36 tensores `attn_k_b.weight` (ncols = 64, no divisibles por QK_K = 256) se promueven automáticamente a q8_0. No se dispone de datos en la información proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional multilingüe en 24 idiomas.
- Razonamiento con "thinking mode": el autor indica que se activa colocando "reasoning_effort": "high" al inicio del prompt de sistema; sin razonamiento, `reasoning_effort = "none"`.
- Capacidades multimodales de visión mediante la torre de visión y el proyector `mmproj` en F16 (222 tensores de visión y proyector).
- Enfoque agentic y soporte de flujos multi-paso (tag "Agentic" en el repositorio).
- Integración con llama.cpp y Ollama (tags "llama.cpp", "Ollama").
- Compatibilidad con endpoints compatibles ("endpoints_compatible").
- No se detalla en la información disponible si hay soporte explícito de tool calling/function calling ni de audio.

## Casos de uso

- Atención al cliente multimodal: usar el modelo con la torre de visión para procesar capturas o imágenes de documentos junto a texto multi-turno, aprovechando el MoE para mantener un coste de memoria activo moderado.
- Asistente de codificación con razonamiento: activar `reasoning_effort: high` para tareas de depuración o planificación de refactors donde se beneficia de decodificación más reflexiva (temperatura 0.7 recomendada).
- Procesamiento de documentos en varios idiomas: análisis y resumen de PDFs o imágenes en los 24 idiomas soportados, incluyendo español, árabe, hindi y coreano.
- Pipelines de agentes: integrar el modelo como motor de decisión en flujos multi-paso mediante llama.cpp u Ollama, aprovechando los tags "Agentic" y la compatibilidad con endpoints.
- Extracción estructurada de información visual: descripción y transcripción de imágenes con el proyector mmproj F16, útil para catalogación.
- Despliegue en entornos con VRAM limitada: elegir quants GH2TS-Q2_K_L o GH3TS-Q3_K_XL para máquinas consumer de alta gama, según la tabla de calidad del autor.
- Investigación en modelos MoE: comparar el efecto de la cuantización selectiva (expertos en q8_0/q6_k y capas críticas en f16/q8_0) sobre la coherencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- Tamaño por cuantización: GH2TS-Q2_K_L ~48 GiB, GH3TS-Q3_K_XL ~62 GiB, GH4TS-Q4_K_XL ~77 GiB, GH5TS-Q5_K_XL ~93 GiB, GH5TS-Q6_K_L ~118 GiB, más 857 MiB del mmproj F16.
- VRAM mínima orientativa: para Q2_K_L se recomienda "very-low VRAM systems" según el autor (no se indica cifra exacta); para GH4TS-Q4_K_XL, "high enough VRAM systems". Dado el cuello de botella MLA de 256 dimensiones, se aconseja caché KV en F16, lo que añade overhead.
- GPU recomendadas: no se listan modelos concretos en la información proporcionada. Dado el tamaño, se requiere hardware con 48–120 GiB de VRAM según el quant (por ejemplo, A100/H100 para los niveles altos); no cabe en RTX 4090 (24 GiB) en ninguno de los quants publicados.
- Despliegue: llama.cpp (build b12981 documentado) y Ollama; también se menciona compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes de runtime recomendados: -ctk f16 -ctv f16; temperatura 0.7 con reasoning_effort "high" o 0.0–0.7 con "none".

## Comparativa con modelos similares

No se han proporcionado en la información disponible datos de modelos comparables de la misma categoría. La comparación con alternativas GGUF de otros modelos MoE grandes (por ejemplo, de 100B+ parámetros) no es posible con los datos aquí recogidos.

## Limitaciones y advertencias

- Riesgo de alucinación no cuantificado por el autor; el modelo es de razonamiento/agentic y puede generar contenido incorrecto, especialmente con cuantizaciones bajas (Q2_K_L, Q3_K_XL).
- Los quants Q2 y Q3 degradan la coherencia respecto a Q4–Q6; el autor recomienda Q2_K_L solo para sistemas con muy poca VRAM.
- Cuantizar la caché KV puede afectar al cuello de botella MLA de 256 dimensiones; se recomienda F16.
- La licencia apache-2.0 permite uso comercial, siempre con atribución y avisos correspondientes.
- No se detalla la longitud de contexto efectiva ni los límites de idioma; aunque se declaran 24 idiomas, el rendimiento por idioma no está verificado en los datos disponibles.
- El benchmark histórico de conversión (dequantización FP8→F16) muestra que una conversión incorrecta degrada la calidad; conviene validar el quant elegido en el caso de uso concreto.
- La fecha de actualización reciente (2026-12-27) y las correcciones indican que conviene revisar la versión del archivo antes de producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnlistedGhost/Mistral-Small-4-119B-2603-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
