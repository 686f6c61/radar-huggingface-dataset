# Axyndra-Research/Axyndra-14B-R1

## Resumen
Axyndra-14B-R1 es un ajuste fino (SFT) del modelo Qwen/Qwen3-14B desarrollado por Axyndra-Research, orientado a razonamiento matematico y generacion de codigo con un modo de pensamiento conciso. Se entrena sobre trazas de destilacion de DeepSeek-R1 con regularizacion KL anclada a la top-64 del modelo base (Anchor KL), lo que reduce el consumo de tokens de pensamiento entre un 19 % y un 28 % y mejora la perplejidad en WikiText-2 de 15,70 a 13,74 sin degradar las tareas de chat ni de codigo sin modo pensamiento.

El checkpoint resultante es un BF16 standalone completamente fusionado (14.768.307.200 parametros, sin envoltorios LoRA), con una ventana de contexto que el autor evalua hasta 8192 tokens y licencia Apache 2.0. Su relevancia ahora radica en que ofrece ganancias medibles frente al Qwen3-14B original en 8 de 8 celdas de confirmacion con n=600, manteniendo un tamano compatible con hardware de consumo (el entrenamiento se completo en un único Spark GB10 con pico de 31,22 GiB).

La ficha se basa exclusivamente en la informacion publicada en la model card y el model-index del Hub; los resultados declarados proceden del autor y no han sido verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, derivado de Qwen3-14B (no se detalla la configuracion interna) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Evaluado hasta 8192 tokens; longitud nativa del base: no disponible |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; cuantizaciones adicionales (GGUF, AWQ, GPTQ, FP8): no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, completamente fusionado, 0 envoltorios LoRA) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-14B y se obtiene mediante un ajuste fino supervisado (SFT) con regularizacion KL anclada al modelo base en la top-64 de su distribucion logitica ("Anchor Top-64 KL-regularized concise DeepSeek-R1 distillation"). El procedimiento PB-E001-SFT-14B utiliza 4.800 trazas concisas de DeepSeek-R1 estrictamente decontaminadas a nivel de 13-gramas, 300 pasos de entrenamiento, adaptadores LoRA con r=32 y alpha=64, y un coeficiente beta_anchor=0.5. El entrenamiento se ejecuto en un Spark GB10 con un pico de memoria de 31,22 GiB, un final_sft_loss de 0.4413, un mean_anchor_kl de 0.0052 y un dw de 2.084.

Tras el ajuste, los adaptadores se fusionan de forma permanente y se exportan a BF16 en safetensors (verificacion de 280/280 capas lineales, 0 envoltorios LoRA, SHA-256 de model.safetensors: ffea18df19b85ffaaf49856d6b2a10cc8dbb0a5b2b1cdd7357bcfc88d022341a). El autor reporta una auditoria de fuga cero (overlap_count_after_filter=0) exacta y a nivel de 13-gramas frente a todos los conjuntos de evaluacion y a 1.609 elementos sellados de confirmacion. La retencion de chat medida como NLL held-out pasa de 2.9859 a 2.7302 (-0.256) con un mean_kl de 0.00447, y la perplejidad en WikiText-2 baja de 15.70 a 13.74 (-12.5 %) en una comparacion apples-to-apples.

