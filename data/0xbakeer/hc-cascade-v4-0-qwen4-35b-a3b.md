# 0xBakeer/HC-Cascade-v4.0-Qwen4-35B-A3B

## Resumen

HC-Cascade v4.0 es un adaptador de tipo cascade con compuertas de fase (phase-gated) diseñado para el modelo base Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales. Lo desarrolla el usuario 0xBakeer y se publica bajo licencia Apache 2.0. No es un modelo completo, sino un conjunto de 200 tensores (18,20M parámetros, 36,69 MB en BF16 y 72,83 MB en FP32) que se acopla a los pesos congelados del modelo base sin modificarlos ni recuantizarlos.

El adaptador sustituye el esquema de bucle serial de tres pasadas de su predecesor (Loop4-HC v3.0) por un diseño de una sola pasada en atención y Gated DeltaNet, manteniendo un factor de 1,00× en caché KV y estado recurrente GDN hasta 262.144 tokens. Incorpora un router HC de cuatro flujos que refina la selección de expertos top-8, una cascada MoE de dos saltos sin estado que inyecta un residual acotado en carriles ortogonales, y un gating de fase que solo activa el cómputo extra dentro de las etiquetas think.

Es relevante porque demuestra que se puede mejorar el razonamiento de un MoE grande con un adaptador minúsculo y sin tocar los pesos base, preservando además la decodificación especulativa nativa DFlash2 (unas 3× más rápida que v3.0) y eliminando fugas de tool calls XML. El repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador cascade phase-gated sobre transformer MoE (Qwen4-35B-A3B); incluye 4-Stream HC Router Refinement y Stateless Two-Hop MoE Cascade |
| Parametros totales | 18,20M parámetros en el adaptador (200 tensores); el modelo base Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | No disponible para el adaptador; el base es MoE con top-8 expertos por token |
| Longitud de contexto | 262.144 tokens (soporte de prefix caching a esa longitud) |
| Tipos de cuantizacion | Adaptador en BF16 y FP32; compatible con base BF16, FP8 y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP32) |

## Arquitectura y entrenamiento

El adaptador opera sobre un transformer MoE con 40 capas físicas: 10 capas de atención QSA y 30 capas de Gated DeltaNet (GDN). Cada capa se ejecuta estrictamente una vez por token, lo que preserva la huella nativa de 25 KiB/token de caché KV y 60 MiB por carril de estado GDN. El componente FourStreamHCRouterRefine, con rank 16 y un delta de logits acotado a ±2,0, lee el residual completo de Hyper-Connections ([N, 8192]) y refina la selección de expertos top-8 entre las capas 12 y 39.

La StatelessTwoHopMoECascade, activa entre las capas 12 y 27, realiza una segunda pasada top-8 solo sobre expertos enrutados con query_rank 64, router_rank 16, out_rank 32 y u_gate_bias de -2,5, inyectando su residual únicamente en los carriles HC ortogonales (2, 3) sin añadir estado KV ni recurrente. El gating de fase envía prefill, entradas de visión, chat sin thinking y la salida posterior a la etiqueta think por la ruta rápida original (0,00 ms de sobrecarga); el cómputo extra de la cascada solo se ejecuta dentro de las etiquetas think. No se detalla el volumen ni la composición de datos de entrenamiento, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo thinking (reasoning-format tags, reasoning-effort xhigh).
- Razonamiento multi-paso dentro de las etiquetas think, donde se activa el cómputo de la cascada MoE.
- Tool calling y function calling: el adaptador reporta 0 fugas de XML tool call en 325 llamadas de agente en vivo.
- Capacidades de agente con contexto largo, gracias al soporte de 262.144 tokens con prefix caching.
- Entrada multimodal (visión): el gating envía las entradas de visión por la ruta rápida intacta; el runtime TandemEngine incluye un ViT FP32 empaquetado.
- Decodificación especulativa nativa DFlash2 (aproximadamente 3× más rápida que v3.0).
- Transferencia zero-shot de cuantización: el mismo adaptador se acopla a base BF16, FP8 y NVFP4.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento con presupuesto de thinking ajustado: en ventanas de 4k–6k tokens el adaptador reporta una mejora macro de +3,34 pp, útil para pipelines que limitan el coste de razonamiento por consulta.
- Agentes con tool calling en producción: con 0 fugas de XML en 325 llamadas en vivo, es adecuado para orquestadores que parsean payloads de herramientas de forma estricta.
- Contexto largo con prefix caching: el mantenimiento de 1,00× en KV y GDN hasta 262.144 tokens permite reutilizar prefijos largos (documentación, codebases) sin penalización de memoria.
- Servicio multi-usuario: el runtime TandemEngine soporta 8 carriles de serving con CUDA Graphs estáticas, orientado a despliegues concurrentes.
- Despliegue sobre base cuantizada: al no tocar los pesos base, se puede montar sobre NVFP4 o FP8 para reducir VRAM manteniendo el efecto del adaptador.
- Investigación en arquitecturas de bucle y cascada: el adaptador es un caso reproducible de modificación de enrutamiento MoE sin reentrenar el base, útil para estudiar looped transformers y refinamiento de routers.

