# 1337Hero/nemochonk-nano-native-radiance

## Resumen

NemoChonk-Nano Native Radiance es un repositorio de contenedores `.rad` para el motor de inferencia radiance, que empaqueta el modelo multimodal Mistral 5 Nano (NemoChonk-Nano 95B-A7B Preview), desarrollado por Mistral AI en colaboración con NVIDIA a través de la Nemotron Coalition. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B activos, arquitectura `mistrallarge5` y ventana de contexto de 262.144 tokens.

El propósito de este repositorio, publicado por 1337Hero, no es crear un modelo nuevo, sino ofrecer versiones listas para ejecutar en GPU AMD RDNA4 con ROCm mediante el motor radiance. Incluye dos variantes: una nativa en BF16 (58,79 GiB) y una cuantizada IQ8R (55,15 GiB), ambas copiando bit a bit los bytes MXFP4 de los expertos enrutados de Mistral sin recuantizarlos.

Su relevancia radica en que habilita el despliegue de un modelo MoE de gama alta con visión, tool calling y modo de razonamiento en hardware AMD, un ecosistema históricamente menos cubierto que el de NVIDIA, con optimizaciones concretas de rendimiento (decode ~20% y prefill ~25-40% más rápidos en la variante IQ8R).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistrallarge5`: 72 bloques (32 gated DeltaProduct + 8 sparse-attention, 28 MoE, 4 dense), residual ancho de 3 streams, cabeza MTP de 1 capa |
| Parametros totales | 95,2B (MoE) |
| Parametros activos | 6,7B |
| Longitud de contexto | 262.144 tokens (1M posiciones entrenadas) |
| Tipos de cuantizacion | BF16 nativo; IQ8R (int8 grupo 128 con escala bf16, rotación Hadamard fwht128); expertos enrutados en MXFP4 (`fp4_e2m1 * e8m0[1x32]`) copiados bit a bit |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | `.rad` (contenedores nativos de radiance) |
| Expertos | 512 expertos latentes top-10 + 1 compartido por capa MoE |
| Visión | Torre Pixtral de 30 capas en BF16 (3,11 GiB por rank) |
| Cabeza MTP | 1 capa, profundidad 3 |
| Tokenizer | `tekken.json` v15, 262.144 tokens |
| Plantilla de chat | Mistral v15 (`mistrallarge5.jinja`) |
| Modalidades | texto + visión + tool calling + thinking (siempre activo) |
| Tamaño del repo | 245,7 GB |

## Arquitectura y entrenamiento

El modelo base, Mistral 5 Nano (NemoChonk-Nano 95B-A7B Preview), es un transformer MoE de 95,2B parámetros totales con 6,7B activos por token. La arquitectura `mistrallarge5` combina 72 bloques heterogéneos: 32 bloques gated DeltaProduct, 8 bloques de atención dispersa (sparse-attention), 28 bloques MoE y 4 bloques densos, organizados con un residual ancho de 3 streams. Cada capa MoE dispone de 512 expertos latentes con top-10 más un experto compartido. El modelo se entrenó hasta 1M posiciones de contexto, con capacidades multimodales mediante una torre de visión Pixtral de 30 capas.

Los contenedores de este repositorio son repacks, no recuantizaciones: los bytes MXFP4 de los expertos enrutados se copian de forma exactamente idéntica en ambas variantes. La variante nativa conserva todos los pesos en BF16 tal como los publicó Mistral. La variante IQ8R cuantiza 218 pesos: 208 lineales del tronco (BF16 a int8, códigos -127..127 con una escala bf16 por cada (fila, 128 de K), rotados con Hadamard sin normalizar antes del redondeo, sin datos de calibración), las 7 lineales de la capa MTP, `mtp.eh_proj`, `output.weight` en int8 sin rotar y `mtp.draft_head.weight` en u2. El error máximo del tronco reportado es de 6,37e-3 y el del lm_head es de 6,87e-3. La decodificación especulativa se apoya en la cabeza MTP (1 capa, profundidad 3). Se desconoce el número de tokens de entrenamiento y la composición del dataset, así como si se aplicó RLHF o DPO, por lo que esos datos no están disponibles.

## Capacidades

- Generación de texto y razonamiento con modo thinking siempre activo, configurable con `reasoning_effort` (low, high, max).
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante la torre de visión Pixtral de 30 capas.
- Tool calling y function calling.
- Razonamiento multi-paso y soporte para flujos de agentes.
- Ventana de contexto de 262.144 tokens apta para documentos largos y conversaciones multi-turno extensas.
- Decodificación especulativa nativa mediante la cabeza MTP (num-speculative-tokens: 3).
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto puede gestionar conversaciones multi-turno extensas y recordar el historial completo de una sesión larga, además de interpretar capturas o documentos enviados por el usuario.
- Análisis de documentos con imágenes: extracción de información de facturas, informes o contratos escaneados combinando la torre Pixtral con razonamiento de cadena larga.
- Agentes autónomos de propósito general: el soporte de tool calling y el modo thinking lo hacen adecuado para pipelines de agentes que encadenan llamadas a APIs y pasos de razonamiento.
- Generación y revisión de código en entornos de desarrollo con AMD: sirve para autocompletado, revisión de PRs y explicación de código dentro de entornos con GPU RDNA4.
- Investigación multimodal: experimentación con modelos MoE grandes en AMD sin depender de CUDA, gracias a los contenedores listos para radiance.
- Asistentes de accesibilidad: descripción de imágenes y resumen de texto largo para usuarios con discapacidad visual, con baja latencia en la variante IQ8R.
- Procesamiento por lotes de alto rendimiento: 8 sesiones simultáneas a 262.144 tokens cada una caben en la pila KV estimada (20,53 GiB por tarjeta), apta para tareas de extracción masiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son de inferencia:

| Métrica | Valor |
|---|---|
| Throughput agregado | 271 t/s con 8 streams (`max-num-seqs: 8`) |
| TTFT p50 con 8 streams | 0,32 s |
| Comparativa con `max-num-seqs: 4` | 190 t/s y 7,9 s de TTFT p50 al saturar |
| Mejora IQ8R vs nativo | decode ~20% más rápido; prefill ~25-40% más rápido |
| Pila KV por tarjeta | 20,53 GiB (2.097.168 tokens, 8 sesiones completas) |
| Error máx. tronco IQ8R | 6,37e-3 (`blk.0.gdp_out`) |
| Error lm_head IQ8R | 6,87e-3 |

## Requisitos de hardware

- VRAM estimada: el tronco nativo ocupa 58,79 GiB y el IQ8R 55,15 GiB; la configuración de referencia utiliza tensor parallelism `tp: 2` sobre 2 tarjetas de 32 GiB. En una sola tarjeta no se ha medido.
- GPU recomendadas: tarjetas AMD con arquitectura RDNA4 y soporte ROCm (p. ej. RX 9070 XT de 16 GiB no alcanzaría; se requiere configurar con 2× 32 GiB o más). No es compatible con CUDA.
- Cabe en consumer GPU: solo con dos tarjetas de 32 GiB; en una sola unidad consumer estándar no cabe según los 55-58 GiB del tronco.
- Opciones de despliegue: exclusivamente el motor radiance 2.11.0 o superior (imagen `stilldeadcode/radiance:2.11.0`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Configuración crítica: `max-num-seqs: 8` para evitar cola de streams; `vision-tower-placement: ram` para liberar 3,11 GiB por rank de VRAM; `host-pool-mib: 40960` obligatorio si se usa `placement: expert_tiered`.
- Latencia y throughput: 271 t/s agregados y 0,32 s de TTFT p50 a 8 streams (medido con GPU RDNA4 en configuración de dos tarjetas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano 95B-A7B (radiance) | 95,2B totales / 6,7B activos | 262.144 | Texto + visión | mistral-5-ecosystem-open-weight-license | Solo radiance 2.11.0+ en ROCm |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | no disponible | Texto + visión | mistral-5-ecosystem-open-weight-license | Hugging Face, formato original |
| Alternativas equivalentes en AMD RDNA4 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con radiance 2.11.0 o posterior; las primeras versiones (2026-12-17) generadas con la build PR #1394 de `rad-convert` no cargan en 2.11.0 porque nombran la cabeza MTP como `mtp.mtp.blk.72.*` y rechazan una cabeza MTP bf16 sobre tronco int8. Usa siempre esta revisión.
- Exclusivo para GPU AMD RDNA4 con ROCm: no hay soporte CUDA ni para NVIDIA.
- Requiere tensor parallelism sobre al menos dos tarjetas; no existe medición monofásica documentada.
- `vision-tower-placement: ram` no es opcional: en VRAM la torre Pixtral (3,11 GiB por rank) desplaza la caché KV y reduce la capacidad efectiva.
- El modo `expert_tiered` exige `host-pool-mib: 40960`; con detección automática el arranque agota memoria.
- Los parámetros de sampling recomendados (temperature 1.0, top-p 1.0, min-p 0.005) son los de Mistral; desviarse puede degradar la calidad de respuesta.
- Riesgo de alucinación: no disponible (no hay evaluación publicada).
- Sesgos conocidos: no disponible.
- La licencia `mistral-5-ecosystem-open-weight-license` (categoría "other") puede restringir usos comerciales; es necesario revisar el texto completo antes de producción.
- Idiomas soportados no documentados; el rendimiento multilingüe no está verificado.
- El modelo base es una versión "Preview", por lo que su estado de desarrollo no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1337Hero/nemochonk-nano-native-radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Pull request de soporte `mistrallarge5`: https://codeberg.org/StillDeadcode/radiance/pulls/1394
- Imagen Docker: `stilldeadcode/radiance:2.11.0` (19 de diciembre de 2026)
