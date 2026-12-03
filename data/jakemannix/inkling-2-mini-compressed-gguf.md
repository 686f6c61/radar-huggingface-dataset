# jakemannix/Inkling-2-Mini-Compressed-GGUF

## Resumen

Inkling-2-Mini-Compressed-GGUF es una colección de compilaciones GGUF comprimidas del modelo base `thinkingmachines/Inkling-2-Mini`, un transformer con arquitectura MoE "looped" (bucle) de aproximadamente 23.350 millones de parámetros totales. La colección la publica el usuario jakemannix y su objetivo es hacer viable la ejecución de un MoE de este tamaño en hardware de consumo: Macs con Apple Silicon de 16 GB (M1–M5) y GPUs con menos de 12 GiB o menos de 8 GiB de VRAM. No se trata de un modelo nuevo, sino de una reempaquetadura agresiva del modelo base mediante poda de neuronas, cuantización dirigida y destilación de reparación.

La innovación principal reside en el método de compresión: se recorta el ancho SwiGLU de cada experto de 1152 a 1024 neuronas (eliminando el 11,1 % menos relevante según la saliencia ponderada por activación), se mantienen intactas las 24 capas físicas y los 128 expertos, y se aplica cuantización ImMatrix selectiva (Q2_K o Q3_K en los expertos, Q4_K/Q6_K en atención, embeddings y `lm_head`). El resultado son ficheros de entre 7,62 y 9,80 GiB que, según la model card, quedan a menos de 0,6 puntos porcentuales del Q4_K_M original de 16,28 GiB en una batería de 308 tareas.

Es relevante ahora porque demuestra que un MoE de 23B con bucle puede desplegarse en portátiles de 16 GB con velocidades de 70–77 tok/s en un M4 Max, abriendo la inferencia local de modelos de razonamiento y agentes a hardware que hasta hace poco solo podía ejecutar modelos densos de 7–8B. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped): 24 capas físicas, 48 pasadas lógicas mediante 3× looping en capas 6–17; 128 expertos; SwiGLU con FF original 1152, recortado a 1024 en esta colección |
| Parametros totales | 23.352.476.160 (23,35B) según safetensors del modelo base |
| Parametros activos | no disponible (MoE de 128 expertos; el número de expertos activos por token no se especifica en la información proporcionada) |
| Longitud de contexto | 16.384 tokens en los ejemplos de `llama.cpp`/`erisinky`; la model card menciona soporte de "256K" mediante `Kv256kPool` con KV disperso WHT-KV4 en `erisinky` (contexto nativo del modelo base no disponible) |
| Tipos de cuantizacion | Q2_K (ImMatrix y QAD), Q3_K (ImMatrix), Q4_K, Q5_0, Q6_K en capas selectivas; también variantes IQ2_S e IQ3_XXS citadas como referencia comparativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con arquitectura de transformer "looped": 24 capas físicas que se ejecutan hasta 48 pasadas lógicas, aplicando 3 bucles sobre las capas 6–17. Cada capa contiene 128 expertos con SwiGLU de ancho 1152. Esta estructura de bucle permite aumentar la profundidad efectiva sin incrementar el número de parámetros físicos, un patrón similar al de otros modelos recientes que buscan eficiencia paramétrica. Los detalles sobre el número de tokens de entrenamiento, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

El proceso de compresión de esta colección consta de tres etapas documentadas en la model card. Primero, la poda de ancho SwiGLU (`FF: 1152 → 1024`) elimina el 11,1 % de neuronas por experto según saliencia `|act| * ||W_down||`, manteniendo todas las capas y expertos y alineando `FF = 1024 = 4 × 256` con los super-bloques nativos de Q2_K/Q3_K; el KL zero-shot frente al profesor BF16 es de 0,0176. Segundo, la cuantización ImMatrix preserva proyecciones densas sensibles (atención `Q4_K`, `attn_v` en `Q6_K`, embeddings `Q4_K`, `lm_head` en `Q6_K`) y cuantiza los expertos MoE con calibración de matriz de importancia. Tercero, la variante "Healed" aplica destilación on-policy Forward-KL sobre 0,72M tokens con las capas densas, normas, routers y convoluciones congeladas para evitar regresiones en las puertas de bucle y convolución corta. También existe una variante experimental QAD (Quantization-Aware Distillation) entrenada con 565K tokens y coste de 5,36 USD.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, incluyendo modo "thinking" con parámetro `effort` (los benchmarks usan `effort="low"`).
- Generación de código: los benchmarks incluyen HumanEval+ (164 tareas) y MBPP+ (64 tareas), con resultados del 87–92 % en HE+ en las mejores variantes.
- Tool calling / function calling: evaluado con xLAM (80 tareas), con resultados del 80–88,3 %.
- Comportamiento agéntico: evaluado con AgentBench (12 tareas), alcanzando 12/12 en varias variantes.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de decodificación especulativa DSpark en el fork `erisinky`, con incremento de aceptación del +45 % en `code_avl` para la variante QAD.
- Soporte de contexto largo mediante `Kv256kPool` con KV disperso WHT-KV4 (cartuchos `.ikv`).

