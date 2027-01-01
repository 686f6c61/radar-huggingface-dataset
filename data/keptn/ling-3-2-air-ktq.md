# keptn/ling-3.2-air-ktq

## Resumen

Ling-3.2-air KTQ es una cuantización del modelo multimodal inclusionAI/Ling-3.2-air, un transformer MoE con capacidades de visión y vídeo, publicada por el usuario keptn. La cuantización emplea KTQ-v1 (Knapsack Trellis Quant) con el formato EXL3-V3, orientada a GPUs AMD RDNA 4 (Radeon AI PRO R9700 de 32 GiB) y al runtime Radiance mediante el plugin radiance-ktq. El objetivo es reducir los requisitos de VRAM del modelo original manteniendo la fidelidad de la distribución de salida mediante una asignación de bits por experto en una frontera de Pareto continua.

Se distribuyen dos variantes: `m369` (57,86 GiB, ideal para 2x 32 GB con contexto completo de 131.072 tokens en VRAM) y `m516` (78,67 GiB, orientada a 4x 32 GB o despliegues con expertos por niveles). Ambas preservan el codificador de visión y vídeo en BF16 (333 tensores), el borrador especulativo MTP de una capa, las proyecciones KDA fusionadas y las claves de cuantización de activaciones densas `a8g128`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 42 capas, 35 con atención lineal KDA y 7 con MLA comprimida, más 1 capa MTP de borrador especulativo; codificador vision+video `qwen3_moe_vit` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 131.072 tokens (BF16) |
| Tipos de cuantización | KTQ-v1 sobre EXL3-V3 (`mad`, escalera fraccional 1/8 bpw), mixta por experto (rutas entre K2.75 y K5.5 según tier); activaciones densas en `a8g128` (208 claves); KV cache en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato propio de Radiance) |

## Arquitectura y entrenamiento

La arquitectura subyacente combina 35 capas de atención lineal KDA (de bajo coste de memoria) con 7 capas de atención MLA comprimida; la caché KV resultante ocupa aproximadamente 9,00 KiB/token en BF16. Además, incluye una capa MTP (blk.42) que actúa como borrador de decodificación especulativa nativa, y un codificador `qwen3_moe_vit` con `mrope_section=[8,12,12]` para procesar imágenes (`image_token_id=157157`) y vídeo (`video_token_id=156909`). Los pesos de los expertos se reparten por cuantización K individual (K4.25..K5.5 en m516; K2.75..K5.0 en m369) siguiendo una frontera de Pareto calculada sobre el límite real de VRAM.

El modelo original fue entrenado con enmascarado estricto de pérdida solo en turnos del asistente, de acuerdo con las notas del autor. La cuantización KTQ-v1 se calibra y evalúa mediante divergencia KL sobre el conjunto `eval160`, comparando contra el checkpoint BF16 original de Hugging Face. No se describe en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni detalles de RLHF o DPO.

## Capacidades

- Generación de texto multimodal: entrada imagen-texto y vídeo-texto (`pipeline_tag: image-text-to-text`).
- Comprensión de vídeo (codificador qwen3_moe_vit preservado en BF16).
- Razonamiento y conversación multi-turno con ventana de 131.072 tokens.
- Decodificación especulativa nativa con MTP-3 y ventana adaptativa.
- Soporte de atención a tokens de imagen y vídeo mediante identificadores dedicados.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información del repositorio.

## Casos de uso

- Atención al cliente multimodal con imágenes: usar el modelo con `vision-tower-placement: ram` para gestionar conversaciones donde el cliente adjunta capturas o fotos, aprovechando 131k tokens de contexto para mantener historial largo sin pérdida de calidad gracias a las capas KDA.
- Descripción y análisis de vídeo en producción: procesar transcripciones de vídeo en streaming con el codificador qwen3_moe_vit y el contexto completo de 131k tokens para resumir reuniones o generar subtítulos.
- Asistente de código con imágenes de diagramas: el modelo puede alternar texto y diagramas de arquitectura, útil en pipelines de revisión de PRs donde los desarrolladores adjuntan capturas de errores.
- Despliegue on-premise en 2x Radeon AI PRO R9700: la variante `m369` cabe completamente en VRAM (0 bytes de offload) y ofrece 228,8 tok/s en decodificación con MTP-3, lo que la hace apta para servidores de inferencia internos con 131k de contexto.
- Evaluación de agentes multi-paso con contexto largo: usar `m516` en 4x 32 GB (mayor precisión, 95,49% top-1) para tareas de razonamiento con trazas largas que requieren mantener cientos de miles de tokens de herramientas y observaciones.
- Investigación en cuantización extrema: el repositorio incluye recetas `.recipe` y benchmarks KL detallados, útil para estudiar la frontera de Pareto bits/precisión en modelos MoE multimodales.
- Servicio con prefill rápido (6.782 tok/s a 2k, 3.739 tok/s a 64k) para aplicaciones con prompts largos de consulta sobre documentos escaneados.

## Benchmarks y rendimiento

