# ahrazzle/SiliGemma-3.0

## Resumen

SiliGemma-3.0 es una release de cuantización post-entrenamiento del modelo `google/gemma-4-E4B-it` de Google, desarrollada por el autor independiente ahrazzle bajo el paraguas de Moissanite-Labs. El modelo base es un transformer de tipo MoE con 8.000 millones de parámetros totales y 4.500 millones efectivos, 42 capas (24 productoras de KV y 18 con KV compartida), vocabulario de 262.144 tokens y una ventana de contexto de 128K tokens. SiliGemma-3.0 empaqueta estos pesos en un formato propietario de dos niveles denominado `.slgb v4`, pensado para ejecución bare-metal sobre GPUs Ampere (`sm_86`).

La propuesta diferencial no es mejorar las capacidades del modelo, sino reducir su huella de memoria y añadir tolerancia a fallos a nivel de peso. Los pesos se almacenan en dos niveles: 226 capas lineales a 4,5 bits por peso (int4 con grupo de 32, pre-rotación ortogonal Hadamard y escala FP16) y 118 capas lineales consideradas sensibles a 8,5 bits por peso (int8). Además, todos los pesos incorporan ECC Hamming `SECDED(72,64)` en línea, de modo que los errores de bit único se corrigen en registro y los de bit doble provocan un rollback antes de confirmar la escritura.

El paquete incluye compresión opcional de caché KV a 3 bits (modo `3b3b`) con cuantización Lloyd-Max y pre-rotación Hadamard, que reduce el arena estático para 128K tokens de 4.994,31 MiB a 3.322,14 MiB. El repositorio ocupa 3,1 GB y se distribuye bajo licencia Apache-2.0, aunque el motor de inferencia requiere compilar el repositorio companion `Moissanite-Labs/siligemma` y no es compatible con las librerías estándar de Hugging Face (vLLM, llama.cpp, TGI).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base `google/gemma-4-E4B-it`), 42 capas, 24 productoras de KV + 18 con KV compartida |
| Parámetros totales | 8.000 millones (modelo base) |
| Parámetros activos | 4.500 millones (modelo base) |
| Longitud de contexto | 128K tokens (131.072 posiciones) |
| Tipos de cuantización | Pesos: 4,5 bpw (int4 grupo-32) y 8,5 bpw (int8 grupo-32) con pre-rotación Hadamard y ECC SECDED(72,64); caché KV opcional a 3,0625 bpw (Lloyd-Max 3 bits) |
| Idiomas soportados | Inglés y multilingüe (según model card) |
| Licencia | Apache-2.0 (con `NOTICE_UPSTREAM_LICENSE.txt` para el modelo base de Google) |
| Formato de pesos | `.slgb v4` (formato propietario bare-metal), fichero `gemma4_e4b_farkas_v4.slgb` de 3.042.551.676 bytes |
| Vocabulario | 262.144 tokens |
| Capas lineales cuantizadas | 344 activas (226 a 4,5 bpw + 118 a 8,5 bpw); 54 tensores KV muertos omitidos |
| Palabras protegidas con ECC | 305.561.600 palabras de 64 bits con SECDED(72,64) |
| Registros SASS | ≤ 48 registros, 0 B de stack, 0 B de memoria local, 0 spill en 57 kernels ejecutables y 50 de librería |
| SHA-256 del artefacto principal | `6cab2be2f0a6280e0b693a7edaa65e09a92502bb9ee1f5eb7f19a25a69886dd5` |

## Arquitectura y entrenamiento

SiliGemma-3.0 no entrena el modelo desde cero: parte de `google/gemma-4-E4B-it` y aplica una cuantización post-entrenamiento con calibración. La arquitectura subyacente es un transformer MoE de 42 capas con atención híbrida: 24 capas producen sus propias claves y valores, mientras que 18 capas comparten la KV de capas anteriores, lo que reduce el coste de memoria de la caché. Las capas de atención se dividen en sliding attention (dimensión de cabeza 256) y global attention (dimensión 512).

La innovación técnica del release está en el formato `.slgb v4` y en la ingeniería de ejecución. Cada matriz lineal se pre-rota con una transformación ortogonal Hadamard `Had.16.3` derivada de retículos de Sloane antes de cuantizar, lo que reduce el error de cuantización en las colas de la distribución. Los pesos cuantizados se protegen con un código Hamming `SECDED(72,64)` embebido en línea en cada palabra de 64 bits, con corrección automática de errores de bit único en registro y rollback pre-commit ante errores de bit doble. La selección de qué capas suben a 8,5 bpw se basa en análisis de sensibilidad: 41 `ple_gate`, 41 `ple_proj`, 13 `o_proj`, 12 `v_proj`, 7 `q_proj`, 2 `k_proj`, 1 `up_proj` y 1 `per_layer_model_projection`.

