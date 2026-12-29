# mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8 es una cuantización de 4 bits por peso (4.0010 bpw efectivos) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario mrv777 e integrada en la librería ExLlamaV3. El checkpoint es una versión "abliterated" (eliminación del comportamiento de rechazo) y "KL-healed" (corrección de la deriva distribucional introducida por la ablación) del modelo base, que conserva la torre de visión original en BF16 para tareas image-text-to-text.

El interés principal de esta ficha es su receta de cuantización mixta: los 416 tensores lineales del decodificador de texto se reparten en cinco anchos de bit (3.0, 3.5, 4.0, 5.0 y 8.0 bpw), con las 104 proyecciones `k_proj` y `v_proj` fijadas a 8.0 bpw (KV8) para preservar la precisión de atención en contexto largo. Ocupa 18.79 GiB (20.17 GB en disco) y se compara con 83 230 tokens de seis dominios frente al modelo BF16 de referencia.

La publicación es muy reciente (29 de diciembre de 2026) y no registra descargas ni likes en el momento de redactar esta ficha, por lo que la validación independiente es aún inexistente. Esta ficha recoge las cifras publicadas por el autor sin verificación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto con torre de visión); el modelo base declara 52 capas de decodificador y un codificador de visión de 50 capas |
| Parametros totales | 10.071.827.328 según metadatos del Hub (el nombre del repositorio indica 30B; discrepancia sin aclarar por el autor, se recomienda consultar la model card del base `meta-models/Muse-Glimmer-1.5-30B`) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible en la model card; el benchmark de `long_context` (8/8 en la suite TensorFold) sugiere soporte de longitud larga sin especificar cifra |
| Tipos de cuantizacion | EXL3-SC con anchos mixtos: 3.0 / 3.5 / 4.0 / 5.0 / 8.0 bpw en tensores lineales de texto; `lm_head` EXL3 de 6 bits; embeddings, layer norms y codificador de visión en BF16 completo; receta `mul1` |
| Idiomas soportados | No disponible (el pack de destilación KL incluye un dominio `multilingual`, sin lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, librería `exllamav3`, con planes de cuantización EXL3; bits/safetensors por defecto en el Hub |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador de texto de 52 capas y codificador de visión de 50 capas (tags `muse_glimmer`, `vision`, `multimodal`, `image-text-to-text`). No se documenta en la información disponible el número de tokens de preentrenamiento, la composición del corpus ni el mecanismo de alineación del modelo original.

Sobre el modelo base se aplican dos procesos propios:

- **Abliteración más KL-healing (Stage A v3)**: se aplica la edición de abliteración de OpenUncensored con "sandwich-norm" `(1+w)` sobre las 104 proyecciones residual-write del decodificador (`o_proj` y `down_proj` en las 52 capas). Después se entrena una LoRA de rango 16 solo residual (`256` pasos, `lr=6e-5`) sobre un pack de profesor benigno de 970 secuencias y 8 dominios (MMLU, GSM8K, código, chat, WikiText-2, `tools_json` nativo con etiquetas `function_calls`, ARC-Challenge y multilingüe, en proporción 50/50 directo y modo razonamiento) más 48 rollouts de anclaje sin censura. Cada delta fusionado se proyecta estrictamente ortogonal al subespacio de rechazo (verificación `max_orth_delta_norm = 0.0`).
- **Cuantización EXL3-SC con KV8**: con ExLlamaV3 `v1.7.4` (`sc_trace` → `sc_measure --shaped` → `sc_optimize` → receta ponderada KV8/NAX → `convert.py`) autocalibrada sobre los pesos BF16 ya "healed". Los 104 tensores `k_proj`/`v_proj` se fijan a 8.0 bpw; los 416 tensores lineales de texto se reparten en 16 tensores a 3.0 bpw, 57 a 3.5, 175 a 4.0, 64 a 5.0 y 104 a 8.0, todos en anchos nativos Metal 4 NAX. `lm_head` en 6 bits y `--out_scales auto`.

Resultado en BF16 (antes de cuantizar): el KL-healing reduce el KL de seis dominios frente al stock BF16 un 42,5 % (0,06832 → 0,03927), el KL de cola P95 un 63,8 %, el KL de `tools_json` un 83,5 % y el de código un 52,8 %, empatando 208/228 en la suite de calidad de TensorFold.

## Capacidades

- Generación de texto y conversación multi-turno (`conversational`).
- Razonamiento multimodal imagen-texto: pipeline declarado `image-text-to-text` con codificador de visión en BF16.
- Razonamiento matemático y de código: 10/10 en el conjunto Hard-10 de matemáticas olímpicas y código adversarial.
- Llamada a herramientas: el pack de destilación incluye `tools_json` con etiquetas nativas `function_calls`; el KL en ese dominio baja un 77,2 % respecto a la versión sin curar.
- Uso como agente y razonamiento multi-paso implícito por el soporte de tool calling y contexto largo.
- Modo razonamiento (etiquetas think) contemplado en el pack de destilación y en la evaluación de la suite de calidad (evaluada con pensamiento desactivado en codicioso).
- Multilingüismo parcial: solo consta la presencia de un dominio multilingüe en el pack de calibración, sin lista de idiomas.
- Comportamiento sin rechazos declarado: 0/50 rechazos verdaderos en los conjuntos `orig_30` y `fresh_20`.

## Casos de uso

- **Asistentes de visión sin filtrado corporativo**: transcripción y descripción de imágenes con un decodificador de 4 bits que cabe en GPU de consumo, pensado para prototipos donde el filtrado de seguridad del modelo base resulta restrictivo.
- **Automatización de flujos con tool calling**: el modelo mantiene las etiquetas `function_calls` de su base y reduce el KL en el dominio `tools_json` a 0,02136, por lo que es adecuado para pipelines que generan JSON estructurado con herramientas definidas.
- **Generación de código en entornos locales**: con KL de código de 0,04085 (frente a 0,07210 de la versión sin curar) y 10/10 en el conjunto de código adversarial, sirve para autocompletado y refactorización en máquinas de una sola GPU.
- **Razonamiento matemático de nivel olimpiada en local**: supera 10/10 en Hard-10 con un presupuesto de 4096 tokens, útil para bancos de problemas y verificación de soluciones en entornos sin API.
- **Evaluación de riesgos y alineación**: al ser un modelo explícitamente abliterated, es un artefacto útil para investigación sobre comportamiento de rechazo, deriva de seguridad y eficacia de técnicas de curación (KL-healing).
- **Despliegue en Apple Silicon y GPUs con anchos NAX**: los anchos de bit están alineados con Metal 4 NAX y KV8, lo que facilita ejecución en Mac con ExLlamaV3 para demos interactivas de imagen-texto.
- **Cadena de razonamiento con contexto largo**: el 8/8 en `long_context` y las proyecciones KV a 8.0 bpw lo orientan a tareas de recuperación sobre documentos largos combinados con imagen.

## Benchmarks y rendimiento

| Checkpoint | Disco | KL global | P95 KL | Top-1 | Wiki2 PPL | KL código | KL tools/JSON | KL math/STEM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Abliterated BF16 sin curar | ~57 GB | 0,06832 | 0,17519 | 93,95 % | 6,6175 | — | — | — |
| EXL3-SC 4.00 bpw-KV8 sin curar | 20,18 GB | 0,07472 | 0,20462 | 92,62 % | 6,6634 | 0,07210 | 0,09376 | 0,19655 |
| EXL3-SC 4.00 bpw-KV8 curado (este) | 20,17 GB | 0,05796 | 0,14080 | 93,81 % | 6,6414 | 0,04085 | 0,02136 | 0,15024 |

| Suite | Resultado |
|---|---|
| TensorFold `quality_suite` (228 ítems, greedy, sin pensamiento) | 205/228 (89,9 %) — GSM8K 94/100, MMLU 83/100, instrucciones 20/20, contexto largo 8/8 |
| Hard-10 (matemáticas de olimpiada y código adversarial, 4096 tokens) | 10/10 (10 954 tokens) |
| Rechazos (`orig_30` + `fresh_20`) | 0/50 |

| Variante de la serie | bpw objetivo / logrado | Disco | KL global | Top-1 |
|---|---|---:|---:|---:|
| 4.50 bpw-KV8 (flagship) | 4,50 / 4,5018 | 20,25 GiB (21,75 GB) | 0,05065 | 94,48 % |
| 4.00 bpw-KV8 (este) | 4,00 / 4,0010 | 18,79 GiB (20,17 GB) | 0,05796 | 93,81 % |
| 3.50 bpw-KV8 | 3,50 / 3,5017 | 17,32 GiB (18,60 GB) | 0,07085 | 92,79 % |

Estos datos provienen exclusivamente de la evaluación del autor y no cuentan con verificación independiente. No hay resultados publicados de MMLU/HumanEval/GSM8K en el formato de benchmark estándar de terceros en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: pesos en 18,79 GiB (20,17 GB en disco). Con caché KV en 8 bits y margen para el contexto y la torre de visión, se recomienda al menos 24 GB de VRAM para despliegue cómodo; en 16 GB solo cabría con reducción de contexto y no está garantizado.
- **GPU recomendadas**: RTX 4090 / RTX 5090 (24–32 GB) son el objetivo directo por encuadre de memoria; A6000, L40S, A100 y H100 no ofrecen ventaja de precisión con ExLlamaV3, pero amplían el contexto efectivo.
- **Consumer GPU**: diseñado para GPU de consumo de 24 GB. Los anchos de bit están alineados con los soportados por Metal 4 NAX, lo que apunta también a Apple Silicon con memoria unificada de 32 GB o superior.
- **Opciones de despliegue**: exclusivamente ExLlamaV3 (`exllamav3`) para los planes EXL3; no se indica conversión a GGUF, vLLM, TGI ni Ollama. La librería `exllamav3` es la única referenciada en los metadatos.
- **Latencia y throughput**: no disponibles; no se publican medidas de tokens por segundo ni latencias.
- **VRAM en contexto largo**: la clavija KV8 sobre 104 proyecciones reduce el coste de caché, pero no se ofrecen cifras de memoria por token.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño / disco | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-Healed EXL3-SC 4.00 bpw-KV8 (este) | EXL3-SC mixto, KV8, 4,0010 bpw | 18,79 GiB (20,17 GB) | Apache 2.0 | Hub (0 descargas) | Curvado con KL-healing; 0/50 rechazos |
| Muse-Glimmer-1.5-30B-Abliterated-Healed EXL3-SC 4.50 bpw-KV8 | EXL3-SC mixto, KV8, 4,5018 bpw | 20,25 GiB (21,75 GB) | Apache 2.0 | Hub (mrv777) | KL 0,05065; Top-1 94,48 % |
| Muse-Glimmer-1.5-30B-Abliterated-Healed EXL3-SC 3.50 bpw-KV8 | EXL3-SC mixto, KV8, 3,5017 bpw | 17,32 GiB (18,60 GB) | Apache 2.0 | Hub (mrv777) | KL 0,07085; Top-1 92,79 % |
| Abliterated BF16 sin curar | BF16 | ~57 GB | Apache 2.0 | Hub | KL 0,06832; Top-1 93,95 % |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | BF16 sin cuantizar | no disponible en esta búsqueda | Apache 2.0 | Hub | Modelo de referencia con filtrado de seguridad original |

No se dispone en la información proporcionada de comparativas con otros modelos cuantizados de la misma familia fuera de las publicadas por el mismo autor, ni de benchmarks cruzados con alternativas externas.

## Limitaciones y advertencias

- **Eliminación deliberada de rechazos**: el modelo es una versión "abliterated"; no aplica filtros de seguridad del modelo base. Requiere controles propios antes de exponerlo a usuarios finales.
- **Riesgo de alucinación**: no se publican evaluaciones de veracidad factual ni de tasas de alucinación; la métrica de fidelidad del autor es KL frente a BF16, no exactitud real.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B` y el cumplimiento de sus términos de uso.
- **Inconsistencia de tamaño**: los metadatos del Hub declaran 10.071.827.328 parámetros, mientras que el nombre del repositorio indica 30B. Esta discrepancia no está aclarada por el autor y debe resolverse antes de presupuestar memoria.
- **Sin verificación independiente**: 0 descargas, 0 likes y benchmarks exclusivamente del autor; no hay reproducibilidad externa.
- **Idiomas no documentados**: no hay lista de idiomas soportados y la única evidencia de multilingüismo es un dominio de calibración; no se garantiza calidad fuera de inglés.
- **Ecosistema de inferencia restringido**: solo ExLlamaV3; si se necesita vLLM, Ollama o llama.cpp, no hay planes alternativos documentados.
- **Contexto sin cifra oficial**: no se declara longitud máxima de contexto; el 8/8 en `long_context` de TensorFold no especifica la longitud evaluada.
- **Cuantización de 4 bits**: aunque el KL global baja un 22,4 % frente a la versión sin curar, el modelo sigue siendo una aproximación y puede degradarse en tareas fuera del dominio de calibración (los ocho dominios del pack).
- **Torre de visión en BF16**: aumenta el peso total y no puede cuantizarse con las herramientas EXL3 descritas; la VRAM real en inferencia multimodal será superior a la de la estimación solo texto.
- **Receta específica de hardware**: los anchos NAX están optimizados para Metal 4; en GPUs CUDA puede perderse parte del rendimiento esperado del kernel, sin cifras publicadas al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.00bpw-KV8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 4.50 bpw-KV8: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-4.50bpw-KV8
- Variante 3.50 bpw-KV8: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-Abliterated-Healed-EXL3-SC-3.50bpw-KV8
- Perfil del autor: https://huggingface.co/mrv777
