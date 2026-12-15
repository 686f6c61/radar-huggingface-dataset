# koreashin/sisa-vs-transformer-50m

## Resumen

`sisa-vs-transformer-50m` es un repositorio de investigación publicado por el usuario koreashin que contiene dos familias de modelos de lenguaje causales de 50 millones de parámetros, entrenadas con la misma receta y sobre los mismos datos, y que difieren únicamente en la subcapa de atención. La variante SISA sustituye la codificación posicional RoPE por una puntuación de atención compuesta por un término de espacio de estados (posición relativa y recencia) más una puerta de olvido aditiva, todo dentro de un único softmax. La variante Transformer emplea atención estándar con RoPE.

El interés del repositorio es experimental más que de producción: sirve como comparación controlada del mecanismo de atención SISA descrito en arXiv:2606.02332 frente a un Transformer convencional, con tres semillas por familia para medir la varianza entre semillas. Los resultados publicados muestran que SISA obtiene mejor entropía cruzada en datos no vistos y, sobre todo, extrapola a contextos muy superiores a los 2.048 tokens de entrenamiento (hasta 65.536 tokens) sin reescalado posicional, mientras que el Transformer con RoPE se degrada rápidamente más allá de su longitud de entrenamiento.

Ambos modelos se entrenaron sobre 10.000 millones de tokens de FineWeb-Edu con el tokenizador de GPT-NeoX-20B y se distribuyen en fp32 en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer pre-norm con RMSNorm, MLP SwiGLU y embeddings de entrada atados a la cabeza LM; SISA cambia solo la subcapa de atención |
| Parametros totales | 50.911.376 (SISA) / 50.914.304 (Transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante entrenamiento; SISA evaluado hasta 65.536 tokens sin reescalado posicional |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; no se documentan checkpoints cuantizados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32), mas `config.json` y `modeling_transformer.py` |
| Capas / d_model / cabezas | 6 / 512 / 8 |
| Anchura MLP (SwiGLU) | 1.829 (SISA) / 2.048 (Transformer) |
| Tokenizador | EleutherAI/gpt-neox-20b (tamano de embedding 50.277; EOS id 0) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

Ambos modelos son decodificadores pre-norm de 6 capas, dimensión 512 y 8 cabezas de atención, con RMSNorm, MLP SwiGLU y embeddings de entrada atados a la cabeza de lenguaje. La única diferencia está en la subcapa de atención: el Transformer usa puntuación q·k con RoPE y un softmax; SISA usa q·k sin codificación posicional, más un término de espacio de estados que aporta posición relativa y recencia, más una puerta de olvido aditiva, todo integrado en un único softmax. La anchura del MLP se ajusta ligeramente (1.829 frente a 2.048) para igualar el recuento total de parámetros.

El entrenamiento es idéntico en ambos casos: 10.000 millones de tokens de FineWeb-Edu (`sample-100BT`), aproximadamente una pasada, con el tokenizador de GPT-NeoX-20B y documentos unidos mediante EOS (id 0). Se realizaron 19.073 pasos de 524.288 tokens cada uno (16 secuencias × 2.048 tokens × 16 pasos de acumulación), con AdamW (lr 6e-4, betas 0,9 y 0,95, weight decay 0,1, clipping de gradiente 1,0), 500 pasos de warmup lineal y decaimiento coseno hasta cero. La precisión fue fp32 en pesos con autocast en bf16, y el orden de los datos se fijó con `data_seed` 20260911 para que ambas familias vieran exactamente la misma secuencia. Se publican tres semillas por familia (seed1, seed2, seed3) correspondientes a los checkpoints finales del paso 19.073, con el estado del optimizador eliminado y tensores bit-idénticos a los originales.

La innovación técnica destacable es precisamente el mecanismo SISA, que pretende resolver la extrapolación de longitud sin reescalado posicional. El código, los kernels Triton y una referencia en PyTorch puro están en github.com/tlstngud/sisa. El autor aclara que este SISA no tiene relación con el método de *SISA training* de machine unlearning.

## Capacidades

