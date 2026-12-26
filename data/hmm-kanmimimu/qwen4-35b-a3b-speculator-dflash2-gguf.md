# hmm-kanmimimu/Qwen4-35B-A3B-speculator.dflash2-GGUF

## Resumen

Qwen4-35B-A3B-speculator.dflash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por el usuario hmm-kanmimimu, que se acopla al modelo base Qwen/Qwen4-35B-A3B para acelerar la inferencia mediante el metodo DFlash2. No es un modelo generativo autonomo: su funcion es proponer hasta siete tokens candidatos por paso que el verificador (el modelo base) valida o rechaza, reduciendo el coste por token generado en despliegues con vLLM.

El borrador tiene 442,3 millones de parametros en BF16, una fraccion minima del modelo base, y se entreno con el framework Speculators (proyecto de vLLM) sobre un subconjunto de OpenPerfectBlend. La aceptacion media reportada oscila entre el 43,7 % (MBPP) y el 62,6 % (GSM8K), con longitudes de aceptacion de entre 2,98 y 5,38 tokens por paso segun el benchmark, lo que se traduce en ganancias de throughput relevantes en tareas de codigo, matematicas y RAG.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para reducir latencia en produccion sin degradar la calidad del modelo base, y este borrador esta disenado especificamente para la arquitectura Qwen4, incluyendo soporte para ventanas de contexto de hasta 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 5 capas decoder Qwen3 con convoluciones locales (draft model para decodificacion especulativa DFlash2) |
| Parametros totales | 442.345.984 (442,3 M en BF16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en el verificador; el borrador opera sobre bloques de 8 posiciones |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF); el checkpoint de referencia se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF y safetensors (libreria speculators) |

Especificaciones adicionales del borrador:

| Parametro | Valor |
|---|---|
| Atencion | 16 cabezas query, 2 cabezas KV, dimension de cabeza 256 |
| Hidden size / FFN | 2.048 / 6.144 |
| IDs de captura del verificador | [0, 3, 28, 35, 39] |
| Bloque de draft | 8 posiciones (1 ancla y 7 predicciones), sample_from_anchor=false |
| Selector de candidatos | Rango 256, top 16 candidatos |
| Vocabulario | 248.320 entradas, mask token ID 248044 |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: drafter) |

## Arquitectura y entrenamiento

El borrador es una red transformer ligera de 5 capas decoder derivadas de Qwen3, con convoluciones locales y atencion de 16 cabezas query y 2 cabezas KV (dimension 256). Consume los estados ocultos capturados del verificador en los IDs [0, 3, 28, 35, 39] y genera un bloque de draft de 8 posiciones: una posicion ancla y siete predicciones. La seleccion de candidatos emplea un selector de rango 256 con top 16 candidatos sobre un vocabulario de 248.320 entradas.

El entrenamiento se realizo con el framework Speculators del proyecto vLLM sobre un subconjunto del dataset OpenPerfectBlend. La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; dado que es un modelo borrador, el objetivo de entrenamiento es la prediccion de tokens del verificador, no la alineacion conversacional. En inferencia se recomienda usar la fuente de caracteristicas `hc_mix` mediante `--hf-overrides '{"aux_hidden_state":"hc_mix"}'`, ya que el checkpoint no especifica la fuente de caracteristicas usada en entrenamiento.

## Capacidades

- Decodificacion especulativa: propone hasta 7 tokens candidatos por paso para que el verificador Qwen4-35B-A3B los valide en paralelo.
- Integracion con vLLM: soporte nativo mediante `--speculative-config` con metodo `dflash`, `num_speculative_tokens: 7`, `draft_sample_method: probabilistic` y `draft_temperature_scale: 0.6`.
- Aceptacion adaptativa por posicion: la tasa de aceptacion decae de forma monotona desde la posicion 1 (hasta 88,1 % en GSM8K) hasta la posicion 7 (hasta 42,1 % en GSM8K).
- Contexto largo: mantiene tasas de aceptacion estables (50-56 %) en prompts de hasta 1.048.576 tokens, con una longitud de aceptacion media de 4,74 tokens en el benchmark MRCR de 8 agujas.
- Multilingue: el benchmark SPEED-Bench incluye una categoria Multilingual con 37,9 % de aceptacion y longitud 3,65, aunque no se especifican los idiomas concretos.
- No es un modelo de proposito general: no genera respuestas finales, no soporta tool calling ni agentes por si mismo; esas capacidades residen en el modelo verificador.

