# alexLam03/LFM3-1.7B-DSpark-MLX-4bit

## Resumen

LFM3-1.7B-DSpark-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo borrador (draft model) DSpark de Liquid AI, publicado por el usuario alexLam03. No es un modelo autónomo: su función es acelerar la decodificación especulativa de LFM3-1.7B en Apple Silicon, proponiendo hasta 9 tokens por pasada que el modelo objetivo LFM3-1.7B verifica en paralelo. Según los datos del autor, esta versión de 184 MB ofrece hasta 2,6 veces más velocidad que el modelo objetivo solo, manteniendo las mismas respuestas.

La contribución práctica de esta cuantización es reducir el tamaño del borrador a aproximadamente la mitad respecto a la versión de 8 bits, con una pérdida de rendimiento de apenas unos puntos porcentuales. Está pensada para dispositivos con poca memoria y cómputo limitado, como móviles o chips Apple M4, donde el espacio de memoria es crítico. El modelo base DSpark está disponible también en variantes de 8, 6 y 5 bits, además de la familia DFlash2 para chips más recientes.

Al tratarse de un componente auxiliar, su relevancia depende del ecosistema MLX: no funciona con runtimes estándar de MLX sin scripts adicionales, ya que, según el autor, ningún runtime conocido soporta aún LFM3 con este borrador de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (draft model) sobre arquitectura Qwen3/LFM3; no disponible el detalle interno exacto |
| Parametros totales | no disponible (el autor indica que son 184 MB en formato 4-bit, sin cifra explícita de parámetros) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base dispone de variantes de 8, 6, 5 y 4 bits |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (identificador "other" con license_name lfm1.0) |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador para decodificación especulativa: genera hasta 9 tokens candidatos en una sola pasada, que el modelo objetivo LFM3-1.7B verifica simultáneamente. Los tokens rechazados se descartan, de modo que el borrador afecta a la velocidad y no al texto generado. El modelo base es LiquidAI/LFM3-1.7B-DSpark, etiquetado con arquitecturas Qwen3 y LFM3 (Liquid) y con el tag "speculative-decoding".

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas más allá de la propia decodificación especulativa. Respecto a la cuantización, el autor indica que es la variante más pequeña, aproximadamente la mitad del tamaño de la de 8 bits, a cambio de unos pocos puntos porcentuales de rendimiento en la tasa de aceptación.

## Capacidades

- Decodificación especulativa: propone hasta 9 tokens por pasada para acelerar LFM3-1.7B.
- Generación de texto derivada del modelo objetivo (no genera de forma independiente).
- Soporte de modo "thinking" heredado del modelo objetivo (etiquetas think en la model card, con opción `--no-thinking` en el script).
- Aceleración especialmente notable en dominios predecibles como razonamiento matemático (prompts de GSM8K) y menor en instrucciones cotidianas (prompts de IFEval).
- Integración con mlx-vlm 0.8.6 mediante la clase `DSparkDraftModel` (`load_drafter`), aunque esa versión no soporta aún LFM3 como objetivo.
- No se indica soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Aplicaciones móviles en Apple Silicon: usar el borrador de 4 bits como acelerador de LFM3-1.7B en dispositivos con memoria ajustada (móviles, chips M4), donde los 184 MB adicionales son asumibles frente a alternativas más grandes.
- Razonamiento matemático en local: el modo thinking con prompts de GSM8K alcanza hasta 318 tok/s en M4 Pro (x2,6 frente a 120 tok/s sin borrador, con objetivo de 8 bits en Python y greedy).
- Asistentes de instrucciones cotidianas con muestreo: en una app Swift con mlx-swift-lm y los ajustes recomendados de Liquid AI (temperatura 0,1, top-k 50, repetition penalty 1,1) se obtienen 146 tok/s frente a 117 tok/s, con pico de memoria de 2,27 GB frente a 2,09 GB.
- Reducción de latencia del primer token: en los prompts de matemáticas el primer token llega en unos 66 ms en lugar de 84 ms.
- Prototipado e investigación en MLX: el repositorio incluye `generate.py`, un script autocontenido para comparar velocidad con y sin borrador.
- Integración futura en runtimes MLX: los archivos siguen el layout `DSparkDraftModel` de mlx-vlm, lo que permitirá su uso directo cuando se añada soporte de LFM3 como objetivo.

## Benchmarks y rendimiento

Rendimiento en Apple M4 Pro de 24 GB con LFM3-1.7B-MLX-8bit como objetivo. Decodificación greedy, verificación real con rollback de caché, 6 tokens borrador por pasada, prompts de GSM8K e IFEval, hasta 256 tokens nuevos, sin contar el procesamiento del prompt. En paréntesis, la mejora sobre el objetivo sin borrador.

| Build | Tamano | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas |
| --- | ---: | ---: | ---: | ---: |
| Sin borrador | - | 120 | 120 | 121 |
| BF16 original | 655 MB | 292 (x2,4) | 221 (x1,8) | 149 (x1,2) |
| 8-bit | 348 MB | 320 (x2,7) | 243 (x2,0) | 163 (x1,3) |
| 6-bit | 266 MB | 326 (x2,7) | 250 (x2,1) | 170 (x1,4) |
| 4-bit (este) | 184 MB | 318 (x2,6) | 239 (x2,0) | 163 (x1,3) |

Con 9 tokens borrador por pasada, el build de 6 bits rinde 299, 223 y 140 tok/s en las tres columnas.

Rendimiento en app Swift nativa sobre mlx-swift-lm, mismos 18 prompts, hasta 256 tokens nuevos, ajustes recomendados por Liquid AI:

