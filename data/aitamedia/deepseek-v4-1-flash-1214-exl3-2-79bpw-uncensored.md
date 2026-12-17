# aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED es una cuantización EXL3 de 2,79 bits por peso del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario aitamedia sobre el modelo original de DeepSeek (licencia MIT). Se trata de una arquitectura MoE (Mixture of Experts) cuantizada con la herramienta drinkme y empaquetada para servir con vLLM mediante el plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`).

El paquete ocupa 406,7 GB en disco y está optimizado para despliegue en tensor parallel 2 sobre dos nodos DGX Spark (GB10, aarch64, sm121). La model card reporta métricas medidas en vivo: 262.144 tokens de contexto configurado, 100% de fidelidad en recuperación tipo needle a 1,3k/32k/65k, y velocidades de decodificación de 77,0 tok/s en código, 38,6 en prosa y 47,5 en salida estructurada. La cuantización mantiene una fidelidad de KL medio 0,01462 y 96,43% de acuerdo top-1 frente al modelo de referencia de 1214.

Es relevante porque demuestra que un MoE de gran tamaño puede servirse en hardware de escritorio de gama alta (DGX Spark) con pérdida de calidad muy contenida, habilitando inferencia local de contexto largo sin depender de infraestructura cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, cuantizada EXL3 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el motor) |
| Tipos de cuantizacion | EXL3, 2,79 bits por peso (routed experts: media 2,7944 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos); motor v6 Apache-2.0 |
| Formato de pesos | safetensors (48 shards, index sha256 prefijo `187edaf9b43b`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del DeepSeek-V4.1-Flash-1214 original (revisión `8108c1f477ea07125394e8be834696f6f9b13cfe`), realizada con drinkme por Avifenesh y publicada como pack EXL3 de 2,79 bpw. La arquitectura subyacente es un transformer MoE; la cuantización aplica una planificación de asignación de bits por experto (plan `exl3_moe_plan.json`) que promedia 2,7944 bpw en los expertos enrutados. El pack no contiene módulos en BF16 plano (0 plain-BF16 modules), de modo que todos los módulos densos usan la ruta EXL3.

El motor de servicio recomendado es la línea v6 de sudoingX (`dgx-spark-deepseek-v41`, Apache-2.0) con el parche patch-0039 (tokenización de prompt completo) y el plugin `vllm_exl3_moe`. La model card indica que el modo thinking debe desactivarse por defecto, ya que se observaron artefactos en el modo think-ON tanto en el pack vanilla como en los controles de 1017, descartando que el problema provenga del pack. La fidelidad de la cuantización fue evaluada por drinkme sobre 254.846 posiciones de asistente en 199 conversaciones, con KL medio 0,01462 y acuerdo top-1 del 96,43% frente a la referencia.

## Capacidades

- Generación de texto y razonamiento con contexto largo (hasta 262.144 tokens configurados; 40,8k de contexto de trabajo pico observado en pruebas).
- Capacidad de visión activada y validada en la ruta vanilla (smoke test PASS, valoración del propietario "flawless").
- Recuperación de información tipo needle con 100% de fidelidad de dígitos QR-7734 a 1,3k, 32k y 65k de contexto.
- Prompts con forma de agente y tool calling (medido en el benchmark de "agent-shaped tool prompt": 46,1 tok/s).
- Salida estructurada (structured output: 47,5 tok/s).
- Decodificación especulativa DSpark con k=6 y drafter en TP2.
- Modo thinking disponible pero desaconsejado por defecto (artefactos observados en think-ON).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 262.144 tokens de contexto y 100% de fidelidad en needle recall hasta 65k, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos de referencia largos sin perder información crítica.
- Generación de código en producción: la decodificación medida en código es de 77,0 tok/s, la más alta de las categorías probadas, lo que lo hace adecuado para autocompletado y generación de código en pipelines de CI/CD con integración vía tool calling.
- Agentes autónomos multi-paso: el rendimiento en prompts con forma de agente (46,1 tok/s) y la decodificación especulativa DSpark k=6 permiten cadenas de razonamiento y llamadas a herramientas con latencia controlada.
- Análisis de documentos extensos: la ventana de 262.144 tokens permite procesar contratos, informes o bases de código completas en una sola pasada sin troceado agresivo.
- Inferencia local en hardware de escritorio: el despliegue probado en 2× DGX Spark (GB10) con TP2 demuestra que el modelo cabe en infraestructura de gama alta de escritorio, útil para entornos con requisitos de privacidad o sin acceso a cloud.
- Extracción de datos estructurados: la velocidad medida en salida estructurada (47,5 tok/s) lo hace viable para pipelines de extracción JSON/XML a escala.
- Razonamiento multimodal con visión: la capacidad de visión activada permite tareas de descripción de imágenes y análisis visual combinadas con el contexto largo.

## Benchmarks y rendimiento

Métricas medidas en vivo el 2026-12-17 sobre 2× DGX Spark (GB10, aarch64, sm121), TP2, relojes bloqueados a 2171/2190 MHz, thinking OFF, 600 tokens × 3 semillas:

| Metrica | Valor |
|---|---|
| Decodificacion (codigo) | 77,0 tok/s |
| Decodificacion (prosa) | 38,6 tok/s |
| Decodificacion (estructurado) | 47,5 tok/s |
| Decodificacion (prompt agente/tool) | 46,1 tok/s |
| Prefill (solo prompt, needle retenido) | 2.436–3.168 tok/s |
| Needle recall (QR-7734) a 1,3k/32k/65k | 100% |
| Fidelidad cuantizacion (drinkme, 254.846 posiciones / 199 conversaciones) | KL medio 0,01462; acuerdo top-1 96,43% |

Nota de honestidad de relojes de la model card: las cifras públicas previas (1989 tok/s a 163k boot52-canon; 1865 tok/s a 32k sudoingX build) se midieron en otras configuraciones y no deben mezclarse con las anteriores.

## Requisitos de hardware

- Tamaño en disco: 406,7 GB (48 shards safetensors + index).
- Configuración probada: 2× DGX Spark (GB10, aarch64, sm121) con tensor parallel 2.
- VRAM/ajustes probados: `max_model_len 262144`, `max_num_seqs 3`, `gpu_memory_utilization 0.85`, `kv_bytes 1400000000` (1,4 GB de KV).
- Motor: vLLM con plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`), línea v6 de sudoingX + patch-0039, o motor v52rc-c1214 con shim compressor plain-BF16.
- Variables de entorno probadas: `VLLM_EXL3_MOE_SMOE_SHARED=1`, `VLLM_EXL3_MOE_FUSED=1`.
- Decodificación especulativa: DSpark k=6 con drafter en TP2.
- No se indica compatibilidad con GPU consumer (RTX 4090, etc.) en la información disponible; el tamaño de 406,7 GB y el despliegue TP2 sobre DGX Spark sugieren que no cabe en una única GPU consumer.
- Latencia y throughput: ver tabla de benchmarks (decode 38,6–77,0 tok/s; prefill 2.436–3.168 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED (este) | no disponible (MoE) | 262.144 | MIT | safetensors EXL3 | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | safetensors | Hugging Face (deepseek-ai) |
| Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | no disponible | safetensors EXL3 | Hugging Face |
| aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED (gemelo abliterado) | no disponible (MoE) | 262.144 | MIT | safetensors EXL3 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Modo thinking: la model card advierte de artefactos en think-ON (observados también en controles vanilla-1214 y 1017, independientes del pack); se recomienda servir con thinking OFF por defecto.
- Wire shape: bajo el composite wire largo real, ambos packs fallaron en el motor v52rc-c1214; el fallo fue exonerado del pack y corregido con v6 + patch-0039. Requiere usar la configuración recomendada.
- Cuantización agresiva: 2,79 bpw implica pérdida de calidad frente al modelo base; la fidelidad reportada (KL 0,01462, top-1 96,43%) es frente a la referencia de 1214, no frente a benchmarks absolutos.
- Tamaño de despliegue: 406,7 GB en disco y configuración TP2 sobre dos nodos; no apto para GPU consumer ni entornos de un solo nodo pequeño.
- Licencia: MIT en pesos (hereda del base), pero el motor de servicio v6 es Apache-2.0 en su propio repositorio; verificar cumplimiento de ambas.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Descargas y likes: 0 descargas y 0 likes en el momento de la consulta; modelo muy reciente (creado 2026-12-17) sin validación comunitaria amplia.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización EXL3 upstream: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Herramienta drinkme: https://github.com/avifenesh/drinkme
- Motor de servicio v6 (sudoingX): https://github.com/sudoingX/dgx-spark-deepseek-v41
- Recetas y runbooks: https://github.com/styles01/sparkrun-recipes (recetas `deepseek-v41-1214-vanilla-tp2.yaml` y runbook `deepseek-v41-1214-vanilla-tp2.md`)
- Gemelo abliterado (UNCENSORED): https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED
- Archivos del repo: `INFERENCE.md`, `config-v6-forward.py`, `exl3_moe_plan.json`, `model.safetensors.index.json`, `LICENSE`
