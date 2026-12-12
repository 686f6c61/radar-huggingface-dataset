# keptn/lingsante-3.1-air-vl-ktq

## Resumen

LingSante-3.1-air-VL KTQ-v1 es una cuantización de precisión mixta del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por el usuario keptn. El modelo base es un transformer MoE con capacidades de visión y vídeo (image-text-to-text), y esta versión lo empaqueta en el formato propietario KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 en variante `mad`, con una escalera fraccional de 1/8 bits por peso) para su ejecución en GPUs AMD RDNA 4 mediante el runtime Radiance.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue optimizado para hardware AMD con ROCm. El autor ofrece tres niveles de cuantización situados sobre una frontera de Pareto de VRAM, con métricas de divergencia KL medidas contra la referencia BF16 sin cuantizar, lo que permite evaluar la pérdida de calidad de forma cuantitativa antes de desplegar.

El repositorio ocupa 218 GB e incluye los tres ficheros `.rad` junto con las recetas de cuantización. La información sobre arquitectura interna, datos de entrenamiento y benchmarks académicos del modelo base no está disponible en la documentación proporcionada; los datos disponibles se limitan a las métricas de fidelidad de la cuantización y a las cifras de rendimiento en inferencia medidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión y vídeo); atención híbrida KDA lineal + MLA comprimida; encoder de visión `qwen3_moe_vit` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | KTQ-v1 (EXL3-V3 `mad`, escalera fraccional de 1/8 bpw); tres niveles: m381 (~3.81 bpw), m455 (~4.55 bpw), m510 (~5.10 bpw); cuantización de activaciones `a8g128` |
| Idiomas soportados | EN, DE, ZH (según los conjuntos de evaluación `med_eval_v1`); cobertura completa no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (formato nativo del runtime Radiance); referencia BF16 en safetensors vía Hugging Face |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida en la que 35 de las 42 capas utilizan atención lineal KDA y solo 7 capas usan MLA con caché KV comprimida (7,875 KiB por token en BF16). Incorpora un encoder de visión y vídeo `qwen3_moe_vit` con 333 tensores en BF16, `mrope_section=[8, 12, 12]`, `image_token_id=157157` y `video_token_id=156909`, además de proyecciones `attn_fg` fusionadas y expertos compartidos `K6.0` con tronco denso. La cuantización preserva íntegramente el encoder multimodal y añade metadatos de cuantización de activaciones `a8g128` para acelerar el prefill y el decode en contextos largos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por fases de RLHF o DPO. La innovación técnica destacable de esta publicación es el propio esquema KTQ-v1, que combina una escalera fraccional de bits por peso con asignación tipo knapsack sobre la frontera de Pareto de VRAM, midiendo la curvatura log-Kneedle en lugar de usar pasos de bitrate redondos arbitrarios. El autor reporta decodificación especulativa con `spec-ngram: 4` y ventana de borrador adaptativa.

## Capacidades

- Generación de texto e imagen-a-texto en un único pipeline (`image-text-to-text`).
- Comprensión de imágenes y vídeo mediante el encoder `qwen3_moe_vit` preservado en BF16.
- Razonamiento multimodal y respuesta a preguntas sobre documentos visuales.
- Dominio médico y biomédico reforzado (etiqueta `medical`, evaluación `med_eval_v1`).
- Soporte multilingüe limitado a EN, DE y ZH según los conjuntos de evaluación.
- Contexto largo de hasta 131.072 tokens con caché KV BF16.
- Decodificación especulativa mediante n-gramas para acelerar la generación.
- No se documenta soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Análisis de documentación clínica multimodal: el modelo puede procesar informes médicos con imágenes asociadas (radiografías, histologías) en EN, DE o ZH, aprovechando el ajuste específico reflejado en la evaluación `med_eval_v1` y su contexto de 131k tokens para ingerir historiales completos.
- Transcripción y descripción de vídeo: gracias al encoder de vídeo preservado en BF16 y a los tokens de vídeo dedicados, resulta adecuado para generar descripciones, resúmenes o índices de contenido audiovisual en pipelines de catalogación.
- Procesamiento de documentos escaneados de gran extensión: con 131.072 tokens de contexto y prefill medido en 5.975 tok/s sobre 2x R9700 a 64k, permite ingerir contratos o expedientes completos con sus figuras en una sola pasada.
- Despliegue en infraestructura AMD on-premise: el formato KTQ-v1 y el runtime Radiance están diseñados específicamente para Radeon AI PRO R9700 de 32 GiB, lo que permite montar un servidor de inferencia multimodal sin GPUs NVIDIA.
- Asistencia a radiología como segunda lectura: el modelo puede generar descripciones preliminares de estudios de imagen que un profesional revise después, con la advertencia de que las métricas de fidelidad de cuantización no equivalen a validación clínica.
- Servicio de atención al cliente con soporte de capturas de pantalla: el modelo acepta pares imagen-texto, por lo que puede interpretar capturas de error o interfaces de usuario enviadas por clientes y responder en el mismo hilo conversacional.
- Investigación sobre cuantización extrema: las recetas y métricas KL publicadas permiten reproducir experimentos de compresión a 3-5 bits por peso sobre modelos MoE multimodales, comparando la degradación entre niveles.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks académicos. Se midieron sobre 2x Radeon AI PRO R9700 (TP2, P2P activo, `kv-cache-dtype: bf16`, Radiance 2.9.0 + ktq-2.9.0-r0.6.7).

Conjunto `med_eval_v1` (96 documentos, 61.129 posiciones, EN/DE/ZH, PPL de referencia BF16 7,8190):

