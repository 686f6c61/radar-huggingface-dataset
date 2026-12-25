# kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF

## Resumen

Qwen4-35B-A3B-SubMoE-T2-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B (desarrollado originalmente por el equipo Qwen, publicado como base en Hugging Face) realizada por el autor independiente kim2548TH mediante su técnica "submoe-splice". El objetivo es permitir la ejecución de un modelo MoE de gran tamaño en tarjetas gráficas de gama baja (desde 4-6 GB de VRAM) sin perder el contexto completo de 128K tokens y manteniendo velocidades de generación utilizables.

El problema que resuelve es concreto: los MoE de ~35B parámetros con activación de ~3B normalmente requieren más VRAM de la disponible en equipos de consumo, y las cuantizaciones agresivas estándar (como Q4_K_S) o no caben o degradan drásticamente el throughput. Esta variante utiliza una tabla n-gram complementaria en un segundo shard y ajustes de caché de expertos en llama.cpp para mantener la calidad cercana a Q4_K_S con un archivo un 27 % más pequeño.

Es relevante ahora porque demuestra que es posible servir modelos MoE grandes con contexto largo en hardware muy modesto (RTX 3050 Ti de 4 GB, GTX 1660 SUPER de 6 GB, RX 9070 XT de 16 GB), con velocidades reportadas de 37 a 194 tokens/s según el equipo, y sin código personalizado: funciona en llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; variante "submoe-splice" con tabla n-gram en shard 2 |
| Parametros totales | 56.376.690.560 (según metadatos del Hub para los pesos completos); el nombre del modelo indica 35B-A3B |
| Parametros activos | ~3B (indicado por "A3B" en el nombre) |
| Longitud de contexto | 128K (131.072 tokens) |
| Tipos de cuantizacion | GGUF; shard 1 en cuantización tipo Q4_K_S equivalente; caché KV en q4_0 (`-ctk q4_0 -ctv q4_0`); decodificación especulativa con MTP en q4_0 |
| Idiomas soportados | en, th, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: 15,28 GB + 21,76 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: de los 56,4B parámetros totales reportados en los metadatos del Hub, solo ~3B se activan por token, lo que reduce el coste computacional de inferencia. La variante SubMoE-T2 de kim2548TH no reentrena el modelo: es una cuantización que combina un shard 1 comprimido (15,28 GB, comparable a Q4_K_S pero un 27 % más pequeño) con un segundo shard de 21,76 GB que contiene una tabla n-gram utilizada por la técnica "submoe-splice".

El shard 2 puede sustituirse por la versión reducida de Unsloth (`UD-IQ2_XXS`, 11,52 GB), reduciendo el tamaño total de 37,0 GB a 26,8 GB para equipos con 32 GB de RAM o menos. La inferencia se apoya en las optimizaciones estándar de llama.cpp (builds b13385 y b13683): `-fa on` (flash attention), caché KV cuantizada en q4_0, caché de expertos en GPU (`--moe-cache-mib`), `--moe-cache-cpu-share 0` con `-lm none`, y decodificación especulativa MTP (`--spec-type draft-mtp`). No hay información disponible sobre el dataset de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés, tailandés y multilingüe (tags: conversational, multilingual).
- Contexto largo de 128K tokens, con capacidad verificada de recuperar información enterrada en mitad del contexto (test de aguja en un pajar con código: el modelo lo encontró el 100 % de las veces según la model card).
- Generación de código, evaluada con tasas de escritura específicas para prompts de código (164 tok/s con MTP 2 en RX 9070 XT).
- Decodificación especulativa tipo MTP (Multi-Token Prediction) para acelerar la generación.
- Compatible con endpoints (`endpoints_compatible` en los tags), es decir, integrable como servidor tipo API mediante `llama-server`.
- Soporte de llama.cpp estándar sin código personalizado; compatible con CUDA, Vulkan y Metal (según el build de llama.cpp elegido).

## Casos de uso

