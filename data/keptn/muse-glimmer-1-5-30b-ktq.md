# keptn/muse-glimmer-1.5-30b-ktq

## Resumen
`keptn/muse-glimmer-1.5-30b-ktq` es una reconstrucción cuantizada en formato KTQ-v1 (Knapsack Trellis Quant, familia EXL3-V3) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario keptn dentro del ecosistema de cuantización KTQuant y destinada al runtime Radiance sobre GPUs AMD RDNA 4 (`gfx1201`) con ROCm. El pipeline declarado es `image-text-to-text`, con pesos base de alrededor de 30.000 millones de parámetros según el tamaño del modelo base.

El problema que resuelve es llevar un transformer multimodal de tipo GQA de ~30B a tarjetas de consumo y estaciones AMD de 16-32 GiB sin degradar gravemente la perplejidad: ofrece 7 niveles de compromiso (tiers) entre `18.99 GiB` y `31.32 GiB`, con cuantización mixta en las 260 proyecciones del tronco y torres de visión y vídeo conservadas en BF16 (609 tensores). Además incluye un drafter especulativo oficial DFlash-2 en 4 bits TCQ (`1.94 GiB`) para acelerar la decodificación.

Es relevante porque el repositorio suma 9.293 descargas en seis días desde su creación (19 de diciembre de 2026), lo que evidencia interés por ejecutar modelos multimodales grandes en hardware AMD fuera del ecosistema NVIDIA, donde las alternativas GGUF/AWQ escasean. La revisión 2.2 (25 de diciembre de 2026) reemplaza los 9 builds heredados por 7 tiers con búsqueda Knapsack real-KL en pasos de 1/8 de bit y un LM head Trellis shardeado para TP2/TP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con GQA (104 proyecciones `attn_k`/`attn_v` en BF16) y torres de visión y vídeo en BF16; no se detalla el tipo exacto de atención ni si es MoE |
| Parámetros totales | No disponible (modelo base de 30B según nombre y referencia; sin desglose) |
| Parámetros activos | No disponible |
| Longitud de contexto | Hasta 1M tokens con KV BF16 según los YAML de referencia (menciona 1M BF16 KV en el tier h750-iq8r, ~310K con `embed=ram` en m650) |
| Tipos de cuantización | KTQ-v1 (EXL3-V3 `mad`, pasos fraccionales de 1/8 bpp), TCQ 4-bit para el drafter DFlash-2, y `a8g128` selectivo en capas concretas (`arm5`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato Radiance), con recetas `.recipe` y checksums `SHA256SUMS` |

## Arquitectura y entrenamiento
El modelo subyacente `meta-models/Muse-Glimmer-1.5-30B` es un transformer multimodal GQA con torre de visión y vídeo, según los datos del repositorio: preserva 609 tensores de visión y vídeo en BF16, 104 proyecciones `attn_k`/`attn_v` en BF16, y `token_embd` en BF16. Esta cuantización no redacta detalles de entrenamiento del base (token count, dataset, RLHF/DPO); esa información no está disponible en la fuente. La innovación propia reside en la cuantización: KTQuant revisión 2.2 aplica un algoritmo Knapsack real-KL sobre las 260 proyecciones del tronco, con pasos de 1/8 bpp, buscando asignar precisión por capa según impacto en divergencia KL frente al BF16 de referencia.

Se conservan en BF16 los tensores más sensibles (torres visuales, embeddings, K/V de atención) y se aplica cuantización `a8g128` selectiva a `attn_output`, las 11 capas `ffn_down` principales y `output.weight`. El LM head se presenta como Trellis head con `rows=natural` shardeado y sin `all_gather` (entre `0.86` y `1.10 GiB`), lo que reduce a la mitad su VRAM en configuraciones TP2 y TP4. El drafter DFlash-2 se empaqueta en 4 bits TCQ (`1.94 GiB`) para decodificación especulativa en el runtime Radiance 2.13.0 o superior, junto con el plugin `ktquant/radiance-ktq`.