El motor de inferencia es bare-metal para `sm_86` (Ampere), con asignación estática de VRAM (0 B de delta dinámico en 1.000 pasos de decodificación sostenida), guardas fail-closed para `bos_token_id = 2` y para desbordamiento de posición en `pos >= 131072`, y estado IRIS multi-paso verificado (27/27). No se documenta en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe, heredada del modelo base `gemma-4-E4B-it`.
- Razonamiento multi-paso y modo thinking del modelo base (la model card menciona etiquetas think en el modelo original).
- Capacidad de contexto largo: ventana de 128K tokens con recuperación Passkey Needle del 100% (40/40) tanto en modo BF16-KV como en modo `3b3b`.
- Compresión de caché KV seleccionable en tiempo de ejecución (`--kv-mode bf16` o `--kv-mode 3b3b`) con 5,22x de compresión frente a BF16.
- Verificación de integridad de pesos en línea: 305.561.600 palabras protegidas con SECDED(72,64), corrección de errores de bit único y rollback ante errores de bit doble.
- Ejecución con asignación estática de memoria: 0 B de asignación dinámica de VRAM en 1.000 pasos de decodificación.
- Guardas fail-closed de seguridad en runtime (BOS token y límite de posición).
- No se documenta en la información disponible soporte de tool calling, function calling, visión, audio ni capacidades de agente.

## Casos de uso

- Despliegue en GPUs de gama consumer con VRAM limitada: el formato `.slgb v4` reduce el modelo a 3,04 GB en disco y permite ejecutarlo en una RTX 3080 Laptop con 8 GiB de VRAM, algo inviable con los pesos BF16 del modelo base.
- Inferencia de contexto largo en entornos con memoria restringida: el modo `3b3b` reduce el arena estático de 128K tokens a 3.322,14 MiB (frente a 4.994,31 MiB en BF16-KV), lo que permite mantener conversaciones o documentos largos en GPUs de 8 GiB.
- Escenarios con requisitos de integridad de datos: la protección SECDED(72,64) en el 100% de las palabras de peso y el rollback pre-commit ante errores de bit doble son adecuados para entornos donde la corrupción silenciosa de pesos es inaceptable, como sistemas embebidos o hardware sin ECC.
- Investigación en cuantización extrema: el par de niveles 4,5/8,5 bpw con pre-rotación Hadamard y la compresión KV a 3 bits con Lloyd-Max sirven como banco de pruebas reproducible para estudiar el impacto de la cuantización en la perplejidad y en tareas de razonamiento.
- Evaluación de robustez de decodificación: la paridad de logits frente al ancla BF16 (coseno medio de 0,992656 en un conjunto de 24 prompts) permite usar el modelo como referencia para comparar técnicas de cuantización.
- Prototipado de motores de inferencia bare-metal: el repositorio companion permite compilar y ejecutar el motor `sm_86` con verificación de integridad de payload, útil para equipos que desarrollan runtimes CUDA personalizados.
- Benchmarking de recuperación en contexto largo: la suite Passkey Needle (N=40, L=1024/2048, profundidades 10%-90%) con 100% de acierto permite validar pipelines de recuperación de información en ventanas de 128K.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una RTX 3080 Laptop GPU con 8 GiB de VRAM. Las evaluaciones aplican `bos_token_id = 2`, división exacta por saltos de línea en WikiText-2 (12.240 tokens objetivo), GSM8K (11.701 tokens objetivo), ARC-Easy de 4 opciones (N=64) y Passkey Needle nativo (N=40, L=1024/2048, profundidades 10%-90%, passkey de 6 dígitos).

| Modelo / configuración KV | WikiText-2 NLL / PPL | Delta vs BF16 | GSM8K NLL | Delta vs BF16 | Passkey (N=40) | ARC-Easy (N=64) | Throughput B=1 / B=16 (T=128) | Arena estático 128K |
|---|---|---|---|---|---|---|---|---|
| `google/gemma-4-E4B-it` (ancla BF16) | 4,8152 / 123,37 | +0,0000 | 2,3646 | +0,0000 | Ancla | 96,88% (62/64) | Referencia | N/A |
| SiliGemma-3.0 (BF16-KV) | 4,8166 / 123,54 | +0,0014 | 2,3686 | +0,0039 | 100,00% (40/40) | 95,31% (61/64) | 72,38 / 458,89 tok/s | 4.994,31 MiB |
| SiliGemma-3.0 (`3bK/3bV`-KV, 5,22x) | 4,8444 / 127,03 | +0,0293 | 2,4120 | +0,0474 | 100,00% (40/40) | 95,31% (61/64) | 68,31 / 400,10 tok/s | 3.322,14 MiB |

