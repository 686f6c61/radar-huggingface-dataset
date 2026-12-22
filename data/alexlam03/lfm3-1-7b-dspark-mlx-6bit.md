# alexLam03/LFM3-1.7B-DSpark-MLX-6bit

## Resumen

LFM3-1.7B-DSpark-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del borrador de decodificación especulativa LiquidAI/LFM3-1.7B-DSpark, publicado por el usuario alexLam03. No es un modelo independiente: actúa como *draft model* que propone bloques de 9 tokens que el modelo objetivo LFM3-1.7B verifica después, reutilizando los embeddings y la cabeza de salida del objetivo. El objetivo comprueba cada token, de modo que el borrador afecta a la velocidad y no a las respuestas finales.

La relevancia de esta ficha es práctica: permite ejecutar decodificación especulativa en Apple Silicon con un borrador de 266 MB (frente a 655 MB en BF16), manteniendo una tasa de aceptación muy cercana a la del original. Según las mediciones del autor, el 6-bit reduce la aceptación un 1,5 % en GSM8K con modo thinking activado, lo que lo convierte en el mejor compromiso entre tamaño y fidelidad frente a las variantes de 8 y 4 bits.

Es importante señalar que se trata de una conversión no oficial, no avalada por Liquid AI, y que el soporte de ejecución extremo a extremo con LFM3 como objetivo todavía no está disponible en los runtimes MLX en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa (draft model) con cabeza Markov, basado en el original LiquidAI/LFM3-1.7B-DSpark; RoPE con pares adyacentes (`rope_is_neox_style: false`) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se debe inferir el tamaño de pesos a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (cuantización afín estándar de MLX, `mx.quantize`, sin calibración, group size 64); normas y cabeza de confianza de una fila en BF16 |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other` / `lfm1.0`) |
| Formato de pesos | safetensors (MLX), 266 MB |

## Arquitectura y entrenamiento

El componente es un borrador de decodificación especulativa diseñado para acompañar a LFM3-1.7B. Propone bloques de 9 tokens que el modelo objetivo verifica en una sola pasada hacia delante; la métrica de aceptación se define como tokens producidos por pasada del objetivo (aceptados + 1), donde 1 corresponde a operar sin borrador. El borrador comparte los embeddings y la cabeza de salida del modelo objetivo, por lo que su tamaño es reducido en comparación con el modelo completo.

La conversión a 6 bits aplica cuantización afín estándar de MLX (`mx.quantize`) sobre las capas lineales y la cabeza Markov, con group size 64, sin calibración. Las normas y la cabeza de confianza de una fila permanecen en BF16. Los nombres de los tensores no cambian respecto al original (revisión `c1e21ea78e304d36c2f110563feba34c10cdb53b`), y en `config.json` solo se añaden los parámetros de cuantización. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF/DPO del borrador original.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: propone bloques de 9 tokens que el objetivo LFM3-1.7B verifica.
- Aceleración de inferencia en Apple Silicon mediante MLX, reduciendo el número de pasadas del objetivo por token generado.
- Integración con `load_drafter` de mlx-vlm 0.8.6, que carga esta build como `DSparkDraftModel` y produce los mismos borradores que la implementación del autor.
- No es un modelo autónomo: no genera respuestas por sí mismo ni dispone de cabeza de salida propia.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias del borrador.

## Casos de uso

- Aceleración de inferencia local en Mac con Apple Silicon: el borrador de 266 MB se carga junto a LFM3-1.7B-MLX-8bit para reducir el número de pasadas del objetivo por token, aprovechando que el 6-bit mantiene una aceptación cercana a BF16 (5,97 frente a 6,06 en GSM8K con thinking activado).
- Despliegue en dispositivos con poca memoria unificada: al ocupar 266 MB frente a 655 MB del BF16, libera espacio para el modelo objetivo y el contexto en equipos con 8-16 GB de RAM unificada.
- Evaluación de decodificación especulativa en investigación: permite reproducir experimentos de aceptación de borradores con distintas cuantizaciones (8, 6 y 4 bits) y comparar el compromiso tamaño/fidelidad.
- Integración en pipelines de generación de texto con mlx-vlm: el borrador se carga mediante `load_drafter` como `DSparkDraftModel`, lo que facilita su uso en aplicaciones que ya emplean esa librería.
- Prototipado de asistentes conversacionales en local: al no alterar las respuestas del objetivo (este verifica cada token), es adecuado para entornos donde la fidelidad de la salida es crítica y solo se busca mejorar la latencia.
- Selección de variante según hardware: para chips Apple M4 o anteriores se recomienda DSpark, mientras que para chips más recientes el autor sugiere las variantes DFlash2 (8, 6, 5 y 4 bits).

## Benchmarks y rendimiento

El autor publica métricas de aceptación (tokens producidos por pasada del objetivo, aceptados + 1; sin borrador sería 1). Entre paréntesis, la variación frente a BF16. Medido con código MLX propio, 24 prompts por columna, hasta 256 tokens nuevos, decodificación greedy y objetivo LFM3-1.7B-MLX-8bit.

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit | 348 MB | 6,04 (-0,3 %) | 4,86 (-0,5 %) | 2,84 (+0,1 %) |
| 6-bit (esta build) | 266 MB | 5,97 (-1,5 %) | 4,90 (+0,3 %) | 2,83 (-0,1 %) |
| 4-bit | 184 MB | 5,76 (-5,0 %) | 4,68 (-4,4 %) | 2,76 (-2,7 %) |

El autor advierte que, con solo 24 prompts por columna, las diferencias del 1-3 % deben tratarse como aproximadas. La velocidad (tokens por segundo en Apple silicon) no se ha medido todavía y la sección correspondiente quedará actualizada más adelante.

## Requisitos de hardware

- VRAM/RAM estimada para el borrador: 266 MB en 6 bits (frente a 348 MB en 8 bits y 184 MB en 4 bits); debe sumarse la memoria del modelo objetivo LFM3-1.7B-MLX-8bit y del contexto.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon; el autor menciona los chips Apple M4 como dispositivo de referencia para DSpark, y recomienda DFlash2 para chips más recientes.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: MLX y mlx-vlm 0.8.6 (`load_drafter`, clase `DSparkDraftModel`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos todavía; el autor indica que actualizará la sección de velocidad con tokens por segundo en Apple silicon.
- Advertencia de compatibilidad: mlx-vlm 0.8.6 no soporta LFM3 como objetivo de decodificación especulativa, y el autor no ha probado el flujo extremo a extremo en ningún runtime MLX.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Aceptacion GSM8K (thinking on) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| LFM3-1.7B-DSpark BF16 | 655 MB | BF16 | 6,06 | LFM Open License v1.0 | Original de Liquid AI |
| LFM3-1.7B-DSpark-MLX-8bit | 348 MB | 8 bits | 6,04 | LFM Open License v1.0 | Conversión de alexLam03 |
| LFM3-1.7B-DSpark-MLX-6bit | 266 MB | 6 bits | 5,97 | LFM Open License v1.0 | Esta build |
| LFM3-1.7B-DSpark-MLX-4bit | 184 MB | 4 bits | 5,76 | LFM Open License v1.0 | Conversión de alexLam03 |
| LFM3-1.7B-DFlash2-MLX (8/6/5/4 bits) | No disponible | 8, 6, 5 y 4 bits | No disponible | LFM Open License v1.0 | Conversiones de alexLam03 para chips más recientes |

La comparativa se limita a las variantes del mismo borrador y a la familia DFlash2 del mismo autor, ya que no se dispone de datos de otros borradores de decodificación especulativa comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo independiente: requiere LFM3-1.7B como objetivo y reutiliza sus embeddings y cabeza de salida; no puede generar respuestas por sí solo.
- Conversión no oficial: no está creada ni avalada por Liquid AI.
- Compatibilidad incompleta: mlx-vlm 0.8.6 no soporta LFM3 como objetivo de decodificación especulativa y el flujo extremo a extremo no se ha probado en ningún runtime MLX.
- Rendimiento no medido: no hay datos de velocidad (tokens por segundo) publicados.
- Métricas con muestra pequeña: 24 prompts por columna, por lo que las diferencias del 1-3 % son aproximadas.
- Licencia restrictiva: LFM Open License v1.0 limita el uso comercial a empresas con ingresos anuales inferiores a 10 millones de dólares.
- Sin datos de idiomas, sesgos ni alucinación del borrador; al ser verificado por el objetivo, el riesgo de alucinación recae en el modelo objetivo, no en el borrador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el recuento de parámetros no está verificado.
- La cuantización se realizó sin calibración, con redondeo afín estándar de MLX.

## Enlaces

- Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo en MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Variante 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- DFlash2 5-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Licencia: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit/blob/main/LICENSE
