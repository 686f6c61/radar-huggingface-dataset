# ecogpt/humanizer-v195b-INT8

## Resumen
EcoGPT Humanizer v195b (INT8) es un ajuste fino del modelo denso Mistral-Large-Instruct-2411 (122,6B parametros) desarrollado por Karsten Palmer y EcoGPT, orientado a una tarea muy concreta: reescribir textos generados por IA para que se lean como escritura humana natural, manteniendo la misma voz, registro y estructura. No es un modelo generalista, sino un "humanizador" de un solo paso (one-shot) que actua como reescritor especializado.

La variante INT8 emplea cuantizacion simetrica por canal W8A16 con el formato `compressed-tensors`, dejando `lm_head` en BF16 y ocupando aproximadamente 116 GiB. Esta disenada para ejecutarse con el kernel Marlin de vLLM en GPU Ampere (A100), Hopper (H100/H200) y Blackwell (B200/B300), con una fidelidad declarada casi equivalente al maestro BF16.

Su relevancia actual radica en dos factores: por un lado, la proliferacion de detectores de texto IA (GPTZero, Pangram, entre otros) ha creado demanda de reescritura estilistica; por otro, el modelo ofrece una licencia MRL-0.1 (solo investigacion, uso no comercial), lo que restringe severamente su aplicacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dense) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (segun configuracion de ejemplo en vLLM) |
| Tipos de cuantizacion | W8A16 INT8 por canal simetrica (compressed-tensors, Marlin); `lm_head` en BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | MRL-0.1 (Mistral AI Research License, uso no comercial) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer densa de Mistral-Large-Instruct-2411, con 122,6B parametros totales y activos (no es un modelo MoE). El ajuste fino es de tipo one-shot para reescritura estilistica: el prompt certificado indica al modelo que reescriba un borrador manteniendo hechos, nombres propios, numeros, fechas, citas, URLs y encabezados verbatim, sin omitir puntos ni inventar detalles.

No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la cuantizacion W8A16 INT8 por canal simetrica con `compressed-tensors` y kernel Marlin, que permite ejecutar el modelo en vLLM con tensor-parallel-size 1 y prefix caching, reduciendo el peso a ~116 GiB frente a los 228,4 GiB del maestro BF16.

## Capacidades
- Reescritura estilistica de textos generados por IA para simular escritura humana (tarea principal).
- Preservacion de hechos, cifras, nombres propios, fechas, citas directas, URLs y placeholders.
- Mantenimiento de estructura de parrafos y elementos numerados o con vinetas.
- Generacion de texto en un unico paso (one-shot), sin bucle de refinamiento.
- Soporte de prompt con delimitadores `[INST]` de Mistral.
- Solo ingles; no hay soporte multilingue declarado.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso
- Reescritura de articulos y blogs generados con IA: el modelo toma un borrador en ingles y lo reescribe con voz humana manteniendo cifras y citas, util para editores que quieren reducir marcas de deteccion estilistica en contenido editorial.
- Adaptacion de documentacion tecnica: al preservar verbatim nombres propios, numeros, URLs y encabezados, es adecuado para reescribir guias o manuales sin alterar referencias tecnicas.
- Normalizacion de memorandos y comunicados internos: el prompt certificado exige mantener "memo or section header" y "required safeguard", lo que permite reescribir comunicados corporativos conservando su estructura.
- Investigacion academica sobre deteccion de texto IA: como modelo de referencia para estudiar la evasion de detectores (GPTZero, Pangram) en experimentos controlados, dado su uso no comercial.
- Generacion de corpus sinteticos etiquetados: util para construir datasets de pares (texto IA original, texto reescrito) en investigacion sobre estilometria.
- Evaluacion comparativa de cuantizaciones: la familia incluye BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF y MLX, lo que permite estudiar el impacto de la cuantizacion en fidelidad estilistica.
- Prototipado en entornos de investigacion con A100/H100: la configuracion vLLM con tensor-parallel-size 1 simplifica el despliegue en una sola GPU de gama alta.