## Casos de uso

- Asistencia de código en portátil: un desarrollador con un Mac de 16 GB puede ejecutar la variante Q2_K de 7,74 GiB a ~77 tok/s en un M4 Max y usarla como autocompletado o generación de funciones (ring buffers, parsers, tests) sin conexión a la nube, gracias a sus resultados de 87,5 % en HE+.
- Agentes locales con tool calling: la variante Healed-imatrix-Q2_K alcanza 12/12 en AgentBench con un solo error de herramienta, lo que la hace adecuada para orquestar llamadas a APIs locales (sistema de ficheros, shell, HTTP) en un asistente de escritorio.
- Despliegue en GPUs de gama media con menos de 8 GiB de VRAM: la variante Q2_K cabe en GPUs consumer de 8 GiB y permite servir un MoE de 23B en estaciones de trabajo modestas mediante `llama.cpp` con `-ngl 99`.
- Procesamiento de documentos largos: con `Kv256kPool` y contexto de 256K en `erisinky`, el modelo puede resumir o extraer información de contratos, informes o bases de código extensas en un Mac de 16 GB usando ~8,4 GiB de RAM total.
- Evaluación e investigación de compresión: los ficheros QAD y las variantes con poda a 96 expertos sirven como banco de pruebas reproducible para estudiar el impacto de la poda de neuronas y la cuantización agresiva en MoEs con bucle.
- Prototipado de chatbots conversacionales: la licencia Apache 2.0 y el formato GGUF permiten integrar el modelo en prototipos comerciales con `llama-server --jinja` y contexto de 16K sin coste de licencia.
- Inferencia en CI/CD para revisión de código: el throughput de ~71–77 tok/s en un M4 Max permite ejecutar análisis estáticos asistidos por LLM sobre diffs en pipelines locales, siempre que el contexto quepa en 16K.

## Benchmarks y rendimiento

Resultados de la model card. La batería completa es de 308 tareas (164 HE+, 64 MBPP+, 80 xLAM, 12 AgentBench) con `effort="low"` y `temp=0`.

| Modelo | Tamano | HE+ (164) | MBPP+ (64) | xLAM (80) | Media 3 tareas | AgentBench (12) | M4 Max `erisinky` |
|---|---:|---:|---:|---:|---:|---:|---:|
| Stock Q4_K_M (referencia) | 16,28 GiB | 88,4 % | 82,8 % | 80,0 % | 83,74 % | 12/12 (0 err) | 85,5 tok/s |
| FF1024-ZS-imatrix-Q3_K | 9,80 GiB | 90,8 % | 79,7 % | 80,0 % | 83,51 % | 12/12 | 70,9 tok/s |
| FF1024-Healed-imatrix-Q3_K | 9,80 GiB | 89,6 % | 79,7 % | 80,0 % | 83,11 % | 11/12 (0 err) | 70,0 tok/s |

Pantalla sub-8 GiB (64 HE+, 48 MBPP+, 60 xLAM, 12 AgentBench):

