# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una cuantización mixta en NVFP4 del modelo Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) con capacidades de vision-language, video, razonamiento y tool calling. Lo publica el usuario jnjn sobre el trabajo previo de DealignAI, que a su vez derivó del Qwen4-35B-A3B oficial de Qwen. El objetivo declarado es servir el modelo de forma rápida y nativa en vLLM sobre DGX Spark (GB10, arquitectura Blackwell), reduciendo el consumo de memoria UMA y manteniendo la ventana completa de 1M tokens de contexto.

La ficha se centra en el perfil de despliegue: soporte nativo de KV-cache en NVFP4, decodificación especulativa DFlash2 y MTP, y una cuantización mixta de precisión equilibrada. La versión es una variante "uncensored" (sin rechazos ni restricciones de persona/estilo) heredada de DealignAI. El repositorio ocupa 62,4 GB y se distribuye en formato safetensors para la librería sglang/vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con módulo MTP y soporte vision-language |
| Parámetros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parámetros activos | A3B (aproximadamente 3B activos; recuento no verificado) |
| Longitud de contexto | 1M tokens (soporte declarado) |
| Tipos de cuantización | NVFP4 (W4A4), GPTQ, FP8, mixed-precision, KV-cache NVFP4 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (licencia "other" en HF) |
| Formato de pesos | safetensors (sharded, con `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen (familia Qwen4) con rutado de expertos y un módulo MTP (multi-token prediction) para decodificación especulativa. La variante de jnjn reaplica una cuantización mixta NVFP4 sobre el checkpoint de DealignAI: los expertos enrutados se cuantizan a W4A4 con el recetario canónico de ModelOpt (escalas de bloque FP8-E4M3 de grupo 16, redondeo FP4 E2M1 con tabla de umbrales y empaquetado de nibbles lo-first), mientras que los tensores no-expertos permanecen en BF16. Los `input_scale` se heredan de la release anterior sin recalibrar.

En la versión v0.5 se refrescaron los pesos MTP a la release oficial del 2026-12-07 (`e45bb95`): 31 claves `mtp.*`, con los 3072 tensores de expertos enrutados re-cuantizados a NVFP4 y error medio de de-cuantización de 0,0023 frente a la fuente. La v0.6 no cambia pesos: actualiza la receta de servicio DFlash2 para vLLM reciente (requiere `aux_hidden_state` en la config del draft, resuelto con `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`) y hace content-adaptativo el plugin `qwen4-dflash-plugin`. No se dispone de datos sobre el número de tokens de entrenamiento ni de la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento de varios pasos (modo de razonamiento con etiquetas think).
- Entrada multimodal image-text-to-text: visión y vídeo.
- Generación de código y matemáticas (perfil típico de la familia Qwen4).
- Tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües en en, zh, ja, ko, de, fr y es.
- Decodificación especulativa con DFlash2 y con MTP (aceptación medida de 65,1% acumulada con MTP, 2,1–2,7 tokens/step).
- Ventana de contexto de 1M tokens.
- Variante "uncensored": sin rechazos y con persona/estilo sin restricciones.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, usando tool calling para consultar sistemas internos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática, con latencia baja gracias a los ~3B parámetros activos.
- Análisis de documentos largos y vídeo: la entrada image-text-to-text permite procesar capturas, diagramas y fotogramas de vídeo junto con texto extenso para resúmenes y extracción estructurada.
- Agentes autónomos multi-paso: el modo de razonamiento y el soporte de function calling permiten orquestar tareas con varias llamadas a herramientas y verificación intermedia.
- Despliegue en DGX Spark (GB10): el objetivo principal del autor es servir el modelo en vLLM con KV-cache NVFP4 y `--gpu-memory-utilization 0.35`, aprovechando la memoria unificada del dispositivo.
- Evaluación de razonamiento científico: el modelo alcanza 86,36% en GPQA Diamond con parámetros de muestreo ajustados, adecuado para benchmarks y tareas de QA técnica.
- Asistentes multilingües: cobertura de siete idiomas para atención, traducción y generación de contenido en mercados europeos y asiáticos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 86,36% | Pico medido con `frequency_penalty=0.02` a temp=0 o `repetition_penalty=1.17`; a 0,54 pp del BF16 oficial (86,9%) |
| GPQA Diamond (temp=1.0) | 83,33% | Con `frequency_penalty` en 0,01–0,0125 |
| GPQA Diamond (repetition_penalty=1.1) | 82,8% | Ronda anterior |
| GPQA Diamond (sin penalización) | 74,75% | Configuración base |
| Throughput decode single-stream | ~100 tok/s | 102,4 tok/s medidos con DFlash2 (2026-12-13) |
| Aceptación MTP | 65,1% acumulada | ~86% en salidas cortas/regulares, 56–60% en generaciones largas |

## Requisitos de hardware

- VRAM: el repositorio ocupa 62,4 GB en disco; el consumo en memoria depende de la cuantización NVFP4 y del tamaño de KV-cache, no disponible con precisión. El autor recomienda `--gpu-memory-utilization 0.35` en DGX Spark (GB10).
- GPU objetivo: DGX Spark (GB10, Blackwell) con vLLM nightly; también compatible con GPUs Blackwell que soporten NVFP4.
- GPU de consumo: no disponible confirmación de ejecución en RTX 4090 u otras; el formato NVFP4 está orientado a Blackwell.
- Despliegue: vLLM nightly con `--kv-cache-dtype nvfp4`, DFlash2 spec=3 o MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'`), `--max-num-batched-tokens 8192`; el repositorio declara la librería sglang.
- Latencia y throughput: ~100 tok/s en decode single-stream con DFlash2; no se dispone de datos de throughput agregado ni de latencia de prefill.
- Parámetros de muestreo recomendados: `temperature=1.0`, `frequency_penalty=0.011`; evitar decodificación greedy en razonamiento largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spark-UC-NVFP4 | 35B totales / ~3B activos | 1M | 86,36% | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face (jnjn) |
| Qwen/Qwen4-35B-A3B (BF16 oficial) | 35B / ~3B | 1M | 86,9% | licencia Qwen (no detallada) | Hugging Face (Qwen) |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B / ~3B | 1M | no disponible | licencia DealignAI v0.3 | Hugging Face (dealignai) |

## Limitaciones y advertencias

- Variante "uncensored": elimina rechazos y restricciones de persona; puede producir contenido no apto para entornos regulados o públicos.
- Licencia por capas (`layered-dealignai-v0.3-apache-2.0-jnjn-additions`): es necesario revisar `LICENSE.derivative.md` y la licencia de DealignAI antes de uso comercial; las condiciones no están resumidas en la información disponible.
- Riesgo de alucinación propio de modelos de razonamiento; el autor recomienda evitar decodificación greedy en cadenas largas.
- La cuantización NVFP4 introduce error de cuantización (error medio de de-cuantización de 0,0023 en los expertos MTP); la diferencia de 0,54 pp en GPQA frente al BF16 oficial es pequeña pero medible.
- Dependencia de vLLM nightly y de un plugin externo (`qwen4-dflash-plugin`); versiones antiguas de vLLM pueden fallar al arrancar con DFlash2.
- El recuento de parámetros de 35B/A3B no está verificado en la información proporcionada.
- No se dispone de datos de sesgos, cobertura idiomática real ni comportamiento en contextos de 1M tokens más allá de la declaración del autor.
- El modelo está orientado a GPUs Blackwell (NVFP4); su ejecución en hardware anterior no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- Repositorio GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
