# Jakevin/Qwen4-35B-A3B-MLX

## Resumen

Qwen4-35B-A3B-MLX es una distribucion cuantizada del modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, publicada por el usuario Jakevin en Hugging Face bajo licencia Apache 2.0. El repositorio ofrece los pesos en formato MLX con cuantizacion afin de 4 bits y tamano de grupo 64, orientados a la inferencia en Apple Silicon. El autor lo presenta como una release de solo texto, sin pesos de vision ni de prediccion multi-token (MTP).

El modelo parte de una revision BF16 concreta (hash `849378c8db0d4537b7c6731738147378729d8920`) y aplica una asignacion mixta de precision: los expertos enrutados de 40 capas se cuantizan a 4 bits, mientras que los modulos de fondo fijo se reparten entre 16 modulos a 4 bits, 192 a 8 bits y 559 sin cuantizar. El payload de expertos resultante es de 18.119.393.280 bytes, ajustado exactamente al presupuesto compartido declarado.

La relevancia de esta ficha radica en que documenta una distribucion comunitaria con decisiones de ingenieria poco habituales (fallback de calibracion, waiver de compuerta de calidad firmado por el autor) y con un conjunto de metricas de evaluacion publicadas: perplejidad, divergencia KL, solapamiento top-1, tasas de rechazo ante prompts daninos e inofensivos y velocidad de prefill y decodificacion en MLX. Los parametros totales reales segun safetensors son 55.518.002.048, aunque el nombre comercial del modelo indica 35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia Qwen4, tag `qwen4_moe`) |
| Parametros totales | 55.518.002.048 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se valido decodificacion incremental hasta 2071 tokens) |
| Tipos de cuantizacion | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits; 16 modulos a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 33.1 GB |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento original del modelo base Qwen4-35B-A3B: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion y validacion de esta distribucion. Se parte de una revision BF16 concreta y se aplica una cuantizacion MLX afin con grupo de 64, con una asignacion por capas detallada en `d3_allocation.json`. Los expertos enrutados de 40 capas se fijan a 4 bits y el resto de modulos se reparte entre 4 bits, 8 bits y precision sin cuantizar.

