# kavin251/850M-Looped

## Resumen

850M-Looped es un transformer de profundidad recurrente (looped transformer) de 849,3 millones de parámetros únicos, desarrollado por el usuario kavin251 y publicado en Hugging Face bajo licencia Apache 2.0. En lugar de una pila fija de capas, el modelo utiliza un núcleo de 4 bloques con pesos compartidos que se itera R veces en el espacio latente entre un preludio de 2 bloques y una coda de 2 bloques, lo que permite variar la profundidad efectiva (de 8 a 68 o más capas) en tiempo de inferencia con un único conjunto de pesos.

El modelo se entrenó desde cero sobre 21,85 mil millones de tokens mediante un pipeline de preentrenamiento multi-etapa, extensión de contexto, SFT y GRPO (400 pasos). Incorpora adaptadores LoRA por bucle (hasta 8 bucles, rango 16), una puerta de detención aprendida y compartición de KV cada 2 intervalos. Su relevancia radica en demostrar escalado de cómputo en tiempo de prueba (test-time compute) en un modelo sub-1B: aumentar la recurrencia de R=1 a R=8 produce una ganancia estadísticamente significativa de +4,78 puntos porcentuales en ARC-Challenge.

Es un modelo de investigación, orientado a texto en inglés, con contexto soportado de 8.192 tokens y tokenizador SmolLM2 (49.152 tokens de vocabulario). Su rendimiento en tareas de conocimiento amplio y código es limitado, pero sirve como banco de pruebas para arquitecturas recurrentes y estrategias de profundidad adaptativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrent-Depth Transformer (2 Prelude + R × 4 Core + 2 Coda) |
| Parametros totales | 849,3M únicos (987,7M con tensores atados) + adaptadores LoRA por bucle |
| Parametros activos | No es MoE; profundidad efectiva variable de 8 a 68+ capas según R |
| Longitud de contexto | 8.192 tokens soportados (evaluado a 2.048 con RoPE nativo) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, bfloat16, 1,74 GB) |

Detalles adicionales de arquitectura: `d_model=2816`, SwiGLU con `d_ff=7936`, GQA con 44 cabezas Q y 11 KV, Sandwich RMSNorm, RoPE con `θ=50.000` y `rope_factor=4.0`, adaptadores LoRA por bucle (`max_loops=8`, `rank=16`, `alpha=32`), `halting_gate` aprendida y `kv_share_interval=2`.

## Arquitectura y entrenamiento

La arquitectura es un transformer de profundidad recurrente con pesos compartidos en el núcleo: un preludio de 2 bloques, un núcleo de 4 bloques que se itera R veces y una coda de 2 bloques. Cada iteración del núcleo aplica adaptadores LoRA específicos por bucle, lo que introduce especialización por profundidad sin multiplicar el número de parámetros base. La puerta de detención aprendida (`halting_gate`) permite decidir cuándo dejar de iterar, y `kv_share_interval=2` reduce el coste de memoria de la caché KV compartiendo claves y valores entre iteraciones consecutivas.

El entrenamiento total abarca 21,85 mil millones de tokens distribuidos en cinco fases: preentrenamiento fundacional, fase de annealing, extensión de contexto a 8K, SFT y 400 pasos de GRPO (optimización de política con recompensas, orientada a razonamiento). El tokenizador es SmolLM2 con 49.152 entradas de vocabulario y el formato de chat es `chatml-v1`. No se detalla la composición exacta del dataset ni si hubo DPO adicional.

## Capacidades

- Generación de texto en inglés con formato ChatML.
- Razonamiento de sentido común (PIQA, HellaSwag, ARC, OpenBookQA) con rendimiento moderado.
- Razonamiento matemático básico (GSM8K, MATH-500) con resultados limitados.
- Generación de código (HumanEval) con rendimiento bajo, especialmente en especificaciones largas.
- Seguimiento de instrucciones (IFEval) con precisión estricta del 18,48%.
- Escalado de cómputo en tiempo de prueba: la profundidad de recurrencia R es configurable (4, 6, 8, 16, 24), permitiendo más capas efectivas a cambio de más cómputo.
- Soporte de contexto de hasta 8.192 tokens (entrenado con extensión a 8K).
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de pensamiento explícito documentados.

