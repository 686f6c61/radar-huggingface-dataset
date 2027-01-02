# BlairQ/qwen4-35b-a3b-idiotsavant

## Resumen

qwen4-35b-a3b-idiotsavant es una variante cuantizada a int4 y optimizada para inferencia sobre GPU Ampere (sm_86) del modelo Qwen/Qwen4-35B-A3B, publicado por BlairQ en Hugging Face. Parte de la edición sin censura yanauto/Qwen4-35B-A3B-Heretic y fusiona el adaptador LoRA rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora (RL agéntico) con peso 1.0 en las capas de atención y atención lineal. El resultado son 32,6 GB de pesos int4 con una rotación Hadamard aplicada a la entrada de cada capa lineal cuantizada.

El modelo es un MoE de 35B de parámetros totales con 3B activos por token, que conserva una ventana de contexto de 450.000 tokens por petición y 6 peticiones concurrentes. Su relevancia radica en que demuestra inferencia W4A8 (pesos int4 x activaciones int8 por token) con caché KV en int8, cabeza de salida en int8 y tabla de embeddings por capa en int4 residente en RAM de host, todo ello sobre 2x RTX 3090 en TP=2 y CUDA 13.5, alcanzando 277,9 tok/s en prosa y 482,9-497,8 tok/s en código puro.