| Modelo | Tamano | KL media | KL mediana | KL p99 | Top-1 | PPL (cand/ref) | PPLx |
|---|---:|---:|---:|---:|---:|---|---:|
| HF BF16 (referencia) | 237,47 GiB | 0,00000 | 0,00000 | 0,0000 | 100,00% | 7,8190 / 7,8190 | 1,0000x |
| ktq-v1-m510 | 76,27 GiB | 0,03522 | 0,00515 | 0,5646 | 93,65% | 7,8619 / 7,8190 | 1,0055x |
| ktq-v1-m455 | 68,61 GiB | 0,04092 | 0,00639 | 0,6344 | 93,06% | 7,8270 / 7,8190 | 1,0010x |
| ktq-v1-m381 | 58,16 GiB | 0,05669 | 0,01042 | 0,8462 | 91,75% | 7,8191 / 7,8190 | 1,0000x |

Conjunto `eval160` (160 documentos, 74.476 posiciones, PPL de referencia BF16 5,5034):

| Modelo | Tamano | KL media | KL mediana | KL p99 | Top-1 |
|---|---:|---:|---:|---:|---:|
| HF BF16 (referencia) | 237,47 GiB | 0,00000 | 0,00000 | 0,0000 | 100,00% |
| ktq-v1-m510 | 76,27 GiB | 0,03106 | 0,00336 | 0,5232 | no disponible |
| ktq-v1-m455 | 68,61 GiB | no disponible (cifra truncada en la model card) | no disponible | no disponible | no disponible |
| ktq-v1-m381 | 58,16 GiB | no disponible (cifra truncada en la model card) | no disponible | no disponible | no disponible |

Rendimiento en inferencia medido por el autor:

| Configuracion | Prefill | Decode (b=1) |
|---|---:|---:|
| 2x R9700, TP2, 64k contexto | 5.975 tok/s | 122,9 tok/s (m381) |
| 4x R9700, TP4 | no disponible | no disponible |

## Requisitos de hardware

- VRAM para m381: 28,47 GiB por tarjeta en TP2 con 2x R9700 de 32 GiB; cubre una sesión completa de 131k tokens en VRAM pura con 0 B de offload de expertos.
- VRAM para m455: 16,90 GiB por tarjeta en TP4; soporta el pool KV BF16 de 8 x 131.072 tokens íntegramente en VRAM.
- VRAM para m510: 18,81 GiB por tarjeta en TP4; misma cobertura de contexto que m455.
- RAM de host: 828,68 MiB para el encoder de visión y vídeo (colocado en RAM fijada con `vision-tower-placement: ram`) más 191,88 MiB por rango en TP4 o 383,75 MiB en TP2 para `token_embd`.
- GPU recomendadas: AMD Radeon AI PRO R9700 de 32 GiB (RDNA 4) en configuraciones de 2 o 4 tarjetas. No se documenta soporte para GPUs NVIDIA ni para GPUs de consumo.
- No cabe en GPUs de consumo: el requisito mínimo documentado es 2x 32 GiB.
- Opciones de despliegue: runtime Radiance (imagen oficial) con el plugin `radiance-ktq` versión `ktq-2.9.0-r0.6.7` o superior, que aporta `bailing_ktq`, `ktqi` y `libr4d_bailing`. Configuración de referencia en `examples/ling-air-vl-tp2.yaml`.
- Ajustes críticos de serving: `vision-tower-placement: ram`, `max-num-batched-tokens: 2048`, `spec-ngram: 4` con `draft-window: adaptive`, y `kernels: "libr4d_bailing,libr4d,libavx,ktqi,spechub"`.
- Throughput: 5.975 tok/s de prefill a 64k y 122,9 tok/s de decode con batch 1 en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| LingSante-3.1-air-VL KTQ-v1 m510 | no disponible | 131.072 | `.rad` | MIT | 4x R9700 32 GiB (TP4) |
| LingSante-3.1-air-VL KTQ-v1 m455 | no disponible | 131.072 | `.rad` | MIT | 4x R9700 32 GiB (TP4) |
| LingSante-3.1-air-VL KTQ-v1 m381 | no disponible | 131.072 | `.rad` | MIT | 2x R9700 32 GiB (TP2) |
| LingSante-3.1-air-VL BF16 (base) | no disponible | 131.072 | safetensors | MIT | 237,47 GiB de VRAM |

No se dispone de información sobre otros modelos multimodales comparables en la documentación proporcionada, por lo que la comparación se limita a los tres niveles de cuantización y a la referencia BF16 del mismo modelo base.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible; las únicas métricas son de fidelidad de cuantización.
- El formato `.rad` y el runtime Radiance son específicos de AMD RDNA 4; no hay soporte documentado para NVIDIA, Apple Silicon ni GPUs de consumo.
- La cuantización introduce divergencia respecto a BF16: la KL media oscila entre 0,031 y 0,057 según el nivel, con colas que alcanzan KL máxima de 9,046 en m510 y 27,464 en m381 sobre `med_eval_v1`, lo que puede traducirse en degradaciones puntuales en generaciones largas.
- El uso en dominio médico no está validado clínicamente; la etiqueta `medical` y la evaluación `med_eval_v1` son indicios de ajuste, no garantías de seguridad para diagnóstico.
- La cobertura de idiomas documentada se limita a EN, DE y ZH; el rendimiento en castellano no está medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de las cifras publicadas.
- El autor no documenta sesgos conocidos, riesgo de alucinación específico ni limitaciones de tool calling.
- La licencia MIT del artefacto de cuantización no exime de verificar la licencia del modelo base inclusionAI/LingSante-3.1-air-VL para uso comercial.
- El despliegue exige ajustes de kernel y plugin muy concretos; configuraciones distintas de las documentadas pueden degradar el throughput o romper el contexto de 131k.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/lingsante-3.1-air-vl-ktq
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP2 de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