## Benchmarks y rendimiento
Los datos publicados por el autor corresponden a evaluaciones internas de deteccion (GPTZero 5.0b, DualDet-v3 y RegMech), no a benchmarks academicos estandar como MMLU o HumanEval.

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

No se han publicado resultados de benchmarks para la variante INT8 en la informacion disponible. El autor indica que la INT8 se ejecuta con fidelidad "near-lossless" respecto al BF16, pero no aporta cifras propias.

Gate interno de 16 documentos (`DualDet-v3-9B`, K=1):
- DualDet GZ5: 7/16 (43,8%)
- PG41: 9/16 (56,2%)
- Joint: 7/16 (43,8%)
- Mech Fidelity: 43,8%
- Median Len Ratio: 1,155x
- Number Retention: 0,885
- Loops/Bad: 0

En `student_docs_30`, el maestro BF16 certifica 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 116 GiB para los pesos INT8, mas overhead de KV cache y activaciones; el repo ocupa 125,3 GB.
- GPU recomendadas: Ampere A100, Hopper H100/H200 y Blackwell B200/B300 (requiere soporte del kernel Marlin de vLLM).
- No cabe en GPU de consumo (RTX 4090 con 24 GB queda muy lejos); para consumo existen las variantes Mini 27B, 14B y 9B destiladas de v195b.
- Opciones de despliegue: vLLM con Marlin (`--tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`). La familia incluye GGUF y MLX para otros entornos, pero esta variante INT8 concreta esta pensada para vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de decodificacion certificados: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b INT8 | 122,6B dense | 4096 | Reescritura humanizadora | MRL-0.1 (no comercial) | Hugging Face |
| Mistral-Large-Instruct-2411 (base) | ~123B dense | no disponible | Instrucciones generales | MRL-0.1 | Hugging Face |
| EcoGPT Humanizer v195b FP8 | 122,6B dense | 4096 | Reescritura humanizadora | MRL-0.1 | Hugging Face |
| EcoGPT Humanizer v195b BF16 | 122,6B dense | 4096 | Reescritura humanizadora | MRL-0.1 | Hugging Face |
| EcoGPT Humanizer Mini 27B / 14B / 9B | 27B / 14B / 9B | no disponible | Reescritura humanizadora (destilada) | no disponible | Hugging Face |

La comparativa natural es con el propio maestro BF16 y las demas cuantizaciones de la familia, asi como con el modelo base Mistral-Large-Instruct-2411. No se dispone de datos de benchmarks academicos para comparar con otros humanizadores de terceros.

## Limitaciones y advertencias
- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL seccion 2.3): cualquier uso, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: no hay soporte multilingue declarado, lo que limita su uso en castellano u otros idiomas.
- Tarea muy especializada: no es un modelo generalista; su uso fuera de la reescritura estilistica no esta documentado.
- Riesgo de alucinacion: aunque el prompt exige preservar hechos verbatim, no hay garantia formal; el Number Retention de 0,885 en el gate interno indica que aproximadamente un 11,5% de las cifras pueden no conservarse.
- Evaluaciones basadas en detectores comerciales (GPTZero, Pangram) que pueden cambiar de version y alterar los resultados; los numeros publicados no son reproducibles de forma estable.
- El uso del modelo para evadir detectores de texto IA puede tener implicaciones eticas y legales segun el contexto (educativo, editorial, academico).
- Contexto de 4096 tokens en la configuracion de ejemplo: insuficiente para documentos largos sin troceado.
- El alcance del recuento de parametros no esta verificado por la plataforma; el tamano de 122,6B procede de la model card del autor.
- Sin soporte documentado de tool calling, agentes, vision ni modo de razonamiento extendido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
- Repositorio ecogpt.co: https://www.ecogpt.co/
