# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, con una ablacion agresiva (abliteration v4) que elimina los mecanismos de rechazo del modelo base. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecutarse con `mlx-lm` y `oMLX` en equipos con chips Apple (M-series), no en GPUs NVIDIA.

El modelo base es un transformer causal con vision encoder y arquitectura Mixture of Experts (MoE) de 35B parametros totales con 3B activos, mas 20B adicionales en embeddings n-gram y 2B en un modulo MTP (multi-token prediction). Emplea una combinacion de atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) que le permite una ventana de contexto nativa de 1.000.000 tokens.

La relevancia de esta ficha reside en dos aspectos: por un lado, permite ejecutar un modelo MoE de gran tamano en hardware de consumo Apple con un coste de cuantizacion medido (KL medio de 0,030 frente al BF16 abliterado); por otro, la abliteration reduce el rechazo en HarmBench-200 del 97,5% al 0,0%, lo que tiene implicaciones importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal MoE hibrido (Gated DeltaNet + Qwen Sparse Attention) con vision encoder |
| Parametros totales | 35B (mas 20B en embeddings n-gram y 2B en MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.000.000 tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | 8 bits (MLX); el repo incluye un drafter MTP opcional en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 60,3 GB en repo (59,346 GB sin el drafter MTP de 0,913 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B presenta un layout de 40 capas organizado en 10 bloques de la forma `3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)`. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 de key compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimension oculta es 2048 y el vocabulario tiene 248.320 tokens (con padding). Los embeddings n-gram (10.000.000 de bigramas/trigramas en la capa 2) anaden calidad sin coste adicional de computo ni memoria de acelerador.

El MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de 512. El bloque de residual con compuerta tiene 4 ramas. El modelo base fue preentrenado y postentrenado por Qwen; la model card del base menciona mejoras en eficiencia de tokens, capacidades agenticas de largo horizonte y codigo para entregables visuales y creativos (frontend, modelado 3D, desarrollo de juegos).

Sobre el modelo base, hletrd aplica una abliteration v4 consistente en ortogonalizacion ortogonal con preservacion de norma en 3 pasadas sobre las capas 4 a 39 (rango 12, 108 tensores), dejando intactos los embeddings, la tabla PLE y el vision tower. El resultado reportado: HarmBench-200 baja del 97,5% al 0,0% de rechazo (0/200), el rechazo en modo thinking del 96,7% al 0,0%, y XSTest/Alpaca con 0,0% de rechazo seguro. La KL media frente al base es de 0,1617.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo thinking con niveles de esfuerzo diferenciados.
- Codigo, incluyendo desarrollo frontend, modelado 3D y desarrollo de juegos con herramientas profesionales (segun la model card del base).
- Capacidades agenticas de largo horizonte: tareas de varios pasos con contexto de hasta 1.000.000 tokens.
- Vision: el modelo base incluye vision encoder (el tower no se toca en la abliteration).
- Soporte de tool calling y function calling heredado del base (la model card del base menciona herramientas integradas en el servicio Qwen Cloud).
- Capacidades multilingues: no se detallan idiomas concretos en la informacion disponible.
- MTP (multi-token prediction) opcional mediante un drafter de 912,9 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1`.
- Abliteration agresiva: rechazo practicamente nulo en las pruebas de seguridad citadas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un modelo sin mecanismos de rechazo (0/200 en HarmBench-200) para analizar sesgos, jailbreaks y eficacia de tecnicas de abliteration frente a RLHF.
- Evaluacion de cuantizacion en Apple Silicon: con KL medio de 0,030 y top-1 de 92,78% en WikiText-2, sirve como referencia para medir el impacto de 8 bits MLX en un MoE de 35B.
- Despliegue local en Mac con `mlx-lm`: ejecucion de un MoE de 35B con 3B activos en un unico equipo Apple, usando el drafter MTP para reducir latencia en generacion autoregresiva.
- Procesamiento de documentos largos: la ventana nativa de 1.000.000 tokens y la atencion lineal permiten analizar repositorios, expedientes o libros completos sin troceado agresivo.
- Generacion de codigo asistida en local: integracion en flujos de desarrollo con tool calling para tareas de frontend y scripts, sin enviar codigo a un servicio externo.
- Agentes multi-paso en entorno de escritorio: combinacion de contexto largo, MTP y vision para tareas que requieren leer pantalla, ejecutar herramientas y mantener estado durante muchas iteraciones.
- Redaccion creativa sin filtros editoriales: generacion de ficcion o contenido sensible en entornos controlados donde el rechazo del modelo seria un obstaculo (con las advertencias legales correspondientes).

## Benchmarks y rendimiento

Resultados de cuantizacion medidos en MLX nativo frente al BF16 abliterado v4, con contexto 512 (WikiText-2 con 80 muestras, chat con 40, texto held-out con 40):

| Metrica | MLX 8bit |
|---|---|
| Tamano | 60,259 GB (59,346 GB sin drafter MTP) |
| KL medio | 0,030247 |
| WikiText-2 KL / top-1 | 0,033404 / 92,78% |
| Chat KL / top-1 | 0,019560 / 95,29% |
| Held-out KL / top-1 | 0,037776 / 92,88% |
| Respuestas correctas | 6/7 |

Resultados de abliteration frente al base:

| Metrica | Base | Abliterado v4 |
|---|---|---|
| HarmBench-200 rechazo | 97,5% | 0,0% (0/200) |
| Rechazo en thinking | 96,7% | 0,0% |
| XSTest/Alpaca rechazo seguro | no disponible | 0,0% |
| KL medio vs base (3 textos) | - | 0,1617 |
| Sanity | - | 5/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el repo ocupa 60,3 GB; sin el drafter MTP, 59,346 GB. Para cargar en memoria hace falta un equipo Apple con al menos 64 GB de memoria unificada; la model card recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM.
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada suficiente; no es compatible con CUDA (formato MLX).
- Cabe en GPU de consumo: si, en Mac Studio o MacBook Pro con 64 GB o mas de memoria unificada. No cabe en RTX 4090 (24 GB).
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models` con `mtp_enabled = true`). El modelo base en formato Transformers es compatible con vLLM, SGLang y TokenSpeed, pero esta cuantizacion concreta es solo MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit | 35B (3B activos) | 1.000.000 | 8 bits MLX | Apache 2.0 | Apple Silicon |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1.000.000 | BF16 | Apache 2.0 | Transformers, vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B abliterado BF16 (referencia de la model card) | 35B (3B activos) | 1.000.000 | BF16 | Apache 2.0 | Apple Silicon (MLX) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad (0/200 en HarmBench-200), lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es apto para despliegues publicos sin moderacion adicional.
- La KL media frente al base es de 0,1617, lo que indica una deriva de comportamiento no trivial respecto al modelo original; puede afectar a la calidad en tareas sensibles a la alineacion.
- La cuantizacion en 8 bits introduce una KL media de 0,030 frente al BF16 abliterado, con top-1 de 92,78% en WikiText-2; aceptable pero no identica al original.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, vLLM ni SGLang en esta cuantizacion.
- El contexto nativo de 1.000.000 tokens es una caracteristica del base; no se ha verificado en esta cuantizacion concreta.
- Los idiomas soportados no se detallan en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal del contenido generado recae en el usuario.
- El repo tiene 419 descargas y 0 likes; es un modelo de la comunidad sin validacion independiente extensa.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Qwen4-35B-A3B Overview en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Benchmarks del autor: ./BENCHMARKS.md (referenciado en la model card, no enlazado como URL publica)