- Generación de texto causal en inglés con ventana de entrenamiento de 2.048 tokens.
- Modelado de lenguaje y puntuación de secuencias (logits por token, entropía cruzada).
- Extrapolación de longitud en la variante SISA: la pérdida sigue bajando al evaluar a 4.096, 8.192, 16.384, 32.768 y 65.536 tokens sin reescalado posicional.
- Recuperación de información tipo passkey dentro del contexto (0,634 de exactitud a 2.048 tokens en SISA frente a 0,137 en el Transformer).
- Evaluación zero-shot en tareas de opción múltiple (LAMBADA, HellaSwag, ARC-Easy, PIQA, WinoGrande), aunque a esta escala los resultados están cerca del azar.
- No soporta tool calling, function calling, modo agente, visión, audio ni modo de razonamiento explícito; no se documenta ninguna de estas capacidades.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación sobre extrapolación de longitud: el repositorio permite reproducir la comparación controlada entre SISA y un Transformer con RoPE bajo receta idéntica, útil para validar mecanismos de atención alternativos antes de escalar a modelos mayores.
- Estudio de mecanismos de atención en espacio de estados: los checkpoints de 50M con tres semillas permiten analizar la varianza entre semillas y aislar el efecto de la puerta de olvido y del término de recencia sin el coste de entrenar modelos grandes.
- Evaluación de recuperación en contexto largo: la tarea de passkey a 2.048, 4.096, 8.192 y 16.384 tokens sirve como banco de pruebas para medir degradación de memoria a medida que crece el contexto.
- Docencia y experimentación en PyTorch: el modelo cabe en CPU y en cualquier GPU consumer, y el paquete `sisa` incluye kernels Triton para GPU NVIDIA con compute capability ≥ 8.0, lo que lo hace adecuado para cursos y prácticas de arquitecturas de atención.
- Punto de partida para preentrenamiento a pequeña escala: la receta completa (FineWeb-Edu, 10B tokens, AdamW, schedule coseno) está documentada y es reproducible, por lo que sirve como plantilla para experimentos de bajo presupuesto.
- Análisis de sesgo y ruido experimental: al publicarse tres semillas por familia con métricas por semilla, es útil para ilustrar cómo diferencias de menos de un punto en tareas de opción múltiple quedan dentro del ruido entre semillas.
- No es adecuado como modelo de producción para generación de texto abierta: a 50M de parámetros y con métricas cercanas al azar en tareas de conocimiento, su uso realista es la investigación, no el despliegue.

## Benchmarks y rendimiento

Media sobre 3 semillas; todas las evaluaciones usan datos no vistos durante el entrenamiento.

| Metrica | SISA | Transformer |
|---|---|---|
| Entropia cruzada en held-out a 2.048 tokens (nats/token, menor es mejor) | 3,2442 | 3,2802 |
| Perplejidad en WikiText-103 (menor es mejor) | 43,15 | 47,92 |
| Exactitud en LAMBADA (%) | 16,95 | 15,30 |
| HellaSwag (%) | 27,32 | 26,96 |
| ARC-Easy (%) | 41,74 | 41,25 |
| PIQA (%) | 60,90 | 60,01 |
| WinoGrande (%) | 51,51 | 52,12 |
| Recuperacion de passkey a 2.048 tokens | 0,634 | 0,137 |

Entropía cruzada sobre los mismos 2.097.152 tokens de FineWeb-Edu no vistos, con ventanas no solapadas, a distintas longitudes de evaluación (entrenados a 2.048, sin reescalado posicional):

| Longitud de evaluacion | SISA | Transformer |
|---|---|---|
| 2.048 | 3,2413 | 3,2766 |
| 4.096 | 3,2147 | 4,7404 |
| 8.192 | 3,2005 | 6,0000 |
| 16.384 | 3,1918 | 6,7251 |
| 32.768 | 3,1883 | — |
| 65.536 | 3,1863 | — |

Recuperación de passkey más allá de la longitud de entrenamiento:

| Longitud | SISA | Transformer |
|---|---|---|
| 4.096 | 0,300 | 0,000 |
| 8.192 | 0,088 | 0,000 |
| 16.384 | 0,006 | 0,000 |

Valores por semilla:

| Checkpoint | CE held-out | LAMBADA | HellaSwag | ARC-E | WinoGrande | PIQA | WikiText-103 ppl | Passkey@2048 |
|---|---|---|---|---|---|---|---|---|
| `sisa-50m/seed1` | 3,24485 | 17,89 | 27,24 | 41,18 | 51,78 | 59,85 | 44,58 | 0,643 |
| `sisa-50m/seed2` | 3,24404 | 16,71 | 27,33 | 42,48 | 51,46 | 60,88 | 42,49 | 0,670 |
| `sisa-50m/seed3` | 3,24375 | 16,24 | 27,39 | 41,56 | 51,30 | 61,97 | 42,37 | 0,590 |
| `transformer-50m/seed1` | 3,28176 | 15,35 | 26,64 | 41,01 | 53,04 | 60,28 | 45,87 | 0,087 |
| `transformer-50m/seed2` | 3,27810 | 15,29 | 27,01 | 41,47 | 51,70 | 60,12 | 46,37 | 0,223 |
| `transformer-50m/seed3` | 3,28070 | 15,25 | 27,24 | 41,26 | 51,62 | 59,63 | 51,52 | 0,100 |

