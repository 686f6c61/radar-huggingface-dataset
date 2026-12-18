# JoaoZaokk/FlashNext-H100-Distilled-LoRAs

## Resumen

FlashNext-H100-Distilled-LoRAs es un repositorio de investigación publicado por el usuario JoaoZaokk que empaqueta tres adaptadores LoRA de rango 64 (BF16) destilados a partir de trayectorias de razonamiento de Qwen3.8-Flash-Next. Los adaptadores se entrenaron sobre tres modelos base congelados de arquitecturas y tamaños distintos: Qwen/Qwen3.5-4B (4B parámetros densos), openbmb/MiniCPM5-15B-A2.5B (MoE de 15B totales y 2.5B activos) y Qwen/Qwen3.8-27B (27B parámetros). El paquete incluye además el script exacto de entrenamiento y los informes JSON con los resultados de benchmarks antes y después del ajuste.

El objetivo del trabajo es estudiar si el rango del adaptador es el cuello de botella al destilar capacidades de razonamiento bajo un límite estricto de 2.048 tokens de pensamiento. La conclusión empírica del autor es que no lo es: los LoRA de rango 64 igualan al ajuste completo en BF16 en todas las métricas evaluadas, y la limitación real es el control de cierre de las etiquetas think (la asignación de `</think>`), que deja a los modelos atrapados entre el 11 % y el 17 % de cierres naturales. Es relevante ahora porque documenta de forma transparente resultados positivos, neutros y negativos, algo poco habitual en publicaciones de adaptadores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (r = 64, lora_alpha = 128.0, escala 2.0, BF16) sobre modelos base transformer; se dirigen a proyecciones lineales de atención/MLA/Gated DeltaNet, MLP densos y compartidos, y routers MoE |
| Parámetros totales | No aplica a los adaptadores; los modelos base congelados son 4B (Qwen3.5-4B), 15B (MiniCPM5-15B-A2.5B) y 27B (Qwen3.8-27B) |
| Parámetros activos | MiniCPM5-15B-A2.5B: 2.5B activos (MoE). Qwen3.5-4B y Qwen3.8-27B: no disponible |
| Parámetros entrenables del LoRA | 121.896.960 (Qwen3.5-4B), 52.854.784 (MiniCPM5-15B), 435.159.040 (Qwen3.8-27B) |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantización | No disponible (los adaptadores se distribuyen en BF16; el modelo base admite las cuantizaciones de cada familia) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (diccionario con `lora_state_dict` y `meta`), cargable mediante un wrapper `LoRALinear` propio |
| Tamaño del repositorio | 1,2 GB totales |

## Arquitectura y entrenamiento

Los tres adaptadores se entrenaron con un wrapper `LoRALinear` mínimo (rango 64, alpha 128, escala 2,0, BF16) sobre los modelos base congelados. Los módulos objetivo son todas las proyecciones lineales no de visión y no de expertos enrutados con `in_features >= 64` y `out_features >= 64`: atención, MLA, Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), MLP densos y compartidos, y routers MoE, excluyendo `vision*`, `lm_head`, `embed*` y expertos individuales. El número de tensores LoRA es de 400 en Qwen3.5-4B, 392 en MiniCPM5-15B y 800 en Qwen3.8-27B.

El entrenamiento consistió en destilación supervisada sobre trayectorias de pensamiento limpias e íntegras de Qwen3.8-Flash-Next: 2.067 trayectorias de entrenamiento y 179 de validación extraídas de 6.400 filas brutas. Se realizaron 120 pasos en Qwen3.5-4B (3,93M tokens empaquetados, 2,35M supervisados) y 110 pasos en los otros dos modelos (3,60M empaquetados y 2,16M/2,01M supervisados). El pico de memoria HBM3 fue de 37,06 GiB (Qwen3.5-4B), 35,75 GiB (MiniCPM5-15B) y 35,02 GiB (Qwen3.8-27B) en H100 80GB. No se menciona RLHF ni DPO; el ajuste es SFT. Se incluye también un control de ajuste completo en BF16 con 4.205,8M parámetros entrenables en Qwen3.5-4B y 15.002,6M en MiniCPM5-15B.

## Capacidades

- Generación de texto con modo de razonamiento mediante etiquetas think.
- Razonamiento multidisciplinar evaluado en tareas de C, geometría 3D, Python, decompilación de RE, Rust y control de verbosidad.
- Destilación de trayectorias de razonamiento de un modelo mayor (Qwen3.8-Flash-Next).
- Soporte multilingüe limitado a inglés y chino.
- No se informa de soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre destilación de razonamiento: el repositorio permite reproducir el experimento completo con el script incluido y comparar LoRA de rango 64 frente a ajuste completo en BF16, útil para estudiar el efecto del rango del adaptador.
- Evaluación de control de cierre de las etiquetas think: los informes JSON permiten analizar la tasa de cierre natural (`</think>`) y las vacilaciones, un problema relevante para quien entrene modelos con presupuesto de pensamiento acotado.
- Prototipado de modelos de 4B con capacidades de razonamiento destiladas: el adaptador de Qwen3.5-4B ocupa 243,94 MB y puede cargarse sobre el modelo base congelado para experimentos de bajo coste.
- Estudio de adaptadores en modelos MoE: el adaptador de MiniCPM5-15B-A2.5B (105,85 MB) permite investigar el ajuste de routers y MLP compartidos sin tocar los expertos individuales.
- Ajuste sobre modelos de 27B en una sola H100: el adaptador de Qwen3.8-27B (870,60 MB) muestra que es viable entrenar LoRA de rango 64 sobre un modelo de 27B con 35,02 GiB de pico de HBM3.
- Análisis de regresiones en benchmarks: los resultados documentan un caso de regresión (MiniCPM5 pasa de 3/18 a 2/18 tareas) y otro neutro (Qwen3.8-27B), útiles como referencia para diseñar evaluaciones de destilación.

