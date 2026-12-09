# Blackfrost-AI/Cyber-Frost-35B-DFlash2

## Resumen

Cyber-Frost-35B-DFlash2 es un modelo borrador (draft model) de decodificación especulativa de tipo DFlash2, desarrollado por Blackfrost-AI como acelerador para la familia de modelos Cyber-Frost-35B, especializada en ciberseguridad. No es un modelo generativo autónomo: se acopla a un modelo objetivo (el Cyber-Frost-35B en sus variantes BF16, FP8 o NVFP4) para proponer tokens candidatos que el modelo grande verifica, reduciendo la latencia de inferencia sin alterar la distribución de salida.

El modelo emplea una arquitectura ligera de 5 capas con atención GQA de ventana deslizante, convoluciones causales agrupadas y un selector de candidatos top-16, con un total de 395 millones de parámetros y un tamaño de repositorio de 0,8 GB. Se inicializa por calentamiento exacto desde RadixArk/Qwen4-35B-A3B-Dflash2 y se entrena sobre trayectorias on-policy del propio Cyber-Frost-35B, lo que lo especializa en los dominios de uso del modelo objetivo.

Su relevancia radica en que consigue aceleraciones de hasta 2,66× en decodificación con temperatura 1.0 en dominios de código, y revierte una penalización de concurrencia (0,91×) en una ganancia del 19% (1.581 tok/s) frente al modelo sin especulación en lotes de 8. Está publicado con licencia Apache 2.0 y librería SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador DFlash2: 5 capas GQA de ventana deslizante con convoluciones causales agrupadas y selector de candidatos top-16 |
| Parametros totales | 395.158.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, en el servidor SGLang configurado); ventana deslizante interna de 2.048 |
| Tipos de cuantizacion | BF16 (pesos del borrador, 754 MB); el modelo objetivo admite BF16, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,8 GB |
| Libreria | sglang |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B y RadixArk/Qwen4-35B-A3B-Dflash2 |
| Block size | 8 |
| Capas objetivo (target_layer_ids) | [19, 23, 27, 31, 35] |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con atención GQA de ventana deslizante (sliding_window=2048), convoluciones causales agrupadas y un selector de candidatos top-16 que elige qué tokens proponer en cada bloque de 8 posiciones (block_size=8). Se inicializa mediante calentamiento exacto (strict=True) de los 81 tensores canónicos del modelo RadixArk/Qwen4-35B-A3B-Dflash2, de modo que hereda la estructura del borrador original de Qwen4 y se reespecializa sobre el modelo objetivo.

El entrenamiento se realizó con SpecForge durante 3 épocas (2.249 pasos), con paralelismo de datos DP=2 y dos servidores de captura de estados ocultos SGLang TP=1 sobre Mooncake en 4 GPUs B300. Se usó lr=1.5e-4 con decaimiento coseno, lk_lambda, selector y dpace(0.5), y target_layer_ids=[19, 23, 27, 31, 35]. El conjunto de datos son 23.991 trayectorias on-policy puras del Cyber-Frost-35B (55,06M tokens, 0 errores), balanceadas en ingeniería inversa y búsqueda de bugs (5K), ciberseguridad ofensiva y defensiva (5K), código/SWE (5K), STEM (4K), razonamiento general (3K) y uso de herramientas/agéntico (2K).

## Capacidades

- Decodificación especulativa DFlash2: propone bloques de 8 tokens candidatos que el modelo objetivo verifica en paralelo.
- Aceleración de inferencia en dominios especializados: STEM, código, ciberseguridad y razonamiento.
- Compatibilidad drop-in con las variantes BF16, FP8 y NVFP4 de Cyber-Frost-35B.
- Soporte de contexto largo de hasta 1M tokens en SGLang.
- Integración nativa con SGLang (--speculative-algorithm DFLASH) y con el adaptador Flare/Helios de NVIDIA.
- Soporte de modo de razonamiento con etiquetas think en el modelo objetivo, con separación de reasoning_content y content.
- Capacidad de tool calling y agentes heredada del modelo objetivo (parsers qwen4).
- No genera texto de forma autónoma: su función es exclusivamente la aceleración.

## Casos de uso

- Despliegue de asistentes de ciberseguridad en producción: acoplado al Cyber-Frost-35B, acelera la generación de análisis de vulnerabilidades y triaje de alertas con ganancias de 1,37× a temperatura 0.0 en el régimen cyber.
- Generación de código en pipelines de CI/CD: con temperatura 1.0 alcanza 2,66× de aceleración en coding, lo que reduce el tiempo de revisión automática y generación de parches.
- Razonamiento matemático y STEM interactivo: acelera respuestas de 2,00× a temperatura 0.0, adecuado para tutores o herramientas de cálculo en tiempo real.
- Servicio de atención con concurrencia: en lotes de 8 alcanza 1.581 tok/s (1,19× frente a sin especulación), útil para APIs multiusuario.
- Ingeniería inversa y bug hunting asistidos: el entrenamiento on-policy sobre 5K trayectorias de este dominio lo hace especialmente afinado para estas tareas.
- Despliegue en estación de trabajo: con el adaptador Flare en una DGX Spark GB10 alcanza 160,7 tok/s en flujo único y 123,1 tok/s en razonamiento, permitiendo uso local con contexto de 1M.
- Investigación en decodificación especulativa: sirve como referencia reproducible de borradores DFlash2 entrenados on-policy con SpecForge.