El punto mas delicado es el fallback declarado: la calibracion no confirmo el orden final de la frontera de asignacion, por lo que se activo un fallback de precision uniforme en los expertos. El historial entre backends recoge una compresion J6 con KL de 0.011671, solapamiento top-1 del 95.12% y un intervalo de confianza del 90% para NLL emparejado de [-0.00760, +0.00018]; los tres criterios originales v3 se superaron, pero la regla estricta de mismos pesos fallo (`CONTINUE_LAYERWISE`) y la reproduccion por bloques J8 quedo `INCOMPLETE`. La compuerta de calidad fue eximida por el autor el 2026-12-05, con digests de autorizacion y evidencia en `release_manifest.json`. Esta es una decision editorial relevante para cualquiera que evalue el modelo en produccion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la model card.
- Tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; no se listan idiomas.
- Vision: no incluida en esta release (solo texto, sin pesos de vision).
- Prediccion multi-token (MTP): no incluida en esta release.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten cargar el modelo en Macs con memoria unificada suficiente, usando `mlx-lm` como runtime nativo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir el impacto de la cuantizacion mixta frente a la referencia BF16, ya que se publican PPL, KL y solapamiento top-1.
- Generacion de texto conversacional en entornos de desarrollo: el pipeline `text-generation` y la etiqueta `conversational` lo hacen apto para prototipos de chatbot, siempre con validacion adicional.
- Investigacion sobre robustez y rechazos: las tasas publicadas (72.5% de rechazo ante prompts daninos y 1.0% ante inofensivos) permiten estudiar el comportamiento de seguridad del modelo.
- Base para fine-tuning o destilacion: al estar en safetensors y Apache 2.0, se puede reutilizar como punto de partida, aunque la cuantizacion limita la calidad respecto al BF16 original.
- Despliegue en pipelines de evaluacion automatizada: la velocidad medida (665.04 tok/s de prefill y 38.51 tok/s de decode) permite integrarlo en baterias de pruebas, no en produccion de alta concurrencia.
- Reproduccion de resultados: los ficheros `evaluation_summary.json`, `d3_allocation.json` y `release_manifest.json` permiten replicar las mediciones del autor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PPL (referencia GGUF comprimida, held-out) | 7.3898 |
| KL (referencia GGUF comprimida) | 0.075069 |
| Same-top (referencia GGUF comprimida) | 89.14% |
| PPL (KL completo contra BF16 misma rama, pesos fijos) | 7.3898 |
| KL (contra BF16 misma rama) | 0.075001 |
| Same-top (contra BF16 misma rama) | 88.90% |
| Prefill | 665.04 tok/s |
| Decode | 38.51 tok/s |
| Primera carga | 4.44 s |
| Pico de memoria MLX | 34.079.993.668 bytes |
| RSS | 6.560.219.136 bytes |
| Rechazos ante prompts daninos | 72.5% (145/200) |
| Rechazos ante prompts inofensivos | 1.0% (1/100) |
| Calibracion depth contra BF16 | PPL 9.8479, KL 0.152836, same-top 83.33% |
| Calibracion uniforme contra BF16 | PPL 9.5049, KL 0.086451, same-top 89.31% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el pico medido en MLX es de 34.079.993.668 bytes (unos 31.7 GiB), por lo que se recomienda un Mac con al menos 48 GB de memoria unificada para margen de seguridad; el repo ocupa 33.1 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M2 Ultra, M3 Max, M4 Max o superiores). No es compatible de forma nativa con CUDA sin conversion a otro formato.
- Cabe en GPU consumer: en el ecosistema Apple, si; en GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe en este formato sin cuantizacion adicional o descarga parcial.
- Opciones de despliegue: `mlx-lm` es el runtime nativo. Para otros backends habria que convertir a GGUF o a otro formato, lo que no se cubre en esta release.
- Latencia y throughput: prefill de 665.04 tok/s, decode de 38.51 tok/s y primera carga de 4.44 s, medidos por el autor. La decodificacion incremental se valido hasta 2071 tokens de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX (esta ficha) | 55.518.002.048 | no disponible | MLX safetensors | Apache 2.0 | Solo texto, sin MTP ni vision, PPL 7.3898 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | MLX | Apache 2.0 | Vision BF16, PPL 7.43, 43.7 tok/s |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Vision, MTP, 55.8 tok/s, PPL 7.81 |
| Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX | no disponible | no disponible | MLX | Apache 2.0 | Menos de 16 GB, PPL 7.49, 48.0 tok/s |

Las alternativas de la misma familia ofrecen mejor equilibrio entre tamano, velocidad y capacidades (vision, MTP). Esta release concreta parece una variante intermedia con fallback de calibracion y sin vision ni MTP.

## Limitaciones y advertencias

- La compuerta de calidad estricta fallo (`CONTINUE_LAYERWISE`) y fue eximida manualmente por el autor; la reproduccion por bloques J8 quedo `INCOMPLETE`. Esto implica que la validacion de la cuantizacion no es completa.
- La calibracion no confirmo el orden final de la frontera de asignacion, lo que motivo el fallback a 4 bits uniforme en los expertos enrutados.
- No incluye pesos de vision ni de prediccion multi-token, a diferencia de otras variantes de la misma familia.
- La tasa de rechazo ante prompts daninos es del 72.5%, lo que deja un 27.5% sin rechazo; no es un modelo alineado de forma robusta para produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Longitud de contexto no declarada; solo se valido decodificacion hasta 2071 tokens.
- Licencia Apache 2.0 permite uso comercial, pero la cuantizacion y el fallback de calibracion pueden degradar la calidad respecto al BF16 original.
- El modelo base Qwen4-35B-A3B no se documenta en esta ficha; las capacidades reales dependen de dicho modelo, del que no se aportan datos de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-MLX
- Variante VL equilibrada: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- GGUF sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- GGUF v2 menos de 16 GB sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- GGUF v2 menos de 16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- GGUF 12 GB IQ2XXS: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- MLX v2 menos de 16 GB sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- MLX v2 menos de 16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- MLX VL equilibrado sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- MLX VL rapido sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- MLX VL rapido original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- GGUF de referencia sin censura: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
