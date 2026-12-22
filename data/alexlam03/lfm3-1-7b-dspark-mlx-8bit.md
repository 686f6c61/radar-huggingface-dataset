# alexLam03/LFM3-1.7B-DSpark-MLX-8bit

## Resumen

LFM3-1.7B-DSpark-MLX-8bit es una conversión no oficial a MLX de 8 bits del modelo borrador (drafter) LiquidAI/LFM3-1.7B-DSpark, publicado por el usuario alexLam03. No es un modelo autónomo: se trata de un drafter de decodificación especulativa que propone bloques de 9 tokens que el modelo objetivo LFM3-1.7B verifica después, reutilizando los embeddings y la cabeza de salida del modelo objetivo.

El interés de esta publicación radica en que permite ejecutar decodificación especulativa en Apple Silicon (chips como M4) con un drafter de 348 MB cuantizado a 8 bits, frente a los 655 MB del original en BF16, con una degradación de aceptación inferior al 1 % según las mediciones del autor. La arquitectura subyacente es de tipo Qwen3/LFM3 (transformer con RoPE en pares adyacentes, no estilo NeoX), con una cabeza Markov adicional para proponer los bloques de tokens.

Es relevante ahora porque la decodificación especulativa se ha convertido en una técnica estándar para acelerar la inferencia en local, y este tipo de drafter cuantizado reduce la huella de memoria en equipos con recursos limitados. No obstante, el soporte de LFM3 como objetivo de decodificación especulativa en runtimes MLX todavía está llegando y no se ha probado de extremo a extremo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo LFM3/Qwen3 con cabeza Markov para propuesta de borradores (drafter de decodificación especulativa) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir el tamaño de pesos a partir de él) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (capas lineales y cabeza Markov, group size 64; normas y cabeza de confianza de una fila en BF16) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia `other`, nombre `lfm1.0`) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa basado en la arquitectura LFM3 (etiquetada también como Qwen3 en los tags del repositorio). Propone bloques de 9 tokens que el modelo objetivo LFM3-1.7B verifica en una única pasada forward; el objetivo comprueba cada token, de modo que el drafter afecta a la velocidad y no a las respuestas del objetivo. El drafter reutiliza los embeddings y la cabeza de salida del modelo objetivo y emplea RoPE en pares adyacentes (`rope_is_neox_style: false`), igual que el original.

La conversión a 8 bits se realizó con redondeo afín estándar de MLX (`mx.quantize`) sin calibración, cuantizando las capas lineales y la cabeza Markov a 8 bits con group size 64, mientras que las normas y la cabeza de confianza de una fila permanecen en BF16. Los nombres de los tensores no cambiaron y en `config.json` solo se añadieron los parámetros de cuantización. No se dispone de información sobre datos de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: propone bloques de 9 tokens que el modelo objetivo verifica.
- No es un modelo autónomo: no puede usarse sin el modelo objetivo LFM3-1.7B, del que depende para embeddings y cabeza de salida.
- Compatibilidad con `load_drafter` de mlx-vlm 0.8.6, que lo carga como `DSparkDraftModel` y produce los mismos borradores que la implementación del autor.
- Soporte de modo thinking en el objetivo (las métricas de aceptación se miden con thinking activado y desactivado).
- No dispone de tool calling, capacidades de agente, visión ni audio propias, al ser un drafter.
- Capacidades multilingües: no disponible.

## Casos de uso

- Aceleración de inferencia local en Apple Silicon: el drafter se empareja con LFM3-1.7B-MLX-8bit para reducir el número de pasadas forward del objetivo mediante verificación especulativa de bloques de 9 tokens, pensado para chips como Apple M4 con menos cómputo.
- Despliegue en equipos con memoria unificada limitada: al ocupar 348 MB en 8 bits frente a 655 MB en BF16, permite mantener el drafter residente en memoria junto al objetivo en portátiles y Mac mini.
- Evaluación de decodificación especulativa en pipelines de investigación: sirve para medir tasas de aceptación y comparar variantes de cuantización (8, 6 y 4 bits) en tareas como GSM8K e IFEval.
- Integración en aplicaciones de chat local con mlx-vlm: el drafter se carga mediante `load_drafter` como `DSparkDraftModel` para acelerar la generación de respuestas en asistentes locales, siempre que el runtime soporte LFM3 como objetivo.
- Prototipado de sistemas de generación con verificación garantizada: como el objetivo verifica cada token, el drafter es adecuado para entornos donde se exige que la salida sea idéntica a la del modelo objetivo y solo se busca mejorar el throughput.
- Comparación de trade-offs de cuantización en hardware de consumo: el autor señala que la variante de 6 bits ofrece el mejor equilibrio entre tamaño y tasa de aceptación, lo que permite elegir la cuantización según la memoria disponible.