- **Servidor LLM local en GPU de consumo (16 GB)**: con un RX 9070 XT se sirve el modelo completo con 128K de contexto usando `llama-server`, a 139-194 tokens/s. Adecuado para asistentes locales de programación con contexto de repositorio completo.
- **Análisis de documentos extensos en portátiles (4 GB de VRAM)**: en una RTX 3050 Ti con 16 GB de RAM se procesan prompts reales de 120.000 tokens en ~4 minutos y luego se genera a 37-38 tok/s. Útil para resumir informes largos o auditar contratos sin subir datos a la nube.
- **Asistente de código offline en estaciones modestas**: la cuantización mantiene calidad comparable a Q4_K_S (76,6 frente a 76,5 en un examen de 29.793 preguntas) mientras cabe en menos VRAM, lo que permite integrarlo en flujos de revisión de código locales en portátiles de desarrollo.
- **Procesamiento multilingüe inglés-tailandés**: es uno de los pocos GGUF con rendimiento reportado específicamente en tailandés (194 tok/s con MTP 2), adecuado para atención al cliente o localización en mercados del sudeste asiático.
- **Escenarios con restricción de RAM (32 GB o menos)**: sustituyendo el shard 2 por la variante UD-IQ2_XXS de Unsloth se reduce el total a 26,8 GB, lo que permite desplegar el modelo en PCs de gama media sin SSD NVMe rápido.
- **Evaluación e investigación de cuantizaciones MoE**: el repositorio incluye datos brutos de experimentos (resultados exp46, exp50, exp55, exp56 en GitHub) que sirven como referencia para reproducir y comparar técnicas de splicing de expertos y cachés de expertos en llama.cpp.
- **Ajuste automático de configuración por hardware**: el autor menciona un comando de autotuning (resultados del experimento exp55_auto_tuner) para encontrar los mejores parámetros de caché de expertos para cada equipo, útil en despliegues heterogéneos.

## Benchmarks y rendimiento

Calidad (evaluación del autor en un examen de 29.793 preguntas):

| Metrica | T2-Fast-v2 | GSQ-RCO-Q4_K_S | Diferencia |
|---|---|---|---|
| Puntuación con las 5 tareas ponderadas igual | 76,6 | 76,5 | +0,1 |
| Respuestas correctas sobre el total de preguntas | — | +0,8 puntos | Q4_K_S superior |
| Tamano del archivo | 27 % menor | referencia | — |

Velocidad en RX 9070 XT (16 GB, contexto 128K, mediana de 3 ejecuciones):

| Metrica | T2-Fast-v2 | GSQ-RCO-Q3_K_XXS | GSQ-RCO-Q4_K_S |
|---|---|---|---|
| Escritura, código / tailandés | 139 / 139 tok/s | 125 / 125 | 65 / 65 |
| Escritura con MTP 2, código / tailandés | 164 / 194 tok/s | 161 / 168 | 56 / 52 |
| Lectura de prompt de 123K | 39 s (3.119 tok/s) | 40 s (3.094) | 145 s (847) |
| Escritura tras ese prompt | 117 tok/s | 105 | 56 |

Velocidad en 6 GB (caché de expertos frente a configuración simple):

| Hardware y prueba | Configuración simple | Caché de expertos | Caché verificada en GPU |
|---|---|---|---|
| RTX 2080 Ti limitada a 6 GB, 64K, código / prosa | 31,9 / 31,6 tok/s | 46,8 / 45,9 | 58,7 / 59,2 tok/s |
| GTX 1660 SUPER, 64K, media de 8 prompts | no medido | 42,1 | 46,3 tok/s |
| GTX 1660 SUPER, 124K, código / tailandés, build T2 anterior | 24,3 / 21,2 tok/s | 44,6 / 38,0 | no medido |

Velocidad en portátil de 4 GB (RTX 3050 Ti, Ryzen 5 6600H, 16 GB RAM):

| Contexto | Prompt | Tiempo de lectura | Velocidad de lectura | Escritura posterior, código / tailandés |
|---|---|---|---|---|
| 124K | 120.040 tokens | 4 min 8 s | 483 tok/s | 37 / 38 tok/s |
| 64K, escritura rápida | 60.049 tokens | 2 min 57 s | 340 tok/s | 45 / 40 tok/s |
| 64K, lectura rápida | 60.049 tokens | 2 min 5 s | 480 tok/s | 43 / 34 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM mínima verificada**: 4 GB (RTX 3050 Ti, con 16 GB de RAM del sistema y lectura parcial desde SSD).
- **VRAM recomendada**: 16 GB para el modelo completo con contexto 128K en GPU (RX 9070 XT, 15,5 GB ocupados con MTP activado).
- **GPU probadas en la model card**: RX 9070 XT (16 GB, AMD, Vulkan), RTX 2080 Ti limitada a 6 GB (NVIDIA CUDA), GTX 1660 SUPER (6 GB, NVIDIA CUDA), RTX 3050 Ti (4 GB, portátil).
- **RAM del sistema**: 32 GB recomendados para el shard 2 completo; con 32 GB o menos, sustituir por UD-IQ2_XXS de Unsloth (26,8 GB totales). Para la caché verificada en GPU (`--moe-cache-cpu-share 0`) se necesitan ~16 GB de RAM libre y GPU NVIDIA.
- **Almacenamiento**: 37 GB para los dos shards completos; 26,8 GB con el shard 2 reducido; se recomienda SSD/NVMe rápido si parte del modelo se lee desde disco.
- **Despliegue**: llama.cpp build b13385 o b13683 (CUDA para NVIDIA, Vulkan para AMD/Intel); `llama-server` como servidor compatible con API. No se menciona soporte de vLLM, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: 139-194 tok/s en 16 GB; 38-59 tok/s en 6 GB; 34-45 tok/s en 4 GB portátil. Lectura de prompts de 120K: 39 s en 16 GB, 12 min en GTX 1660 SUPER, ~4 min en portátil RTX 3050 Ti.
- **MTP (decodificación especulativa)**: añade ~10-40 % de velocidad de escritura pero llena casi por completo la VRAM de 16 GB (15,5 GB). Algunos equipos NVIDIA con `--spec-draft-n-max 2` tienen cierres reportados en el issue 33673 de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SubMoE-T2-Fast-v2 (este) | 56,4B totales / ~3B activos | 128K | 76,6 en examen de 29,8K preguntas; 139-194 tok/s en 16 GB | Apache 2.0 | GGUF en HF, funciona en llama.cpp estándar |
| Qwen4-35B-A3B-GGUF GSQ-RCO-Q4_K_S (misma base) | ~56B / ~3B activos | 128K | 76,5 en el mismo examen; 65 tok/s en 16 GB; no cabe en 16 GB con contexto completo | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-GGUF GSQ-RCO-Q3_K_XXS (misma base) | ~56B / ~3B activos | 128K | 125-168 tok/s en 16 GB, calidad inferior a T2-Fast-v2 | Apache 2.0 | GGUF en HF |
| Qwen4-35B-A3B-UD-IQ2_XXS (Unsloth, shard 2 reducido) | ~56B / ~3B activos | 128K | Usado solo como shard 2 de la tabla n-gram, no medido de forma independiente | Apache 2.0 | GGUF en HF (unsloth) |

