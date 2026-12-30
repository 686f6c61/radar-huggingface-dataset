# eidonix/Qwen4-35B-A3B-BVT-HYB-E4M3-2.50bpw

## Resumen

Qwen4-35B-A3B-BVT-HYB-E4M3-2.50bpw es un checkpoint cuantizado de forma nativa y post-entrenamiento (PTQ, sin QAD) del modelo MoE `Qwen/Qwen4-35B-A3B`, publicado por el usuario `eidonix` dentro del proyecto BVT (Bitwise Vernier Transform, version v4, esquema `bvt_v4_n32k64`). Convierte únicamente los pesos de los expertos enrutados al formato empaquetado `HYB-E4M3` a un coste efectivo de 2,50 bits por peso, mientras que el resto de parámetros del modelo (embeddings, atención, DeltaNet, expertos compartidos, routers, normas, torre de visión y `lm_head`, 1.386 tensores) se mantienen en su precisión original.

El resultado es un modelo multimodal de tipo imagen-texto-a-texto con 27.143.314.147 parámetros totales declarados en los metadatos del Hub y un tamaño de repositorio de 59,3 GB (55,22 GiB en pesos, repartidos en 16 shards de safetensors de 4 GiB o menos). La cuantización reduce los expertos enrutados de 64,42 GB en BF16 a 10,07 GB, lo que supone una compresión de 6,4 veces; el objetivo es hacer viable la inferencia de un MoE grande en un único nodo con GPU de memoria limitada sin sacrificar de forma apreciable el rendimiento de razonamiento.

