# alexLam03/LFM3-1.7B-DSpark-MLX-4bit

## Resumen

LFM3-1.7B-DSpark-MLX-4bit es una conversión no oficial a 4 bits en formato MLX del modelo borrador (drafter) LiquidAI/LFM3-1.7B-DSpark, creado por el usuario alexLam03. No es un modelo independiente: se trata de un drafter de decodificación especulativa que propone bloques de 9 tokens que el modelo objetivo LFM3-1.7B verifica después, reutilizando los embeddings y la cabeza de salida del objetivo.

El interés de esta ficha radica en que cuantiza el drafter a 4 bits (grupo de 64) para reducir su huella en memoria hasta 184 MB, frente a los 655 MB del BF16 original, pensado para dispositivos con poca capacidad de cómputo como los Apple M4. El autor publica también variantes de 8, 6 y 5 bits, y señala que la de 6 bits es el mejor compromiso entre tamaño y fidelidad de aceptación.

La relevancia es limitada pero concreta: permite acelerar la generación con LFM3-1.7B en Apple Silicon con un drafter muy ligero, aunque el soporte de LFM3 como objetivo de decodificación especulativa en los runtimes MLX todavía está llegando y no se ha probado de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter de decodificación especulativa, base Qwen3/LFM3 según tags), con cabeza Markov y cabeza de confianza de una fila |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, grupo de 64 (MLX affine, `mx.quantize`, sin calibración); normas y cabeza de confianza en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (licencia "other", `lfm1.0`) |
| Formato de pesos | safetensors (MLX), 184 MB |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa que propone bloques de 9 tokens para que el modelo objetivo LFM3-1.7B los verifique. Utiliza los embeddings y la cabeza de salida del modelo objetivo, por lo que no es autónomo. Incluye una cabeza Markov y una cabeza de confianza de una fila que se mantiene en BF16. El RoPE emplea pares adyacentes (`rope_is_neox_style: false`), igual que el original.

Esta versión concreta es una cuantización del original LiquidAI/LFM3-1.7B-DSpark (revisión `c1e21ea78e304d36c2f110563feba34c10cdb53b`). Se cuantizaron a 4 bits las capas lineales y la cabeza Markov con grupo de 64; los nombres de tensor no cambian y el `config.json` solo añade los parámetros de cuantización. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que el drafter original fue creado por Liquid AI y esta conversión no lo documenta.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: propone bloques de 9 tokens que el objetivo verifica.
- Aceleración de inferencia: reduce el número de pasos del modelo objetivo por token generado (aceptación medida de hasta 5,76 tokens por forward pass del objetivo en GSM8K con thinking activado).
- No es un modelo de propósito general: no genera respuestas por sí solo ni sustituye al objetivo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- Compatible con `load_drafter` de mlx-vlm 0.8.6, que lo carga como `DSparkDraftModel` y produce los mismos borradores que la implementación del autor.

## Casos de uso

- Aceleración de LFM3-1.7B en Apple Silicon con poca memoria: el drafter de 184 MB se carga junto al objetivo en chips como el M4, reduciendo el coste por token generado sin cambiar las respuestas del objetivo.
- Despliegue en portátiles con memoria unificada limitada: al ocupar menos de 200 MB, deja más espacio para el modelo objetivo y el contexto en equipos con 16 GB o menos.
- Evaluación de decodificación especulativa en investigación: permite medir tasas de aceptación y ganancias de velocidad con distintos grados de cuantización (4, 5, 6 y 8 bits) sobre el mismo objetivo.
- Integración en pipelines MLX experimentales: útil para desarrolladores que prueban el soporte de LFM3 como objetivo especulativo en mlx-vlm u otros runtimes MLX.
- Comparación de trade-offs de cuantización: sirve para cuantificar la pérdida de aceptación (5,0 % en GSM8K con thinking activado frente a BF16) y decidir entre 4 y 6 bits.
- Prototipado de asistentes locales de bajo consumo: en combinación con LFM3-1.7B cuantizado a 8 bits, para tareas de generación de texto en local donde la latencia importa.

