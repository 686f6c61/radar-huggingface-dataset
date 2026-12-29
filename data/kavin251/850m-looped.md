# kavin251/850M-Looped

## Resumen

850M-Looped es un transformer de profundidad recurrente (looped transformer) de 849,3 millones de parámetros únicos, desarrollado por el usuario kavin251 y publicado en Hugging Face bajo licencia Apache 2.0. En lugar de apilar un número fijo de capas, el modelo utiliza un núcleo de 4 bloques con pesos compartidos que itera R veces en espacio latente, intercalado entre un preludio de 2 bloques y una coda de 2 bloques. Esto permite escalar el cómputo en tiempo de inferencia de forma variable: con R=1 el modelo opera como un transformer de 8 capas efectivas y con R=16 llega a 68 capas efectivas, todo con un único conjunto de pesos.

El modelo se ha entrenado desde cero con 21,85 mil millones de tokens en un pipeline de múltiples etapas que combina preentrenamiento, extensión de contexto hasta 8.192 tokens, ajuste supervisado (SFT) y una fase final de GRPO de 400 pasos. Su relevancia actual reside en que es un ejemplo práctico y reproducible de arquitectura looped con adaptadores LoRA por bucle y una compuerta de detención aprendida, orientada a explorar el escalado de cómputo en tiempo de prueba en modelos de tamaño reducido.

