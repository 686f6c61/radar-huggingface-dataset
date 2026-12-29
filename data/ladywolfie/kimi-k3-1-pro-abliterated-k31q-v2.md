# LADYwolfie/Kimi-K3.1-Pro-abliterated-k31q-v2

## Resumen
Kimi-K3.1-Pro-abliterated-k31q-v2 es un checkpoint cuantizado del modelo de razonamiento multimodal Kimi-K3.1-Pro de Moonshot AI, publicado por el usuario LADYwolfie. Parte de la arquitectura original de 2,8 billones de parámetros totales (93 capas, de las cuales 92 son MoE con 896 expertos enrutados y top-16 activos) y le aplica la edición de "abliteration" de 111 tensores en BF16 procedente de moeadham/Kimi-K3.1-Pro-abliterated, orientada a eliminar la dirección de rechazo del modelo antes de cuantizar.

La novedad principal es el perfil de cuantización `k31q` v2 (perfil `q225_comine_384k`), un esquema híbrido de cuantización vectorial (VQ) 2D para los expertos MoE —con tasas mezcladas por capa de 1,625, 2,125 y 2,625 bits por peso (bpw), promediando 2,043 bpw enrutados y 2,170 bpw all-in— combinado con EXL3 de 6 bits para las proyecciones densas. El resultado ocupa 742,23 GB (691,26 GiB) en disco y está calibrado para despliegues `8+2` (TP2 x PP5) sobre dos RTX PRO 6000 Blackwell de 96 GB y ocho GPU de 80 GB (CMP 170HX o A100 PCIe), con contexto de 393.216 tokens (384K) y offload de KV a RAM de host.

