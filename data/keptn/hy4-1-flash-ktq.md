# keptn/hy4.1-flash-ktq

## Resumen

hy4.1-flash-ktq (KTQ-v1) es una cuantización mixta de precisión del modelo multimodal tencent/Hy4.1-flash, publicada por el proyecto KTQuant (usuario keptn) y empaquetada para el runtime Radiance en GPUs AMD RDNA 4 (gfx1201). El modelo base es un MoE multimodal de tipo image-text-to-text con torre de visión SigLIP2, y esta versión lo redistribuye en contenedores `.rad` de tres niveles (`m620`, `m540`, `m480`) pensados para ejecutarse en configuraciones TP4 de 4x 32 GiB VRAM con contexto de 131K tokens.

El problema que resuelve es la imposibilidad de cargar el modelo original en hardware de consumo o de gama profesional: la referencia BF16 ocupa 373.43 GiB en disco y 292.28 GiB en VRAM, mientras que el tier más agresivo (`m480`) reduce el uso a 91.37 GiB de VRAM / 172.52 GiB de disco. Además incorpora un tablero Engram `ktq_eblock` sin pérdida de 81.15 GiB servido desde disco o RAM de host (0 VRAM), un drafter especulativo DFly2.1 de 5 capas y plugins multi-cohort que, según el autor, aún están en desarrollo y testing.

Es relevante ahora porque abre la inferencia de un MoE multimodal grande a estaciones AMD RDNA 4 con TP4, algo que hasta hace poco solo estaba cubierto por ecosistemas CUDA, y porque permite elevar el contexto a 131K tokens con KV en BF16 usando cuantización de 1/8 de bit-por-peso en pasos fraccionales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con torre de visión SigLIP2 (BFL de BF16 preservado); trunk denso y expertos enrutados cuantizados en KTQ-v1 (cub + mad) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (131K BF16 KV en tieres m620/m540; 131K+ en m480) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, pasos fraccionales de 1/8 bpw), cub K8.0 en trunk denso, cub + mad en expertos enrutados, cub K7.0 en drafter especulativo; Engram `ktq_eblock` sin pérdida (lossless) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | `.rad` (contenedores Radiance); repo de 589.6 GB |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer multimodal MoE con pipeline image-text-to-text. La versión KTQ-v1 conserva íntegra la torre de visión SigLIP2 en BF16, la tabla Engram `ktq_eblock` (81.15 GiB, sin pérdida, con 0 VRAM), y ciertas capas críticas en BF16 (`blk.0`, `output.weight`, `attn_kv_a`, `attn_kv_b`, `ffn_latent_out`). Las capas densas del trunk se calibran a `cub K8.0` (sin pesos `a8g128` pre-horneados). Los expertos enrutados usan una combinación balanceada multi-cohort de `cub` + `mad`, con refit de `down_proj` mediante Coupled-SwiGLU.