| Tier | Tamaño `.rad` | bpw expertos | Top-1 `general` | KL media `general` | KL media `all` | Decode MTP-3 |
|---|---:|---:|---:|---:|---:|---:|
| `ktq-v1-m369` | 57,86 GiB | 3,6854 | 92,69% | 0,03384 | 0,08185 | 228,8 tok/s |
| `ktq-v1-m516` | 78,67 GiB | 5,1646 | 95,49% | 0,01401 | 0,04922 | TP4 no medido |

Mediciones adicionales publicadas por el autor: PPL `general` para m369 `6,2951` frente a `6,2704` de referencia (1,0039x); prefill de 6.782 tok/s a 2k y 3.739 tok/s a 64k en 2x R9700. La rejilla `eval160 general` contiene 53.179 posiciones no-chat; la rejilla `all` contiene 74.476 posiciones sobre 160 documentos.

## Requisitos de hardware

- VRAM estimada en inferencia: 57,86 GiB (m369) o 78,67 GiB (m516) en pesos `.rad`; con caché KV BF16 y 131k de contexto se añade espacio adicional, cubierto por configuraciones de 2x32 GB o 4x32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB (RDNA 4, ROCm). El autor indica explícitamente que `m369` requiere 2x R9700 (TP=2) y `m516` 4x R9700 (TP=4) o 2x R9700 con `expert_tiered`.
- Cabe en GPU de consumo: no disponible (no hay validación publicada sobre GPUs RDNA4 de consumo).
- Opciones de despliegue: runtime Radiance con el plugin radiance-ktq (`ktq-2.9.0-r0.6.10` o superior, módulos `bailing_ktq`, `ktqi`, `libr4d_bailing`), kernels `libr4d_bailing,libr4d,libavx,ktqi,spechub`; configuración de ejemplo `examples/ling-air-vl-tp2.yaml`.
- Latencia y throughput estimados: 228,8 tok/s en decodificación (b=1, MTP-3) en 2x R9700 TP2 con P2P activo; prefill de 6.782 tok/s a 2k y 3.739 tok/s a 64k. Con MTP-0 para decodificación clásica: ocupación de 2,2 sesiones completas de 131k.
- Requiere colocar el codificador de visión (828,68 MiB) en RAM host fijada (`vision-tower-placement: ram`) para alcanzar el límite anunciado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Rendimiento relativo |
|---|---|---|---|---|---|
| `keptn/ling-3.2-air-ktq` | MoE, no disponible | 131.072 | MIT | `.rad`, Radiance (AMD RDNA4) | 92,69%–95,49% top-1 en eval160 |
| `inclusionAI/Ling-3.2-air` (base BF16) | MoE, no disponible | no disponible | no disponible | safetensors BF16 | Referencia de KL/PPL |
| Qwen4-35B-A3B | 35B totales / A3B activos (según referencias del autor) | no disponible | no disponible | no disponible | Mencionado por el autor como patrón de enmascarado de pérdida |

No se han encontrado comparativas de rendimiento directas frente a otros modelos cuantizados en la información disponible.

## Limitaciones y advertencias

- Requiere hardware AMD RDNA 4 (Radeon AI PRO R9700) y el runtime Radiance con el plugin radiance-ktq; no es desplegable con vLLM, llama.cpp, Ollama ni TGI en el formato `.rad`.
- La cuantización introduce pérdida: KL media 0,03384 (m369) frente a 0,01401 (m516) sobre el slice general; en prompts de usuario con enmascarado de pérdida el PPL de referencia es mayor (hasta 84,66 en algunos casos), por lo que el comportamiento en chat real puede degradarse más que en general.
- Dependencia de la RAM host para el codificador de visión (828,68 MiB) y de la co-ubicación de 383,75 MiB/rank de embeddings; configuraciones sin RAM fijada pueden no alcanzar la ventana de 131k.
- No se han publicado evaluaciones de sesgos, alucinación ni idioma; no es posible verificar comportamiento fuera del inglés de forma fiable.
- La licencia MIT del artefacto cuantizado cubre los pesos subidos; deben verificarse las condiciones del modelo base inclusionAI/Ling-3.2-air antes de uso comercial.
- El borrador MTP y la decodificación especulativa están pensados para Radiance; en otros runtimes no funcionarán de forma nativa.
- El repositorio no documenta cuantizaciones alternativas ni soporte en GPUs NVIDIA.

## Enlaces

- Repositorio del modelo: https://huggingface.co/keptn/ling-3.2-air-ktq
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Pesos m369: https://huggingface.co/keptn/ling-3.2-air-ktq/blob/main/ling-3.2-air-ktq-v1-m369.rad
- Pesos m516: https://huggingface.co/keptn/ling-3.2-air-ktq/blob/main/ling-3.2-air-ktq-v1-m516.rad
- Receta m369: recipes/ling-3.2-air-ktq-v1-m369.recipe
- Receta m516: recipes/ling-3.2-air-ktq-v1-m516.recipe
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
