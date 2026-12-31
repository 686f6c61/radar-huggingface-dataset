# ktquant/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B KTQ es un contenedor cuantizado del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por ktquant el 19 de diciembre de 2026. El modelo base es un modelo de 30.000 millones de parámetros con pipeline image-text-to-text, es decir, capaz de procesar imágenes y texto para generar respuestas textuales. La versión distribuidor aplica cuantización KTQ-v1 (Knapsack Trellis Quant), una técnica mixta de precisión variable con pasos fraccionarios de 1/8 de bit por parámetro que combina formatos "cub" y "mad".

El objetivo del cuantizador es reducir el peso del modelo de 55,46 GiB en BF16 a entre 18,99 y 29,85 GiB según el nivel de compresión, manteniendo intactas las torres de visión y vídeo (609 tensores en BF16), los embeddings de tokens y las proyecciones de atención GQA K/V. El formato está optimizado para el runtime Radiance sobre hardware AMD RDNA 4 (Radeon RX 9070 de 16 GiB y Radeon R9700 de 32 GiB), e incluye el borrador especulativo DFlash-2 de 1,94 GiB.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo multimodal de 30.000 millones de parámetros en una GPU de consumo AMD de 16-32 GiB con pérdida de fidelidad mínima respecto al modelo BF16 (delta KLD de hasta +0,00056 en WikiText-2 para el nivel más alto). El repositorio acumula 19.811 descargas, lo que indica adopción activa en la comunidad. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + texto) con atención GQA; cuantización KTQ-v1 "cub" + "mad" trellis |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B); pesos distribuidos en 7 niveles de cuantización |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M en BF16 KV (hardware 2x32 GiB TP2); ~475K en i8 KV con 1x32 GiB; ~256K en hardware 2x16 GiB TP2 |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, precisión mixta 1/8-bpw, hibridación "cub" K4.5..K8.0 y "mad" K<=4.375); KV cache en BF16 o i8; activaciones exactas en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores Radiance (.rad); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 30.000 millones de parámetros que procesa imágenes y texto juntos para generar respuestas textuales. La cuantización KTQ-v1 retiene íntegramente 609 tensores de las torres de visión y vídeo en BF16, los embeddings de tokens en BF16 y las 104 proyecciones de atención GQA K/V en BF16, de modo que la pérdida de precisión se concentra en las matrices de transformadores lineales (MLP y proyecciones Q/O). La técnica elimina el techo de saturación de búsqueda INT8 (~6,7 bits) mediante un códec trellis continuo en FP16, y aplica un "padded Trellis LM head" en orden natural con padding de 202.240 que reduce hasta 10,6 veces la distorsión de la cabeza de salida y permite sharding por filas en TP1, TP2 y TP4 sin "all_gather" entre ranks.

El decodificador especulativo DFlash-2 (1,94 GiB) va incluido en cada nivel. Por defecto, la decodificación y el prefill usan activaciones exactas f16; la variante opcional `i8g128` intercambia algo de KLD en prefill por velocidad en prompts largos. La cuantización se evaluó con protocolo de referencia Radiance BF16 (PPL 7,7910 en WikiText-2), con 488 fragmentos y 287.883 posiciones, y se validó con pruebas de silicio TP2 que cubren rol de sistema, activación/desactivación de modo de razonamiento, doble imagen PNG, tool call, aguja en 32K y paridad codiciosa con DFlash-2 (3/3).

## Capacidades

- Generación de texto y procesamiento multimodal de entrada (imágenes y vídeo como entrada, texto como salida).
- Razonamiento con modo thinking opcional (la validación incluye prueba `thinking_on_off`).
- Uso de herramientas y function calling (validado con `tool_call`).
- Recuperación de información en contexto largo (validado con aguja en 32K).
- Comprensión de múltiples imágenes en una misma petición (validado con `vision_dual_png`).
- Decodificación especulativa integrada mediante DFlash-2 para acelerar la generación.
- Multilingüe: no disponible (no se detallan los idiomas soportados).

## Casos de uso

- Atención al cliente multimodal: con ventanas de hasta 1M tokens en BF16 KV, el modelo puede mantener conversaciones largas con historial extenso y adjuntos de imágenes (capturas, fotos de producto) en una sola sesión.
- Análisis de documentos con imágenes: procesar facturas, informes con gráficos o capturas de pantalla y extraer datos estructurados mediante tool calling, gracias a las torres de visión intactas en BF16.
- Automatización de flujos con agentes: el soporte validado de function calling permite encadenar pasos de razonamiento y llamadas a APIs en pipelines de automatización.
- Generación de descripciones y etiquetado de vídeo: el modelo conserva los tensores de la torre de vídeo en BF16, lo que permite tareas de descripción y análisis de secuencias.
- Despliegue local en estaciones de trabajo AMD: con los niveles m470 o m405 se ejecuta en configuraciones 2x16 GiB (RX 9070 en TP2) o 1x24 GiB, adecuado para entornos sin GPUs NVIDIA.
- Evaluación de calidad de cuantización: el repositorio y las recetas permiten a investigadores reproducir la escalera de KLD y validar fidelidad por nivel de compresión en sus propios datos.
- Inferencia de alto rendimiento con inferencia distribuida: la compatibilidad con TP1, TP2 y TP4 y el sharding de la cabeza de salida sin all_gather facilitan escalar a 2x32 GiB o 4x32 GiB.

## Benchmarks y rendimiento

Los datos publicados corresponden a calidad de cuantización sobre `wikitext-2-raw-v1` (test, 488 fragmentos, 287.883 posiciones, top-512 + cola, KV BF16, 0 tokens especulativos, referencia Radiance BF16 PPL 7,7910):