## Benchmarks y rendimiento

Los datos publicados por el autor miden la tasa de aceptación (tokens producidos por pasada forward del objetivo, aceptados + 1; sin drafter sería 1), con 24 prompts por columna, hasta 256 tokens nuevos, decodificación greedy y objetivo LFM3-1.7B-MLX-8bit. Entre paréntesis, la variación respecto a BF16.

| Build | Tamaño | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit (este modelo) | 348 MB | 6,04 (-0,3 %) | 4,86 (-0,5 %) | 2,84 (+0,1 %) |
| 6-bit | 266 MB | 5,97 (-1,5 %) | 4,90 (+0,3 %) | 2,83 (-0,1 %) |
| 4-bit | 184 MB | 5,76 (-5,0 %) | 4,68 (-4,4 %) | 2,76 (-2,7 %) |

El autor advierte que, con solo 24 prompts por columna, las diferencias del 1-3 % deben considerarse aproximadas. La velocidad (tokens por segundo en Apple silicon) no se ha medido todavía.

## Requisitos de hardware

- VRAM/memoria estimada para el drafter: 348 MB en 8 bits (el repositorio ocupa 0,3 GB); debe sumarse la memoria del modelo objetivo LFM3-1.7B-MLX-8bit.
- GPU recomendadas: Apple Silicon, en particular chips como Apple M4 para los que Liquid AI proporciona DSpark; para chips más nuevos se recomienda DFlash2.
- Cabe en GPU de consumo: sí, al ser un drafter de menos de 400 MB, aunque está orientado a memoria unificada de Apple Silicon mediante MLX.
- Opciones de despliegue: MLX, mlx-vlm 0.8.6 (`load_drafter`, clase `DSparkDraftModel`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; el autor indica que actualizará la sección de velocidad con tokens por segundo en Apple silicon.
- Advertencia de compatibilidad: mlx-vlm 0.8.6 no soporta LFM3 como objetivo de decodificación especulativa y no se ha probado de extremo a extremo en ningún runtime MLX.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | GSM8K thinking on (aceptación) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LFM3-1.7B-DSpark-MLX-8bit (este) | 348 MB | 8 bits | 6,04 | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DSpark-MLX-6bit | 266 MB | 6 bits | 5,97 | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DSpark-MLX-4bit | 184 MB | 4 bits | 5,76 | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DSpark (BF16 original) | 655 MB | BF16 | 6,06 | LFM Open License v1.0 | Hugging Face, MLX |
| LFM3-1.7B-DFlash2-MLX (8/6/5/4-bit) | No disponible | 4-8 bits | No disponible | LFM Open License v1.0 | Hugging Face, MLX |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo LFM3-1.7B y no puede generar respuestas por sí solo.
- Conversión no oficial: no está hecha ni respaldada por Liquid AI.
- Soporte de runtime incompleto: mlx-vlm 0.8.6 no soporta LFM3 como objetivo de decodificación especulativa y no hay pruebas de extremo a extremo en ningún runtime MLX.
- Las métricas de aceptación se basan en 24 prompts por columna, por lo que las diferencias del 1-3 % son aproximadas.
- La velocidad en tokens por segundo no se ha medido.
- Licencia LFM Open License v1.0: limita el uso comercial a empresas con ingresos anuales de 10 millones de dólares o más.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto o idioma: no disponibles en la información proporcionada.
- Al ser un drafter, el objetivo verifica cada token, por lo que una cuantización más agresiva afecta a la velocidad y no a la calidad de las respuestas del objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo en MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Variante 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- DFlash2 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia: LICENSE en el repositorio del modelo
