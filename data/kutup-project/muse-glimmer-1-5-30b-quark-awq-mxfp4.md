# kutup-project/Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4 es una cuantización de precisión reducida del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el proyecto kutup-project. Combina dos técnicas de compresión: cuantización OCP MXFP4 (bloques de 32 elementos con escalas E8M0) sobre las capas lineales de atención y MLP del modelo de lenguaje, y suavizado AWQ sobre las proyecciones MLP, aplicadas mediante la herramienta AMD Quark. El resultado reduce el peso en BF16 de 59,6 GB a 21,7 GiB, manteniendo en BF16 exacto el `lm_head`, los embeddings, el `vision_tower`, el `vision_adapter` y la proyección de visión.

El modelo resuelve el problema de desplegar un modelo de 30B con capacidades de visión y contexto muy largo en hardware AMD Radeon AI PRO R9700 (gfx1201). La model card reporta resultados verificados con vLLM ROCm v0.35.0: en configuración de 2 GPUs con tensor parallelism (TP=2) alcanza 1.048.576 tokens de contexto con 60,0 tok/s en decodificación de un solo flujo y 172,2 tok/s con 8 flujos concurrentes, usando un drafter especulativo FP8 (DFlash-2 K=15). En una sola R9700 (TP=1) mantiene 131.072 tokens de contexto y 16,0 tok/s.

Es relevante ahora porque demuestra un pipeline de cuantización MXFP4 + AWQ funcional sobre ROCm, con kernels nativos (`radiance_mxfp4_fp8.so`) y sin fallbacks a AITER, lo que permite ejecutar un modelo multimodal de 30B con contexto de un millón de tokens en dos GPUs de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + vision tower con adaptador y proyección); detalles internos no disponibles |
| Parametros totales | 17.194.763.264 (metadatos del Hub); el modelo base se denomina 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (TP=2, con drafter); 131.072 tokens (TP=1) |
| Tipos de cuantizacion | MXFP4 (group_size=32, escalas E8M0) + AWQ en MLP; BF16 en lm_head, embeddings y componentes de visión; drafter opcional en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vllm) |

## Arquitectura y entrenamiento

La model card describe la receta de cuantización, no el entrenamiento del modelo base. La cuantización se aplica a 260 capas lineales repartidas en 52 capas del modelo de lenguaje (atención y MLP). Las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a OCP MXFP4 con escalas E8M0 por grupo de 32 y suavizado AWQ calibrado con 128 muestras de `pileval`, aplicado entre `pre_feedforward_layernorm` y las proyecciones. La atención también se cuantiza a MXFP4 sin AWQ.

Los componentes que no se cuantizan son `lm_head`, `embed_tokens`, `vision_tower`, `vision_adapter` y `vision_projection`, que permanecen en BF16 exacto. La model card indica que las 260 capas MXFP4 se ejecutan con el kernel nativo `radiance_mxfp4_fp8.so`, sin fallbacks a AITER, y que el drafter FP8 DFlash-2 usa `radiance_fp8_gemm.so`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprensión de imágenes: el modelo base incluye `vision_tower`, `vision_adapter` y `vision_projection`, y la model card reporta "Vision & Tools: PASS" en las pruebas de la cuantización.
- Soporte de herramientas (tool calling) verificado en las pruebas de la model card ("Vision & Tools: PASS").
- Contexto muy largo: hasta 1.048.576 tokens en TP=2 y 131.072 tokens en TP=1.
- Decodificación especulativa con un drafter FP8 opcional (DFlash-2, K=15) para acelerar la generación.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto) gracias a su pipeline `image-text-to-text` y a un contexto de hasta 1M tokens en TP=2, lo que permite mantener historiales largos sin truncar.
- Análisis de documentos extensos con imágenes: con 131.072 tokens en una sola R9700 o 1.048.576 en dos, puede procesar informes, contratos o manuales técnicos que incluyan figuras y tablas en una sola pasada.
- Automatización con tool calling: la model card verifica el soporte de herramientas, por lo que puede integrarse en agentes que consulten APIs o bases de datos y encadenen varias llamadas.
- Despliegue en infraestructura AMD: es adecuado para entornos con GPUs Radeon AI PRO R9700 y ROCm, donde los kernels nativos MXFP4 evitan dependencias de CUDA y permiten servir el modelo con vLLM ROCm.
- Servicio de alto rendimiento con concurrencia: en TP=2 con drafter alcanza 172,2 tok/s con 8 flujos concurrentes (21,5 tok/s por flujo), suficiente para servir a varios usuarios simultáneos en una API interna.
- Prototipado y evaluación de cuantización: el repositorio sirve como referencia reproducible de una receta Quark AWQ + MXFP4 con benchmarks publicados, útil para validar pipelines de compresión antes de aplicarlos a otros modelos.
- Investigación con contexto de un millón de tokens: permite experimentar con tareas de recuperación y razonamiento sobre ventanas de 1M tokens en hardware de dos GPUs, algo poco habitual en modelos de este tamaño.

