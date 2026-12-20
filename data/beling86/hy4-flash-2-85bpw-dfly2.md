# Beling86/Hy4-Flash-2.85BPW-DFly2

## Resumen

Hy4-Flash-2.85BPW-DFly2 es una cuantización de precisión mixta del modelo `tencent/Hy4-flash`, publicada por el usuario Beling86. Se ha generado con AutoRound (versión 0.16.1, combinación de SignRoundV2 y NeUQI) y está diseñada específicamente para servir el modelo en una única GPU de 64 GiB de arquitectura SM80 (concretamente, NVIDIA CMP 170HX), utilizando decodificación especulativa DFly2 con N=5 tokens en BF16 y un módulo Engram en FP8 descargado a disco.

El objetivo de esta ficha no es ofrecer un modelo nuevo, sino una versión optimizada en memoria del modelo base: el backbone cuantizado ocupa 51,3 GiB a 2,83 bits por peso (BPW), lo que permite cargar el modelo completo (55,3 GiB en VRAM) dejando 4,79 GiB para caché KV (51.954 tokens, aproximadamente 6,34× de concurrencia a 8k de contexto). El autor reporta velocidades en vivo de entre 47,9 y 85,8 tokens por segundo según el dominio (código, prosa, matemáticas) y una aceptación media de 2,72 tokens por paso con la decodificación especulativa DFly2.