## Casos de uso

- Servido de Qwen4-35B-A3B con baja latencia en produccion: desplegar el modelo base en vLLM con `--speculative-config` apuntando a este borrador reduce el tiempo por token generado, especialmente en tareas de codigo y matematicas donde la aceptacion supera el 50 %.
- Generacion de codigo en pipelines de CI/CD: con una aceptacion del 51,2 % en HumanEval y longitud de aceptacion de 4,58 tokens, el borrador acelera la generacion de parches y tests en entornos donde la latencia importa.
- Razonamiento matematico asistido: en GSM8K la aceptacion alcanza el 62,6 % y la longitud de aceptacion 5,38 tokens, lo que lo hace adecuado para tutores o asistentes que resuelven problemas paso a paso.
- Procesamiento de documentos largos (RAG): con aceptacion del 42,0 % en la categoria RAG de SPEED-Bench y estabilidad hasta 1 M de tokens, es util en pipelines de recuperacion aumentada sobre corpus extensos.
- Chat multi-turno de proposito general: en MT-Bench la aceptacion es del 28,3 % (longitud 2,98), por lo que la ganancia es menor pero sigue siendo positiva en conversaciones de dos turnos.
- Resumen y reescritura de textos: la categoria Summarization de SPEED-Bench reporta 40,0 % de aceptacion y longitud 3,80, adecuado para tareas de condensacion de documentos.
- Evaluacion comparativa de tecnicas de speculative decoding: el repositorio incluye contadores por posicion y por categoria que sirven como referencia reproducible para investigacion en decodificacion especulativa.

## Benchmarks y rendimiento

Aceptacion por benchmark (contadores agrupados de todas las peticiones exitosas con verificacion adaptativa desactivada):

| Benchmark | Peticiones | Longitud de aceptacion | Aceptacion de draft | Pos 1 | Pos 7 |
|---|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 5,3831 | 62,62 % | 88,10 % | 42,08 % |
| HumanEval | 164 | 4,5826 | 51,18 % | 82,69 % | 29,87 % |
| MATH-500 | 500 | 4,6169 | 51,67 % | 83,75 % | 28,42 % |
| MBPP | 500 | 4,0599 | 43,71 % | 79,32 % | 20,59 % |
| MT-Bench | 160 | 2,9809 | 28,30 % | 68,67 % | 7,80 % |

Aceptacion por categoria en SPEED-Bench (880 conversaciones cualitativas):

| Categoria | Peticiones | Longitud de aceptacion | Aceptacion de draft |
|---|---:|---:|---:|
| Coding | 89 | 3,5046 | 35,78 % |
| Humanities | 88 | 2,9652 | 28,07 % |
| Math | 98 | 3,5073 | 35,82 % |
| Multilingual | 80 | 3,6527 | 37,90 % |
| QA | 80 | 3,1728 | 31,04 % |
| RAG | 105 | 3,9404 | 42,01 % |
| Reasoning | 190 | 3,1526 | 30,75 % |
| Roleplay | 158 | 2,2786 | 18,27 % |
| STEM | 86 | 3,1172 | 30,25 % |
| Summarization | 80 | 3,7974 | 39,96 % |
| Writing | 84 | 2,6480 | 23,54 % |
| Pooled | 1.138 | 3,0894 | 29,85 % |

Aceptacion en contexto largo (MRCR, 8 agujas, 788 prompts):

| Tokens del prompt | Peticiones | Longitud de aceptacion | Aceptacion de draft |
|---|---:|---:|---:|
| 0-8.192 | 105 | 4,8629 | 55,18 % |
| 8.193-16.384 | 92 | 4,4400 | 49,14 % |
| 16.385-32.768 | 99 | 4,3043 | 47,20 % |
| 32.769-65.536 | 96 | 4,3917 | 48,45 % |
| 65.537-131.072 | 101 | 4,5995 | 51,42 % |
| 131.073-262.144 | 100 | 4,7887 | 54,12 % |
| 262.145-524.288 | 100 | 4,9495 | 56,42 % |
| 524.289-999.999 | 86 | 4,7328 | 53,33 % |
| 1.000.000-1.048.576 | 9 | 4,5375 | 50,54 % |
| Overall | 788 | 4,7386 | 53,41 % |

