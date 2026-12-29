# keptn/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B KTQ es una cuantización de precisión mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario keptn y empaquetada en el formato propietario KTQ-v1 (Knapsack Trellis Quant) para el runtime Radiance. El modelo base es un modelo de 30.000 millones de parámetros con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto; la cuantización preserva íntegramente las 609 torres de visión y vídeo en BF16, el token_embd y las 104 proyecciones attn_k/attn_v GQA.

La relevancia de esta publicación está en que ofrece siete niveles de compresión entre 18,99 GiB y 29,85 GiB que permiten ejecutar un modelo de 30B con visión en GPUs AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB), algo inviable en BF16, que ocupa 55,46 GiB. Cada tier incluye además el drafter especulativo DFlash-2 de 1,94 GiB, lo que acelera la decodificación sin salir del contenedor.

El repo acumula 17.425 descargas y 11 likes desde su creación el 19 de diciembre de 2026, con licencia Apache 2.0. La información disponible no detalla el número de parámetros activos ni la longitud de contexto nativa del modelo base, aunque los tiers documentan ventanas de KV de hasta 1M tokens BF16 en configuraciones multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención GQA; cuantización trellis KTQ-v1 con mezcla cub + mad |
| Parametros totales | 30B (según nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los tiers documentan ventanas KV de hasta 1M tokens BF16 (m695 en 2x 32 GiB TP2) y ~475K con KV i8 (m595 en 1x 32 GiB) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, pasos fraccionales de 1/8 bpw, cub K4.5..K8.0 y mad K<=4.375); siete tiers: m695, m650, m595, m545, m470, m405, m335; activaciones f16 exactas por defecto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores .rad para el runtime Radiance (tamaño total del repo: 1147,9 GB) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer multimodal con atención de consultas agrupadas (GQA), con 104 proyecciones attn_k/attn_v y 609 tensores de torre de visión y vídeo que la cuantización mantiene en BF16 para no degradar la entrada visual. La cuantización KTQ-v1 aplica un esquema trellis de precisión mixta con pasos fraccionales de 1/8 de bit por peso, combinando un códec continuo en FP16 (cub, K4.5..K8.0) para las capas sensibles con un códec mad (K<=4.375) para el resto. Según la model card, esto elimina el techo de saturación de las tablas INT8 de ~6,7 bits y permite alcanzar un KLD de +0,00056 frente al BF16 en el tier m695 con 1,47 GiB menos de espacio que la receta anterior h750-iq8r.

Otras innovaciones documentadas son el head LM en trellis con orden natural cub + hout y padding de 202.240, que reduce la distorsión del head de salida hasta 10,6 veces y permite sharding por filas en TP1, TP2 y TP4 sin all_gather entre rangos; la decodificación y el prefill en f16 exacto por defecto (con la opción opt-in i8g128 para prefill más rápido en prompts largos, a costa de algo de KLD); y la inclusión del drafter especulativo DFlash-2 de 1,94 GiB en todos los builds. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto a partir de entradas de imagen y texto (pipeline image-text-to-text) con torre de visión y vídeo en BF16.
- Comprensión de múltiples imágenes por petición: la model card menciona una puerta de validación vision_dual_png superada.
- Modo de razonamiento conmutable: la suite de pruebas incluye thinking_on_off, lo que indica soporte de etiquetas think activables y desactivables.
- Tool calling / function calling: hay una puerta específica tool_call que todos los tiers superan.
- Recuperación de contexto largo: la puerta needle_32k valida la localización de información a 32K tokens como mínimo.
- Decodificación especulativa con DFlash-2 integrado, con paridad greedy 3/3 verificada.
- Soporte multilingüe: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atención al cliente con imágenes: el pipeline image-text-to-text permite procesar capturas, fotos de producto o documentos adjuntos en conversaciones multi-turno; el tier m595 ofrece ~245K tokens de KV BF16 en una sola R9700 de 32 GiB, suficiente para historiales largos con adjuntos.
- Análisis de documentos y extracción estructurada: la combinación de visión BF16 intacta y tool calling validado permite convertir facturas, formularios o tickets en llamadas a funciones con salida JSON, desplegando el tier m650 en una GPU de 32 GiB con embed en RAM.
- Agentes multimodales de múltiples pasos: el soporte de tool calling y modo thinking, junto con DFlash-2 para acelerar la decodificación, encaja en bucles de agente que alternan razonamiento y llamadas a herramientas sobre entradas visuales.
- Despliegue en estaciones de trabajo AMD RDNA 4: los tiers m470 y m335 están pensados para 2x RX 9070 (16 GiB) o una sola RX 9070 con embed y visión en RAM, permitiendo inferencia local de un 30B multimodal sin GPUs NVIDIA.
- Razonamiento sobre vídeo e imagen en investigación: los 609 tensores de visión y vídeo se mantienen en BF16 incluso en el tier más agresivo, lo que hace viable la evaluación de modelos multimodales en pipelines de investigación con hardware modesto.
- Servicio de inferencia con sharding tensor: los YAML mantenidos para TP1, TP2 y TP4 con head LM shardeado por filas sin all_gather permiten escalar de una a cuatro R9700 de 32 GiB para contextos de hasta 1M tokens BF16 (tier m695 en TP2).
- Generación asistida con contexto muy largo: la opción de prefill i8g128 acelera prompts largos en aplicaciones de resumen o búsqueda sobre documentos extensos, manteniendo la decodificación en FP16 exacto.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantización frente al BF16 en wikitext-2-raw-v1 (488 chunks, 287.883 posiciones, top-512 + tail, KV BF16, 0 tokens especulativos) y a la puerta QuantMark Pub-210 Macro KL para el tier m695.