Es relevante ahora porque demuestra que un modelo MoE de gran tamaño puede servirse en hardware de gama profesional antigua (SM80, 64 GiB) mediante cuantización agresiva de los expertos enrutados, manteniendo una divergencia KL media de 0,591 frente al profesor en BF16 y una coincidencia top-1 del 79,5 %. La información disponible sobre el modelo base (parámetros totales, contexto nativo, licencia, idiomas) es muy limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 512 expertos por capa enrutada; capas densas, atención, expertos compartidos, router y capas DFly preservadas en W4/W8/BF16 |
| Parametros totales | No disponible (el recuento de parámetros del repo está sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma nativa; la configuración de servicio reportada usa `--max-model-len 8192` |
| Tipos de cuantizacion | AutoRound 0.16.1 (SignRoundV2 + NeUQI), precisión mixta: W3g64, W3g128, W2g64, W2g128 en expertos enrutados; W4/W8/BF16 en el resto; FP8 E4M3 por fila en Engram |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 120,8 GB; incluye `engram-fp8-L{01,11,21,31}.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `tencent/Hy4-flash` es un transformer de tipo Mixture of Experts con 512 expertos por capa enrutada. La cuantización aplicada por Beling86 utiliza AutoRound en modo simétrico (`sym=True`, `auto_round:auto_gptq`) con una asignación de precisión por capa: las capas de expertos enrutados se cuantizan a 2 o 3 bits con distintos tamaños de grupo (`W3g64`, `W3g128`, `W2g64`, `W2g128`), mientras que las capas densas, de atención, expertos compartidos, router y las capas `dfly_layers.0..4` se mantienen en W4, W8 o BF16 según los requisitos de vLLM SM80 Humming y HYV4DFly.

El módulo Engram se almacena en FP8 E4M3 por fila y se descarga a disco (`59,0 GiB` repartidos en cuatro ficheros safetensors), lo que libera VRAM en la GPU. Las capas DFly (`model.dfly_layers.0..4`) se mantienen en BF16 (1,58 GiB) y se usan para la decodificación especulativa DFly2 con N=5 tokens. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en dominios de código, matemáticas, prosa y chat, con métricas de divergencia KL reportadas por dominio.
- Decodificación especulativa DFly2 integrada (N=5 tokens, BF16), con aceptación media de 2,72 tokens por paso.
- Servido mediante vLLM con backend de atención `TRITON_MLA_SPARSE` y tamaño de bloque 64.
- Soporte de descarga a disco del módulo Engram (`--engram-config '{"disk_offload": true}'`).
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia en GPU SM80 de 64 GiB (NVIDIA CMP 170HX): el modelo cabe en una sola GPU con 55,3 GiB de VRAM cargada y 4,79 GiB de caché KV, lo que permite servir un MoE grande en hardware de gama profesional antigua sin clúster multi-GPU.
- Generación de código en producción: el autor reporta 47,9 tok/s en código y una coincidencia top-1 del 89,3 % frente al profesor en BF16, adecuado para asistentes de código con latencia interactiva.
- Razonamiento matemático: 85,8 tok/s en matemáticas y coincidencia top-1 del 85,4 %, útil para pipelines de resolución de problemas con verificación posterior.
- Atención al cliente multi-turno: la caché KV de 51.954 tokens permite aproximadamente 6,34× de concurrencia a 8k de contexto, suficiente para conversaciones multi-turno con historial largo.
- Evaluación comparativa de cuantizaciones: el repo incluye métricas KL por dominio frente al profesor BF16, útil para investigadores que comparan esquemas de cuantización mixta en MoE.
- Despliegue con decodificación especulativa: la configuración DFly2 con N=5 y aceptación de 2,72 tokens por paso reduce la latencia en generación autoregresiva, adecuada para entornos con requisitos de throughput.
- Investigación en cuantización AutoRound: la asignación de precisión por capa (W2/W3/W4/W8/BF16) sirve como referencia reproducible para estudiar el impacto de la precisión mixta en expertos enrutados.

## Benchmarks y rendimiento

Divergencia KL de vocabulario completo en FP32 frente al profesor BF16 (Engram activo, 24 × 1024):

| Checkpoint | Tamano backbone GPU | KL medio (±SEM) | KL mediana | KL P99 | Coincidencia top-1 | PPL (BF16 22,07) |
|---|---:|---:|---:|---:|---:|---:|
| Hy4-Flash-2.85BPW-DFly2 (este repo) | 51,3 GiB | 0,591 ± 0,010 | 0,051 | 8,61 | 79,5 % | 26,95 |
| Hy4-Flash-3.03BPW (sin DFly2) | 54,9 GiB | 0,549 | — | — | 80,0 % | — |

Desglose por dominio de Hy4-Flash-2.85BPW-DFly2:

| Dominio | KL medio | Top-1 | PPL BF16 → cuantizado |
|---|---:|---:|---:|
| Código | 0,343 | 89,3 % | 6,778 → 7,984 |
| Matemáticas | 0,349 | 85,4 % | 13,082 → 16,624 |
| Prosa | 0,733 | 72,5 % | 34,995 → 41,287 |
| Chat | 0,780 | 74,5 % | 43,030 → 53,156 |

Rendimiento en vivo en CMP 170HX 64 GiB (vLLM SM80): 47,9–85,8 tok/s (código 47,9, prosa 56,1, matemáticas 85,8). Aceptación DFly2 con N=5: 2,72 tokens por paso de media, con aceptación por posición de [68,0 %, 45,8 %, 25,6 %, 18,2 %, 14,3 %].

## Requisitos de hardware

- VRAM cargada en GPU: 55,3 GiB (22× HummingIndexedExperts con pesos uint2 + 19× HummingIndexedExperts con pesos uint3 + DFly en BF16 con N=5).
- Caché KV en GPU: 4,79 GiB (51.954 tokens; 6,34× de concurrencia a 8k de contexto).
- Backbone cuantizado: 51,3 GiB a 2,83 BPW; capas DFly en BF16: 1,58 GiB.
- Engram en FP8 descargado a disco: 59,0 GiB en cuatro ficheros safetensors.
- GPU objetivo: NVIDIA CMP 170HX de 64 GiB (SM80). No se reporta compatibilidad con otras GPU.
- No cabe en GPU de consumo (24 GiB o menos) según los tamaños reportados.
- Despliegue: vLLM con backend `TRITON_MLA_SPARSE`, `--block-size 64`, `--safetensors-load-strategy lazy`, `--engram-config '{"disk_offload": true}'`, `--speculative-config '{"method":"dfly","num_speculative_tokens":5}'`, `--max-model-len 8192`, `--gpu-memory-utilization 0.96`, `--language-model-only`, `--trust-remote-code`.
- Latencia y throughput: 47,9–85,8 tok/s según dominio; aceptación especulativa media de 2,72 tokens por paso.

## Comparativa con modelos similares

| Modelo | Backbone GPU | KL medio | Top-1 | PPL | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Hy4-Flash-2.85BPW-DFly2 (este repo) | 51,3 GiB | 0,591 | 79,5 % | 26,95 | no disponible | Hugging Face (36 descargas) |
| Hy4-Flash-3.03BPW (sin DFly2) | 54,9 GiB | 0,549 | 80,0 % | no disponible | no disponible | no disponible en la información |
| Profesor BF16 (tencent/Hy4-flash) | no disponible | referencia | referencia | 22,07 | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia del modelo base y de esta cuantización no está disponible; no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- El recuento de parámetros del repo está sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- La cuantización introduce degradación medible: KL medio de 0,591 y PPL de 26,95 frente a 22,07 del profesor BF16; el dominio de chat es el más afectado (KL 0,780, top-1 74,5 %).
- El diseño está optimizado para una GPU concreta (CMP 170HX, SM80, 64 GiB); no se reporta funcionamiento en otras arquitecturas.
- Requiere descarga a disco del módulo Engram (59,0 GiB adicionales) y espacio en disco suficiente.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio.
- El modelo tiene solo 36 descargas y 0 likes; no hay evidencia comunitaria de validación independiente.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Hy4-Flash-2.85BPW-DFly2
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