El prompt mas largo completado con exito contuvo 1.048.209 tokens. Los resultados de MRCR miden unicamente la aceptacion del borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: 442,3 M de parametros en BF16 equivalen a unos 0,9 GB de pesos; en GGUF cuantizado puede ocupar menos de 0,5 GB. Se suma a la VRAM del verificador Qwen4-35B-A3B.
- VRAM del verificador: no disponible en la informacion proporcionada; el ejemplo oficial usa `--tensor-parallel-size 4`, lo que indica despliegue multi-GPU para el modelo base.
- GPUs recomendadas: no disponible de forma explicita; el comando de ejemplo de la model card asume 4 GPUs para tensor parallel del verificador.
- Consumer GPU: el borrador cabe holgadamente en cualquier GPU consumer, pero el verificador Qwen4-35B-A3B no cabe en una sola GPU consumer en BF16.
- Opciones de despliegue: vLLM con soporte DFlash2 y `tiktoken` instalado para el tokenizador nativo de Qwen4. El ejemplo oficial usa `--max-model-len 40960`, `--max-num-seqs 128`, `--max-num-batched-tokens 16384` y `--no-enable-prefix-caching`.
- Latencia y throughput: no se proporcionan cifras absolutas de throughput ni latencia; solo se reportan longitudes de aceptacion y tasas de aceptacion. La model card menciona que la linea base MTP nativa de Qwen4 usa hasta tres tokens de draft con verificacion adaptativa y salida temprana, pero la seccion de throughput queda truncada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-speculator.dflash2-GGUF (este) | 442,3 M | Hasta 1.048.576 tokens (verificador) | Aceptacion 43,7-62,6 % en benchmarks principales | Apache 2.0 | Hugging Face, libreria speculators |
| MTP nativo de Qwen4 | no disponible | no disponible | Hasta 3 tokens de draft con verificacion adaptativa y salida temprana | Apache 2.0 (heredada del base) | Incluido en Qwen4 |
| RedHatAI/Qwen4-35B-A3B-speculator.dflash2 | no disponible | no disponible | Referenciado en el comando de ejemplo de vLLM | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el verificador Qwen4-35B-A3B no produce texto utilizable; su unica funcion es acelerar la decodificacion.
- Dependencia de vLLM con soporte DFlash2 y de `tiktoken` para el tokenizador nativo de Qwen4; no se garantiza compatibilidad con otros motores de inferencia.
- La fuente de caracteristicas de entrenamiento no esta especificada en el checkpoint; la model card recomienda usar `hc_mix` en inferencia, lo que puede no coincidir con el entrenamiento original.
- La aceptacion cae drasticamente en tareas creativas y de rol: Roleplay (18,3 %) y Writing (23,5 %) son las categorias con peor rendimiento, por lo que la ganancia de throughput es marginal en esos casos.
- La aceptacion por posicion decae de forma marcada: en MT-Bench la posicion 7 solo se acepta el 7,8 % de las veces, lo que limita el beneficio de configurar `num_speculative_tokens` alto en conversacion general.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-26); no hay evidencia de uso en produccion ni validacion independiente.
- No se especifican los idiomas soportados; la categoria Multilingual de SPEED-Bench sugiere cobertura multilingue, pero sin detalle de que idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse por separado.
- El ejemplo de servido usa `--no-enable-prefix-caching` y `--trust-remote-code`, lo que implica ejecutar codigo remoto y renunciar a una optimizacion de cache relevante en cargas con prefijos compartidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hmm-kanmimimu/Qwen4-35B-A3B-speculator.dflash2-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Framework Speculators (vLLM): https://github.com/vllm-project/speculators
- Modelo de referencia RedHatAI: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-speculator.dflash2
- Dataset OpenAI MRCR: https://huggingface.co/datasets/openai/mrcr/tree/f4c69fae7cf81f7ca26b9fee34b392a50f6b8a1d/8needle
- Resultados MRCR del autor: eval/mrcr-8needle-32768.csv (en el repositorio)
- Resultados SPEED-Bench del autor: eval/speed_bench_qualitative.csv, eval/acceptance_length_by_category.csv, eval/acceptance_rate_by_category.csv (en el repositorio)