| Build | Matematicas, thinking on | Matematicas, thinking off | Instrucciones cotidianas | Memoria pico |
| --- | ---: | ---: | ---: | ---: |
| Sin borrador | 117 | 117 | 117 | 2,09 GB |
| 8-bit | 275 (x2,4) | 245 (x2,1) | 152 (x1,3) | 2,43 GB |
| 6-bit | 279 (x2,4) | 245 (x2,1) | 153 (x1,3) | 2,35 GB |
| 4-bit (este) | 276 (x2,4) | 236 (x2,0) | 146 (x1,2) | 2,27 GB |

Tasa de aceptación (tokens por pasada del objetivo, aceptados + 1, 24 prompts por columna, greedy, 9 tokens borrador):

| Build | Tamano | GSM8K, thinking on | GSM8K, thinking off | IFEval, thinking off |
| --- | ---: | ---: | ---: | ---: |
| BF16 original | 655 MB | 6,06 | 4,89 | 2,84 |
| 8-bit | 348 MB | 6,04 (-0,3%) | 4,86 (-0,5%) | 2,84 (+0,1%) |
| 6-bit | 266 MB | 5,97 (-1,5%) | 4,90 (+0,3%) | 2,83 (-0,1%) |
| 4-bit (este) | 184 MB | 5,76 (-5,0%) | 4,68 (-4,4%) | 2,76 (-2,7%) |

## Requisitos de hardware

- Memoria: el borrador ocupa 184 MB en disco; no está disponible una estimación independiente de VRAM, pero el pico de memoria medido con objetivo de 8 bits en Swift es de 2,27 GB (frente a 2,09 GB sin borrador).
- GPU recomendadas: probado en Apple M4 Pro de 24 GB; el autor indica que DSpark está pensado para dispositivos con poco cómputo, como chips Apple M4.
- Compatibilidad con GPU de consumo: sí, en hardware Apple Silicon con MLX; no se ha validado en GPU NVIDIA ni en el resto de hardware de consumo.
- Despliegue: no hay runtime MLX conocido que soporte LFM3 con este borrador de serie; el repositorio incluye `generate.py`, un script autocontenido. Requiere una versión de mlx-lm desde Git (LFM3 no está en release, comprobado con 0.32.2). Los archivos siguen el layout `DSparkDraftModel` de mlx-vlm 0.8.6, que puede cargar el borrador pero no usar LFM3 como objetivo.
- Latencia y throughput: véanse las tablas de la sección de benchmarks; el primer token en prompts de matemáticas llega en unos 66 ms frente a 84 ms.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Velocidad (M4 Pro, Python, math thinking on) | Licencia | Disponibilidad |
| --- | ---: | --- | ---: | --- | --- |
| LFM3-1.7B-DSpark-MLX-4bit | 184 MB | no disponible | 318 tok/s (x2,6) | lfm1.0 | MLX, repo alexLam03 |
| LFM3-1.7B-DSpark-MLX-6bit | 266 MB | no disponible | 326 tok/s (x2,7) | lfm1.0 | MLX, repo alexLam03 |
| LFM3-1.7B-DSpark-MLX-8bit | 348 MB | no disponible | 320 tok/s (x2,7) | lfm1.0 | MLX, repo alexLam03 |
| LFM3-1.7B-DSpark BF16 original | 655 MB | no disponible | 292 tok/s (x2,4) | lfm1.0 | MLX |
| LFM3-1.7B-MLX-8bit (objetivo sin borrador) | no disponible | no disponible | 120 tok/s (x1) | lfm1.0 | MLX, LiquidAI |

Alternativas de la familia DFlash2 (para chips más recientes) disponibles en versiones de 8, 6, 5 y 4 bits; no se han proporcionado sus cifras de rendimiento. No se dispone de datos de modelos comparables de otros fabricantes.

## Limitaciones y advertencias

- Es un modelo borrador, no autónomo: requiere un modelo objetivo LFM3-1.7B compatible y no genera respuestas por sí mismo.
- Ningún runtime MLX conocido soporta LFM3 con este borrador de forma nativa; es necesario usar `generate.py` o esperar a que mlx-vlm añada soporte como objetivo.
- La aceptación en 4 bits cae entre un 2,7% y un 5,0% respecto a BF16, la mayor pérdida de la familia, independientemente del tamaño.
- Las diferencias de unos pocos puntos porcentuales entre builds están dentro del ruido, según el autor; en muestreo aleatorio la variación también es ruido.
- El texto puede diferir de la decodificación greedy simple cuando dos tokens siguientes están empatados o casi empatados; en dos ejecuciones greedy de unos 4.000 tokens cada una, todos los tokens estaban dentro de 0,25 logits de la primera opción del objetivo.
- La licencia lfm1.0 (identificador "other") puede imponer restricciones al uso comercial; no se ha detallado el contenido en la información disponible.
- El script `generate.py` descarga automáticamente el objetivo de 8 bits en el primer uso; hay que tenerlo en cuenta en entornos sin red o con cuotas.
- El port en Swift del borrador es propio del autor y no está incluido en el repositorio.
- No hay información sobre idiomas soportados, sesgos ni riesgo de alucinación propia, al depender todo ello del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-4bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-DSpark
- Objetivo LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Objetivo 8 bits: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-8bit
- Variante 8 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-8bit
- Variante 6 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DSpark-MLX-6bit
- Familia DFlash2 8 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-8bit
- Familia DFlash2 6 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-6bit
- Familia DFlash2 5 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-5bit
- Familia DFlash2 4 bits: https://huggingface.co/alexLam03/LFM3-1.7B-DFlash2-MLX-4bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
