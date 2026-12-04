# darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q-v2

## Resumen

Kimi-K3.1-Pro-abliterated-k31q-v2 es un checkpoint cuantizado de forma agresiva del modelo Kimi-K3.1-Pro de Moonshot AI, publicado por el usuario darkmaniac7. Se trata de una versión "abliterated", es decir, con la dirección de rechazo eliminada mediante una edición de 111 tensores en BF16 aplicada sobre las capas 48 a 84 antes de la cuantización, partiendo del trabajo previo de moeadham. El resultado es un modelo que reduce drásticamente las negativas a generar cierto tipo de contenido.

El modelo conserva la arquitectura original de Kimi-K3.1-Pro: 2,8 billones de parámetros totales, 93 capas decodificadoras (una densa y 92 MoE con 896 expertos enrutados, top-16 activos, más 2 expertos compartidos), 69 capas de atención lineal KDA y 24 capas de atención dispersa MLA con compuerta, tamaño oculto de 7168, vocabulario de 163.840 tokens y una torre de visión de 27 capas. La innovación principal de este checkpoint es su esquema de cuantización híbrido: cuantización vectorial 2D por capas para los expertos MoE enrutados (media de 2,043 bits por peso) combinada con EXL3 de 6 bits para las proyecciones densas y el `lm_head`.

El checkpoint está calibrado específicamente para despliegues de 10 GPU (2 tarjetas RTX PRO 6000 Blackwell de 96 GB más 8 GPU GA100 de 80 GB, como CMP 170HX o A100 PCIe) con contexto de 393.216 tokens y offload de caché KV a RAM del host. Ocupa 742,23 GB en disco y requiere un parche del motor vLLM y cinco extensiones CUDA personalizadas para cargarse, por lo que no es compatible con `transformers` ni con vLLM sin parchear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal KDA y MLA dispersa con compuerta |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 16 expertos enrutados de 896 por capa (top-16) más 2 expertos compartidos |
| Longitud de contexto | 393.216 tokens (384K) |
| Tipos de cuantizacion | Cuantización vectorial 2D mixta (vq_d2_b3/b4/b5) para expertos MoE enrutados; EXL3 de 6 bits para proyecciones densas y `lm_head`; BF16/FP32 para embeddings, visión, RMSNorm y compuertas de enrutamiento |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (other) |
| Formato de pesos | safetensors (97 archivos, formato `k31q` propietario) |

## Arquitectura y entrenamiento

La arquitectura base es la de Kimi-K3.1-Pro de Moonshot AI: un transformer híbrido con 93 capas decodificadoras, de las cuales la capa 0 es densa y las 92 restantes son MoE con 896 expertos enrutados (top-16 activos, dimensión intermedia 3072) más 2 expertos compartidos. Combina 69 capas de atención lineal KDA con 24 capas de atención dispersa MLA con compuerta, tamaño oculto de 7168 y vocabulario de 163.840 tokens. Incluye una torre de visión de 27 capas que habilita la modalidad image-text-to-text.