## Casos de uso

- Investigación en arquitecturas recurrentes: el modelo permite experimentar con profundidad adaptativa en tiempo de inferencia sin reentrenar, variando R entre 1 y 16 para medir el impacto en precisión y latencia en tareas como ARC-Challenge.
- Evaluación de test-time compute en entornos con recursos limitados: con 849M de parámetros únicos, se puede desplegar en una GPU de consumo (por ejemplo, Apple M3 Max a 27,9 tok/s con R=8) para estudiar el compromiso entre profundidad y velocidad.
- Prototipado de pipelines de razonamiento con profundidad configurable: integrar el modelo en un banco de pruebas donde se ajuste R según la dificultad de la consulta, usando R=4 para consultas simples y R=8 o 16 para tareas de razonamiento.
- Generación de texto en inglés para tareas de baja exigencia factual: resúmenes breves, reformulación o generación de borradores donde el conocimiento enciclopédico no sea crítico, dado el 25,32% en MMLU 5-shot.
- Educación e investigación sobre SFT y GRPO: el checkpoint `grpo_final.pt` y el paquete de inferencia `training20b/` sirven como referencia reproducible para estudiar el efecto de GRPO en modelos pequeños.
- Benchmarking de eficiencia de memoria: la compartición de KV (`kv_share_interval=2`) y los adaptadores LoRA por bucle permiten medir el ahorro de VRAM frente a un transformer denso de profundidad equivalente (36 capas efectivas con R=8).
- Evaluación de seguimiento de instrucciones en modelos pequeños: útil como línea base para comparar técnicas de alineación en modelos sub-1B con IFEval estricto (18,48%).

## Benchmarks y rendimiento

Resultados sobre `grpo_final.pt` en splits oficiales completos, NVIDIA L4, bfloat16, contexto 2.048, temperatura 0,0, R=8:

| Categoria | Benchmark | Tamano split | Puntuacion (R=8) | IC 95% | Aciertos / Total |
|---|---|---|---|---|---|
| Codigo | HumanEval (Pass@1, ChatML) | 164 | 18,90% | ±6,68% | 31 / 164 |
| Matematicas | GSM8K (Exact Match, ChatML) | 1.319 | 16,91% | ±2,12% | 223 / 1.319 |
| Matematicas | MATH-500 (Boxed Match, ChatML) | 500 | 9,60% | ±2,90% | 48 / 500 |
| Instrucciones | IFEval (strict / loose) | 541 | 18,48% / 19,78% | ±3,5% | 100 / 107 de 541 |
| Razonamiento | PIQA (length-norm) | 1.838 | 68,34% | ±2,16% | 1.256 / 1.838 |
| Razonamiento | HellaSwag (length-norm) | 10.042 | 44,47% | ±0,97% | 4.466 / 10.042 |
| Razonamiento | ARC-Challenge (length-norm) | 1.172 | 31,83% | ±2,72% | 373 / 1.172 |
| Razonamiento | ARC-Easy (length-norm / raw) | 2.376 | 52,53% (raw 56,40%) | ±2,01% | 1.248 / 2.376 |
| Razonamiento | OpenBookQA (length-norm) | 500 | 35,20% | ±4,28% | 176 / 500 |
| Conocimiento | MMLU (5-shot, 57 materias) | 14.042 | 25,32% | ±0,73% | 3.556 / 14.042 |

Escalado de profundidad en ARC-Challenge completo (N=1.172):

| Recurrencia (R) | Capas efectivas | Raw Acc | Length-Norm Acc (IC 95%) |
|---|---|---|---|
| R=1 | 8 | 22,53% | 27,05% ± 2,62% (317/1.172) |
| R=2 | 12 | 24,49% | 26,88% ± 2,61% (315/1.172) |
| R=4 | 20 | 28,67% | 31,06% ± 2,71% (364/1.172) |
| R=6 | 28 | 29,44% | 31,31% ± 2,71% (367/1.172) |
| R=8 | 36 | 29,18% | 31,83% ± 2,72% (373/1.172) |
| R=16 | 68 | 29,61% | 31,66% ± 2,72% (371/1.172) |

