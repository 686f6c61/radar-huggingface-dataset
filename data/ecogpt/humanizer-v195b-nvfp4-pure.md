# ecogpt/humanizer-v195b-NVFP4-Pure

## Resumen

EcoHuman-1, publicado como `ecogpt/humanizer-v195b-NVFP4-Pure`, es un modelo de generacion de texto especializado en "humanizar" escritura: reescribe borradores para que suenen a voz humana manteniendo hechos, estructura y elementos verbatim. Lo desarrolla Karsten Palmer para EcoGPT, y es un fine-tune one-shot de `mistralai/Mistral-Large-Instruct-2411` con 122,6B parametros densos.

Su relevancia tecnica esta en la cuantizacion: es una variante "Pure NVFP4" (NVFP4A16), con pesos FP4 en todas las capas lineales, `lm_head` en BF16 y activaciones de 16 bits, empaquetada con `compressed-tensors` en safetensors. El repositorio ocupa 70,1 GB y el autor indica que cabe en una GPU de 80-96 GB o en un B200/B300.

El modelo esta orientado a un unico caso de uso muy concreto (reescritura de estilo) y se distribuye bajo la Mistral AI Research License, no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (dato del autor; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | NVFP4A16 (pesos FP4 en capas lineales, `lm_head` BF16, activaciones 16-bit); familia con FP8, INT8, NVFP4 hibrido, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / solo investigacion |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 70,1 GB |
| Modelo base | mistralai/Mistral-Large-Instruct-2411 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Large-Instruct-2411, un transformer denso de 122,6B parametros, y se ha ajustado de forma one-shot para la tarea de humanizacion de texto. El autor no publica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es la cuantizacion: todos los pesos de las capas lineales se almacenan en FP4 (NVFP4A16) mientras `lm_head` permanece en BF16 y las activaciones en 16 bits, lo que reduce el peso a unos 65 GiB segun el autor. El prompt de uso esta certificado con delimitadores `[INST]` de Mistral y parametros de muestreo especificos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `[INST]` y `</s>`).

## Capacidades

- Generacion de texto y reescritura de estilo (humanizacion) con preservacion de hechos, nombres propios, numeros, fechas, citas directas, URL y encabezados.
- Mantenimiento de estructura: parrafos, listas numeradas o con vinetas.
- Control de longitud relativa al original (el autor reporta un ratio mediano de 1,23x en su smoke gate).
- Retencion de numeros (0,877 en el smoke gate interno).
- Modelo orientado a un unico idioma (ingles).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Reescritura de articulos y posts de blog: pasar un borrador generado o propio por el prompt certificado para reducir marcas de escritura artificial manteniendo citas y datos. Adecuado por su entrenamiento especifico en voz humana.
- Humanizacion de documentacion tecnica: reescribir guias manteniendo verbatim numeros, versiones y comandos, gracias a la instruccion de preservacion de hechos del prompt.
- Preparacion de textos academicos o de investigacion en ingles: mejorar el estilo de abstracts o resumenes sin alterar cifras ni referencias.
- Redaccion de correos y comunicaciones internas: suavizar el tono de borradores corporativos manteniendo la estructura de puntos.
- Deteccion de "slop" en pipelines editoriales: usar el modelo como paso de post-procesado antes de publicar contenido generado por IA.
- Evaluacion comparativa de detectores: el autor publica metricas contra GPTZero 5.0b y su propio EcoSlop-9B, util para investigacion sobre deteccion de texto IA.
- Generacion de variantes de copy para marketing: producir versiones con voz mas natural de un mismo mensaje manteniendo placeholders y llamadas a la accion.

## Benchmarks y rendimiento

Datos publicados por el autor (single-pass K=1):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| BF16 master | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| FP8_BLOCK | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| NVFP4 hibrido | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

Smoke gate interno de 16 documentos (EcoSlop-9B, K=1): GZ5 8/16 (50,0%), PG41 12/16 (75,0%), Joint 8/16 (50,0%), fidelidad mecanica 43,8%, ratio de longitud mediano 1,23x, retencion de numeros 0,877, 0 loops/bad.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Tampoco hay cifras especificas para la variante NVFP4-Pure en la tabla del autor.

## Requisitos de hardware

- VRAM estimada: el autor indica ~65 GiB en pesos para la variante NVFP4A16; el repositorio completo ocupa 70,1 GB.
- GPU recomendadas: 1x GPU de 80-96 GB (A100 80GB, H100 80GB, H200) o 1x B200/B300 segun el autor.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, etc.) en esta variante; para consumo el autor ofrece las variantes Mini 27B, 14B y 9B, y cuantizaciones MLX 3/4/6/8-bit y GGUF.
- Despliegue: vLLM con `--tensor-parallel-size 1`, `--max-model-len 4096`, `--enable-prefix-caching` y `--generation-config vllm` segun el ejemplo del autor. No se documentan otros motores en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 NVFP4-Pure | 122,6B denso | No disponible | Humanizacion de escritura en ingles | MRL-0.1 (no comercial) | Hugging Face |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | No disponible en la informacion | Instrucciones generales multilingues | MRL-0.1 | Hugging Face |
| EcoHuman-1 BF16 / FP8 / NVFP4 hibrido | 122,6B denso | No disponible | Misma tarea, distintas cuantizaciones | MRL-0.1 | Hugging Face |
| EcoHuman Mini 27B / 14B / 9B | 9B-27B | No disponible | Misma tarea, destilados para consumo | No disponible en la informacion | Hugging Face |

No se dispone de datos de modelos comparables de terceros especializados en humanizacion en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial / solo investigacion. Cualquier uso comercial requiere licencia aparte de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio.
- Solo ingles: no hay soporte documentado de otros idiomas.
- Tarea muy especifica: no es un modelo generalista; su uso fuera de reescritura de estilo no esta avalado por benchmarks publicados.
- Riesgo de alucinacion: aunque el prompt exige preservar hechos verbatim, no hay evaluacion publicada de fidelidad factual en esta variante.
- Recuento de parametros no verificado: la propia ficha advierte que el alcance del recuento no esta verificado.
- La variante NVFP4-Pure no tiene metricas propias en la tabla del autor; las cifras mostradas corresponden a BF16, FP8 y NVFP4 hibrido.
- Requiere hardware de datacenter (80-96 GB); no es desplegable en GPU de consumo.
- El smoke gate interno reporta fidelidad mecanica baja (43,8%) y ratio de longitud 1,23x, lo que implica que la reescritura puede alargar el texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variante BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 hibrido: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variantes MLX: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit , https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit , https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit , https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Minis de consumo: https://huggingface.co/ecogpt/humanizer-mini-27b , https://huggingface.co/ecogpt/humanizer-mini-14b , https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
