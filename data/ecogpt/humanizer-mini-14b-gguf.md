# ecogpt/humanizer-mini-14b-GGUF

## Resumen

EcoGPT Humanizer Mini 14B GGUF imatrix es un modelo de generacion de texto especializado en reescritura ("humanizacion") de borradores con voz de escritura natural. Lo desarrolla Karsten Palmer junto con EcoGPT, y se obtiene por destilacion del modelo docente EcoGPT Humanizer v195b (122.6B, derivado de Mistral-Large-Instruct-2411) sobre la arquitectura base Qwen/Qwen3-14B (14.768.307.200 parametros, densa). El objetivo es ofrecer una alternativa autocontenida de 14B que ejecute la tarea de reescritura en un solo paso, sin bloques de razonamiento, en entornos de inferencia locales.

La relevancia del modelo radica en su empaquetado GGUF con cuantizacion guiada por matriz de importancia (imatrix) y en la publicacion de una evaluacion propia con un detector calibrado (DualDet-v3-9b) y comprobaciones mecanicas de fidelidad. El repositorio ocupa 55.5 GB e incluye cinco cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS), con la variante Q4_K_M de 8.38 GiB como opcion de compromiso para GPU de consumo.

El modelo esta orientado exclusivamente al ingles y su licencia efectiva es la Mistral AI Research License (MRL-0.1), no comercial, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (no MoE) |
| Parametros totales | 14.768.307.200 (14.8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (los ejemplos de uso configuran `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS (Q3_K_M excluida tras la puerta de calidad) |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), no comercial / solo investigacion |
| Formato de pesos | GGUF (con matriz de importancia `imatrix.dat`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.8B parametros con licencia Apache 2.0, y se destila desde EcoGPT Humanizer v195b, un modelo docente de 122.6B derivado de Mistral-Large-Instruct-2411. La destilacion se orienta a una tarea concreta: reescritura de un borrador en un unico paso conservando voz, registro, estructura de parrafos, hechos, nombres propios, cifras, fechas, citas y encabezados. El modelo utiliza una plantilla ChatML directa sin etiquetas think, de modo que genera la reescritura de forma inmediata.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el proceso de cuantizacion GGUF guiado por una matriz de importancia especifica del dominio, acompanado de una "puerta de humo" (smoke gate) sobre 16 documentos con DualDet-v3 para descartar cuantizaciones que degradan la calidad (se excluyo Q3_K_M). El docente v195b emplea FP8 como formato de referencia, y el modelo se distribuye tambien en variantes FP8 y MLX de 8 y 4 bits dentro de la familia.

## Capacidades

- Reescritura de texto en un solo paso ("one-shot") con preservacion de voz, registro y punto de vista.
- Conservacion de estructura: parrafos, listas numeradas y con vinetas, encabezados de memo o seccion.
- Retencion de hechos, nombres propios, numeros, fechas, citas directas, URL y marcadores de posicion.
- Control de longitud cercano al original (ratio de longitud mediano de 0.95x en la evaluacion del autor).
- Generacion de texto conversacional mediante plantilla ChatML sin etiquetas think.
- Compatibilidad con endpoints y motores de inferencia estandar (vLLM, llama.cpp, Ollama, LM Studio, MLX).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe la instruccion y el borrador en un unico mensaje de usuario y devuelve una version con voz humana, conservando encabezados, cifras y fechas, lo que lo hace adecuado para equipos que quieren homogeneizar el tono de comunicaciones sin perder datos criticos.
- Edicion de prosa academica de estudiantes: con la instruccion de mantener estructura de parrafos y citas verbatim, sirve para revisar ensayos y trabajos donde la fidelidad factual es obligatoria.
- Explicaciones tecnicas y documentacion: el modelo preserva URL, marcadores de posicion y terminos propios, por lo que puede usarse para suavizar el estilo de guias y notas tecnicas antes de publicarlas.
- Procesamiento por lotes en local: al no requerir bloques de razonamiento y caber en GPU de consumo con Q4_K_M (8.38 GiB), permite reescribir conjuntos de documentos en estaciones de trabajo sin depender de APIs externas.
- Evaluacion de pipelines de deteccion de texto IA: el autor publica metricas frente a un detector calibrado (DualDet-v3-9b), de modo que el modelo puede emplearse como referencia en experimentos de robustez de detectores, siempre dentro del marco de investigacion que permite la licencia.
- Prototipado de asistentes de escritura en ingles: integrado via Ollama o llama-server con los parametros de muestreo recomendados (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08), sirve para validar flujos de reescritura antes de invertir en modelos mayores.
- Comparacion de cuantizaciones: las cinco variantes GGUF con metricas de smoke gate permiten estudiar el impacto de la cuantizacion en una tarea generativa concreta, un caso de uso util para investigadores de eficiencia de inferencia.

## Benchmarks y rendimiento

Evaluacion del autor sobre 64 borradores IA estrictamente disjuntos en una pasada (K=1), puntuados con ecogpt/dualdet-v3-9b (sustituto calibrado de GPTZero 5.0b y Pangram 4.1, no puntuaciones de API en vivo) y comprobaciones mecanicas de fidelidad:

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Mech Fidelity | Strict (Joint + Mech) | Median Len Ratio | Number Retention |
|---|---:|---:|---:|---:|---:|---:|---:|
| Docente v195b-FP8 (122.6B) | 31/64 (48.4%) | 52/64 (81.2%) | 31/64 (48.4%) | 53.1% | 20.3% | 0.956x | 0.889 |
| Mini 14B (GGUF imatrix) | 24/64 (37.5%) | 44/64 (68.8%) | 24/64 (37.5%) | 75.0% | 28.1% | 0.95x | 0.936 |

Rendimiento por cuantizacion en la puerta de humo de 16 documentos:

| Quant | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Mech Fidelity | Loops/Bad |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 14.62 GiB | 9/16 | 11/16 | 9/16 | 37.5% | 0 |
| Q6_K | 11.29 GiB | 5/16 | 9/16 | 5/16 | 56.2% | 0 |
| Q5_K_M | 9.79 GiB | 6/16 | 9/16 | 6/16 | 43.8% | 0 |
| Q4_K_M | 8.38 GiB | 4/16 | 11/16 | 4/16 | 31.2% | 0 |
| IQ4_XS | 7.55 GiB | 3/16 | 8/16 | 3/16 | 50.0% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB con Q4_K_M (8.38 GiB de pesos), 10-11 GB con Q5_K_M (9.79 GiB), 12 GB con Q6_K (11.29 GiB) y 15-16 GB con Q8_0 (14.62 GiB); IQ4_XS ocupa 7.55 GiB.
- El autor indica que la familia de 14B esta pensada para ejecutarse en 12-16 GB de VRAM o en Mac de 16-24 GB de memoria unificada.
- GPU de consumo: cabe en RTX 4080/4090 (16-24 GB) con Q6_K o Q8_0 y en tarjetas de 12 GB con Q4_K_M o Q5_K_M; no se especifican modelos concretos de GPU en la informacion disponible.
- GPU de datacenter: no se documentan requisitos ni rendimiento especifico en A100, H100 u otras.
- Opciones de despliegue: llama.cpp (`llama-server -hf ecogpt/humanizer-mini-14b-GGUF:Q4_K_M -c 4096`), Ollama (`ollama run hf.co/ecogpt/humanizer-mini-14b-GGUF:Q4_K_M`), LM Studio, MLX (variantes propias de la familia) y vLLM segun la model card.
- Parametros de muestreo recomendados: temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08, tokens de parada `<|im_end|>` y `<|endoftext|>`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 14B (este) | 14.8B denso | No disponible | Joint 37.5% en 64 docs; Strict 28.1% | MRL-0.1 (no comercial) | GGUF, FP8, MLX |
| EcoGPT Humanizer v195b (docente) | 122.6B | No disponible | Joint 48.4% en 64 docs; Strict 20.3% | MRL-0.1 (no comercial) | NVFP4 |
| EcoGPT Humanizer Mini 9B | 9B (no confirmado en detalle) | No disponible | No disponible | No disponible | GGUF, FP8, MLX |
| EcoGPT Humanizer Mini 27B | 27B (no confirmado en detalle) | No disponible | No disponible | No disponible | GGUF, FP8, MLX |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial: los pesos y las salidas estan sujetos a la Mistral AI Research License (MRL-0.1), ya que el docente deriva de Mistral-Large-Instruct-2411; el uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Solo ingles: el modelo esta entrenado y etiquetado unicamente para ingles; no hay garantia de calidad en otros idiomas pese a que el prompt pide mantener el idioma original.
- Riesgo de alucinacion y omision: aunque la instruccion exige no inventar detalles, es un modelo generativo y puede alterar hechos, cifras o citas; las metricas de retencion de numeros son del 0.936 y la fidelidad mecanica del 75.0%, no del 100%.
- Degradacion con cuantizacion agresiva: la puerta de humo muestra caida de calidad en Q4_K_M (4/16 joint) e IQ4_XS (3/16 joint) frente a Q8_0 (9/16); Q3_K_M se excluyo por degradacion.
- Evaluacion no independiente: las metricas proceden del propio autor y usan un detector sustituto calibrado, no APIs de terceros en vivo, por lo que no equivalen a puntuaciones de GPTZero o Pangram reales.
- Contexto no documentado: no se especifica la longitud de contexto nativa; los ejemplos usan 4096 tokens, lo que limita el procesamiento de documentos largos.
- Adopcion muy baja: 49 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- Sin soporte documentado de tool calling, agentes ni vision, por lo que no debe emplearse fuera de su tarea de reescritura.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo docente: https://huggingface.co/ecogpt/humanizer-v195b
- Detector DualDet-v3-9b: https://huggingface.co/ecogpt/dualdet-v3-9b
- Familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Familia Mini 14B (pesos completos): https://huggingface.co/ecogpt/humanizer-mini-14b
- Familia Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Flagship 122.6B NVFP4: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- EcoGPT Study: https://ecogpt.com/study
- EcoGPT.co: https://www.ecogpt.co/
- Licencia Mistral AI: https://mistral.ai/contact/
