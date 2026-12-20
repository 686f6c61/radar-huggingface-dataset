# ecogpt/humanizer-mini-9b-GGUF

## Resumen

EcoGPT Humanizer Mini 9B (GGUF imatrix) es un modelo de 9.000 millones de parametros, de arquitectura densa derivada de Qwen/Qwen3.5-9B, especializado en reescritura de textos generados por IA para que suenen a escritura humana ("humanizer"). Lo desarrolla Karsten Palmer (@karsten-ml) para EcoGPT (ecogpt.com), y se obtiene por destilacion del modelo profesor EcoGPT Humanizer v195b (122.600 millones de parametros, basado en Mistral-Large-Instruct-2411) sobre el estudiante Qwen3.5-9B.

El modelo resuelve un problema muy concreto: reescribir borradores (memorandos, correos, ensayos, prosa academica, explicaciones tecnicas) en una sola pasada, conservando hechos, numeros, fechas, citas, encabezados y estructura, pero alterando el estilo para reducir las senales que los detectores de texto IA suelen marcar. Su relevancia practica radica en que ofrece, en un tamano que cabe en 8 GB de VRAM, un rendimiento en la suite de evaluacion del autor ligeramente superior al del profesor de 122,6B en las metricas de deteccion utilizadas.

Se distribuye exclusivamente en formato GGUF con cuantizaciones generadas mediante imatrix de dominio, y usa una plantilla ChatML directa sin etiquetas think, de modo que produce la reescritura inmediatamente en vLLM, llama.cpp, Ollama, LM Studio y MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.5-9B), ajustado por destilacion desde EcoGPT Humanizer v195b |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa -c 4096) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (GGUF, con imatrix de dominio) |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL (Mistral AI Research License 0.1), uso no comercial / solo investigacion |
| Formato de pesos | GGUF (repo de 39,0 GB con todas las cuantizaciones) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de ~8,95B parametros cuya arquitectura estudiante proviene de Qwen/Qwen3.5-9B (Apache 2.0). Sobre esa base se realizo una destilacion desde el profesor EcoGPT Humanizer v195b (122,6B), derivado a su vez de mistralai/Mistral-Large-Instruct-2411, para transferir la tarea de reescritura humanizadora a un modelo mucho mas pequeno. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable es el uso de una matriz de importancia de dominio (`imatrix.dat`) para generar las cuantizaciones GGUF, calibrada especificamente para la tarea de reescritura y validada con una puerta de calidad ("smoke gate") de 16 documentos evaluados con el detector DualDet-v3. Ademas, el modelo emplea una plantilla ChatML sin etiquetas think, lo que evita la sobrecarga de razonamiento y permite reescrituras de una sola pasada con latencia baja. El autor recomienda unos parametros de muestreo concretos (temperature 0.95, top_p 0.96, min_p 0.020, presence_penalty 0.08) y tokens de parada `<|im_end|>` y `<|endoftext|>`.

## Capacidades