Es relevante porque demuestra que un modelo de escala de 2,8T puede servirse en hardware que no es H100/H200 mediante cuantización agresiva por capa y un motor parcheado, manteniendo contexto de 384K y decodificación especulativa; a cambio, exige un parche de vLLM y cinco extensiones CUDA propias, lo que lo aleja del uso estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 93 capas de decoder (capa 0 densa + 92 capas MoE), 69 capas de atención lineal KDA y 24 capas de atención dispersa MLA con compuerta; torre de visión de 27 capas |
| Parametros totales | 2,8T (arquitectura base) |
| Parametros activos | No disponible de forma explícita (MoE con 896 expertos enrutados, top-16 activos, `I=3072`, más 2 expertos compartidos por capa) |
| Longitud de contexto | 393.216 tokens (384K) en el despliegue de referencia |
| Tipos de cuantizacion | VQ 2D (`dim=2`, `group_size=128`) por capa en expertos MoE: `vq_d2_b5` (2,625 bpw, 3 capas), `vq_d2_b4` (2,125 bpw, 71 capas), `vq_d2_b3` (1,625 bpw, 18 capas); EXL3 de 6 bits (`mul1`) en proyecciones densas y `lm_head`; BF16/FP32 sin cuantizar en embeddings, visión, RMSNorm y gates de router |
| Idiomas soportados | No disponible |
| Licencia | `other`, nombre `kimi-k3.1-pro` (enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (97 archivos: `layer-000` a `layer-092`, `embed`, `head`, `vision`, `codebooks`), `custom_code`, 8-bit |

## Arquitectura y entrenamiento
La arquitectura base es un decoder de 93 capas con tamaño oculto 7168 y vocabulario de 163.840 tokens. Combina 69 capas de atención lineal KDA con 24 capas de atención dispersa MLA con compuerta, y en las capas 1 a 92 usa un bloque MoE con 896 expertos enrutados (top-16), dos expertos compartidos y dimensión intermedia `I=3072`. Incluye una torre de visión de 27 capas, lo que habilita el pipeline `image-text-to-text`.

Sobre el modelo base se aplicó la edición de abliteración de moeadham/Kimi-K3.1-Pro-abliterated: 111 tensores en BF16 repartidos entre las capas 48 y 84 (`self_attn.o_proj`, `block_sparse_moe.shared_experts.down_proj`, `block_sparse_moe.routed_expert_up_proj`), aplicada antes de cuantizar. El propio autor no documenta datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF/DPO; esos detalles pertenecen a la model card del modelo base original y no se reproducen aquí. La innovación técnica destacable es el esquema `k31q` v2, que asigna presupuesto de bits distinto por capa (más bits en las capas 41, 58 y 59; menos en las capas 22-29 y 75-84) y requiere un parche de motor y extensiones CUDA para interpretar los shards.

## Capacidades
- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text` con torre de visión de 27 capas.
- Razonamiento y matemáticas por herencia de la arquitectura Kimi-K3.1-Pro, con 896 expertos enrutados y top-16 activos por token.
- Contexto largo de hasta 393.216 tokens en el despliegue de referencia, con EV de KV en HBM más offload a RAM de host (se documenta un pool total de 2,81M de tokens).
- Decodificación especulativa: compatible con el drafter compañero `darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6` (1,83 GiB, EXL3 de 6 bits), con 3,16 tokens aceptados por paso en mediana.
- Edición de "abliteration": el checkpoint incorpora la eliminación de la dirección de rechazo en 111 tensores; el autor no documenta el efecto preciso sobre los filtros de contenido.
- Soporte de cuantización y reparto por etapas: pesos ubicados por etapa (`PART=22,19,17,17,18`) para TP2 x PP5.
- Tool calling, function calling, agentes o capacidades multilingües explícitas: no disponible (no figuran en la información proporcionada).

## Casos de uso
- Procesamiento de documentos extensos con imagen: con 393.216 tokens de contexto y torre de visión, el modelo puede ingerir manuales técnicos con figuras y diagramas de un solo pasada; la medición de 344.7K tokens "aguja" con recuperación exacta lo hace apto para búsqueda sobre corpus largos.
- Inferencia autoalojada en granjas de GPU de generación mixta: el reparto TP2 x PP5 sobre 8x CMP 170HX u 8x A100 PCIe más 2x RTX PRO 6000 Blackwelly, con 691 GiB en disco, permite desplegar un 2,8T sin H100/H200, con 2,74 GiB de margen libre en etapa 0 y 3,61–4,61 GiB en las tarjetas de 80 GB.
- Evaluación de filtros de contenido en investigación: la versión abliterated sirve para estudiar cómo la eliminación de la dirección de rechazo en las capas 48–84 altera el comportamiento de negativa desde un punto de vista académico y de auditoría.
- Servicio de chat interactivo de baja concurrencia: la decodificación medida alcanza 97,5/73,4/50,2 tok/s (mediana) según el tipo de salida (estructurada, código, prosa) en stream único con T=0.
- Generación de código con decodificación especulativa: con `DSpark-EXL3-K6` como drafter se aceptan 4,25/3,27/2,33 tokens por paso (estructurado/código/prosa), lo que reduce el coste por token en pipelines de autocompletado.
- Análisis de datos tabulares con prefills de 60K–190K: los prefills en frío se miden en 2.333 tok/s a 61,4K, 2.362 tok/s a 191,9K y 2.244 tok/s para la ventana completa de 383,8K (171,0 s), útil para lecturas periódicas de datasets enteros.
- Despliegue de "co-resident" con otro modelo en las mismas GPU, gracias al margen de VRAM documentado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas estándar). Los únicos datos de rendimiento son las mediciones de servicio del propio autor:

| Metrica | Valor |
|---|---|
| Decodificacion single-stream (mediana / media) | 72,0 / 72,7 tok/s |
| Decodificacion estructurada / codigo / prosa (mediana) | 97,5 / 73,4 / 50,2 tok/s |
| Tokens aceptados por paso de decodificacion especulativa (mediana) | 3,16 (4,25 estructurado / 3,27 codigo / 2,33 prosa) |
| Prefill en frio a 61.4K / 191.9K / 383.8K | 2.333 / 2.362 / 2.244 tok/s |
| Tiempo de prefill en frio completo (383,8K) | 171,0 s |
| Recuperacion "aguja" en 344.7K (prefill en frio) | 152,7 s |
| Recarga en caliente desde RAM de host tras eviccion | 2,11 s (163.335 tok/s efectivos) |
| Margen de VRAM tras prefill completo | 2,74 GiB (etapa 0) y 3,61–4,61 GiB (tarjetas de 80 GB) |

## Requisitos de hardware
- VRAM total: 691,26 GiB de pesos repartidos en 10 GPU (2x 96 GB + 8x 80 GB), con `embed` y `vision` duplicados en las etapas 0 y 4.
- GPUs validadas: 2x RTX PRO 6000 Blackwell (96 GB) en la etapa 0, y 8x 80 GB entre CMP 170HX desbloqueadas y A100 PCIe en las etapas 1 a 4.
- No cabe en GPU de consumo: la única combinación documentada es `8+2` (10 GPU), con 125,01–166,52 GiB de shards por etapa; incluso una etapa mínima supera los 80 GB de una GPU individual.
- Opciones de despliegue: vLLM con el parche `k31q` v2 y cinco extensiones CUDA (`sm_80` + `sm_120`) del repositorio `darkmaniac7/kimi-k31-cmp170hx-recipe`, más el lanzador `multinode/layouts/tp2_pp5_2bw_8gpu_coresident.env`. El `transformers` estándar y vLLM sin parchear no leen los shards `k31q`.
- Offload de KV a RAM de host: `KV_OFFLOAD_GIB_LIST=160,160,160,160,260` (2,81M tokens totales de pool); requiere memoria de sistema abundante.
- Latencia y throughput: ver tabla de benchmarks; la ventana completa de 383,8K tarda 171,0 s de prefill en frío y la decodificación cae por debajo de 50 tok/s en prosa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LADYwolfie/Kimi-K3.1-Pro-abliterated-k31q-v2 | 2,8T totales | 384K | VQ 2D + EXL3 6-bit, 2,170 bpw all-in | Decodificacion overall mediana 72,0 tok/s | `other` (kimi-k3.1-pro) | 742,23 GB, 0 descargas, 0 likes |
| darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q | 2,8T totales | no disponible | k31q v1, 1,625 bpw en expertos | no disponible | no disponible | 558,6 GiB, calibrado para `6+2` (TP2 x PP4) |
| moonshotai/Kimi-K3.1-Pro | 2,8T totales | no disponible | pesos BF16 originales | no disponible | kimi-k3.1-pro | modelo base oficial |
| moeadham/Kimi-K3.1-Pro-abliterated | 2,8T totales | no disponible | BF16 (111 tensores editados) | no disponible | no disponible | modelo base de esta abliteration |

La comparativa directa con alternativas de otros fabricantes del mismo tamaño no está disponible en la información proporcionada.

## Limitaciones y advertencias
- Carga no estándar: exige el parche de motor `k31q` v2 y cinco extensiones CUDA compiladas para `sm_80` y `sm_120`; sin ellos el checkpoint es ilegible para `transformers` y para vLLM upstream.
- Licencia `other` con nombre `kimi-k3.1-pro`: no es una licencia permisiva estándar; hay que leer `LICENSE` antes de cualquier uso comercial y verificar si la restricción de marca y de uso de la licencia base se hereda en derivados.
- Abliteración: es un cambio explícito en los pesos de las capas 48–84; no hay evaluación publicada de su impacto en utilidad, alucinación o estabilidad, y puede reducir la fiabilidad de las negativas de seguridad.
- Riesgo de alucinación: no hay benchmarks publicados (MMLU, HumanEval, GSM8K) para verificar la degradación introducida por la cuantización a 2,043 bpw en los expertos enrutados; los SQNR de los codebooks son ~12,92 dB (b5), ~9,70 dB (b4) y ~6,8 dB (b3).
- Reparto de bits heterogéneo: las capas 22–29 y 75–84 se cuantizan a 1,625 bpw, con ~6,8 dB de SQNR, la región más expuesta a errores numéricos.
- Hardware muy específico: las mediciones son en CMP 170HX desbloqueadas y RTX PRO 6000 Blackwell; en A100 PCIe no hay decodificación medida, y no se reporta comportamiento en GPU de consumo ni en H100.
- Producción: 0 descargas y 0 likes en el momento de la captura, creado y actualizado el 2026-12-29; el despliegue depende de un tercero (darkmaniac7) y de scripts de terceros.
- Idiomas soportados no documentados; no hay garantía de cobertura multilingüe declarada.
- El tokenizador y el código custom del repo (`custom_code`) implican ejecución de código remoto al cargar; conviene auditar antes de producción.

## Enlaces
- Hugging Face (checkpoint): https://huggingface.co/LADYwolfie/Kimi-K3.1-Pro-abliterated-k31q-v2
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Abliteration base: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Drafter especulativo: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6
- Checkpoint hermano 6+2: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q
- Repositorio de receta (parche y extensiones CUDA): https://github.com/darkmaniac7/kimi-k31-cmp170hx-recipe
- Wiki CMP 170HX (receta 8+2): https://cmp.wiki/wiki/Kimi_K3.1_Pro_on_8x_8_GB_plus_2x_RTX_PRO_6000_(vLLM_TP2_x_PP5)