Detalles metodológicos: la entropía cruzada en held-out se calculó sobre shards de FineWeb-Edu no usados en entrenamiento, con 4.194.304 tokens objetivo y contexto de 2.048; LAMBADA usa el conjunto de test de OpenAI (5.153 elementos) con coincidencia exacta greedy de la última palabra; la tarea de passkey usa 300 prompts por semilla, con una clave de 5 dígitos colocada entre el 25 % y el 75 % de profundidad en texto de relleno de Pile, con coincidencia exacta greedy. El autor advierte que a esta escala las tareas zero-shot de opción múltiple están cerca del azar y que las diferencias inferiores a un punto están dentro del ruido entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 204 MB por checkpoint (50,9M parámetros × 4 bytes); el repositorio completo con los seis checkpoints ocupa 1,2 GB. En fp32 la inferencia necesita algo más de 200 MB de VRAM más las activaciones, que a 2.048 tokens son modestas.
- GPU recomendadas: cualquier GPU consumer sirve, incluida una RTX 3060 de 12 GB o incluso GPUs de 4 GB; para los kernels Triton rápidos se requiere GPU NVIDIA con compute capability ≥ 8.0 (A100, H100, RTX 30xx y superiores).
- Cabe en GPU consumer: sí, con holgura, en cualquier tarjeta con al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: PyTorch ≥ 2.7 con el paquete `sisa` para la variante SISA (kernels Triton opcionales en GPU) y `modeling_transformer.py` con torch y safetensors para la variante Transformer. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Para alimentar secuencias más largas de 2.048 tokens en la variante Transformer hay que construir el modelo con un `max_seq_len` mayor editando `config.json` o `TransformerConfig`; esto no cambia los pesos, pero la calidad se degrada según los datos de extrapolación anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `koreashin/sisa-vs-transformer-50m` (SISA) | 50,9M | 2.048 en entrenamiento; evaluado hasta 65.536 | q·k sin posicional + termino de espacio de estados + puerta de olvido | Apache 2.0 | Hugging Face, codigo en GitHub |
| `koreashin/sisa-vs-transformer-50m` (Transformer) | 50,9M | 2.048 en entrenamiento; se degrada mas alla | q·k con RoPE | Apache 2.0 | Hugging Face |
| GPT-2 small (referencia de la misma escala) | 124M | 1.024 | Transformer con posicional aprendido | MIT | Hugging Face |
| Modelos de 50M comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos de 50M de la misma categoría (decoder-only con atención alternativa para extrapolación de longitud) con los que comparar parámetros, contexto, rendimiento y licencia. La comparación más directa disponible es la que el propio repositorio ofrece entre sus dos variantes, que comparten receta, datos y semillas y difieren solo en la subcapa de atención.

## Limitaciones y advertencias

- Escala muy reducida: 50M de parámetros y 10.000 millones de tokens de entrenamiento producen métricas zero-shot cercanas al azar en LAMBADA (16,95 %), HellaSwag (27,32 %) y ARC-Easy (41,74 %); no es un modelo utilizable para generación de texto abierta de calidad.
- Sesgos: el entrenamiento usa únicamente FineWeb-Edu en inglés, por lo que hereda los sesgos de ese corpus y no cubre otros idiomas; no se documenta ningún análisis de sesgo específico.
- Riesgo de alucinación: alto en términos relativos, dado que el modelo apenas tiene conocimiento factual a esta escala; cualquier salida debe tratarse como no fiable.
- Limitaciones de contexto: el Transformer con RoPE se degrada gravemente más allá de 2.048 tokens (entropía cruzada de 6,7251 a 16.384 tokens frente a 3,2766 a 2.048). SISA extrapola mejor en pérdida, pero la recuperación de passkey cae de 0,634 a 2.048 tokens a 0,006 a 16.384 tokens, de modo que la ventana efectiva de recuperación de información sigue siendo corta.
- Limitaciones de idioma: solo inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo no está pensado para producción.
- Caveat de producción: la variante SISA requiere el paquete `sisa` (PyTorch ≥ 2.7) y, para aceleración, kernels Triton en GPU NVIDIA con compute capability ≥ 8.0; no hay integración documentada con servidores de inferencia estándar como vLLM, TGI o llama.cpp.
- El autor advierte explícitamente de que las diferencias inferiores a un punto en las tareas de opción múltiple quedan dentro del ruido entre semillas, por lo que no deben interpretarse como mejoras significativas.
- El repositorio publica checkpoints finales en fp32 sin estado del optimizador; no se ofrecen versiones cuantizadas ni checkpoints intermedios.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/koreashin/sisa-vs-transformer-50m
- Paper SISA (arXiv): https://arxiv.org/abs/2606.02332
- Repositorio de codigo, kernels Triton y referencia en PyTorch: https://github.com/tlstngud/sisa
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Tokenizador: https://huggingface.co/EleutherAI/gpt-neox-20b