- Reescritura de texto generado por IA en una sola pasada ("one-shot"), preservando estructura de parrafos, listas numeradas y viñetas.
- Fidelidad mecanica: retencion de numeros, fechas, nombres propios, citas directas, URLs, placeholders y encabezados (ratio de retencion de numeros de 0,986 en la evaluacion del autor).
- Control de longitud: ratio de longitud mediano de 0,998x respecto al original en la suite de 64 documentos.
- Preservacion de voz, registro y punto de vista del texto original.
- Generacion de texto conversacional en plantilla ChatML directa, sin modo de razonamiento.
- Soporte de despliegue en llama.cpp, Ollama, LM Studio, vLLM y MLX (segun la model card).
- Capacidad multilingue: no disponible; el modelo declara unicamente ingles.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Reescritura de memorandos y correos internos: el modelo recibe el borrador y la instruccion en un unico mensaje de usuario y devuelve una version con estilo humano, manteniendo hechos y cifras; es adecuado porque su fidelidad mecanica (67,2% en la suite del autor) y su retencion de numeros (0,986) reducen el riesgo de alterar datos en comunicaciones corporativas.
- Edicion de ensayos y prosa academica de estudiantes: con un prompt que exige conservar citas, encabezados y estructura, el modelo reescribe manteniendo la longitud (ratio 0,998x), lo que encaja con textos con requisitos de extension.
- Explicaciones tecnicas y documentacion: el modelo conserva URLs, placeholders y encabezados de seccion, por lo que puede usarse para pulir la redaccion de guias y notas tecnicas sin romper enlaces ni referencias.
- Procesamiento por lotes en pipelines de contenido: al ser un GGUF de ~5,3 GiB en Q4_K_M y no usar etiquetas think, puede servirse con llama-server o vLLM y procesar lotes de borradores con baja latencia en una GPU consumer.
- Ejecucion local en portatiles y equipos de escritorio: las cuantizaciones Q4_K_M (5,29 GiB) e IQ4_XS (4,9 GiB) caben en GPUs de 8 GB de VRAM o Mac de 16 GB, lo que permite integrar la reescritura en flujos ofimaticos sin conexion a la nube.
- Evaluacion e investigacion sobre deteccion de texto IA: el modelo y su suite de evaluacion (DualDet-v3) sirven como banco de pruebas para estudiar la robustez de detectores y la transferencia de destilacion entre modelos de distinto tamano.
- Filtrado previo en plataformas editoriales: puede aplicarse como paso de normalizacion estilistica sobre textos enviados por usuarios antes de revision humana, con la advertencia de que la licencia restringe el uso comercial.

## Benchmarks y rendimiento

Evaluacion del autor sobre una suite retenida de 64 documentos escritos por IA (memorandos, correos, ensayos, prosa academica y explicaciones tecnicas), en una sola pasada (K=1), puntuada con ecogpt/dualdet-v3-9b como sustituto calibrado de GPTZero 5.0b y Pangram 4.1 (no son puntuaciones de API en vivo):

| Modelo | DualDet GZ5 Pass | DualDet PG41 Pass | DualDet Joint Pass | Fidelidad mecanica | Strict (Joint + Mech) | Ratio de longitud mediano | Retencion de numeros |
|---|---:|---:|---:|---:|---:|---:|---:|
| Profesor v195b-FP8 (122,6B) | 31/64 (48,4%) | 52/64 (81,2%) | 31/64 (48,4%) | 53,1% | 20,3% | 0,956x | 0,889 |
| Mini 9B (GGUF imatrix) | 34/64 (53,1%) | 52/64 (81,2%) | 34/64 (53,1%) | 67,2% | 32,8% | 0,998x | 0,986 |

Rendimiento por cuantizacion en la puerta de calidad de 16 documentos (Smoke-16):

| Cuantizacion | Tamano | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Fidelidad mecanica | Bucles/Errores |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 8,87 GiB | 8/16 | 12/16 | 8/16 | 56,2% | 0 |
| Q6_K | 6,85 GiB | 5/16 | 12/16 | 5/16 | 43,8% | 0 |
| Q5_K_M | 6,05 GiB | 7/16 | 11/16 | 7/16 | 50,0% | 0 |
| Q4_K_M | 5,29 GiB | 8/16 | 11/16 | 8/16 | 56,2% | 0 |
| IQ4_XS | 4,9 GiB | 8/16 | 11/16 | 8/16 | 43,8% | 0 |
| Q3_K_M | 4,36 GiB | 6/16 | 11/16 | 6/16 | 50,0% | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,4 GiB (Q3_K_M) y 8,9 GiB (Q8_0) solo para los pesos; con contexto de 4096 tokens hay que anadir la cache KV.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para Q4_K_M o IQ4_XS; 12 GB o mas para Q6_K y Q8_0. El autor indica explicitamente que la familia de 9B corre en 8 GB de VRAM o en un Mac de 16 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) con Q4_K_M o IQ4_XS; en 12-16 GB (RTX 4070, RTX 4080, RTX 4090) con Q6_K u Q8_0.
- Opciones de despliegue: llama.cpp (llama-server con `-hf ecogpt/humanizer-mini-9b-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/ecogpt/humanizer-mini-9b-GGUF:Q4_K_M`), LM Studio, vLLM y MLX (la model card menciona tambien variantes MLX-8bit y MLX-4bit en el repositorio hermano humanizer-mini-9b).
- Latencia y throughput: no disponibles en la informacion proporcionada. El diseno sin etiquetas think y de una sola pasada busca minimizar la latencia frente a modelos con modo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Joint Pass, suite del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer Mini 9B (GGUF) | ~8,95B denso | No disponible | 34/64 (53,1%) | MRL (no comercial) | GGUF en Hugging Face |
| EcoGPT Humanizer v195b (profesor) | 122,6B | No disponible | 31/64 (48,4%) | MRL (no comercial) | FP8 / NVFP4 en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B denso | No disponible | No evaluado en la suite del autor | Apache 2.0 | Pesos originales en Hugging Face |
| Humanizer Mini 14B / 27B (misma familia) | 14B / 27B | No disponible | No disponible en la informacion proporcionada | MRL (no comercial) | GGUF, FP8, MLX en Hugging Face |