| Modelo | Tamano | HE+ (64) | MBPP+ (48) | xLAM (60) | Macro 3 tareas | AgentBench (12) | Compuesto 4 tareas | M4 Max `erisinky` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FF1024-Healed-imatrix-Q2_K | 7,74 GiB | 87,5 % | 72,9 % | 88,3 % | 82,92 % | 12/12 (1 err) | 87,19 % | 77,0 tok/s |
| FF1024-QAD-Q2_K (exp.) | 7,74 GiB | 89,1 % | 77,1 % | 83,3 % | 83,16 % | 11/12 (3 err) | 85,28 % | 77,0 tok/s |
| FF1024-ZS-imatrix-Q2_K | 7,74 GiB | 92,2 % | 64,6 % | 86,7 % | 81,15 % | 11/12 (5 err) | 83,78 % | 77,0 tok/s |
| 96E-FF1024-Healed-imatrix-Q3_K | 7,62 GiB | 85,9 % | 60,4 % | 81,7 % | 76,00 % | 12/12 (1 err) | 82,01 % | 71,3 tok/s |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 7,62–7,74 GiB para variantes Q2_K; 9,80 GiB para Q3_K; 16,28 GiB para el Q4_K_M de referencia. Con `Kv256kPool` WHT-KV4 y contexto 256K el consumo total en un Mac de 16 GB es de ~8,4 GiB.
- GPUs recomendadas: no se especifican modelos concretos; la model card apunta a GPUs con menos de 12 GiB y menos de 8 GiB de VRAM. Para el modelo base sin comprimir se requeriría hardware de gama alta (no detallado).
- ¿Cabe en GPU consumer? Sí: las variantes Q2_K de 7,74 GiB caben en GPUs de 8 GiB; las Q3_K de 9,80 GiB caben en GPUs de 10–12 GiB.
- Apple Silicon: objetivo explícito M1–M5 con 16 GB. La variante Q2_K "cabe en Macs M1–M4 de 16 GB" según la model card.
- Opciones de despliegue: `llama.cpp` (`llama-server -m ... --jinja -c 16384 -ngl 99`) y el fork `jakemannix/erisinky` (rama `feat/m1-m4-and-compressed-models`) con kernels nativos Q2_K/Q3_K para Metal, decodificación especulativa DSpark y `Kv256kPool`.
- Latencia/throughput: ~77 tok/s standalone en M4 Max para Q2_K; ~70–71 tok/s para Q3_K; ~85,5 tok/s para el Q4_K_M de 16,28 GiB; ~85+ tok/s con DSpark en Q3_K. No hay datos de throughput en GPU NVIDIA/AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Compressed (esta ficha) | 23,35B totales (MoE, 128 expertos, poda FF a 1024) | 16K en ejemplos; 256K vía `Kv256kPool` | 83,11–83,51 % media 3 tareas (308 tareas); 87,19 % compuesto (pantalla sub-8 GiB) | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (base, Q4_K_M) | 23,35B totales | no disponible | 83,74 % media 3 tareas | Apache 2.0 | GGUF y safetensors |
| Inkling-2-Mini-96E-FF1024 (variante de esta colección) | 23,35B totales con 96 expertos | 16K | 76,00 % media 3 tareas; 82,01 % compuesto | Apache 2.0 | GGUF en Hugging Face |
| Otros MoE de ~20–30B (p. ej. Mixtral 8x7B, Qwen MoE) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de otras familias no puede completarse con los datos proporcionados; solo se dispone de comparaciones internas entre variantes del mismo modelo base.

## Limitaciones y advertencias

- La poda de ancho SwiGLU (1152 → 1024) y la cuantización Q2_K introducen degradación medible: la variante Q3_K queda a 0,2–0,6 pp del Q4_K_M, pero las Q2_K pierden hasta 2,6 pp en la media de 3 tareas y muestran mayor varianza entre tareas (por ejemplo, MBPP+ cae del 82,8 % al 64,6 % en la variante ZS-imatrix-Q2_K).
- La variante QAD experimental tiene menor rendimiento agéntico (11/12 en AgentBench con 3 errores frente a 12/12 con 1 error de la Healed-imatrix-Q2_K); no se recomienda para producción sin validación propia.
- No hay datos publicados sobre sesgos, alucinación, idiomas soportados ni comportamiento fuera del inglés en la información disponible.
- El contexto nativo del modelo base no se especifica; los 16K son el valor usado en los ejemplos y los 256K dependen del `Kv256kPool` del fork `erisinky`, no de `llama.cpp` estándar.
- El soporte nativo de kernels Q2_K/Q3_K y DSpark solo está en el fork `jakemannix/erisinky` (rama `feat/m1-m4-and-compressed-models`), no en `llama.cpp` upstream; esto limita la portabilidad y el soporte a largo plazo.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar que las obligaciones de atribución se cumplen al redistribuir los GGUF comprimidos.
- Los benchmarks son autoinformados por el autor de la colección, con `effort="low"` y `temp=0`, y no han sido verificados de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jakemannix/Inkling-2-Mini-Compressed-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de inferencia `erisinky`: https://github.com/jakemannix/erisinky (rama `feat/m1-m4-and-compressed-models`)
- `llama.cpp`: no se proporciona enlace en la información disponible
- Paper, blog o demo: no disponible en la información proporcionada