Métricas de fidelidad adicionales:
- Coseno de logits crudos sobre 262K tokens frente al ancla BF16: 0,954795 (coseno centrado 0,978718; coincidencia exacta de top-1 en 568/568).
- Media en suite de 24 prompts retenidos: 0,992656 (frente a 0,989912 de `.slgb v3` uniforme a 4,5 bpw; lift medio +0,002744, permutación pareada p = 0,0605).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto de pesos ocupa 3,04 GB en disco; en ejecución, el arena estático para 128K tokens es de 4.994,31 MiB con BF16-KV y 3.322,14 MiB con `3bK/3bV`-KV. Para `B=1` en longitudes cortas el consumo es sensiblemente menor.
- GPU verificada: RTX 3080 Laptop GPU con 8 GiB de VRAM, arquitectura Ampere (`sm_86`). El motor está compilado específicamente para `sm_86`.
- GPUs recomendadas: cualquier GPU Ampere con al menos 8 GiB de VRAM para el modo 128K con KV comprimida (RTX 3060 8 GB, RTX 3070, RTX 3080, A10, A100). Para BF16-KV a 128K se recomienda al menos 6 GiB libres adicionales.
- Cabe en GPU consumer: sí, verificado en RTX 3080 Laptop de 8 GiB. No se documenta compatibilidad con arquitecturas anteriores (Turing, Pascal) ni posteriores (Ada, Hopper) en la información disponible.
- Opciones de despliegue: exclusivamente el motor bare-metal del repositorio companion `Moissanite-Labs/siligemma` (`siligemma_v3_bench_sm86`). No compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Latencia y throughput: 72,38 tok/s (B=1) y 458,89 tok/s (B=16, T=128) con BF16-KV; 68,31 tok/s (B=1) y 400,10 tok/s (B=16) con `3b3b`-KV, medidos en RTX 3080 Laptop.
- Compilación requerida: es necesario compilar el motor desde el repositorio companion y verificar la integridad del payload con `--verify` (305.561.600 palabras SECDED + CRC32 IEEE).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Despliegue |
|---|---|---|---|---|---|
| SiliGemma-3.0 | 8B totales / 4,5B activos (MoE) | 128K | 4,5/8,5 bpw `.slgb v4` + KV 3 bits | Apache-2.0 | Motor bare-metal `sm_86` propio |
| `google/gemma-4-E4B-it` (base BF16) | 8B totales / 4,5B activos (MoE) | 128K | BF16 | Apache-2.0 (Gemma 4 License) | vLLM, TGI, transformers |
| Gemma 3 4B IT (generación anterior) | 4B densos | 128K | BF16, int4, GGUF | Gemma License | llama.cpp, Ollama, vLLM |
| Modelos MoE de ~8B con cuantización GGUF (p. ej. Qwen3-8B) | ~8B | 32K-128K | GGUF Q4/Q8 | Apache-2.0 | llama.cpp, Ollama, vLLM |

La comparativa directa más relevante es con el modelo base sin cuantizar: SiliGemma-3.0 mantiene una perplejidad en WikiText-2 de 123,54 frente a 123,37 del ancla BF16 (+0,0014 NLL) y una precisión en ARC-Easy de 95,31% frente a 96,88%, a cambio de un artefacto de 3,04 GB y un motor que no requiere las librerías estándar. Frente a alternativas con cuantización GGUF, la diferencia principal es la portabilidad: SiliGemma-3.0 solo funciona en `sm_86` con su motor propietario, mientras que GGUF es ubicuo. No se dispone de datos de benchmarks comparables de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- El motor de inferencia es exclusivo para GPUs Ampere (`sm_86`); no hay soporte documentado para Turing, Pascal, Ada, Hopper ni ROCm. Esto limita gravemente la portabilidad.
- No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers: requiere compilar el repositorio companion `Moissanite-Labs/siligemma` y usar el binario `siligemma_v3_bench_sm86`.
- La licencia del release es Apache-2.0, pero el modelo base `google/gemma-4-E4B-it` está sujeto a la Gemma 4 License de Google; es necesario revisar `NOTICE_UPSTREAM_LICENSE.txt` antes de uso comercial.
- El modelo base es un MoE de 8B con 4,5B activos; la cuantización a 4,5 bpw en 226 capas lineales introduce una degradación medible: +0,0014 NLL en WikiText-2 con BF16-KV y +0,0293 con KV a 3 bits, y una caída de 1,57 puntos en ARC-Easy (95,31% frente a 96,88%).
- La compresión KV a 3 bits reduce el throughput un 5,6% en B=1 (68,31 frente a 72,38 tok/s) y un 12,8% en B=16 (400,10 frente a 458,89 tok/s).
- El rendimiento medido corresponde a una RTX 3080 Laptop de 8 GiB; no se publican cifras para otras GPUs, por lo que la extrapolación a A100 o H100 no está verificada.
- Riesgo de alucinación: no se documenta en la información disponible ninguna evaluación específica de factualidad o tasa de alucinación.
- Sesgos: no se documenta en la información disponible ningún análisis de sesgos del modelo base ni del proceso de cuantización.
- Idiomas: la model card declara inglés y multilingüe, pero no se especifica la lista concreta de idiomas ni se publican evaluaciones por idioma; el rendimiento en castellano no está verificado.
- El estado del repositorio es reciente (creado el 30 de noviembre de 2026) y cuenta con 203 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- La verificación de integridad (`--verify`) es un paso obligatorio recomendado por el autor antes de ejecutar el modelo; omitirla deja sin comprobar los 305.561.600 palabras protegidas con SECDED.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio; estas capacidades, si existen en el modelo base, no están garantizadas tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahrazzle/SiliGemma-3.0
- Repositorio companion (código fuente del motor): https://github.com/Moissanite-Labs/siligemma
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia del modelo base: https://ai.google.dev/gemma/docs/gemma_4_license