Velocidad de inferencia en flujo único (bfloat16, `kv_share_interval=2`):

| Recurrencia (R) | Capas efectivas | Apple M3 Max (mps) | NVIDIA L4 (cuda) |
|---|---|---|---|
| R=4 | 20 | 48,9 tok/s | 31,9 tok/s |
| R=6 | 28 | 35,1 tok/s | 22,9 tok/s |
| R=8 | 36 | 27,9 tok/s | 17,8 tok/s |
| R=16 | 68 | 15,1 tok/s | 9,5 tok/s |

Desglose adicional: en IFEval, la precisión estricta/loose a nivel de instrucción es 28,06% / 30,58% (834 instrucciones). En MATH-500, la precisión es 18,6% (nivel 1), 21,1% (nivel 2) y 14,3% (nivel 3), cayendo a ~2,3% en niveles de competición 4-5. En HumanEval, resuelve el 45,3% (29/64) de las especificaciones cortas (0..63) y el 2,0% (2/100) de las especificaciones largas con múltiples restricciones (64..163).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 1,74 GB; con caché KV y overhead de inferencia, se estima un uso de 3-5 GB según longitud de contexto y R.
- GPU recomendadas: NVIDIA L4 (evaluado, 17,8 tok/s con R=8), Apple M3 Max vía MPS (27,9 tok/s con R=8). No hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de pesos (1,74 GB en bfloat16); no se han publicado mediciones específicas en RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: el repositorio incluye un paquete de inferencia PyTorch mínimo (`training20b/`) con la clase `Generator`, que soporta dispositivos `cuda`, `mps` y `cpu`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es `.pt` y la arquitectura es personalizada.
- Latencia y throughput: ver tabla de velocidad de inferencia en la sección de benchmarks (9,5 a 31,9 tok/s en L4; 15,1 a 48,9 tok/s en M3 Max según R).

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la misma categoría en la información disponible. Como referencia de tamaño (sub-1B), se puede comparar con modelos densos de ~850M parámetros, aunque no hay datos de rendimiento cruzados en la model card:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 850M-Looped | 849,3M únicos | 8.192 | Apache 2.0 | Hugging Face (kavin251) | Transformer recurrente, profundidad variable |
| Alternativas sub-1B | No disponible | No disponible | No disponible | No disponible | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Entrenado con solo 21,85B tokens, órdenes de magnitud menos datos que modelos sub-1B de múltiples billones de tokens; el conocimiento enciclopédico es limitado (25,32% en MMLU 5-shot).
- Riesgo alto de alucinación en tareas de conocimiento factual y generación de código con especificaciones largas (2,0% en HumanEval para especificaciones 64..163).
- Seguimiento de instrucciones estricto bajo (18,48% en IFEval strict).
- Solo soporta inglés; no hay datos de rendimiento multilingüe.
- Contexto máximo de 8.192 tokens; las evaluaciones se realizaron a 2.048, por lo que el rendimiento a 8K no está verificado en benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es de investigación y no está validado para producción.
- La arquitectura personalizada (transformer recurrente con LoRA por bucle) no es compatible con frameworks de inferencia estándar como vLLM o llama.cpp; requiere el paquete `training20b/` incluido en el repositorio.
- El escalado de profundidad se satura en R=8 (los adaptadores LoRA se limitan a `max_loops=8`); R=16 no mejora la precisión length-normalized en ARC-Challenge (31,66% frente a 31,83%).
- No dispone de tool calling, capacidades de agente, visión ni audio.
- No se documentan sesgos específicos, pero al entrenarse solo en inglés y con datos limitados, es probable que herede sesgos de su corpus de entrenamiento (no detallado).

## Enlaces

- Hugging Face: https://huggingface.co/kavin251/850M-Looped
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