No hay en la información disponible comparativas con modelos de otras familias (Llama, Mistral, DeepSeek) del mismo rango.

## Limitaciones y advertencias

- **Calidad ligeramente inferior en el cómputo global**: aunque iguala a Q4_K_S cuando las 5 tareas ponderan igual (76,6 vs 76,5), responde 0,8 puntos porcentuales menos de todas las preguntas correctamente.
- **Dependencia del build de llama.cpp**: las cifras se obtuvieron con builds concretos (b13385, b13683); versiones distintas pueden comportarse de forma diferente, especialmente en la caché de expertos y en MTP.
- **MTP puede bloquear el sistema en algunos equipos NVIDIA**: el issue 33673 de llama.cpp documenta cierres con `--spec-draft-n-max 2`; se recomienda probar con 1 o desactivar.
- **Shard 2 intercambiable con trampas**: enlazar el shard 2 de Unsloth (UD-IQ2_XXS) en lugar de descargar el original requiere enlaces simbólicos o hard links manuales y cambia el tamaño total (37,0 → 26,8 GB); no es un repositorio autocontenido y depende de un tercero (Unsloth).
- **Rendimiento sensible al disco en 4 GB**: con 16 GB de RAM parte del modelo se lee desde SSD; un disco lento degrada las cifras reportadas.
- **Idiomas**: los idiomas declarados son inglés, tailandés y multilingüe; no se garantiza calidad en castellano ni se han publicado evaluaciones en español.
- **Sesgos y alucinaciones**: no hay información sobre evaluación de sesgos ni tasas de alucinación; como todo modelo cuantizado agresivamente, presenta riesgo de degradación en tareas de razonamiento matemático o de precisión.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B (no listada en la información disponible aparte de la heredada).
- **Fecha y autoría**: el modelo fue creado el 22 de diciembre de 2026 y actualizado el 25 de diciembre de 2026 por un autor independiente (kim2548TH), con solo 2 likes y 3.737 descargas en el momento de la consulta; el soporte de la comunidad es limitado.
- **Procedencia del dato de parámetros**: el Hub reporta 56.376.690.560 parámetros totales para los pesos, mientras que el nombre del modelo indica 35B-A3B; esta discrepancia no está explicada en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kim2548TH/Qwen4-35B-A3B-SubMoE-T2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Shard 2 reducido de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio GitHub con resultados de los experimentos: https://github.com/KIM2548TH/submoe-splice
- Datos brutos del experimento en 16 GB: https://github.com/KIM2548TH/submoe-splice/tree/main/results/exp46_speed
- Datos brutos del experimento en GTX 1660 SUPER: https://github.com/KIM2548TH/submoe-splice/tree/main/results/exp50_gtx1660s_in_graph
- Datos brutos del experimento en portátil: https://github.com/KIM2548TH/submoe-splice/tree/main/results/exp56_laptop_v2
- Datos brutos del experimento en RTX 2080 Ti (autotuner): https://github.com/KIM2548TH/submoe-splice/tree/main/results/exp55_auto_tuner
- Issue de llama.cpp sobre cierres con MTP: https://github.com/ggml-org/llama.cpp/issues/33673