## Benchmarks y rendimiento

| Metrica | HC-Cascade v4.0 | Loop4-HC v3.0 |
|---|---|---|
| Mejora macro en thinking 4k–6k | +3,34 pp | referencia |
| Decodificación especulativa DFlash2 | ~3× más rápida | 27,8 tok/s (rota) |
| Fugas de XML tool call | 0 en 325 llamadas | no disponible |
| Factor KV/GDN a contexto largo | 1,00× | 1,80× |
| Rendimiento en coding competitivo 32k xhigh | Gap documentado (sin cifra) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 36,69 MB (BF16) o 72,83 MB (FP32); el grueso de VRAM lo determina el modelo base de 35B.
- VRAM estimada para el base: no disponible en la información proporcionada; depende de la cuantización (NVFP4 reduce sustancialmente frente a BF16).
- GPU recomendadas: no especificadas; el runtime TandemEngine se documenta con soporte de CUDA Graphs y serving de 8 carriles, lo que sugiere GPUs de datacenter (A100/H100) aunque no se confirma.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: TandemEngine (main) con motor nativo hc_cascade_qwen4_moe; PyTorch/Transformers mediante el wrapper de referencia cascade_v4.py (HCCascadeQwen4Moe). vLLM, ExLlamaV3 y MLX no están portados para v4.0.
- Latencia y throughput: DFlash2 reportado como ~3× más rápido que v3.0; sin cifras absolutas de tok/s para v4.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HC-Cascade v4.0 | 18,20M (adaptador) sobre 35B base | 262.144 | Cascade phase-gated sobre MoE | Apache 2.0 | HF, runtime TandemEngine y referencia PyTorch |
| Loop4-HC v3.0 | Adaptador sobre mismo base | No disponible | Bucle serial de 3 pasadas | No disponible | HF (predecesor) |
| Qwen4-35B-A3B (base) | 35B totales, MoE top-8 | No disponible | Transformer MoE estándar | No disponible | HF |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Existe un gap documentado y no resuelto en coding competitivo con 32k xhigh sin límite de thinking; el autor lo reconoce explícitamente sin cifra concreta.
- El adaptador solo funciona con el runtime TandemEngine o con el wrapper de referencia; vLLM, ExLlamaV3 y MLX no tienen plugin para v4.0.
- Requiere configuración manual (variables de entorno, overlay de model_type, ruta del adaptador), lo que añade fricción operativa.
- El cómputo extra de la cascada solo se activa dentro de las etiquetas think; fuera de ellas no aporta mejora.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe más allá de la del base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 1 like: sin validación comunitaria ni evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/HC-Cascade-v4.0-Qwen4-35B-A3B
- Modelo predecesor Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