La innovación principal es el propio esquema KTQ-v1 (Knapsack Trellis Quant), que cuantiza con pasos fraccionales de 1/8 de bit-por-peso y cohortes de precisión mixta gestionadas mediante plugins multi-cohort (`ktqi`, PR #711 de radiance-ktq, que requiere `ktq-2.14.0-r0.7.18+`). También se incluye un drafter especulativo DFly2.1 de 5 capas calibrado en `cub K7.0`, usado con `num-speculative-tokens: 5` para decodificación especulativa. No se han publicado datos de entrenamiento, número de tokens ni composición del dataset en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Procesamiento de visión mediante la torre SigLIP2 conservada en BF16.
- Inferencia con contexto largo: hasta 131K tokens con KV en BF16 (131K+ en el tier m480).
- Decodificación especulativa nativa mediante el drafter DFly2.1 (5 tokens especulativos configurados).
- Decodificación y prefill exactos en FP16 por defecto según el autor.
- Soporte multi-GPU por tensor paralelo (TP4) con `tp-wire: exact` y P2P activado.
- Desplazamiento de componentes fuera de VRAM (Engram en disco o RAM, embeddings y torre de visión en RAM).
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes y contexto de hasta 131K tokens, usando el tier m540 en 4x32 GiB con KV en BF16 y `max-model-len: 131072`.
- Análisis de documentos con imagen y texto: OCR, extracción de tablas y resumen de facturas o informes usando la torre SigLIP2 y el contexto largo; adecuado porque la torre de visión se mantiene en BF16 sin pérdida de calidad.
- Despliegue en estaciones AMD RDNA 4: servicio de inferencia local en 4x Radeon AI PRO R9700 con Radiance 2.14.0 y `radiance-ktq`, aprovechando `embedding-placement: ram` y `vision-tower-placement: ram`.
- Generación asistida con decodificación especulativa: entornos con latencia sensible donde el drafter DFly2.1 permite reducir el coste por token con `num-speculative-tokens: 5`.
- Evaluación offline de calidad de cuantización: los tableros KLD y PPL publicados (wikitext-2 y eval160) permiten comparar tiers y decidir el equilibrio VRAM/calidad antes de producción.
- Inferencia de contexto muy largo en batch pequeño: con `max-num-seqs: 4` y `max-num-batched-tokens: 4096`, se adapta a escenarios de análisis caso por caso con poca concurrencia y contexto grande.

## Benchmarks y rendimiento

El autor publica evaluaciones de fidelidad de la cuantización (KLD y PPL frente a la referencia BF16 + ktq_eblock, 373.43 GiB en disco / 292.28 GiB en VRAM) ejecutadas sobre 4x AMD Radeon AI PRO R9700 (`gfx1201`, Radiance 2.14.0, `spec=0`, prefill FP16 exacto).

Resultados en `wikitext-2-raw-v1` (488 documentos, 295,601 posiciones, PPL de referencia 33.225):

| Tier | VRAM / Disco | Mean KLD | Mediana | p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| m620 | 113.38 / 194.53 GiB | 0.100116 | 0.010431 | 1.6384 | 90.86% | 33.291 |
| m540 | 100.87 / 182.02 GiB | 0.113287 | 0.013418 | 1.8257 | 90.04% | 33.655 |
| m480 | 91.37 / 172.52 GiB | 0.128276 | 0.017680 | 1.9207 | 89.02% | 33.492 |

Resultados en `eval160_v2_4k` (160 documentos, 249,780 posiciones, PPL de referencia 34.662):

| Tier | VRAM / Disco | Mean KLD | Mediana | p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| m620 | 113.38 / 194.53 GiB | 0.187162 | 0.003375 | 5.2202 | 91.27% | 34.836 |
| m540 | 100.87 / 182.02 GiB | 0.195086 | 0.004873 | 5.2574 | 90.61% | 34.893 |
| m480 | 91.37 / 172.52 GiB | 0.212120 | 0.007325 | 5.5972 | 89.62% | 35.117 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM mínima para el tier más agresivo (m480): 91.37 GiB (sin contar el Engram, que va en disco o RAM de host).
- VRAM para el tier intermedio (m540): 100.87 GiB; para el tier de máxima calidad (m620): 113.38 GiB.
- Disco: 172.52 GiB (m480), 182.02 GiB (m540), 194.53 GiB (m620); repositorio completo de 589.6 GB.
- GPU objetivo: AMD RDNA 4 `gfx1201`, configuración TP4 de 4x 32 GiB; el autor ha validado en 4x AMD Radeon AI PRO R9700.
- RAM de host recomendada: ≥ 192 GiB si se coloca el Engram en RAM en lugar de disco (`engram-placement: ram`); con `disk` se usan 0 VRAM y el GPU sizing se calcula solo con la columna Non-Engram.
- Opciones de despliegue: runtime oficial StillDeadcode/Radiance `2.14.0` con plugins `ktquant/radiance-ktq` (PR #711, `r0.7.18+`). Opciones como vLLM, llama.cpp, Ollama o TGI no están soportadas en la información disponible (formato `.rad` propietario).
- Ajustes de despliegue sugeridos: `tp: 4`, `tp-wire: exact`, `p2p: on`, `max-model-len: 131072`, `max-num-seqs: 4`, `max-num-batched-tokens: 4096`, `num-speculative-tokens: 5`.
- Latencia y throughput estimados: no disponibles; solo se documenta decodificación y prefill exactos en FP16 y el uso de decodificación especulativa con 5 tokens.

## Comparativa con modelos similares

El único punto de comparación publicado es la referencia BF16 original del propio modelo base:

| Modelo | VRAM / Disco | Mean KLD (wikitext-2) | Top-1 (wikitext-2) | Licencia |
|---|---:|---:|---:|---|
| tencent/Hy4.1-flash (BF16 + ktq_eblock, referencia) | 292.28 / 373.43 GiB | 0 (referencia) | 100% | no disponible en esta ficha |
| keptn/hy4.1-flash-ktq `m620` | 113.38 / 194.53 GiB | 0.100116 | 90.86% | other |
| keptn/hy4.1-flash-ktq `m540` | 100.87 / 182.02 GiB | 0.113287 | 90.04% | other |
| keptn/hy4.1-flash-ktq `m480` | 91.37 / 172.52 GiB | 0.128276 | 89.02% | other |

No se conocen otros modelos cuantizados equivalentes del mismo modelo base ni alternativas comparables en la información disponible.

## Limitaciones y advertencias

- Se trata de un early preview experimental: los plugins multi-cohort `hyv4flash` y `ktq-v1` siguen en desarrollo activo y no están finalizados para todas las configuraciones de hardware y runtime.
- Requiere la rama/PR #711 de `radiance-ktq` y una versión mínima `ktq-2.14.0-r0.7.18+`; sin esa combinación el contenedor no se carga.
- Hardware actualmente limitado a AMD RDNA 4 (`gfx1201`) con Radiance 2.14.0; no hay soporte declarado para CUDA ni otras arquitecturas.
- La licencia figura como `other` y no se detalla el texto de la licencia en la información disponible; hay que revisar las condiciones del modelo base (tencent/Hy4.1-flash) antes de uso comercial.
- La cuantización introduce degradación medible: el tier m480 baja a 89.02% de Top-1 en wikitext-2 y a 89.62% en eval160, con KLD de 0.128 y 0.212 respectivamente; conviene validar la calidad en la tarea concreta antes de producción.
- Los idiomas soportados no están declarados, por lo que el comportamiento multilingüe es desconocido.
- Requiere infraestructura de disco y RAM considerable (hasta 172-194 GiB en disco, ≥192 GiB de RAM de host si el Engram va en memoria), además de 4x 32 GiB de VRAM.
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K), por lo que solo se puede evaluar fidelidad respecto al modelo base.
- No se documenta soporte de tool calling ni de agentes; no asumirlo disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/hy4.1-flash-ktq
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- PR #711 (soporte multi-cohort sigmoid-router): https://git.stilldeadco.de/ktquant/radiance-ktq/pulls/711
- Checksums: https://huggingface.co/keptn/hy4.1-flash-ktq/blob/main/SHA256SUMS
- Contacto: mail@ktquant.org