## Capacidades
- Razonamiento matematico avanzado, con un modo de pensamiento (etiquetas think) que el autor evalua con post-procesado estricto posterior a la etiqueta de cierre.
- Generacion de codigo en Python, evaluada en HumanEval y MBPP bajo los brazos nothink_512 y think_2048.
- Resolucion de problemas de competicion: MATH-500, AIME 2024, AIME 2025 y AMC 2023.
- Modo sin pensamiento (nothink_512) que preserva chat conversacional y codigo sin regresion frente al Qwen3-14B base.
- Pensamiento conciso: reduce el uso de tokens de pensamiento entre un 19 % y un 28 % frente al base, lo que mejora el presupuesto de contexto efectivo en ventanas de 4096 y 8192.
- Generacion de texto multilingue limitada al ingles, segun los metadatos del Hub.
- Compatibilidad declarada con transformers, vLLM y SGLang; pipeline de text-generation y endpoints compatibles.
- Soporte de tool calling, function calling y agentes multietapa: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Tutoria matematica con ventana amplia: el modelo puede mantener explicaciones paso a paso para problemas de nivel universitario o de competicion, beneficiandose del modo de pensamiento conciso que reduce tokens y hace viable una ventana de 8192 tokens con margen.
- Asistente de resolucion de ejercicios tipo olimpiada en entornos educativos: la mejora en AMC 2023 (85 % frente a 62,5 % del base a 8192) y en AIME 2025 (33,3 % frente a 23,3 %) lo hace adecuado para contenido de entrenamiento avanzado, siempre con revision humana.
- Generacion de codigo en pipelines de evaluacion: el brazo nothink_512 mantiene HumanEval en 33/35 y MBPP en 24/25, lo que permite usarlo en tareas de autocompletado y refactorizacion sin pagar el coste del razonamiento extendido.
- Analisis de problemas geometricos y algebraicos en herramientas de estudio: con 2311 tokens medios por traza a presupuesto 4096, el coste de inferencia es un 23 % menor que el modelo base, lo que reduce costes por consulta en servicios de alto volumen.
- Generacion de razonamiento sintetico para destilacion o aumento de datos: las trazas cortas y el bajo uso de tokens permiten producir conjuntos de entrenamiento razonables en cantidad de tokens por muestra.
- Despliegue en hardware de consumo: al ser un BF16 de 14,7B y entrenado en 31,22 GiB de pico, puede servirse con cuantizacion en GPU de 24 GB, encajando en escenarios de laboratorio o desarrollo individual.
- Chat conversacional en ingles con latencia ajustada: el brazo nothink_512 no muestra regresion en GSM8K (49/50) ni en HumanEval, por lo que es seguro integrarlo en productos de chat tecnicos donde no se requiere razonamiento extendido.

## Benchmarks y rendimiento
Resultados declarados por el autor (vLLM v0.27.1, greedy, post-procesado estricto tras la etiqueta think), matriz de confirmacion con n=600 por presupuesto:

| Modelo | Presupuesto | MATH-500 | Tokens/tr. | AIME 2025 | AIME 2024 | AMC 2023 | Oly. /100 | WT2 PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen3-14B | 4096 | 298 (59,6 %) | 3016 | 0 (0,0 %) | 1 (3,3 %) | 14 (35,0 %) | 15 | 15,70 |
| Axyndra-14B-R1 | 4096 | 375 (75,0 %) | 2311 | 4 (13,3 %) | 3 (10,0 %) | 19 (47,5 %) | 26 | 13,74 |
| Base Qwen3-14B | 8192 | 412 (82,4 %) | 3940 | 7 (23,3 %) | 11 (36,7 %) | 25 (62,5 %) | 43 | 15,70 |
| Axyndra-14B-R1 | 8192 | 434 (86,8 %) | 2844 | 10 (33,3 %) | 12 (40,0 %) | 34 (85,0 %) | 56 | 13,74 |

Suites de desarrollo con presupuesto ajustado (sin regresion):

| Modelo | Brazo | MATH L3-5 (30) | AIME24 (30) | AMC23 (40) | GSM8K (50) | MBPP (25) | HumanEval (35) |
|---|---|---:|---:|---:|---:|---:|---:|
| Base Qwen3-14B | nothink_512 | 9 | 0 | 5 | 49 | 24 | 33 |
| Axyndra-14B-R1 | nothink_512 | 11 | 1 | 5 | 49 | 24 | 33 |
| Base Qwen3-14B | think_2048 | 5 | 0 | 5 | 44 (1057 t) | 17 | 17 |
| Axyndra-14B-R1 | think_2048 | 10 | 0 | 9 | 49 (657 t) | 20 | 24 |