Con solo 849 millones de parámetros, su rendimiento en benchmarks es modesto (MMLU 25,32 %, GSM8K 16,91 %, HumanEval 18,90 %), por lo que debe entenderse como una pieza de investigación sobre recurrencia y cómputo adaptativo más que como un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de profundidad recurrente: 2 bloques de preludio + R x 4 bloques de núcleo con pesos compartidos + 2 bloques de coda |
| Parametros totales | 849,3 M únicos (987,7 M en tensores con pesos atados) más adaptadores LoRA por bucle |
| Parametros activos | No es MoE; el número de parámetros activos equivale al total (los pesos del núcleo se reutilizan en cada iteración) |
| Longitud de contexto | 8.192 tokens (soportado); evaluaciones realizadas con contexto nativo de 2.048 |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; los pesos se distribuyen en bfloat16 |
| Idiomas soportados | Inglés (`en` en la model card y en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` en bfloat16 (1,74 GB, pesos atados, sin pickle); también se incluye `grpo_final.pt` |

Detalles adicionales de la arquitectura: `d_model=2816`, FFN SwiGLU con `d_ff=7936`, GQA con 44 cabezas de consulta y 11 de clave/valor, RMSNorm tipo sándwich, RoPE con `theta=50.000` y `rope_factor=4.0`. Mejoras de recurrencia: adaptadores LoRA por bucle (`max_loops=8`, `rank=16`, `alpha=32`), `halting_gate` aprendida y `kv_share_interval=2`. Tokenizador SmolLM2 con vocabulario de 49.152 y formato `chatml-v1`.

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de un transformer de profundidad recurrente. Un preludio de 2 bloques procesa la entrada y la coda de 2 bloques produce la salida; entre ambos, un núcleo de 4 bloques con pesos compartidos se ejecuta R veces. Cada iteración cuenta con su propio adaptador LoRA (hasta 8 bucles, rango 16, alpha 32), lo que permite especializar el comportamiento de cada paso sin duplicar los pesos base. Una compuerta de detención (`halting_gate`) aprendida permite que el número de iteraciones no sea fijo, y el intervalo de compartición de KV (`kv_share_interval=2`) reduce el coste de la caché durante la inferencia.

Con respecto al entrenamiento, el modelo acumula 21,85 mil millones de tokens repartidos en cinco etapas: preentrenamiento base, etapa de annealing, extensión de contexto a 8.192, ajuste supervisado y una fase final de GRPO de 400 pasos. No se especifica la composición exacta del dataset ni detalles del proceso de RLHF o DPO más allá del uso de GRPO en la última etapa. La innovación técnica principal es el escalado del cómputo en tiempo de prueba: el usuario puede escoger la profundidad de recurrencia en cada petición, obteniendo más capas efectivas a costa de latencia. En ARC-Challenge, pasar de R=1 a R=8 produce una ganancia estadísticamente significativa de +4,78 puntos porcentuales en precisión normalizada por longitud, que se estabiliza a partir de R=8 porque los adaptadores LoRA están limitados a `max_loops=8`.

## Capacidades

- Generación de texto en inglés con plantilla ChatML.
- Razonamiento de opción múltiple y comprensión lectora (PIQA, HellaSwag, ARC, OpenBookQA).
- Generación de código en Python: resuelve funciones cortas de HumanEval (45,3 % Pass@1 en las 90 especificaciones más cortas, 2,0 % en las 100 más largas).
- Resolución de problemas matemáticos con enunciado (GSM8K, MATH-500), con mayor precisión en niveles de dificultad 1-3.
- Seguimiento de instrucciones evaluado en IFEval (precisión estricta/relajada a nivel de instrucción del 28,06 %/30,58 %).
- Escalado de cómputo en tiempo de prueba seleccionable por petición mediante el parámetro `recurrence_depth` (R=4, 6, 8, 16).
- Compuerta de detención (`halting_gate`) para decidir el número de iteraciones de forma aprendida.
- No se documenta soporte de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre cómputo adaptativo en tiempo de prueba: permite medir en una misma familia de pesos cómo afecta el número de iteraciones (R=1 a R=16) a la precisión en tareas de razonamiento, sirviendo de banco de pruebas para técnicas como el escalado de recursión o supervisión de adaptadores por bucle.
- Evaluación académica de arquitecturas looped frente a transformers apilados: un investigador puede entrenar su propio baseline de 849 M parámetros y comparar curvas de precisión frente a capas efectivas usando los resultados publicados en ARC-Challenge como referencia.
- Despliegue en entornos con recursos muy limitados: con un solo checkpoint bfloat16 de 1,74 GB puede ejecutarse en CPU o en una GPU consumer con memoria reducida; R=4 ofrece 20 capas efectivas a 48,9 tok/s en un Apple M3 Max por MPS.
- Generación de funciones Python cortas en asistentes locales educativos: el modelo resuelve un 45,3 % de las especificaciones breves de HumanEval, lo que resulta útil como ejemplo didáctico de completado de código en un entorno sin servicios externos.
- Prototipos de asistentes conversacionales con contexto conversacional corto: la plantilla ChatML permite conversaciones multi-turno; a 8.192 tokens de contexto sirve para demostraciones de chat sobre documentos breves.
- Experimentación con GRPO y alineación: el repositorio incluye el checkpoint final tras 400 pasos de GRPO, útil para estudiar cómo este tipo de refuerzo afecta a la tasa de seguimiento de instrucciones sin recurrir a RLHF clásico.
- Benchmarking de infraestructura en GPUs L4 y Apple Silicon: los tiempos de throughput publicados (17,8 tok/s en L4 y 27,9 tok/s en M3 Max con R=8) permiten usar el modelo como referencia reproducible para medir rendimiento de kernels de recurrencia con KV compartida.

## Benchmarks y rendimiento

Evaluado en `grpo_final.pt` sobre las particiones oficiales completas, en NVIDIA L4, bfloat16, contexto nativo de 2.048, temperatura 0,0, ChatML en tareas generativas y log-verosimilitud normalizada por longitud en opción múltiple, con intervalos de confianza de Wilson al 95 %.

| Categoría | Benchmark | Tamaño | Puntuación (R=8) | IC 95 % | Aciertos / Total |
|---|---|---|---|---|---|
| Código | HumanEval Pass@1 (ChatML) | 164 | 18,90 % | ±6,68 % | 31 / 164 |
| Matemáticas | GSM8K Exact Match | 1.319 | 16,91 % | ±2,12 % | 223 / 1.319 |
| Matemáticas | MATH-500 Boxed Match | 500 | 9,60 % | ±2,90 % | 48 / 500 |
| Instrucciones | IFEval estricto / relajado | 541 | 18,48 % / 19,78 % | ±3,5 % | 100 / 107 de 541 |
| Razonamiento | PIQA (log-verosimilitud norm.) | 1.838 | 68,34 % | ±2,16 % | 1.256 / 1.838 |
| Razonamiento | HellaSwag (log-verosimilitud norm.) | 10.042 | 44,47 % | ±0,97 % | 4.466 / 10.042 |
| Razonamiento | ARC-Challenge (log-verosimilitud norm.) | 1.172 | 31,83 % | ±2,72 % | 373 / 1.172 |
| Razonamiento | ARC-Easy (norm. / bruto) | 2.376 | 52,53 % (bruto 56,40 %) | ±2,01 % | 1.248 / 2.376 |
| Razonamiento | OpenBookQA (log-verosimilitud norm.) | 500 | 35,20 % | ±4,28 % | 176 / 500 |
| Conocimiento | MMLU 5-shot (57 materias) | 14.042 | 25,32 % | ±0,73 % | 3.556 / 14.042 |

Escalado de cómputo en tiempo de prueba sobre ARC-Challenge completo (N = 1.172):

| Recurrencia (R) | Capas efectivas | Precisión bruta | Precisión norm. por longitud (IC 95 %) |
|---|---|---|---|
| R=1 | 8 | 22,53 % | 27,05 % ±2,62 % (317/1.172) |
| R=2 | 12 | 24,49 % | 26,88 % ±2,61 % (315/1.172) |
| R=4 | 20 | 28,67 % | 31,06 % ±2,71 % (364/1.172) |
| R=6 | 28 | 29,44 % | 31,31 % ±2,71 % (367/1.172) |
| R=8 | 36 | 29,18 % | 31,83 % ±2,72 % (373/1.172) |
| R=16 | 68 | 29,61 % | 31,66 % ±2,72 % (371/1.172) |

Rendimiento de inferencia en un solo stream (bfloat16, `kv_share_interval=2`):

| Recurrencia (R) | Capas efectivas | Apple M3 Max (MPS) | NVIDIA L4 (CUDA) |
|---|---|---|---|
| R=4 | 20 | 48,9 tok/s | 31,9 tok/s |
| R=6 | 28 | 35,1 tok/s | 22,9 tok/s |
| R=8 | 36 | 27,9 tok/s | 17,8 tok/s |
| R=16 | 68 | 15,1 tok/s | 9,5 tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 1,74 GB, por lo que se puede ejecutar en GPUs con 4-6 GB de memoria y en CPU. La caché KV crece con el contexto soportado (hasta 8.192 tokens) y con el número de iteraciones efectivas.
- GPU recomendadas: NVIDIA L4 (referencia oficial del autor), H100/A100 para lotes grandes; Apple Silicon (M3 Max) mediante MPS con 27,9 tok/s a R=8.
- GPU de consumo: sí, cabe en tarjetas con 6-8 GB como la RTX 3060 o la RTX 4060 en bfloat16; no hay datos publicados de rendimiento en esas tarjetas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere el código de modelo personalizado) y el paquete propio `training20b.inference.Generator` con caché KV estática en BF16 o INT8 y elección entre contexto 2.048 u 8.192. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 31,9 tok/s (R=4) y 9,5 tok/s (R=16) en NVIDIA L4, y entre 48,9 tok/s (R=4) y 15,1 tok/s (R=16) en Apple M3 Max, según las tablas del autor.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la información disponible. Como referencia por tamaño, cabe comparar de forma cualitativa con modelos de ~800-1000 M de parámetros como Qwen2.5-0.5B, SmolLM2-1.7B o Llama-3.2-1B, pero el autor no proporciona datos comparativos directos con ninguno de ellos, y los benchmarks publicados de 850M-Looped reflejan un rendimiento inferior o no directamente comparable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Comparativa directa |
|---|---|---|---|---|---|
| 850M-Looped | 849,3 M | 8.192 | Apache 2.0 | Hugging Face, weights safetensors | Modelo objeto de la ficha |
| Alternativas de ~1B (Qwen, SmolLM2, Llama) | No disponible | No disponible | No disponible | No disponible | Sin datos de comparación en la información proporcionada |

## Limitaciones y advertencias

- Rendimiento bajo en general: MMLU de 25,32 % y HellaSwag de 44,47 %, muy por debajo de lo esperado en modelos de tamaño comparable; debe tratarse como prototipo de investigación y no como modelo listo para tareas abiertas.
- Dependencia de código personalizado: requiere `trust_remote_code=True` para cargar con `transformers`, y la API `Generator` del paquete `training20b/`; el ecosistema estándar (vLLM, llama.cpp, Ollama) no está soportado de forma documentada.
- Sesgos conocidos: no se documentan análisis de sesgo ni sesgos medidos; al ser un modelo entrenado principalmente en inglés con datasets no descritos, es probable la reproducción de sesgos de dichos corpora, extremo no verificado.
- Riesgo de alucinación: alto en un modelo de este tamaño con baja precisión en MMLU, GSM8K y seguidimiento de instrucciones; no debe emplearse en tareas factuales o sensibles sin validación humana.
- Sólo inglés: los metadatos y la model card declaran únicamente `en`; no se documenta rendimiento multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; sin embargo, el código personalizado y los adaptadores LoRA son del autor y no hay garantías expresas.
- Contexto: soporta hasta 8.192 tokens, pero las evaluaciones publicadas se hicieron con contexto de 2.048; el rendimiento con el contexto ampliado no está verificado en benchmarks.
- Plafón de escalado: los adaptadores LoRA están limitados a `max_loops=8`; a partir de R=8 la ganancia de precisión se estanca, por lo que el beneficio de R=16 es marginal.
- Existencia de benchmarks parciales: en HumanEval, el 45,3 % Pass@1 corresponde únicamente a las 90 especificaciones más cortas; el agregado es 18,90 %, y el 2,0 % restante corresponde a las 100 especificaciones largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kavin251/850M-Looped
- No se han encontrado otros enlaces (papers, blogs, demos o repositorios adicionales) en la información proporcionada.