No es un checkpoint int4 drop-in: requiere el fork vllm-idiotsavant porque cada capa lineal cuantizada espera la rotación Hadamard declarada en `config.json` (`residual_rotation`) y la tabla de embeddings usa un formato int4 propio (`ple_int4g32m.json`). Con vLLM estándar o transformers el modelo produce salida basura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4, con capas de atención lineal y hyper-connections |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 450.000 tokens por peticion, 6 peticiones concurrentes; cache KV de 1.388.513 tokens en int8 sobre 2x RTX 3090 (8,0 GiB por tarjeta) |
| Tipos de cuantizacion | W4A8 (pesos int4 x activaciones int8 por token), cache KV int8, cabeza de salida int8, hyper-connections int8, tabla de embeddings por capa int4 en RAM de host; GPTQ con rotaciones Hadamard y compressed-tensors |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (32,6 GB efectivos de pesos int4; repositorio de 34,7 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B: 35B de parámetros totales de los que 3B se activan por token, con capas de atención lineal y hyper-connections. Sobre esa base, BlairQ aplica una cuantización int4 con rotaciones Hadamard en la entrada de cada capa lineal cuantizada (`residual_rotation` en `config.json`, con tamaño de bloque y signos por familia) y una tabla de embeddings por capa en formato int4 propio. La edición no censurada procede de yanauto/Qwen4-35B-A3B-Heretic, una edición abliterated publicada del modelo base; el adaptador LoRA de RL agéntico de rdsm se fusiona en atención y atención lineal a peso 1.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica principal está en el stack de inferencia: decodificación especulativa con un drafter DFlash2 entrenado contra este mismo checkpoint (`dflash2/`), con 4,43 tokens por paso en peticiones de código agéntico con muestreo de opencode y 5 tokens de borrador. El fork vllm-idiotsavant incorpora kernels CUDA 13.5 optimizados para sm_86, kernels fusionados (`sk46_sig`, `sk58_sig`, `sk100_copia_cuenta`, `sk105_dflash_conv`, `sk106_arbol_aceptar`), local-argmax greedy (128 B frente a 4 MB por PCIe), 22 lineares W8A16 del drafter, caché en disco de `.cubin` (340x más rápido en ensamblado PTX) y `malloc_trim` para reducir la RAM de host a 9,05 GiB (-55%).

## Capacidades

- Generación de texto y razonamiento en modo thinking, con nivel de esfuerzo de razonamiento `xhigh`.
- Capacidad multimodal image-text-to-text (pipeline declarado: `image-text-to-text`).
- Generación de código y resolución de problemas de programación, con énfasis en código agéntico (tag `agentic-coding`).
- Soporte de tool calling y function calling para uso agéntico.
- Razonamiento multi-paso y ejecución de sesiones agénticas: en opencode logró 10/10 sesiones anti-bucle sin bucles ni llamadas rotas, y una tarea de RPG de consola verificada con 17 tests unitarios superados y demo determinista.
- Multilingüe en inglés, español y chino.
- Modo thinking con etiquetas think, medido en los benchmarks con `reasoning_effort` `xhigh`.
- Decodificación especulativa integrada mediante drafter DFlash2 (5 tokens de borrador, 4,43 tokens por paso en código agéntico).

## Casos de uso

- Asistencia de programación agéntica en IDE o CLI: el modelo muestra 10/10 sesiones sin bucles en opencode y una tarea compleja de RPG de consola verificada con 17 tests unitarios, gracias a su ventana de 450.000 tokens que permite cargar repositorios completos y mantener el estado de la sesión agéntica.
- Generación de código en producción con tool calling: su rendimiento de 482,9-497,8 tok/s en código puro y 300,1 tok/s en código con razonamiento lo hace adecuado para pipelines de CI/CD que necesitan generar, revisar o parchear código con latencia baja.
- Atención al cliente automatizada multi-turno: con 450.000 tokens de contexto por petición y 6 peticiones concurrentes, puede gestionar conversaciones largas con historial extenso sin truncar, aunque conviene evaluar los sesgos derivados de la edición abliterated.
- Análisis de documentos extensos y multimodal: el pipeline image-text-to-text y el contexto de 450k tokens permiten procesar manuales, informes o capturas junto con texto en una sola petición.
- Inferencia on-premise sobre hardware de gama alta de consumo: con 2x RTX 3090 en TP=2 y 8,0 GiB por tarjeta de caché KV, encaja en despliegues locales con presupuesto limitado de VRAM frente a soluciones de 70B o más.
- Agentes autónomos de múltiples pasos: el soporte de tool calling, el razonamiento thinking y la decodificación especulativa (9,39 ms/paso de verificación) permiten orquestar agentes con muchas llamadas encadenadas.
- Evaluación de técnicas de cuantización e inferencia: el repositorio incluye configuraciones exactas, kernels y benchmarks reproducibles, útil para investigadores que comparan W4A8 con rotaciones Hadamard y decodificación especulativa DFlash2.

## Benchmarks y rendimiento

Resultados publicados por el autor con el arnés externo, sobre el modelo tal como se sirve (W4A8, KV int8, DFlash2, 2x RTX 3090, contexto de 450.000 tokens, 6 peticiones concurrentes, `reasoning_effort` `xhigh`, modo thinking, una ejecución por benchmark):

| Benchmark | n | this model | previous | Qwen4-35B-A3B BF16 (card) | Qwen3.8-27B idiotSavant | cap (this / previous) | cut (this / previous) |
|---|---|---|---|---|---|---|---|
| IFBench | 300 | 45,0 | 46,3 | no publicado | 83,0 | 200.000 / 430.000 | 0 / 2 |
| GPQA Diamond | 198 | 89,4 | 88,9 | 86,9 | 91,9 | 430.000 / 430.000 | 0 / 2 |
| LiveCodeBench v6 (2025-02-01..2025-05-01) | 131 | 63,4 | 63,4 | no publicado | 90,8 | 430.000 / 430.000 | 2 / 4 |
| LiveCodeBench v6 por dificultad: easy (31) / medium (39) / hard (61) | | 90,3 / 76,9 / 41,0 | 87,1 / 74,4 / 44,3 | no publicado | no disponible | | |

Rendimiento medido (2x RTX 3090, TP=2, CUDA 13.5, `spec=7`, `vivo=1`):

| Metrica | Valor |
|---|---|
| Generación prosa (2k) | 277,9 tok/s |
| Generación código con etiquetas think (2k) | 300,1 tok/s |
| Código puro (1 petición) | 482,9-497,8 tok/s |
| Throughput total con 6 peticiones | 651 tok/s |
| Prefill en frío | 8.756 tok/s a 11k; 8.742 tok/s a 22k; 7.781 tok/s a 57k |
| Verificación por paso | 9,39 ms/paso |
| Aceptación del drafter DFlash2 | 4,43 tokens por paso en código agéntico con opencode, 5 tokens de borrador |
| RAM de host total (4 procesos) | 9,05 GiB (-55% por `malloc_trim`) |

Nota del autor: los datos de tokens de salida por respuesta (mediana, p90, media) y tiempo de pared aparecen parcialmente truncados en la información disponible.

## Requisitos de hardware

- VRAM: no se ha publicado cifra exacta de VRAM por tarjeta más allá de los 8,0 GiB por tarjeta dedicados a caché KV en int8 sobre 2x RTX 3090; el repositorio de pesos ocupa 34,7 GB y los pesos efectivos int4 son 32,6 GB, repartidos en TP=2 (aproximadamente 16,3 GB por tarjeta si se reparte por igual, cifra no confirmada por el autor).
- GPU recomendadas: 2x NVIDIA RTX 3090 (sm_86, Ampere) con CUDA 13.5 y TP=2 es la configuración de referencia medida. Los kernels están optimizados para sm_86; no hay datos de rendimiento en A100, H100 u otras arquitecturas.
- Cabe en GPU de consumo: sí, en la configuración validada de 2x RTX 3090. No hay datos de si cabe en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente vllm-idiotsavant, fork de vLLM con las rotaciones, kernels enteros, tabla de embeddings int4, especulación DFlash2 y la configuración exacta medida. Imagen Docker pública `ghcr.io/blairq/vllm-idiotsavant` y compose conocido `docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml`. vLLM estándar y transformers no ejecutan el modelo correctamente.
- Latencia y throughput: 277,9 tok/s en prosa (2k), 300,1 tok/s en código con thinking (2k), 482,9-497,8 tok/s en código puro a una petición, 651 tok/s totales con 6 peticiones, 9,39 ms por paso de verificación, prefill de 8.756 a 7.781 tok/s según la longitud; 9,05 GiB de RAM de host para 4 procesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlairQ/qwen4-35b-a3b-idiotsavant | 35B totales, 3B activos | 450.000 tokens | GPQA Diamond 89,4; LiveCodeBench v6 63,4; IFBench 45,0 | Apache 2.0 | Hugging Face, requiere vllm-idiotsavant |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | GPQA Diamond 86,9 (tarjeta oficial); IFBench y LiveCodeBench v6 no publicados | Apache 2.0 | Hugging Face |
| yanauto/Qwen4-35B-A3B-Heretic | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (edición abliterated) |
| BlairQ/qwen3.8_27b_idiotSavant_sm_86 | 27B (sibling, arquitectura no detallada) | no disponible | IFBench 83,0; GPQA Diamond 91,9; LiveCodeBench v6 90,8 | no disponible | Hugging Face, misma imagen Docker |
| Checkpoint previo de este repo (sin LoRA) | 35B totales, 3B activos | no disponible | GPQA Diamond 88,9; LiveCodeBench v6 63,4; IFBench 46,3 | Apache 2.0 | mismo repo, versión anterior |

## Limitaciones y advertencias

- No es un checkpoint int4 drop-in: requiere el fork vllm-idiotsavant y la rotación Hadamard declarada en `config.json`; con vLLM estándar o transformers la salida es basura.
- La cuantización a W4A8 y la edición abliterated pueden degradar la calidad frente al BF16 original; el IFBench de este modelo (45,0) es inferior al del checkpoint previo (46,3), aunque el rendimiento en GPQA y LiveCodeBench es similar (una ejecución por benchmark, sin intervalos de confianza).
- Al ser una edición uncensored/abliterated, es previsible un mayor riesgo de generar contenido inapropiado o de incumplir políticas de moderación; en producción conviene añadir filtros externos y evaluación de seguridad propia. No hay datos publicados de sesgos específicos.
- Riesgo de alucinación: no se publican estudios de fidelidad ni tasas de alucinación; el modo thinking con `xhigh` y contextos de hasta 430.000-450.000 tokens puede incrementar coste y respuestas truncadas (2 cortes en LiveCodeBench v6 y 2 en el checkpoint previo).
- Limitaciones de idioma: solo se declaran en, es y zh; no hay evaluaciones por idioma publicadas.
- Restricción de hardware: los kernels están optimizados para sm_86 (Ampere) y CUDA 13.5; no hay datos de funcionamiento en otras GPU. La configuración medida es 2x RTX 3090 con TP=2.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de modelos con ediciones abliterated conviene revisar las condiciones de los modelos base y de las ediciones intermedias.
- Dependencia de un fork no oficial de vLLM: implica riesgo de mantenimiento y de compatibilidad con futuras versiones.
- El recuento de parámetros no está verificado por el Hub y no debe inferirse VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlairQ/qwen4-35b-a3b-idiotsavant
- Fork de vLLM: https://github.com/idiotsavant-labs/vllm-idiotsavant
- Compose de referencia: https://github.com/idiotsavant-labs/vllm-idiotsavant/blob/main/docker/idiotsavant/docker-compose.qwen4-35b-sm86.yml
- Imagen Docker: ghcr.io/blairq/vllm-idiotsavant
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición abliterated: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Adaptador LoRA: https://huggingface.co/rdsm/qwen4_hermes_tune-qwen4-35b-a3b-rl-v2-lora
- Modelo hermano 27B: https://huggingface.co/BlairQ/qwen3.8_27b_idiotSavant_sm_86
- Papers referenciados en los tags: arxiv:2404.00456, arxiv:2405.16406, arxiv:2501.13484