Metricas del model-index: MATH-500 a 8192 = 86,8 %, MATH-500 a 4096 = 75,0 %, AIME 2025 a 8192 = 33,3 %, AIME 2024 a 8192 = 40,0 %, AMC 2023 a 8192 = 85,0 % y perplejidad WikiText-2 (4096 tokens) = 13,74. Ningun resultado ha sido verificado por terceros.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 29,5 GB de pesos, por lo que se necesita una GPU de 40 GB (A100 40 GB) o mayor para servirlo sin comprimir.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 15-16 GB; en 4 bits, en torno a 8-9 GB (estimacion basada en el tamano del checkpoint, no publicada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para BF16; RTX 4090 24 GB o RTX 3090 24 GB solo con cuantizacion AGPTQ/GPTQ/AWQ o GGUF de 4-8 bits.
- Cabe en consumer GPU: si, en tarjetas de 24 GB con cuantizacion; el entrenamiento se completo en Spark GB10 con 31,22 GiB de pico, lo que indica que el despliegue en ese dispositivo es viable en BF16.
- Opciones de despliegue: transformers, vLLM v0.27.1 (usado para las evaluaciones), SGLang, y text-generation-inference segun los tags del Hub. Los formatos GGUF o llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles. El autor reporta tokens por traza (2844 a 8192 y 2311 a 4096 frente a 3940 y 3016 del base), pero no valores de latencia ni de generaciones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (8192) | AIME 2025 | AMC 2023 | WT2 PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Axyndra-14B-R1 | 14,77B | 8192 evaluado | 86,8 % | 33,3 % | 85,0 % | 13,74 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14B aprox. | 8192 evaluado | 82,4 % | 23,3 % | 62,5 % | 15,70 | Apache 2.0 | Hugging Face |
| DeepSeek-R1 destilados 14B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Dentro de la misma categoria (modelos de razonamiento de ~14B), la informacion disponible solo permite comparar de forma directa con el Qwen3-14B base, sobre el que Axyndra-14B-R1 mejora en MATH-500 (+4,4 puntos a 8192 y +15,4 a 4096), AIME 2025 (+10 puntos), AIME 2024 (+3,3 puntos), AMC 2023 (+22,5 puntos), Oly. /100 (56 frente a 43) y perplejidad WikiText-2 (-1,96 puntos). Las comparaciones con otros destilados de DeepSeek-R1 o con modelos de tamano similar no se han publicado en la model card.

## Limitaciones y advertencias
- Sesgos: al estar entrenado fundamentalmente en ingles, el rendimiento fuera de ese idioma no esta evaluado y no es recomendable su uso comercial en productos en castellano sin evaluacion adicional.
- Riesgo de alucinacion: el modo de pensamiento conciso reduce el numero de tokens de razonamiento (2311 frente a 3016 en MATH-500 a 4096); los problemas abiertos o ambiguos pueden sufrir respuestas precipitadas y deben validarse con verificacion externa.
- Tareas de codigo en modo pensamiento: en think_2048 la mejora en HumanEval es moderada (24/35 frente a 17/35 del base), pero el rendimiento absoluto sigue por debajo del brazo nothink_512 del propio modelo (33/35), por lo que no conviene asumir que el modo pensamiento mejora todas las tareas.
- Resultados no verificados: todas las metricas proceden del autor y no cuentan con verificacion independiente; el model-index marca verified: false en todas las entradas.
- Contexto: el modelo se ha evaluado hasta 8192 tokens, pero la longitud nativa soportada por Qwen3-14B y el comportamiento mas alla de 8192 tokens no estan documentados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales declaradas, pero al derivar de Qwen3-14B conviene verificar la compatibilidad de licencias en despliegues de produccion.
- Tool calling y agentes: las etiquetas no acreditan soporte funcional de function calling; se recomienda validarlo antes de integrarlo en flujos de agentes.
- El checkpoint no ha sido convertido a formatos ligeros (GGUF, AWQ, GPTQ) por el autor; las cuantizaciones utilizadas en produccion deberan generarse y validarse internamente.

## Enlaces
- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-14B-R1
- Paper #8 (Zenodo DOI): https://doi.org/10.5281/zenodo.25585237
- Repositorio de codigo y ledger: https://github.com/Axyndra-Research/axyndra-path-b
- Todos los modelos Path B: https://huggingface.co/Axyndra-Research
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Dataset AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
- Dataset AIME 2024: https://huggingface.co/datasets/Maxwell-Jia/AIME_2024
- Dataset AMC 2023: https://huggingface.co/datasets/zwhe99/amc23
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