La modificación respecto al modelo original consiste en una edición de abliteración de 111 tensores en BF16 distribuidos en las capas 48 a 84, afectando a `self_attn.o_proj`, `block_sparse_moe.shared_experts.down_proj` y `block_sparse_moe.routed_expert_up_proj`, aplicada antes de la cuantización. El esquema de cuantización es mixto por capas: 3 capas en `vq_d2_b5` (2,625 bpw, códec de 32 entradas, ~12,92 dB SQNR), 71 capas en `vq_d2_b4` (2,125 bpw, 16 entradas, ~9,70 dB SQNR) y 18 capas en `vq_d2_b3` (1,625 bpw, 8 entradas, ~6,8 dB SQNR), con escalas de eje de entrada por grupo de 128 y códecs almacenados en `codebooks.safetensors`. Las proyecciones densas y el `lm_head` usan EXL3 de 6 bits con códec de retícula `mul1` (~35,2 dB SQNR). No se dispone de información sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 384K tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión de 27 capas.
- Capacidades de código y matemáticas heredadas del modelo base Kimi-K3.1-Pro.
- Soporte de decodificación especulativa mediante el drafter complementario DSpark EXL3 K6 (1,83 GiB).
- Despliegue en vLLM con parche específico y extensiones CUDA para `sm_80` y `sm_120`.
- Capacidad de offload de caché KV a RAM del host con recarga en caliente (pool de 2,81M tokens KV).
- Comportamiento "abliterated": reducción de rechazos en la generación de contenido.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar el efecto de la edición de abliteración sobre el comportamiento del modelo en comparación con el original, útil para equipos que analizan mecanismos de rechazo en modelos de gran escala.
- Despliegue de contexto ultralargo en clústeres heterogéneos: con 384K tokens de contexto y offload de KV a RAM, encaja en escenarios de análisis de documentos extensos, auditoría de código o revisión de contratos que superan la ventana de modelos convencionales.
- Evaluación de esquemas de cuantización extrema: sirve como referencia para estudiar la degradación de calidad entre 1,625 y 2,625 bpw en expertos MoE y el impacto del SQNR en tareas downstream.
- Procesamiento de documentos con imagen y texto: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados combinados con texto largo en un mismo prompt.
- Generación de código asistida en pipelines internos: hereda las capacidades de código del modelo base y puede integrarse en entornos con vLLM parcheado para autocompletado o revisión.
- Investigación sobre decodificación especulativa: el drafter DSpark permite medir la tasa de aceptación (3,16 tok/step de mediana) y el rendimiento en decodificación single-stream (72,0 tok/s de mediana global).
- Reproducción de recetas de serving multi-GPU: la receta pública permite replicar despliegues TP2 x PP5 en hardware GA100 y Blackwell, útil para laboratorios con clústeres de GPU de generaciones mixtas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decodificación single-stream (mediana, 512 tokens) | 72,0 tok/s global (97,5 estructurado / 73,4 código / 50,2 prosa) |
| Tokens aceptados por paso (mediana) | 3,16 global (4,25 / 3,27 / 2,33) |
| Prefill en frío a 61,4K | 2.333 tok/s |
| Prefill en frío a 191,9K | 2.362 tok/s |
| Prefill en frío a 383,8K | 2.244 tok/s (171,0 s) |
| Recarga en caliente desde RAM (344,7K needle) | 2,11 s (163.335 tok/s efectivos) |
| VRAM libre tras prefill completo (stage 0) | 2,74 GiB |
| VRAM libre tras prefill completo (GPU de 80 GB) | 3,61 a 4,61 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 742,23 GB en disco; el despliegue de referencia usa 2 GPU de 96 GB más 8 GPU de 80 GB (992 GB de VRAM total) con offload de KV a RAM del host.
- GPU recomendadas: 2x RTX PRO 6000 Blackwell (96 GB) para el stage 0 y 8x GA100 de 80 GB (CMP 170HX o A100 PCIe) para los stages 1 a 4.
- No cabe en GPU de consumo: el tamaño mínimo del shard mayor es de 166,52 GiB, muy por encima de cualquier tarjeta consumer.
- Opciones de despliegue: exclusivamente vLLM con el parche `k31q` y las cinco extensiones CUDA del repositorio `darkmaniac7/kimi-k31-cmp170hx-recipe`; `transformers` y vLLM sin parchear no pueden cargar los shards.
- Offload de KV: requiere configuración `KV_OFFLOAD_GIB_LIST=160,160,160,160,260` para un pool de 2,81M tokens KV sincronizados en RAM del host.
- Latencia y throughput: prefill de ~2.244 a 2.362 tok/s y decodificación de 72,0 tok/s de mediana en single-stream según las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated-k31q-v2 (este) | 2,8T totales | 384K | vq 2,043 bpw + EXL3 6 bits | kimi-k3.1-pro | Requiere parche vLLM |
| moonshotai/Kimi-K3.1-Pro | 2,8T totales | no disponible | BF16 original | kimi-k3.1-pro | Estándar |
| moeadham/Kimi-K3.1-Pro-abliterated | 2,8T totales | no disponible | BF16 con edición de abliteración | no disponible | Estándar |
| darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q (v1) | 2,8T totales | no disponible | vq 1,625 bpw, 558,6 GiB | kimi-k3.1-pro | Requiere parche vLLM |

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede producir contenido inapropiado, dañino o sin filtros de seguridad; no es apto para aplicaciones de cara al público sin moderación adicional.
- La cuantización extrema (1,625 bpw en 18 capas, ~6,8 dB SQNR) implica una degradación de calidad significativa frente al modelo original, especialmente en las capas 22 a 29 y 75 a 84.
- El formato `k31q` es propietario y no está soportado por `transformers` ni por vLLM sin parchear; requiere compilación de cinco extensiones CUDA para `sm_80` y `sm_120`.
- El despliegue exige hardware muy específico (10 GPU con mezcla de arquitecturas) y configuración manual de offload de KV, lo que limita su reproducibilidad.
- La licencia `kimi-k3.1-pro` (other) puede imponer restricciones al uso comercial; no se detallan los términos en la información disponible.
- No hay información sobre idiomas soportados ni sobre sesgos conocidos del modelo base.
- Riesgo de alucinación inherente al modelo base, potencialmente agravado por la cuantización agresiva.
- No se han publicado benchmarks de calidad estándar, por lo que no es posible cuantificar la pérdida respecto al modelo original.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q-v2
- Modelo base original: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo abliterated de referencia: https://huggingface.co/moeadham/Kimi-K3.1-Pro-abliterated
- Drafter especulativo: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-DSpark-EXL3-K6
- Drafter original: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Checkpoint v1 más pequeño: https://huggingface.co/darkmaniac7/Kimi-K3.1-Pro-abliterated-k31q
- Repositorio de receta y parches: https://github.com/darkmaniac7/kimi-k31-cmp170hx-recipe
- Wiki de la receta en CMP: https://cmp.wiki/wiki/Kimi_K3.1_Pro_on_8x_8_GB_plus_2x_RTX_PRO_6000_(vLLM_TP2_x_PP5)