## Benchmarks y rendimiento

La model card no publica benchmarks académicos (MMLU, HumanEval, GSM8K, etc.). Sí incluye mediciones de rendimiento de inferencia verificadas en Radeon AI PRO R9700 (gfx1201), con caché KV en BF16:

| Hardware | Drafter | Pesos / GPU | Contexto | Pool KV (VRAM) | Prefill en frío (8,5K) | TTFT en caché | Decode (1 flujo, T=0) | 8 flujos concurrentes | Visión y herramientas |
|---|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| 2× R9700 (TP=2) | Muse-Glimmer-1.5-30B-assistant-FP8 (DFlash-2 K=15) | 14,02 GiB | 1.048.576 | 1.390.188 tok (1,33× @ 1M) | 1.466 tok/s | 0,21 s | 60,0 tok/s | 172,2 tok/s (21,5/flujo) | PASS |
| 1× R9700 (TP=1) | Ninguno | 21,71 GiB | 131.072 | 265.147 tok (2,02× @ 128K) | 2.677 tok/s | 0,28 s | 16,0 tok/s | — | PASS |

No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para pesos: 21,71 GiB en una sola GPU (TP=1) o 14,02 GiB por GPU en TP=2, según la model card.
- VRAM adicional para KV cache: el pool reportado es de 265.147 tokens en una R9700 con 128K de contexto y de 1.390.188 tokens en dos R9700 con 1M de contexto (caché KV en BF16).
- GPUs verificadas: AMD Radeon AI PRO R9700 (gfx1201), en configuraciones de 1 y 2 unidades.
- GPUs NVIDIA: no disponible; la cuantización está orientada a ROCm y AMD Quark.
- Cabe en GPU de consumo: no disponible; los 21,71 GiB de pesos en TP=1 exceden la VRAM de la mayoría de GPUs de consumo, aunque no se han publicado pruebas en ellas.
- Opciones de despliegue: vLLM ROCm (`vllm/vllm-openai-rocm:v0.35.0`) mediante el repositorio `kutup-inference`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT en caché de 0,21 s (TP=2) y 0,28 s (TP=1); prefill en frío de 1.466 tok/s (TP=2) y 2.677 tok/s (TP=1) para 8,5K tokens; decodificación de 60,0 tok/s (TP=2 con drafter) y 16,0 tok/s (TP=1 sin drafter).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada. La única comparación disponible es con la variante hermana publicada por el mismo autor:

| Modelo | Cuantización | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4 | MXFP4 + AWQ (MLP), BF16 en visión y embeddings | 21,7 GiB | hasta 1.048.576 (TP=2) | Apache 2.0 | Hugging Face, vLLM ROCm |
| Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn | MXFP4 en MLP + FP8 en atención | 23,0 GB | no disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (base) | BF16 | 59,6 GB | no disponible | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- La cuantización MXFP4 con group_size=32 introduce pérdida de precisión frente al BF16 original; no se han publicado evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen esa degradación.
- El AWQ se aplica solo a las proyecciones MLP; la atención se cuantiza a MXFP4 sin suavizado, lo que puede afectar más a tareas sensibles a la atención de largo contexto.
- Los resultados de rendimiento están verificados únicamente en AMD Radeon AI PRO R9700 con ROCm y vLLM ROCm v0.35.0; el comportamiento en otras GPUs o versiones de software no está documentado.
- La configuración de 1M de contexto requiere dos GPUs en TP=2 y el drafter FP8; en una sola GPU el contexto máximo verificado es de 131.072 tokens.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuya licencia no se detalla en la información proporcionada.
- El repositorio tiene 24 descargas y 0 likes, por lo que la validación comunitaria es mínima; conviene reproducir los benchmarks antes de usarlo en producción.
- No se mencionan opciones de despliegue fuera de vLLM ROCm y el repositorio `kutup-inference`, lo que limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-AWQ-MXFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante MXFP4 + FP8 en atención: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-Quark-MXFP4-FP8Attn
- Drafter especulativo FP8: https://huggingface.co/kutup-project/Muse-Glimmer-1.5-30B-assistant-FP8
- Repositorio de inferencia: https://github.com/kutup-project/kutup-inference
- Recetas y benchmarks: https://inference.kutup.dev