Su relevancia ahora es doble: por un lado, aplica una técnica de cuantización poco común basada en un plan de bits con tabla de códigos (`P1_8K_D2`), tasas mixtas por experto y alineación de superbloques a 128 bytes, verificada con error de redondeo circular de `0.0e+00` tanto en CUDA como en un desempaquetador NumPy independiente en CPU; por otro, publica evaluaciones detalladas de fidelidad al modelo profesor (KLD sobre un vocabulario de 248.320 tokens y evaluación de razonamiento apareada de 758 ítems).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE en transformer con componentes DeltaNet; el repo declara tensores de atención, DeltaNet, expertos compartidos, routers, normas, MTP y torre de visión (`qwen4_moe`, `image-text-to-text`) |
| Parametros totales | 27.143.314.147 (metadatos del Hub); 35B de nombre, de los cuales 32,21B son parámetros de expertos enrutados |
| Parametros activos | no disponible (se infiere A3B del nombre, pero la model card no lo detalla) |
| Longitud de contexto | no disponible como valor explícito; las evaluaciones se ejecutaron con ventanas de 16K y 32K tokens |
| Tipos de cuantizacion | BVT v4 nativo `HYB-E4M3`, plan único, tasas mixtas `R200` a `R400`, 2,499997 bpw efectivos (código 2,484326 bpw) solo en expertos enrutados; resto de tensores en precisión nativa; activaciones `W4A8` con `FWHT128 -> K32_PERM -> k32 UE8M0 MXFP8` en la evaluación |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (preserva la licencia upstream de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (16 shards, 55,22 GiB), librería `transformers`; tensores empaquetados `*.bvt_codes` (uint32), `*.bvt_row_scale` (float16), `*.bvt_rate_id` (uint8), `*.bvt_expert_offsets` (int64) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de tipo transformer con atención estándar y capas DeltaNet, una torre de visión (por las etiquetas `image-text-to-text`) y cabeza de predicción multítoken (MTP). La capa de expertos enrutados consta de 40 capas, 256 expertos por capa y 2 proyecciones por experto, lo que suma 20.480 matrices y 32,21B de parámetros. Sobre ese modelo, el checkpoint de `eidonix` aplica cuantización post-entrenamiento congelada con el códec `bvt_v4_n32k64`: superbloques `(N32, K64)` alineados a 128 bytes (`D = 64`, `blk_K = 32`), tasa adaptada por experto (en `W1`, 4.441 matrices a R200 y solo 5 a R400; en `W2`, 3.089 a R200 y 40 a R400), tabla de códigos `codebook_lut_u16` de 4.096 entradas de 8 KiB en memoria compartida, y `scale_iters = 2` con `beta_fold = true`. El paso de cuantización se etiqueta como `ptq_step0`, es decir, sin QAD (quantization-aware distillation). La calibración se hizo con el conjunto BOS-clean EidoCal-PTQ v1.1.1+ (`mix_B 50/25/25`, commit `44214fd`). La model card no documenta sobre el entrenamiento del modelo original: ni número de tokens, ni composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica destacable es el propio formato BVT: una representación de bit-packing nativo que sustituye las matrices de expertos por códigos, escalas por fila e identificadores de tasa, con operaciones PRMT nulas (`PRMT = 0`) y un ABI versionado (`bvt_v4_n32k64_moe_hf_standalone.v1`) auditable mediante manifiestos, recibos y sumas SHA-256 publicados en el repositorio del proyecto.

## Capacidades

- Generación de texto multimodal: la etiqueta de pipeline `image-text-to-text` indica entrada de imagen y texto con salida de texto.
- Razonamiento de alto esfuerzo: las evaluaciones de la model card se ejecutaron con `reasoning_effort = "high"`, lo que sugiere modo de razonamiento extensible; no se confirma la sintaxis exacta de activación.
- Razonamiento matemático: resultados de AIME 2024-2025 (85% con 2,50 bpw) y MATH-500 (96,40%, empate exacto con BF16).
- Razonamiento científico: GPQA Diamond con 75,25% de acierto cuantizado frente a 80,81% en BF16.
- Capacidad multimodal integrada: torre de visión preservada en precisión nativa, no cuantizada.
- Predicción multítoken (MTP) como componente presente en el modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint; el modelo base Qwen4 lo implementa según la práctica de la familia, pero la model card no lo confirma.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento de alto esfuerzo y la ventana de 32K en las pruebas son compatibles con flujos multi-paso.
- Capacidades multilingües: no disponible (el campo de idiomas del Hub está vacío).

## Casos de uso

- Evaluación de técnicas de cuantización PTQ: el checkpoint incluye KLD exacto en FP64 sobre 248.320 tokens de vocabulario, PPL en WikiText-2 y OOD-15, y una evaluación apareada de 758 ítems, por lo que sirve como referencia replicable para comparar códecs de baja precisión en MoE.
- Despliegue de un MoE multimodal en un nodo con memoria limitada: con 59,3 GB de pesos, encaja en configuraciones de una o dos GPUs de 80 GB, donde la versión BF16 no cabría, y conserva el 97,99% de acierto de razonamiento en el conjunto combinado de la evaluación.
- Asistencia matemática de nivel competitivo: con 51/60 en AIME 24+25 a 32K tokens, es adecuado para tutoría o generación de soluciones paso a paso donde el razonamiento extendido aporta valor y la pérdida de 5,6 puntos porcentuales supremos es aceptable.
- Análisis de documentos con imagen y texto largo: la torre de visión intacta más ventanas de 32K permiten procesar páginas escaneadas o figuras acompañadas de contexto extenso, por ejemplo informes técnicos o papers.
- Investigación sobre cuantización de expertos enrutados: los manifiestos por experto (recuentos de tasa R200-R400 en `W1` y `W2`) permiten estudiar la asignación de bits por proyección y reproducir el empaquetado con el desempaquetador NumPy publicado.
- Prototipado de pipelines de razonamiento con verificación de integridad: las sumas SHA-256 y las comprobaciones de redondeo circular (`0.0e+00`) facilitan la validación de despliegues en entornos con requisitos de trazabilidad.
- Evaluación comparativa de retención tras cuantizar: el conjunto de 758 ítems con McNemar exacto (p = 0,0595 en el total) sirve para diseñar metodologías de evaluación de pérdida de precisión antes de adoptar un códec en producción.

## Benchmarks y rendimiento

Fidelidad al profesor BF16 en evaluación FP64 sobre vocabulario completo (activaciones W4A8):

| Suite | Posiciones | KL medio (IC 95%) | Acuerdo top-1 | TV95 | PPL estudiante (BF16) |
|---|---|---|---|---|---|
| WikiText-2 (terceros) | 296.815 | 0,228699 [0,222733, 0,234731] | 81,934% | 0,4978 | 7,7047 (7,2891, +5,70%) |
| OOD-15 (terceros) | 30.530 | 0,143070 [0,099474, 0,195541] | 88,778% | 0,3740 | 3,9489 (3,7369) |
| panel-v1 (terceros) | 12.276 | 0,098024 | 89,418% | 0,3448 | no disponible |
| eval_dev_384 (total) | 332.939 | 0,195763 [0,174420, 0,218531] | 87,076% | 0,4935 | no disponible |
| eval_dev_384 (completado) | 281.806 | 0,133134 [0,117940, 0,148827] | 89,128% | no disponible | no disponible |

Evaluación apareada de razonamiento (758 ítems, T=0,7, top_p=0,95, top_k=20, seed=42, razonamiento alto, sin TF32, sin QAD):

| Benchmark | Ítems | BF16 (16,0 bpw) | HYB-E4M3 2,50 bpw | Retención BF16 | McNemar exacto p |
|---|---|---|---|---|---|
| AIME 24+25 (32K) | 60 | 54/60 (90,00%) | 51/60 (85,00%) | 94,44% | 0,5078 |
| GPQA Diamond (16K) | 198 | 160/198 (80,81%) | 149/198 (75,25%) | 93,12% | 0,0347 |
| GPQA Física | 86 | 80/86 (93,02%) | 80/86 (93,02%) | 100,00% | 1,0000 |
| MATH-500 (uniform_v1) | 500 | 482/500 (96,40%) | 482/500 (96,40%) | 100,00% | 1,0000 |
| Total 758 ítems | 758 | 696/758 (91,82%) | 682/758 (89,97%) | 97,99% | 0,0595 |

## Requisitos de hardware

- VRAM para inferencia: los pesos ocupan 55,22 GiB (59,3 GB en el repositorio), por lo que la inferencia requiere al menos una GPU de 64 GB o dos de 48 GB; con caché KV y activaciones de contexto de 32K conviene una GPU de 80 GB o dos de 80 GB para batch pequeño.
- GPUs recomendadas: H100 80 GB, A100 80 GB, H200 o configuraciones de 2x L40S/RTX 6000 Ada 48 GB; el checkpoint no está pensado para GPUs de consumo de 24 GB en este formato, al superar holgadamente esa cifra solo en pesos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin un reempaquetado adicional a un formato de menor tamaño que no se ha publicado; el caso de uso natural es el servidor de 80 GB.
- Despliegue: el modelo se etiqueta con `transformers` y `endpoints_compatible`, pero el formato empaquetado `bvt_v4_n32k64` requiere implementación de decodificación BVT; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI. Existe un desempaquetador NumPy puro en CPU en el repositorio del proyecto.
- Latencia y throughput: no disponible en la información proporcionada. Como referencia cualitativa, el 6,4x de compresión en expertos reduce transferencia de memoria, pero no hay cifras de tokens por segundo ni latencias medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BVT-HYB-E4M3-2.50bpw | 27,14B totales, 32,21B en expertos enrutados | 16K-32K usados en evaluación; máximo no disponible | AIME 85%, GPQA Diamond 75,25%, MATH-500 96,40% | apache-2.0 | Hugging Face, 0 descargas, 0 likes en la fecha de creación |
| Qwen/Qwen4-35B-A3B (BF16) | 35B de nombre, 32,21B enrutados | no disponible | AIME 90%, GPQA Diamond 80,81%, MATH-500 96,40% | apache-2.0 | Hugging Face, modelo base oficial |
| Alternativas MoE de ~30B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable con datos confirmados en la información disponible es el propio modelo base en BF16: el checkpoint cuantizado pierde 0,5 veces en el total de 758 ítems (97,99% de retención) a cambio de 6,4 veces menos peso en expertos y una reducción del repositorio de 64,42 GB a 10,07 GB en esa parte. No hay datos de otros modelos de la categoría en la documentación aportada.

## Limitaciones y advertencias

- Riesgo de discrepancia estadística: la caída en GPQA Diamond es significativa con McNemar exacto (p = 0,0347), así que en tareas de razonamiento científico la pérdida no es atribuible solo al azar.
- No hay estimaciones de sesgo, toxicidad ni seguridad del modelo base ni del cuantizado.
- Riesgo de alucinación: el PPL en WikiText-2 sube un 5,70% respecto a BF16, lo que anticipa mayor degradación en generación libre en comparación con tareas de respuesta corta.
- Idiomas soportados no documentados; no se puede garantizar el comportamiento en castellano ni en idiomas distintos del inglés.
- La arquitectura exige un decodificador específico del códec BVT: sin implementación compatible, no funciona con la carga estándar de `transformers`, ni con vLLM, llama.cpp o Ollama según la información disponible.
- Licencia Apache 2.0 heredada del modelo base; el uso comercial es posible siempre que se conserven avisos y atribución, pero el upstream de Qwen impone sus propios términos de uso aceptable que conviene revisar.
- El checkpoint se publicó el 29 de diciembre de 2026 y no registra descargas ni likes; no hay evidencia comunitaria de despliegues en producción.
- Los benchmarks provienen del propio autor con un motor de evaluación concreto y una única semilla; no han sido replicados de forma independiente.
- Tamaño de repositorio de 59,3 GB: la descarga y el almacenamiento son costosos y conviene verificar `SHA256SUMS.txt` antes de usar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eidonix/Qwen4-35B-A3B-BVT-HYB-E4M3-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio BVT (recibos, manifiestos y registros de verificación): https://github.com/eidonix-ai/bvt/tree/dev/v4/experiments/models/
- Licencia upstream: LICENSE dentro del repositorio del modelo y del modelo base
- Paper, blog o demo avec les résultats: no disponibles en la información proporcionada