## Benchmarks y rendimiento

Tokens producidos por forward pass del objetivo (aceptados + 1); sin drafter sería 1. Entre paréntesis, variación frente a BF16.

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
| --- | ---: | ---: | ---: | ---: |
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit | 348 MB | 6,04 (-0,3 %) | 4,86 (-0,5 %) | 2,84 (+0,1 %) |
| 6-bit | 266 MB | 5,97 (-1,5 %) | 4,90 (+0,3 %) | 2,83 (-0,1 %) |
| 4-bit | 184 MB | 5,76 (-5,0 %) | 4,68 (-4,4 %) | 2,76 (-2,7 %) |

Medido con el código MLX del autor: 24 prompts por columna, hasta 256 tokens nuevos, decodificación greedy, objetivo LFM3-1.7B-MLX-8bit. Con tan pocos prompts, las diferencias de 1-3 % deben tratarse como aproximadas. La velocidad (tokens por segundo en Apple silicon) no se ha medido todavía.

## Requisitos de hardware

- VRAM/RAM estimada para el drafter: 184 MB en 4 bits (frente a 655 MB en BF16); debe sumarse a la memoria del modelo objetivo LFM3-1.7B.
- GPU recomendadas: Apple Silicon (M4 y similares, según el autor); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no se especifican modelos concretos de NVIDIA.
- Opciones de despliegue: MLX y mlx-vlm 0.8.6 (`load_drafter` como `DSparkDraftModel`); el soporte de LFM3 como objetivo especulativo en mlx-vlm 0.8.6 no está disponible y no se ha probado de extremo a extremo en ningún runtime MLX.
- Latencia y throughput: no medidos todavía.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Aceptacion GSM8K (thinking on) | Licencia | Notas |
| --- | ---: | --- | ---: | --- | --- |
| LFM3-1.7B-DSpark-MLX-4bit | 184 MB | 4 bits | 5,76 | LFM Open License v1.0 | Esta ficha |
| LFM3-1.7B-DSpark-MLX-6bit | 266 MB | 6 bits | 5,97 | LFM Open License v1.0 | Mejor compromiso según el autor |
| LFM3-1.7B-DSpark-MLX-8bit | 348 MB | 8 bits | 6,04 | LFM Open License v1.0 | Casi idéntico a BF16 |
| LFM3-1.7B-DSpark BF16 | 655 MB | BF16 | 6,06 | LFM Open License v1.0 | Original de Liquid AI |
| LFM3-1.7B-DFlash2-MLX (4/5/6/8 bits) | No disponible | 4-8 bits | No disponible | LFM Open License v1.0 | Alternativa para chips más nuevos |

## Limitaciones y advertencias

- No es un modelo independiente: requiere LFM3-1.7B como objetivo y reutiliza sus embeddings y cabeza de salida.
- El soporte de LFM3 como objetivo de decodificación especulativa en mlx-vlm 0.8.6 no existe todavía; no se ha probado de extremo a extremo en ningún runtime MLX.
- Conversión no oficial: no está hecha ni respaldada por Liquid AI.
- La cuantización a 4 bits reduce la aceptación un 5,0 % en GSM8K con thinking activado y un 4,4 % con thinking desactivado frente a BF16; el autor recomienda 6 bits como mejor compromiso.
- Las métricas de aceptación se midieron con solo 24 prompts por columna; diferencias de 1-3 % son aproximadas.
- La velocidad no se ha medido; no hay datos de tokens por segundo.
- Licencia LFM Open License v1.0: limita el uso comercial a empresas con ingresos anuales de 10 millones de dólares o más.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación: no aplica de forma directa al drafter, ya que el objetivo verifica cada token; un drafter más pequeño afecta a la velocidad, no a las respuestas del objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Variante 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- DFlash2 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