| Tier | Tamano | KL Mean | Delta KLD vs BF16 | Top-1 | PPL | Value Score |
|---|---:|---:|---:|---:|---:|---:|
| Radiance BF16 | 55,46 GiB | 0,00000 | +0,00000 | 100,00% | 7,7910 | - |
| m695 | 29,85 GiB | 0,00056 | +0,00056 | 99,06% | 7,7903 | 10,89 |
| m650 | 28,38 GiB | 0,00076 | +0,00076 | 98,88% | 7,7921 | 10,99 |
| m595 | 26,68 GiB | 0,00121 | +0,00121 | 98,58% | 7,7960 | 10,93 |
| m545 | 25,25 GiB | 0,00201 | +0,00201 | 98,19% | 7,7976 | 10,68 |
| m470 | 22,99 GiB | 0,00481 | +0,00481 | 97,22% | 7,8177 | 10,08 |
| m405 | 21,02 GiB | 0,01080 | +0,01080 | 95,85% | 7,8438 | 9,35 |
| m335 | 18,99 GiB | 0,02710 | +0,02710 | 93,50% | 7,9186 | 8,25 |

El tier m695 registra además un QuantMark Pub-210 Macro KL de 0,000625. Todos los tiers superan las seis puertas de validación en silicio TP2 (system_role, thinking_on_off, vision_dual_png, tool_call, needle_32k y paridad greedy 3/3 de DFlash-2, sin errores RAD_E_). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: entre 18,99 GiB (m335) y 29,85 GiB (m695) de pesos; hay que sumar el drafter DFlash-2 de 1,94 GiB incluido en cada contenedor y el espacio de KV, que depende del tier y de la cuantización BF16 o i8.
- GPU objetivo: AMD RDNA 4, concretamente RX 9070 de 16 GiB y R9700 de 32 GiB, con soporte ROCm. No se mencionan GPUs NVIDIA.
- Encaje por hardware según la model card: m335 cabe en 1x RX 9070 (16 GiB) con embed y visión en RAM; m470 en 2x 16 GiB con TP2; m545 y m405 en 1x 24 GiB; m595 y m650 en 1x 32 GiB (embed en RAM para m650 y m695); m695 en 2x 32 GiB TP2 con hasta 1M tokens de KV BF16.
- Configuración multi-GPU: TP2 y TP4 soportados con YAML mantenidos en el repositorio del plugin ktquant/radiance-ktq.
- Despliegue: runtime stilldeadcode/radiance:2.13.0 o superior con el plugin ktquant/radiance-ktq (mínimo ktq-2.13.0-r0.7.9 para el códec cub; r0.7.16+ recomendado para prefill f16 exacto por defecto). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras; la model card solo indica que DFlash-2 acelera la decodificación y que el prefill i8g128 es una opción opcional de velocidad para prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B KTQ (este) | 30B | Hasta 1M KV BF16 documentado en m695 TP2 | KTQ-v1, 7 tiers, 18,99-29,85 GiB | Apache 2.0 | AMD RDNA 4 (ROCm) |
| Muse-Glimmer-1.5-30B BF16 | 30B | No disponible | BF16, 55,46 GiB | Apache 2.0 (heredada del base) | Multi-GPU de alta capacidad; no cabe en 16-32 GiB |
| Receta previa h750-iq8r del mismo modelo | 30B | No disponible | INT8 trellis, techo ~6,7 bits | Apache 2.0 | AMD RDNA 4; 1,47 GiB más grande que m695 con peor fidelidad |

No se dispone de datos de otros modelos multimodales comparables de 30B en la información proporcionada, ni de cifras de benchmarks de tareas para comparar rendimiento funcional.

## Limitaciones y advertencias

- Restricción de ecosistema: los contenedores .rad solo funcionan con el runtime Radiance y el plugin ktquant/radiance-ktq; no hay conversión a GGUF ni soporte documentado en vLLM o llama.cpp. El plugin requiere versión mínima ktq-2.13.0-r0.7.9 (r0.7.16+ para el comportamiento por defecto).
- Hardware: orientado a GPUs AMD RDNA 4 con ROCm; no se menciona compatibilidad con NVIDIA. En los tiers con embed o visión en RAM (m335, m545, m650) la latencia dependerá del ancho de banda de la memoria host.
- Degradación por tier: el tier m335 pierde 6,5 puntos porcentuales de top-1 frente al BF16 (93,50% frente a 100%) y su Delta KLD es 50 veces mayor que el de m695; elegir el tier según la tolerancia de calidad.
- Riesgo de alucinación: al ser un modelo multimodal de 30B no se han publicado evaluaciones de alucinación visual ni de tareas; el KLD frente al BF16 mide fidelidad a la distribución base, no la fiabilidad factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad en castellano sin evaluación adicional.
- Repo de 1147,9 GB: contiene siete tiers más recetarios y checksums; conviene descargar solo el contenedor del tier necesario para no llenar el disco.
- El prefill i8g128 es un compromiso explícito que reduce el KLD de prefill en prompts largos; para reproducir la tabla publicada debe usarse f16 por defecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B, cuyo entrenamiento y datos no se documentan aquí.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/keptn/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Releases del plugin Radiance KTQ: https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1 (1x 32 GiB, KV i8): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4 (2x/4x 32 GiB, KV BF16): https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