## Benchmarks y rendimiento

Evaluación en H100 80GB HBM3 con `max_new = 2048` sobre 18 tareas difíciles (3 de cada dominio: C, geom3d, Python, decompilación de RE, Rust y verbosidad), antes (B) y después (A) de la destilación.

| Ejecución | Parámetros entrenables | NLL de validación (B → A) | Δ NLL | Tareas superadas (B → A) | Casos superados (B → A) | Pensamiento medio (B → A) | Vacilaciones (B → A) | Cierre natural (B → A) | Veredicto |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| qwen3.5-4b :: heavy_lora_r64 | 121,9M | 1,1353 → 0,6653 | -0,4700 | 1/18 → 2/18 (+5,6 pp) | 4,8 % → 11,1 % | 1914,8 → 1908,1 | 6,61 → 3,56 | 16,7 % → 11,1 % | Mejorado |
| qwen3.5-4b :: full_bf16 (control) | 4.205,8M | 1,1353 → 0,6663 | -0,4690 | 1/18 → 2/18 (+5,6 pp) | 4,8 % → 15,8 % | 1914,8 → 1861,6 | 6,61 → 4,22 | 16,7 % → 16,7 % | Mejorado |
| qwen3.8-27b :: heavy_lora_r64 | 435,2M | 0,6280 → 0,5450 | -0,0830 | 3/18 → 3/18 (+0,0 pp) | 21,1 % → 21,1 % | 1819,7 → 1811,7 | 2,67 → 2,61 | 16,7 % → 16,7 % | Neutro |
| minicpm5-15b :: heavy_lora_r64 | 52,9M | 0,8474 → 0,6303 | -0,2171 | 3/18 → 2/18 (-5,6 pp) | 21,1 % → 15,8 % | 1765,0 → 1791,9 | 5,61 → 3,28 | 16,7 % → 16,7 % | Regresado |
| minicpm5-15b :: full_bf16 (control) | 15.002,6M | 0,8474 → 0,6297 | -0,2177 | 3/18 → 2/18 (-5,6 pp) | 21,1 % → 15,8 % | 1765,0 → 1884,6 | 5,61 → 4,28 | 16,7 % → 11,1 % | Regresado |

Ablación 2×2 de Qwen3.5-4B con guarda de ejecución Cassandra (N = 18):

| Brazo | Tareas superadas | Casos superados | Pensamiento medio | Tokens de respuesta medios | Vacilaciones | Cierre natural | Intervenciones |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1_base | 1/18 (5,6 %) | 5,6 % | 1.928,9 | 37,9 | 4,72 | 11,1 % | 0 |
| 2_base_cass | 3/18 (16,7 %) | 22,8 % | 1.282,6 | 380,3 | 2,67 | 72,2 % | 16 |
| 3_heavy_r64 | 2/18 (11,1 %) | 15,8 % | 1.866,6 | 4,1 | 3,83 | 16,7 % | 0 |
| 4_heavy_r64_cass | 2/18 (11,1 %) | 26,5 % | 1.332,4 | 246,6 | 2,67 | 77,8 % | 13 |

## Requisitos de hardware

- Entrenamiento: los tres adaptadores se entrenaron en una H100 80GB HBM3 con picos de 35,02 a 37,06 GiB, por lo que caben en una única GPU de 40 GB o superior.
- Inferencia: el adaptador añade 105,85 MB (MiniCPM5), 243,94 MB (Qwen3.5-4B) u 870,60 MB (Qwen3.8-27B) al modelo base. La VRAM total depende del modelo base y de su cuantización; no se proporcionan cifras de inferencia.
- GPU recomendadas: H100 80GB para entrenamiento y evaluación. Para inferencia, cualquier GPU con VRAM suficiente para el modelo base (no especificado).
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. Los adaptadores se distribuyen como `.pt` y se cargan con un wrapper `LoRALinear` propio sobre el modelo base congelado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashNext-H100-Distilled-LoRAs (este) | 4B / 15B MoE / 27B | Adaptadores LoRA de destilación | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | Denso | No disponible | No disponible | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | MoE | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a otros adaptadores LoRA de destilación.

## Limitaciones y advertencias

- Resultados mixtos: de los tres adaptadores, uno mejora (Qwen3.5-4B), uno es neutro (Qwen3.8-27B) y uno regresa (MiniCPM5-15B pasa de 3/18 a 2/18 tareas superadas). No son adaptadores listos para producción.
- Bajo el límite de 2.048 tokens de pensamiento, los modelos quedan atrapados en un 11 %–17 % de cierre natural de las etiquetas think, con un pensamiento medio de 1.800–1.910 tokens. El autor lo atribuye a la asignación de `</think>` y propone abordarlo con arquitecturas posteriores (Eigen Native Transfer v4 y Multi-Verifier GRPO v5).
- La destilación supervisada no corrige el problema del cierre de pensamiento ni en el ajuste completo en BF16 (15B parámetros).
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano.
- No se informa de sesgos conocidos ni de tasas de alucinación.
- Licencia Apache 2.0, compatible con uso comercial, pero los modelos base tienen sus propias licencias que deben verificarse por separado.
- El formato `.pt` requiere código propio de carga (`LoRALinear`); no hay integración documentada con frameworks de inferencia estándar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es material de investigación sin validación externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JoaoZaokk/FlashNext-H100-Distilled-LoRAs
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base openbmb/MiniCPM5-15B-A2.5B: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Modelo base Qwen/Qwen3.8-27B: no disponible (no se incluye enlace en la información proporcionada)