## Benchmarks y rendimiento

Resultados head-to-head en B300 TP=1, BF16, contexto 1M, SGLang, 768 tokens máximos y CUDA graphs activados:

| Regimen | Sin especulacion | Qwen4-DFlash2 stock | Cyber-Frost-35B-DFlash2 | Mean AL |
|---|---:|---:|---:|---:|
| STEM (T=0.0, BS=1) | 299,3 tok/s | 590,3 (1,97×) | 598,2 tok/s (2,00×) | 3,75 |
| Coding (T=0.0, BS=1) | 299,1 tok/s | 418,7 (1,40×) | 426,5 tok/s (1,43×) | 2,71 |
| Cyber (T=0.0, BS=1) | 295,0 tok/s | 376,2 (1,28×) | 403,6 tok/s (1,37×) | 2,55 |
| Coding (T=1.0, BS=1) | 135,5 tok/s | 138,7 (1,02×) | 361,0 tok/s (2,66×) | 2,67 |
| STEM (T=1.0, BS=1) | 296,8 tok/s | 545,2 (1,84×) | 549,0 tok/s (1,85×) | 3,48 |
| Cyber (T=1.0, BS=1) | 296,6 tok/s | 388,7 (1,31×) | 377,3 tok/s (1,27×) | 2,49 |
| Concurrencia (BS=8, T=1.0) | 1.328,7 tok/s | 1.211,3 (0,91×) | 1.581,0 tok/s (1,19×) | 3,05 |
| Compuesto vs sin especulacion | 1,00× | — | 1,61× (7/7) | — |

Resultados en una DGX Spark GB10 (121 GiB LPDDR5X unificada, 273 GB/s) con el adaptador Flare:

| Regimen (1M ctx) | Throughput | Detalle |
|---|---:|---|
| Pico flujo único (estructurado/calentamiento) | 160,7 tok/s | TTFT en caché de 6 ms; 37 ms/8 tokens |
| Razonamiento/matematicas (think ON) | 123,1 tok/s | reasoning_content + content limpios |
| Sostenido T=0.0 (768 tok) | 99,0 STEM / 83,4 Coding / 72,3 Cyber tok/s | Mean AL 3,71 / 3,21 / 2,74 |
| Sostenido T=1.0 (768 tok) | 93,3 STEM / 68,5 Cyber / 67,2 Coding tok/s | Mean AL no disponible en el extracto |

## Requisitos de hardware

- VRAM del borrador: 754 MB en BF16; el modelo objetivo requiere su propia memoria (BF16, FP8 o NVFP4).
- GPU de referencia en benchmarks: 4× NVIDIA B300 para entrenamiento y 1× B300 para inferencia SGLang TP=1.
- Despliegue en estación de trabajo: validado en una DGX Spark GB10 (sm_121, 121 GiB unificada) con 25,19 GiB de GPU y 4,49M tokens de caché KV FP8.
- Cabe en GPU de consumo: no disponible confirmación explícita; el borrador por sí solo ocupa menos de 1 GB, pero el modelo objetivo de 35B condiciona el requisito total.
- Opciones de despliegue: SGLang (--speculative-algorithm DFLASH) y adaptador Flare/Helios de NVIDIA (--speculative-method dflash2).
- Arranque en frío con Flare: 14,9 s.
- Throughput estimado: 160,7 tok/s pico en flujo único en DGX Spark; 1.581 tok/s en BS=8 con B300.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (compuesto) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Cyber-Frost-35B-DFlash2 | 395M (borrador) | 1M | 1,61× | apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | 1,00× (referencia stock) | no disponible | Hugging Face |
| CF-DSpark v2 (warm) | no disponible | no disponible | 1,23× | no disponible | no disponible |
| Sin especulación (baseline) | — | — | 1,00× | — | — |

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo objetivo Cyber-Frost-35B para funcionar; no puede usarse de forma independiente.
- Dependencia de SGLang o del adaptador Flare: no hay soporte documentado para llama.cpp, Ollama, TGI u otros motores.
- La ventana deslizante interna de 2.048 tokens limita el alcance de las propuestas del borrador, aunque el contexto del objetivo sea de 1M.
- Los benchmarks de la model card son del autor y no han sido verificados de forma independiente; además, las cifras de DGX Spark y B300 no son directamente comparables entre sí.
- Riesgo de alucinación heredado del modelo objetivo; el borrador no corrige errores semánticos, solo acelera.
- Sesgos e idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los modelos base (Cyber-Frost-35B y Qwen4-35B-A3B-Dflash2).
- El entrenamiento se centra en ciberseguridad, código y STEM; el rendimiento en dominios generales puede ser inferior al del borrador stock.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha actual de referencia; verificar la vigencia de los artefactos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Modelo base BF16: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Variante FP8: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-FP8
- Variante NVFP4: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-NVFP4
- Borrador original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Recetas Flare/Helios: https://github.com/Blackfrost-AI/hyperflare-recipes/tree/recipe/cyber-frost-35b-dflash2-dgx-spark