| Nivel | Tamano | KL media | Delta KLD vs BF16 | Top-1 | Delta Top-1 | PPL | Value Score |
|---|---:|---:|---:|---:|---:|---:|---:|
| Radiance BF16 | 55,46 GiB | 0,00000 | +0,00000 | 100,00% | +0,00 pp | 7,7910 | — |
| m695 | 29,85 GiB | 0,00056 | +0,00056 | 99,06% | -0,94 pp | 7,7903 | 10,89 |
| m650 | 28,38 GiB | 0,00076 | +0,00076 | 98,88% | -1,12 pp | 7,7921 | 10,99 |
| m595 | 26,68 GiB | 0,00121 | +0,00121 | 98,58% | -1,42 pp | 7,7960 | 10,93 |
| m545 | 25,25 GiB | 0,00201 | +0,00201 | 98,19% | -1,81 pp | 7,7976 | 10,68 |
| m470 | 22,99 GiB | 0,00481 | +0,00481 | 97,22% | -2,78 pp | 7,8177 | 10,08 |
| m405 | 21,02 GiB | 0,01080 | +0,01080 | 95,85% | -4,15 pp | 7,8438 | 9,35 |
| m335 | 18,99 GiB | 0,02710 | +0,02710 | 93,50% | -6,50 pp | 7,9186 | 8,25 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: de 18,99 GiB (m335) a 29,85 GiB (m695) por los pesos; el KV cache añade hasta 1M tokens en BF16 con 2x32 GiB TP2 o ~475K con i8 en 1x32 GiB. El borrador DFlash-2 ocupa 1,94 GiB adicionales.
- GPUs recomendadas: AMD Radeon R9700 de 32 GiB (1x o 2x en TP2/TP4) y Radeon RX 9070 de 16 GiB (1x con embed/vision en RAM, o 2x en TP2). La cuantización está diseñada para RDNA 4 con ROCm.
- Encaje en GPU de consumo: sí, en RX 9070 16 GiB con el nivel m335 (18,99 GiB, embed/vision en RAM) o en 2x16 GiB TP2 con m470 (22,99 GiB). En 1x24 GiB se usan m545 o m470 en VRAM completa; en 1x32 GiB se recomienda m595 o m650.
- Opciones de despliegue: runtime oficial Radiance (`stilldeadcode/radiance:2.13.0` o posterior) con el plugin `ktquant/radiance-ktq` (mínimo `ktq-2.13.0-r0.7.9` para el códec "cub"; `r0.7.16+` para prefill f16 por defecto). Se incluyen YAMLs mantenidos para TP1 (1x32 GiB, KV i8) y TP2/TP4 (2x/4x32 GiB, KV BF16). vLLM, llama.cpp, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: no disponibles. Se documenta la disponibilidad de decodificación especulativa DFlash-2 y la opción `RADIANCE_KTQ_PREFILL=i8g128` como acelerador de prefill, pero sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 30B | Hasta 1M (KV BF16) | Contenedores Radiance BF16, 55,46 GiB | Apache 2.0 | PPL 7,7910 en WikiText-2 (referencia) |
| ktquant/muse-glimmer-1.5-30b-ktq (m650) | 30B | ~310K BF16 / ~600K i8 (1x32 GiB) | KTQ-v1 Radiance, 28,38 GiB | Apache 2.0 | PPL 7,7921; delta KLD +0,00076 |
| ktquant/muse-glimmer-1.5-30b-ktq (m470) | 30B | ~256K BF16 (2x16 GiB TP2) | KTQ-v1 Radiance, 22,99 GiB | Apache 2.0 | PPL 7,8177; delta KLD +0,00481 |
| ktquant/muse-glimmer-1.5-30b-ktq (m335) | 30B | 1x16 GiB con embed/vision en RAM | KTQ-v1 Radiance, 18,99 GiB | Apache 2.0 | PPL 7,9186; delta KLD +0,02710 |

No se dispone de información sobre modelos alternativos de otros fabricantes con arquitectura y prestaciones comparables en la información proporcionada.

## Limitaciones y advertencias

- Los niveles de cuantización más agresivos (m335, m405) degradan la fidelidad: Top-1 cae hasta el 93,50% y el delta KLD sube a +0,02710, lo que puede afectar a tareas sensibles a la precisión.
- Para mantener las torres de visión y vídeo en BF16 se requiere reservar memoria adicional; en configuraciones de 16 o 24 GiB con embed/vision en RAM, la latencia de acceso puede verse afectada (no se documenta su magnitud).
- El formato está ligado al runtime Radiance y a hardware AMD RDNA 4: no hay soporte documentado en vLLM, llama.cpp, Ollama o GPUs NVIDIA/Apple, lo que limita la portabilidad.
- Por defecto, el prefill y la decodificación usan f16 exacto; activar `RADIANCE_KTQ_PREFILL=i8g128` introduce pérdida adicional de KLD en prefill, por lo que debe tratarse como opción de rendimiento y no de calidad.
- La versión mínima del plugin es `ktq-2.13.0-r0.7.9` para el códec "cub", y `r0.7.16+` para el prefill f16 por defecto: una versión incorrecta del plugin provoca fallos o resultados distintos a los publicados.
- Los datos de benchmarks de tareas (razonamiento, código, matemáticas, visión) no están publicados; la calidad solo está avalada por métricas de cuantización y pruebas de silicio.
- Licencia Apache 2.0: sin restricciones comerciales conocidas, pero el modelo base tiene sus propios términos que deben verificarse antes de producción.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para este modelo ni para su versión cuantizada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingüe completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Releases del plugin Radiance KTQ: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1 (1x32 GiB, KV i8): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4 (2x/4x32 GiB, KV BF16): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Checksums: ./SHA256SUMS (en el repositorio)
- Recetas por nivel: ./recipes/ (en el repositorio)
