# ecogpt/humanizer-mini-14b-FP8

## Resumen

EcoHuman Mini 14B (FP8 Dynamic) es un modelo de generacion de texto especializado en reescritura o "humanizacion" de borradores: recibe un texto generado por IA y devuelve una reescritura con voz humana manteniendo hechos, numeros, citas y estructura. Lo desarrolla EcoGPT (empresa con chat propio en ecogpt.com) con destilacion de EcoHuman-1 (122,6B) sobre Qwen/Qwen3-14B, segun la model card obra de Karsten Palmer (@karsten-ml).

Tiene 14.768.307.200 parametros densos, arquitectura Qwen3 y se distribuye cuantizado en FP8 dinamico mediante compressed-tensors (repo de 17,7 GB, safetensors). Usa una plantilla ChatML directa sin bloques de razonamiento (etiquetas think ausentes), de modo que la reescritura se emite de una sola pasada (`K=1`) sin fase de pensamiento previa, lo que simplifica el despliegue en vLLM, llama.cpp, Ollama, LM Studio y MLX.

Su relevancia actual es de nicho pero concreta: frente a la alternativa de usar un modelo generalista de 100B+ para reescribir texto, esta version de 14B ofrece un equilibrio razonable entre calidad de reescritura y coste de inferencia, con evaluacion publicada sobre 64 borradores retenidos y una familia completa de variantes (9B, 14B, 27B en FP8, GGUF y MLX).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (base: Qwen/Qwen3-14B), con cuantizacion FP8 dinamica (compressed-tensors) |
| Parametros totales | 14.768.307.200 (14,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con vLLM (`--max-model-len 4096`); el modelo base Qwen3-14B soporta ventanas mayores, pero no se documenta en esta ficha un maximo certificado para la variante humanizer |
| Tipos de cuantizacion | FP8 dinamico (este repo); la familia incluye tambien GGUF, MLX 8-bit y MLX 4-bit en repos hermanos |
| Idiomas soportados | Ingles (`en`); la instruccion certificada pide mantener el idioma del borrador, pero no hay evaluacion publicada en otros idiomas |
| Licencia | `other` con `license_name: mrl` (archivo LICENSE en el repo); terminos no detallados en la informacion disponible |
| Formato de pesos | safetensors (compressed-tensors FP8); variantes GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.768.307.200 parametros, y se obtiene por destilacion de EcoHuman-1 (122,6B) sobre esa base. El autor describe el proceso como "one-shot writing humanizer distilled", es decir, una destilacion orientada a una tarea unica: reescribir un borrador de IA en una sola pasada, sin bucle de razonamiento. No se informa del numero de tokens de entrenamiento, de la composicion del dataset de destilacion ni de si hubo RLHF o DPO; tampoco se detalla si la destilacion fue de logits, de preferencias o de salidas de texto. Todo ello queda como "no disponible".

La innovacion practica no esta en la arquitectura, que es Qwen3 sin cambios estructurales, sino en el empaquetado: cuantizacion FP8 dinamica con compressed-tensors (repo de 17,7 GB para 14,8B parametros) y una plantilla ChatML sin etiquetas think que aplica automaticamente la instruccion certificada de reescritura, de modo que el usuario solo pega el borrador. La model card recomienda un prompt de reescritura con restricciones explicitas de fidelidad (preservar hechos, nombres, numeros, fechas, citas, URL, encabezados y estructura de parrafos) y unos parametros de muestreo concretos: `temperature=0.95`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.08`, con tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Reescritura con voz humana de borradores generados por IA (memos, correos, ensayos, prosa academica, explicaciones tecnicas) en una sola pasada.
- Preservacion de fidelidad mecanica: mantenimiento de numeros, fechas, nombres propios, citas directas, URL y placeholders, con ratio de longitud cercano a 1 (0,978x mediano).
- Mantenimiento de estructura: mismo numero de parrafos, items numerados o con vinetas y encabezados de seccion.
- Generacion de texto pura (`text-generation`) con plantilla ChatML sin etiquetas think, orientada a baja latencia.
- Multilingue: solo se certifica ingles; la instruccion pide respetar el idioma del borrador, pero no hay evaluacion publicada en castellano u otros idiomas.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso; el modelo esta entrenado para una tarea de reescritura unica.

## Casos de uso

- Humanizacion de correos y memorandos internos: se pega el borrador generado por otro modelo y se obtiene una version con registro natural, preservando cifras, nombres y fechas gracias a los controles de fidelidad mecanica (71,9% en la evaluacion del autor).
- Adecuacion de prosa academica de estudiantes: reescribe parrafos manteniendo citas directas, encabezados y estructura de secciones, util como paso de post-procesado antes de revision manual.
- Post-procesado de salidas de un LLM en un pipeline editorial: el modelo actua como ultima capa de estilo sobre textos generados, con 4096 tokens de contexto suficiente para articulos cortos o secciones.
- Generacion de explicaciones tecnicas con tono divulgativo: reescribe documentacion excesivamente formal manteniendo URL, placeholders y numeros de version.
- Integracion en una aplicacion de escritura asistida (modo "voz personal"): al usar la plantilla ChatML embebida, la aplicacion puede enviar solo el borrador y devolver timestamps o streaming directo desde vLLM.
- Servicio de reescritura on-premise en equipos de 12-16 GB de VRAM: al caber en una GPU de consumo en FP8 y disponer de variantes GGUF y MLX, permite desplegar la funcion sin exponer los borradores a APIs externas.
- Evaluacion automatica en calidad editorial: combinando el modelo con el detector `ecogpt/dualdet-v3-9b` que recomienda el autor, puede montarse un pipeline que mida derivas antes y despues de la reescritura, si bien ese detector es un sustituto calibrado, no la API de un tercero.

## Benchmarks y rendimiento

Evaluacion publicada por el autor sobre 64 borradores de IA retenidos (suite disjunta), una pasada (`K=1`), puntuada con `ecogpt/dualdet-v3-9b`, un sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API de terceros), mas comprobaciones mecanicas automaticas:

| Modelo | EcoSlop GZ5 Pass | EcoSlop PG41 Pass | EcoSlop Joint Pass | Fidelidad mecanica | Estricto (Joint + mech.) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Teacher EcoHuman-1-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| **Mini 14B (FP8 Dynamic)** | **22/64 (34,4%)** | **43/64 (67,2%)** | **22/64 (34,4%)** | **71,9%** | **23,4%** | 0,978x | 0,936 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Tampoco hay comparativa publicada contra otros humanizadores de terceros.

## Requisitos de hardware

- VRAM estimada: en FP8 dinamico los pesos ocupan en torno a 15 GB (14,8B parametros a 1 byte), mas cache KV; el repo ocupa 17,7 GB en disco. El autor indica que la variante de 14B funciona en 12-16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para produccion con vLLM y `--max-model-len 4096`; en consumo, una RTX 4090 (24 GB) queda holgada; una GPU de 16 GB (RTX 4060 Ti 16 GB o similar) es el minimo razonable en FP8.
- En Apple Silicon: 16 GB de memoria unificada con la variante `humanizer-mini-14b-MLX-4bit` (8,32 GB de pesos); 24-32 GB con la `MLX-8bit` (15,70 GB). Se recomienda `mlx >= 0.33.0` y `mlx-lm >= 0.32.2`.
- Opciones de despliegue: vLLM (`vllm serve ecogpt/humanizer-mini-14b-FP8 --max-model-len 4096 --enable-prefix-caching`), llama.cpp y Ollama a traves de la variante GGUF, LM Studio (con GGUF) y MLX en Mac mediante `mlx_lm.generate`.
- Latencia y throughput: no se publican cifras para esta variante FP8. La model card solo recoge un dato de la hermanita 9B en MLX 4-bit: 48,8 tok/s en un M5 Pro con 5,5 GB de pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman Mini 14B FP8 (este modelo) | 14,8B densos | 4096 tokens (despliegue recomendado) | Joint 34,4% en 64 borradores; fidelidad mech. 71,9% | `other` / `mrl` | Hugging Face (`ecogpt/humanizer-mini-14b-FP8`) y variantes GGUF/MLX |
| EcoHuman-1-FP8 (teacher) | 122,6B densos | No disponible | Joint 48,4%; 81,2% en EcoSlop PG41 | No disponible | Hugging Face (`ecogpt/humanizer-v195b`) |
| EcoHuman Mini 9B | 9B aprox. (no disponible exacto) | No disponible | No disponible | No disponible | Hugging Face (`ecogpt/humanizer-mini-9b`, variantes FP8/GGUF/MLX) |
| Qwen/Qwen3-14B (base) | 14,8B densos | No disponible en esta ficha | No disponible en esta ficha | Licencia de Qwen3 (no detallada aqui) | Hugging Face |

No hay datos publicados que comparen este modelo con humanizadores de otros proveedores; la unica comparativa disponible es interna a la familia EcoHuman.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos del modelo; al derivar de Qwen3-14B, hereda los del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: bajo por diseno (la instruccion prohibe anadir conocimiento externo), pero no nulo; la fidelidad mecanica medida es del 71,9%, lo que implica que cerca de un 28% de los borradores presentan alguna perdida o alteracion detectada por comprobaciones automaticas.
- Evaluacion no independiente: las puntuaciones de EcoSlop provienen de un detector calibrado propio (`dualdet-v3-9b`), no de GPTZero ni Pangram en vivo; los numeros no son comparables con API de terceros.
- Cobertura linguistica: solo ingles certificado; en castellano no hay evaluacion, y el propio prompt pide mantener el idioma del borrador sin garantia empirica.
- Contexto limitado: el ejemplo de despliegue fija 4096 tokens; documentos muy largos no caben sin trocear y podrian perder coherencia.
- Licencia: `other` con identificador `mrl`, cuya condiciones comerciales no se detallan en la informacion disponible; hay que revisar el archivo LICENSE del repositorio antes de uso en produccion.
- Uso etico: la finalidad es la reescritura de estilo; su aplicacion para eludir detectores de IA puede tener implicaciones de integridad academica o editorial y debe valorarse en el contexto de uso.
- Familia en expansion: el README cortado en la informacion proporcionada menciona una variante de 27B; las referencias a modelos no presentes en este repo no deben asumirse estables.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ecogpt/humanizer-mini-14b-FP8
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Teacher EcoHuman-1: https://huggingface.co/ecogpt/humanizer-v195b
- Detector recomendado: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes de la familia: `ecogpt/humanizer-mini-9b`, `ecogpt/humanizer-mini-14b`, `ecogpt/humanizer-mini-14b-GGUF`, `ecogpt/humanizer-mini-14b-MLX-4bit`, `ecogpt/humanizer-mini-14b-MLX-8bit`, `ecogpt/humanizer-mini-27b-MLX-4bit`, `ecogpt/humanizer-mini-27b-MLX-8bit`, `ecogpt/humanizer-v195b-MLX-3bit` (prefijo `https://huggingface.co/`)
- Autor del modelo: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- EcoGPT en frances: https://ecogpt.com/fr
- ecogpt.co: https://www.ecogpt.co/
- About de ecogpt.co: https://www.ecogpt.co/about
- Pull request de MLX citado en la model card: https://github.com/ml-explore/mlx/pull/5214