## Capacidades
- Generación de texto e imagen-a-texto (`image-text-to-text` en el pipeline)
- Procesamiento de visión y vídeo con torres dedicadas en BF16
- Tool calling / function calling, validado en la puerta `tool_call` de las pruebas 6/6
- Modo de razonamiento activable y desactivable (puerta `thinking_on_off`), mediante etiquetas think propias del modelo base
- Rol de sistema validado (puerta `system_role`)
- Capacidad de contexto largo, validada hasta 32K con la puerta `needle_32k` (los YAML soportan hasta 1M con KV BF16)
- Razonamiento multi-paso implícito vía tool calling y modo de pensamiento
- Decodificación especulativa con drafter DFlash-2 integrado (que en tier m335 debe quedar fuera de VRAM)
- Multilingüe: no disponible, no se declaran idiomas

## Casos de uso
- Atención al cliente multimodal en AMD RDNA 4: con 200-300K de contexto en BF16 y torre de visión activa, el modelo puede procesar conversaciones largas con capturas o adjuntos del usuario; los YAML TP1 y TP2 documentados permiten desplegarlo en una RTX-equivalente AMD de 32 GiB o dos de 24 GiB.
- Análisis de documentos con OCR y tablas: el pipeline `image-text-to-text` con torres de visión BF16 preservadas lo hace adecuado para extraer información de PDFs escaneados y facturas, y el modo de thinking permite verificar la respuesta antes de emitirla.
- Agentes con herramientas en producción: el modelo pasa la puerta `tool_call` en los 7 tiers, y la decodificación especulativa con DFlash-2 acelera las llamadas multi-turno típicas de agentes; el tier m595 rinde 168-171 tok/s en TP2 según el autor.
- Generación de código asistida con contexto de repositorio: 245K tokens de contexto en tier m595 (`+3.2 GiB` de KV BF16) permiten incrustar ficheros enteros y documentación en el prompt sin truncar ficheros relevantes.
- Investigación y fine-tuning sobre hardware amplio: los tiers h750-iq8r y m650 con delta KL de +0.00078 y +0.00101 frente a BF16 sirven de base cuantizada para experimentación cuando el BF16 (55.46 GiB) no cabe en una sola tarjeta de 48 GiB.
- Procesamiento de vídeo en edge: el tier m470 cabe en 24 GiB con DFlash-2 y visión en VRAM y mantiene 97.13% top-1, útil para etiquetado de clips y detección visual en estaciones locales.
- Servicio TP4 en servidor: el LM head Trellis shardeado y los YAML TP4 permiten repartir un 30B multimodal en cuatro tarjetas de 32 GiB con KV BF16, reduciendo VRAM por tarjeta a la mitad en la cabeza de salida.

## Benchmarks y rendimiento
Los benchmarks disponibles se refieren a divergencia KL y perplejidad en `wikitext-2-raw-v1` (488 chunks, 287.883 posiciones, top-512 + tail, referencia BF16 PPL 7.7910). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

| Tier | Tamaño | Δ KLD vs BF16 | Top-1 | Δ Top-1 | PPL | Value Score | Encaje hardware |
|---|---:|---:|---:|---:|---:|---:|---|
| BF16 (referencia) | 55.46 GiB | +0.00000 | 100.00% | — | 7.7910 | — | Baseline |
| h750-iq8r | 31.32 GiB | +0.00078 | 98.87% | -1.13 pp | 7.7912 | 9.92 | 2x 24-32 GiB TP2 ALL-VRAM (1M KV BF16) / 1x 32 GiB (`embed=ram`) |
| m650 | 28.38 GiB | +0.00101 | 98.75% | -1.25 pp | 7.7931 | 10.56 | 1x 32 GiB ALL-VRAM (~310K KV BF16 con `embed=ram`) / 2x 24-32 GiB TP2 |
| m595 | 26.68 GiB | +0.00146 | 98.48% | -1.52 pp | 7.7928 | 10.63 | 1x 32 GiB ALL-VRAM (~245K KV BF16 / ~475K i8) / 2x 24-32 GiB TP2 (168-171 tok/s) |
| m545 | 25.25 GiB | +0.00217 | 98.11% | -1.89 pp | 7.7979 | 10.54 | 1x 24 GiB (`vision=ram`, ~205K KV BF16) / 1x 32 GiB (~360K KV BF16) |
| m470 | 22.99 GiB | +0.00494 | 97.13% | — | 7.8190 | 10.03 | 1x 24 GiB (DF2 + visión en VRAM) / 2x 16 GiB TP2 |
| m405 | 21.02 GiB | +0.01080 | 95.85% | — | 7.8438 | 9.35 | 1x 16 GiB sin DF2 / 1x 24 GiB (~256K KV BF16) |
| m335 | 18.99 GiB | +0.02710 | 93.50% | — | 7.9186 | 8.25 | 1x 16 GiB con DFlash-2 (`embed/vision=ram`) |

