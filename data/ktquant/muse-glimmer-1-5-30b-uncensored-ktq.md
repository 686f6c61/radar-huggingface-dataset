# ktquant/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

Muse-Glimmer-1.5-30B-Uncensored (KTQ) es una cuantización mixta de precisión del modelo multimodal `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicada por el usuario `ktquant`. El formato empleado es KTQ-v1 (Knapsack Trellis Quant), una cuantización híbrida `cub` + `mad` con pasos fraccionarios de 1/8 bits por peso, pensada específicamente para el motor de inferencia Radiance sobre GPU AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB).

El modelo base es un transformer multimodal de 30.000 millones de parámetros con torre de visión y vídeo en BF16 (609 tensores) y atención GQA, orientado a tareas image-text-to-text. La cuantización conserva en BF16 las proyecciones `attn_k`/`attn_v`, el `token_embd` y la torre multimodal, y empaqueta además el borrador especulativo DFlash-2 de 1,94 GiB. Se publican siete niveles de compresión entre 18,99 GiB y 29,85 GiB, lo que permite desplegar el modelo desde una única RX 9070 de 16 GiB hasta configuraciones TP2/TP4 de 32 GiB.

Su relevancia actual radica en que demuestra que un modelo multimodal de 30B puede ejecutarse en GPU de consumo AMD con pérdida de fidelidad muy baja (delta KLD de +0,00058 en el nivel m695 frente a BF16) y decodificación especulativa integrada, un nicho hasta ahora dominado por cuantizaciones GGUF para CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención GQA y torre de visión/vídeo en BF16 |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta ~1M tokens BF16 KV en configuración TP2; ~475K con KV i8 en 1x 32 GiB; ~310K BF16 en 1x 32 GiB |
| Tipos de cuantizacion | KTQ-v1 (trellis híbrido `cub` K4.5..K8.0 + `mad` K<=4.375), activaciones exactas `f16`, opción de prefill `i8g128` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance); repo total 844,5 GB con 7 tier files, checksums SHA256 y recetas |
| Libreria / runtime | `radiance` (requiere `stilldeadcode/radiance:2.13.0+` y plugin `ktquant/radiance-ktq` >= ktq-2.13.0-r0.7.9) |
| Tamaño por tier | 18,99 GiB (m335) a 29,85 GiB (m695); baseline BF16: 55,46 GiB |
| Drafter especulativo | DFlash-2 integrado (1,94 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30B con atención de query agrupada (GQA) y una torre de visión y vídeo independiente compuesta por 609 tensores. La cuantización KTQ-v1 actúa únicamente sobre los pesos del modelo de lenguaje: mantiene intactos en BF16 el `token_embd`, las 104 proyecciones `attn_k`/`attn_v` y toda la torre multimodal, y aplica cuantización trellis mixta al resto de matrices. El esquema `cub` (K4.5..K8.0) elimina el techo de saturación de ~6,7 bits que presentaba el esquema INT8 anterior, con pasos fraccionarios de 1/8 bits por peso; el esquema `mad` cubre los rangos K<=4.375.

Dos innovaciones destacan sobre el formato. Por un lado, la LM head usa trellis `cub + hout` en orden natural con padding (`pad=202240`), lo que reduce la distorsión de la cabeza de salida hasta 10,6 veces y permite row-sharding entre TP1, TP2 y TP4 sin `all_gather` entre rangos. Por otro lado, la decodificación y el prefill se ejecutan por defecto en `f16` exacto (gunakan activaciones `ktq.act.*=f16`), y se ofrece un modo opcional `i8g128` para acelerar prompts largos a costa de algo de KLD en prefill. El drafter especulativo DFlash-2 se distribuye como parte del contenedor. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni fases de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text): procesa imágenes y vídeo junto con texto.
- Modo de pensamiento (thinking) con control de activación/desactivación: los gates de validación incluyen `thinking_on_off`.
- Tool calling / function calling verificado en los gates del autor (`tool_call`).
- Recuperación en contexto largo: gate `needle_32k` superado; ventanas de hasta ~1M tokens en BF16 KV con TP2.
- Comprensión y comparación de múltiples imágenes: gate `vision_dual_png`.
- Decodificación especulativa integrada mediante DFlash-2 para reducir latencia.
- Multilingüismo: no se especifica la lista de idiomas soportados.
- Versión "uncensored": el modelo base tiene los filtros de rechazo relajados, lo que amplía el rango de respuestas permitidas pero aumenta el riesgo de contenido inapropiado.

## Casos de uso

- Análisis de documentación técnica con imágenes: extracción de datos de diagramas, capturas o planos junto con preguntas en lenguaje natural, aprovechando la torre de visión en BF16 y ventanas de contexto de hasta 256K-1M tokens.
- Agentes multimodales con tool calling: automatizar flujos donde el modelo inspecciona una captura de pantalla o un PDF y llama a APIs o funciones para ejecutar acciones (por ejemplo, rellenar formularios o lanzar consultas).
- Atención al cliente con contexto largo: conversaciones multi-turno en las que el modelo recuerda historial extenso gracias a la ventana de ~475K tokens con KV en int8 en una única R9700.
- Generación y revisión de código: el soporte de function calling y razonamiento paso a paso permite usarlo en pipelines de CI/CD para revisiones o generación asistida, ejecutándose en hardware AMD local.
- Investigación y desarrollo sobre soberanía del dato: despliegue en estaciones de trabajo con GPU AMD RDNA 4 sin dependencia de CUDA, con pesos Apache 2.0 y cuantización local.
- Prototipos de visión por computador con vídeo: la torre de vídeo intacta en BF16 permite construir demos de descripción y respuesta a preguntas sobre clips cortos.
- Evaluación de modelos "uncensored": estudio comparativo de sesgos y filtros de seguridad frente a versiones alineadas, sobre una base cuantizada de alta fidelidad (delta KLD +0,00058).

## Benchmarks y rendimiento

Resultados de fidelidad frente a la referencia Radiance BF16 sobre `wikitext-2-raw-v1` (488 chunks, 287.883 posiciones, KV en BF16, 0 tokens especulativos, PPL de referencia 7,8566):

| Tier | Tamaño | KL mean | Delta vs BF16 | Top-1 | PPL | Encaje de hardware |
|---|---:|---:|---:|---:|---:|---|
| Radiance BF16 | 55,46 GiB | 0,00000 | +0,00000 | 100,00% | 7,8566 | Baseline sin cuantizar |
| m695 | 29,85 GiB | 0,00058 | +0,00058 | 99,05% | 7,8585 | 2x 32 GiB R9700 TP2, 1M BF16 KV |
| m650 | 28,38 GiB | 0,00078 | +0,00078 | 98,73% | 7,8589 | 1x 32 GiB (embed=ram) / 2x 32 GiB TP2 |
| m595 | 26,68 GiB | 0,00132 | +0,00132 | 98,55% | 7,8613 | 1x 32 GiB (~475K i8 KV) / 2x 32 GiB TP2 |
| m545 | 25,25 GiB | 0,00209 | +0,00209 | 98,06% | 7,8638 | 1x 24 GiB (vision=ram) / 1x 32 GiB ALL-VRAM |
| m470 | 22,99 GiB | 0,00493 | +0,00493 | 97,15% | 7,8780 | 2x 16 GiB RX 9070 TP2 / 1x 24 GiB ALL-VRAM |
| m405 | 21,02 GiB | 0,01160 | +0,01160 | 95,68% | 7,9056 | 1x 24 GiB (~256K BF16 KV) / 2x 16 GiB TP2 |
| m335 | 18,99 GiB | 0,02783 | +0,02783 | 93,22% | 7,9907 | 1x 16 GiB RX 9070 con DFlash-2 (embed/vision=ram) |

El autor indica además métricas KL mediana, p99, p99.9 y máxima por tier en la model card, no reproducidas aquí en detalle. No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 18,99 GiB (m335) y 29,85 GiB (m695) para los pesos; añadir espacio para KV (BF16 de ~300K tokens en 1x 32 GiB, i8 de ~475K en 1x 32 GiB, hasta 1M BF16 en TP2) y 1,94 GiB del drafter DFlash-2.
- GPU objetivo: AMD RDNA 4: Radeon RX 9070 (16 GiB) y Radeon R9700 (32 GiB) en configuraciones TP1, TP2 y TP4 (row-sharding de LM head sin `all_gather`).
- Precisión de activación: `f16` exacto por defecto; la opción `i8g128` acelera prefill en prompts largos.
- Cabe en GPU de consumo: sí; el tier m335 (18,99 GiB) está pensado para una sola RX 9070 de 16 GiB con embed/vision en RAM, y m470 permite 2x 16 GiB TP2.
- Motor de despliegue: Radiance (`stilldeadcode/radiance:2.13.0+`) con plugin `ktquant/radiance-ktq`; se proporcionan YAML TP1/TP2 mantenidos en el repositorio del plugin. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa con DFlash-2 se incluye explícitamente para reducirlas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento / Fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored KTQ (este) | 30B | Hasta ~1M BF16 KV (TP2); ~475K i8 KV (1x 32 GiB) | Delta KLD +0,00058 a +0,02783 frente a BF16; gates de calidad 6/6 superados | Apache 2.0 | Contenedores `.rad` para Radiance en AMD RDNA 4 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | Baseline BF16 (PPL 7,8566) | Apache 2.0 | Repositorio Hugging Face del modelo base |
| Cuantizaciones GGUF estándar de modelos similares | No disponible | No disponible | No disponible | No disponible | No disponible en la información proporcionada |

No se dispone de datos sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización degrada la distribuci­ón de salida; el nivel m335 pierde cerca del 6,8% de Top-1 frente a BF16 y su delta KLD es unas 48 veces mayor que m695, por lo que no se recomienda para tareas de alta sensibilidad.
- Todos los tiers pasan gates especificados al propio autor (system_role, thinking, visión dual, tool call, needle 32K, paridad greedy DFlash-2), pero son pruebas internas, no benchmarks públicos de calidad estándar.
- El modelo es "uncensored": la relajación de filtros de seguridad implica mayor riesgo de respuestas inapropiadas o limitadas, y requiere mitigaciones de moderación propias en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base no está documentado en la información disponible en cuanto a datos de entrenamiento, sesgos o procedencia del cómputo.
- Compatibilidad exclusiva con AMD RDNA 4 vía Radiance y su plugin; no hay soporte documentado para CUDA, vLLM, llama.cpp, Ollama ni TGI.
- El repo pesa 844,5 GB, por lo que es necesario seleccionar un único tier y verificar checksums (SHA256SUMS) al descargar.
- Requisitos de versión estrictos: `radiance:2.13.0+` y plugin `ktq-2.13.0-r0.7.9+`; para el prefill `f16` exacto por defecto se necesita `r0.7.16+` o ajustar la variable `RADIANCE_KTQ_PREFILL`.
- Riesgo de alucinación no cuantificado: no hay métricas de benchmarks de precisión factual en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Plugin Radiance KTQ (releases): https://git.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4: https://git.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
