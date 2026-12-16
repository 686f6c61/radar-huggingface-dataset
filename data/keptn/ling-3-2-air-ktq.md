# keptn/ling-3.2-air-ktq

## Resumen

Ling-3.2-air-ktq es una cuantización de precisión mixta del modelo multimodal inclusionAI/Ling-3.2-air, publicada por el usuario keptn dentro del ecosistema Radiance. Emplea el esquema KTQ-v1 (Knapsack Trellis Quant, formato EXL3-V3 con cuantización fraccional en escalera de 1/8 bit por peso) y está orientada a GPUs AMD de arquitectura RDNA 4, concretamente la Radeon AI PRO R9700 de 32 GiB. El repositorio ofrece dos variantes: una de 57,86 GiB pensada para ejecución completa en VRAM sobre dos tarjetas en tensor parallelism (TP2) y otra de 78,67 GiB para cuatro tarjetas (TP4) o despliegue por niveles.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) que combina atención lineal KDA en 35 de sus 42 capas con atención MLA comprimida en las 7 restantes, más una capa MTP de decodificación especulativa. Incluye codificador de visión y vídeo en BF16 y soporta entrada image-text-to-text con hasta 131.072 tokens de contexto. Su relevancia radica en demostrar que un modelo multimodal MoE de gran tamaño puede servirse íntegramente en VRAM en hardware AMD de consumo profesional con pérdida de calidad medida y controlada (KL media de 0,034 en la variante m369).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal KDA (35 capas) y MLA comprimida (7 capas), más 1 capa MTP para decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (BF16) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`, escalera fraccional de 1/8 bpp); expertos enrutados entre K2.75 y K5.5 según variante; activaciones densas `a8g128` (208 claves) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.2-air emplea una arquitectura híbrida que alterna atención lineal KDA en la mayor parte de las capas con atención MLA comprimida en un subconjunto reducido, lo que reduce drásticamente el coste de la caché KV (9,00 KiB por token en BF16). Incluye un codificador de visión y vídeo `qwen3_moe_vit` de 333 tensores en BF16 con `mrope_section=[8, 12, 12]`, y una capa MTP (blk.42) que actúa como borrador especulativo nativo. Según la model card, el modelo base fue post-entrenado con enmascaramiento estricto de pérdida solo en turnos del asistente, lo que explica que los tokens de prompt del usuario presenten una perplejidad de referencia mucho mayor (16,11 frente a 6,27 en posiciones generales).

La cuantización KTQ-v1 coloca cada nivel de bits directamente sobre una frontera de Pareto continua de 960 unidades, usando techos reales de VRAM en servicio y curvatura previa a la saturación en lugar de pasos redondos arbitrarios. Los archivos conservan íntegro el codificador de visión y vídeo, las proyecciones fusionadas `attn_fg` de KDA, los expertos compartidos y el tronco denso en K6.0, y las 208 claves de cuantización de activaciones densas `a8g128`. La variante m369 asigna entre K2.75 y K5.0 a los expertos enrutados (3,6854 bpw efectivos); la m516, entre K4.25 y K5.5 (5,1646 bpw).

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen y vídeo (pipeline image-text-to-text).
- Procesamiento de vídeo mediante el codificador `qwen3_moe_vit` con `mrope_section=[8, 12, 12]` y tokens dedicados (`image_token_id=157157`, `video_token_id=156909`).
- Decodificación especulativa nativa mediante capa MTP, con hasta 3 tokens especulativos (`num-speculative-tokens: 3`, `draft-window: adaptive`).
- Contexto largo de 131.072 tokens con caché KV BF16 y atención MLA comprimida.
- Capacidades de agente y tool calling inferidas del slice `chat_tool_agentic` presente en la evaluación del autor.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos e imágenes en producción: el modelo acepta entrada image-text-to-text con 131.072 tokens de contexto, lo que permite procesar informes extensos con figuras, tablas o capturas en una sola pasada sin trocear el contenido.
- Comprensión de vídeo para moderación o etiquetado: el codificador de vídeo en BF16 y los tokens de vídeo dedicados permiten clasificar y describir secuencias cortas en pipelines de revisión de contenido.
- Asistentes agénticos con tool calling: el modelo base fue post-entrenado con pérdida enmascarada solo en turnos del asistente y el autor evalúa un slice `chat_tool_agentic`, lo que lo hace adecuado para flujos multi-paso con llamadas a herramientas.
- Despliegue en infraestructura AMD: al estar cuantizado para RDNA 4 y servirse con Radiance y el plugin `radiance-ktq`, encaja en clústeres con Radeon AI PRO R9700 donde no hay GPUs NVIDIA disponibles.
- Servicio de chat de contexto largo en dos tarjetas: la variante m369 permite una sesión completa de 131k tokens con MTP-3 activo y cero offload de expertos sobre 2x 32 GB, útil para atención al cliente con historial extenso.
- Evaluación comparativa de cuantizaciones: las recetas y métricas KL publicadas permiten reproducir el ladder de precisión y elegir el punto de operación según el presupuesto de VRAM en un pipeline de investigación.

## Benchmarks y rendimiento

| Metrica | m369 (57,86 GiB) | m516 (78,67 GiB) | HF Ref (FP8->BF16, 124,9 GiB) |
|---|---:|---:|---:|
| `eval160 general` Top-1 | 92,69 % | 95,49 % | 100,00 % |
| `eval160 general` KL media | 0,03384 | 0,01401 | 0,00000 |
| `eval160 all` KL media | 0,08185 | 0,04922 | no disponible |
| PPL candidato / referencia | 6,2951 / 6,2704 | 6,2674 / 6,2704 | 6,2704 / 6,2704 |
| Decode b=1 con MTP-3 | 228,8 tok/s | no medido (TP4) | no disponible |
| Prefill | 6.782 tok/s a 2k; 3.739 tok/s a 64k | no disponible | no disponible |

Mediciones realizadas sobre 2x Radeon AI PRO R9700 en TP2 con P2P activado, `kv-cache-dtype: bf16`, Radiance 2.9.0 y `ktq-2.9.0-r0.6.7`. La KL se calcula con top-512 más cola frente al checkpoint HF sin cuantizar dequantizado de FP8 a BF16 en bloques de [128, 128].

## Requisitos de hardware

- VRAM para m369: 28,33 GiB por tarjeta en TP2 con MTP-3, más 383,75 MiB de RAM de host para `token_embd` y 828,68 MiB para el codificador de visión y vídeo (1,18 GiB totales).
- VRAM para m516: 78,67 GiB totales, distribuidos en TP4 sobre 4x 32 GB, o en TP2 con expertos por niveles.
- GPU objetivo: Radeon AI PRO R9700 de 32 GiB (RDNA 4). No se documenta soporte para GPUs de consumo doméstico ni para NVIDIA.
- Despliegue: Radiance 2.9.0 o superior con el plugin `ktq-2.9.0-r0.6.10` o posterior (`bailing_ktq`, `ktqi`, `libr4d_bailing`). Configuración YAML de referencia en `examples/ling-air-vl-tp2.yaml`.
- Ajustes críticos de rendimiento: `vision-tower-placement: ram`, `max-num-batched-tokens: 2048`, `num-speculative-tokens: 3`, `draft-window: adaptive` y `kernels: "libr4d_bailing,libr4d,libavx,ktqi,spechub"`.
- Throughput medido en TP2: 228,8 tok/s en decodificación (b=1, MTP-3) y 6.782 tok/s de prefill a 2k, 3.739 tok/s a 64k.
- Concurrencia: la configuración de referencia usa `max-num-seqs: 8` y permite 1,0 sesión completa de 131k con MTP-3 o 2,2 sesiones con MTP-0 en TP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/ling-3.2-air-ktq (m369) | no disponible | 131.072 | KL media 0,03384 en `eval160 general` | MIT | Hugging Face, formato `.rad` |
| keptn/ling-3.2-air-ktq (m516) | no disponible | 131.072 | KL media 0,01401 en `eval160 general` | MIT | Hugging Face, formato `.rad` |
| inclusionAI/Ling-3.2-air (FP8->BF16) | no disponible | 131.072 | Referencia (KL 0) | no disponible | Hugging Face |
| Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card como patrón de entrenamiento comparable |

La model card menciona Qwen4-35B-A3B únicamente como referencia del patrón de enmascaramiento de pérdida, no como comparativa de rendimiento. No se han publicado comparativas frente a otros modelos cuantizados en la información disponible.

## Limitaciones y advertencias

- El modelo está cuantizado específicamente para RDNA 4 y el runtime Radiance; no es portable a llama.cpp, vLLM, Ollama ni TGI sin reconversión.
- La variante m369 pierde un 7,31 % de Top-1 frente a la referencia en `eval160 general` y eleva la KL máxima a 7,420; la m516 reduce la pérdida a 4,51 % de Top-1.
- El modelo base fue entrenado con enmascaramiento de pérdida solo en turnos del asistente, por lo que los tokens de prompt del usuario tienen perplejidad de referencia alta (hasta 84,66 en prompts individuales); esto puede afectar a evaluaciones centradas en el turno del usuario.
- El codificador de visión y vídeo debe residir en RAM de host fijada (`vision-tower-placement: ram`) para alcanzar las cifras de VRAM publicadas; colocarlo en VRAM reduce el contexto disponible.
- El repositorio ocupa 146,6 GB y las descargas registradas son 33, con 0 likes: es un artefacto reciente y poco validado por la comunidad.
- No se documentan sesgos conocidos, idiomas soportados ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- La licencia MIT del artefacto cuantizado no garantiza que el modelo base inclusionAI/Ling-3.2-air tenga la misma licencia; conviene verificar los términos del modelo original antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ling-3.2-air-ktq
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración TP2 de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ling-air-vl-tp2.yaml