Los 7 tiers superaron 6/6 pruebas TP2 en vivo: `system_role`, `thinking_on_off`, `vision_dual_png`, `tool_call`, `needle_32k` y ausencia de errores `RAD_E_`.

## Requisitos de hardware
- VRAM estimada: entre 18.99 GiB (m335) y 31.32 GiB (h750-iq8r), más volteo de KV cache (de 1.4 GiB a 4.0 GiB) y en algunos tiers `embed=ram` u `vision=ram` para aliviar VRAM.
- GPUs objetivo: AMD RDNA 4 con ROCm (`gfx1201`), en configuraciones de 16, 24 y 32 GiB; el autor documenta despliegues TP2 y TP4 sobre 24-32 GiB.
- Cabe en GPU de consumo: sí, en el tier m335 cabe en una GPU de 16 GiB con DFlash-2 activo y embeddings/visión en RAM; el tier m545 encaja en 24 GiB con visión en RAM.
- Despliegue: exclusivamente runtime Radiance 2.13.0 o superior con el plugin `ktquant/radiance-ktq` mínimo `ktq-2.13.0-r0.7.8`; no se proporcionan conversores GGUF, vLLM, llama.cpp u Ollama.
- Throughput estimado: 168-171 tok/s en TP2 para el tier m595, según el autor; el resto de throughputs no están disponibles.
- Latencia p99: entre 0.0087 y 0.0620 en Δ KLD dependiendo del tier.

## Comparativa con modelos similares
No se ha publicado información sobre modelos comparables en la documentación disponible. Los únicos puntos de comparación explícitos son los propios tiers entre sí y el BF16 de referencia. Como referencia estructural, no se dispone de datos cuantitativos de alternativas cuantizadas del mismo base en formatos GGUF, AWQ o EXL2 en la fuente.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 | ~30B | Hasta 1M (según YAML) | PPL 7.7910, 100% top-1 | Apache 2.0 | Hugging Face |
| `keptn/muse-glimmer-1.5-30b-ktq` (tiers) | ~30B | 200K-1M según tier | 93.5%-98.9% top-1 | Apache 2.0 | Hugging Face |
| Alternativas EXL2/GGUF del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El runtime Radiance solo funciona en AMD RDNA 4 (`gfx1201`) con ROCm; no es portable a NVIDIA sin reconversión (no documentada).
- El repositorio mide 1004.9 GB, multiplicando por más de 30 el peso efectivo de un solo tier; sirve como catálogo, no como descarga completa.
- En los tiers m335 y m405 parte del modelo (`embed`, `vision`) reside en RAM, con la latencia e incomodidades asociadas.
- Riesgo de alucinación: como cualquier modelo multimodal de 30B, sin datos de benchmarks estándar (MMLU, HumanEval) que permitan calibrar la tasa de error más allá de la divergencia KL en wikitext-2.
- No se declaran idiomas soportados en el repositorio; no se garantiza cobertura multilingüe.
- Los tests `needle_32k` solo validan 32K; los 200K-1M son claims de los YAML no medidos en benchmark.
- Los deltas Top-1 de h750-iq8r y m650 (-1.13 pp y -1.25 pp) implican degradación medible aunque pequeña respecto a BF16.
- La licencia Apache 2.0 del modelo base aplica al repositorio; el plugin y runtime Radiance tienen sus propias condiciones que deben revisarse antes de uso comercial.
- Las etiquetas think del modelo base permiten razonamiento visible; si se integra en API pública hay que decidir si filtrar o exponer el trace.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin KTQuant para Radiance: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1 (1x 32 GiB, i8 KV): https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4 (2x/4x 32 GiB, bf16 KV): https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