Frente al profesor de 122,6B, el Mini 9B mejora la tasa de paso conjunto (53,1% frente a 48,4%), la fidelidad mecanica (67,2% frente a 53,1%) y la retencion de numeros (0,986 frente a 0,889), con un coste de inferencia mucho menor. Frente a la base Qwen3.5-9B, la diferencia es la especializacion en reescritura humanizadora y la plantilla sin razonamiento. No se dispone de comparativas con otros humanizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos y las salidas estan sujetos a la Mistral AI Research License (MRL-0.1), de uso no comercial y solo para investigacion. Cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion: la MRL §2.3 exige acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio ecogpt/humanizer-mini-9b-GGUF en cualquier uso, derivado, benchmark o publicacion permitidos.
- Solo ingles: el modelo declara unicamente el idioma ingles, por lo que su uso en castellano no esta respaldado por la model card.
- Riesgo de alucinacion y deriva factica: aunque el prompt exige preservar hechos, numeros y citas, es un modelo generativo de 9B; la retencion de numeros no es perfecta (0,986) y la fidelidad mecanica se situa en el 67,2% en la suite del autor.
- Evaluacion no independiente: las metricas proceden de un detector sustituto (DualDet-v3) calibrado por el propio autor, no de APIs en vivo de GPTZero o Pangram; deben interpretarse como indicativas.
- Degradacion por cuantizacion: Q6_K y Q3_K_M obtienen peores resultados en la puerta de calidad (5/16 y 6/16 en Joint Pass) que Q8_0, Q4_K_M e IQ4_XS (8/16), por lo que no conviene asumir que mas bits implica mejor resultado en esta tarea.
- Tamano del repositorio: 39,0 GB en total; hay que descargar solo el archivo de la cuantizacion deseada.
- Sin datos publicados de contexto maximo, sesgos, tool calling ni benchmarks estandar; conviene validar en el caso de uso concreto antes de produccion.
- Uso etico: la finalidad de evadir detectores de texto IA puede entrar en conflicto con politicas academicas o editoriales; el responsable del despliegue debe valorar el contexto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-mini-9b-GGUF
- Modelo profesor: https://huggingface.co/ecogpt/humanizer-v195b
- Detector sustituto DualDet-v3: https://huggingface.co/ecogpt/dualdet-v3-9b
- Variantes de la familia Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b , https://huggingface.co/ecogpt/humanizer-mini-9b-FP8 , https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-8bit , https://huggingface.co/ecogpt/humanizer-mini-9b-MLX-4bit
- Variantes Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b-GGUF
- Variantes Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b-GGUF
- Flagship 122,6B: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/karsten-ml
- Web de EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- Proyecto ecogpt.co: https://www.ecogpt.co/
- Contacto comercial de Mistral AI (licencia): https://mistral.ai/contact/
