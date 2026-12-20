# ecogpt/humanizer-v195b-FP8

## Resumen

EcoGPT Humanizer v195b (FP8_BLOCK) es un ajuste fino de tipo *humanizer* de un solo paso sobre `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer (@karsten-ml) para la plataforma EcoGPT. Su proposito es reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, estructura, nombres propios, cifras y citas literales, sin anadir informacion nueva. Es un modelo denso de 122.610.069.504 parametros (122,6B totales y activos), con pesos cuantizados en FP8 por bloques de 128x128 (`115,0 GiB`, con `lm_head` en BF16).

La relevancia actual del modelo radica en su enfoque especializado: no es un asistente generalista, sino una herramienta de reescritura con instrucciones y parametros de decodificacion certificados (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`). El autor publica metricas propias de deteccion (GPTZero 5.0b, DualDet-v3 y RegMech) que comparan el checkpoint FP8 con el maestro BF16 y una variante NVFP4 hibrida.

Su uso esta restringido por la Mistral AI Research License (MRL-0.1), que limita la explotacion a fines no comerciales o de investigacion. El modelo esta etiquetado unicamente para ingles (`en`), aunque el prompt certificado menciona mantener el idioma original del borrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411); cuantizacion FP8 por bloques de 128x128 (`FP8_BLOCK`), `lm_head` en BF16 |
| Parametros totales | 122.610.069.504 (122,6B) |
| Parametros activos | No aplica (modelo denso: 122,6B totales / 122,6B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | FP8 (`FP8_BLOCK`, este repo); la familia incluye BF16, INT8, NVFP4 hibrido, NVFP4 puro, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Ingles (`en` en metadatos); el prompt certificado pide conservar el idioma del borrador |
| Licencia | Mistral AI Research License (MRL-0.1), uso no comercial / investigacion; uso comercial requiere licencia aparte de Mistral AI |
| Formato de pesos | safetensors (formato `compressed-tensors` para FP8); tamano del repo 123,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros, y se ajusta como *humanizer* de un solo paso: recibe un borrador y devuelve una reescritura que imita voz humana, manteniendo la estructura de parrafos, los elementos numerados o con vinetas, y todos los hechos, nombres, numeros, fechas, citas, URL, marcadores y encabezados de forma literal. El checkpoint publicado aplica cuantizacion FP8 por bloques de 128x128, con la capa `lm_head` mantenida en BF16, lo que reduce el peso a 115,0 GiB frente a los 228,4 GiB del maestro BF16.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino. El autor certifica un conjunto de parametros de decodificacion y un prompt con delimitadores `[INST]` de Mistral, junto con tokens de parada `["[INST]", "</s>"]`. La familia incluye variantes destiladas de menor tamano (Mini 27B, Mini 14B y Mini 9B) derivadas de este modelo.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana natural, conservando voz, registro y punto de vista.
- Preservacion estricta de hechos, nombres propios, cifras, fechas, citas literales, URL, marcadores y encabezados de seccion.
- Mantenimiento de la estructura de parrafos y de listas numeradas o con vinetas.
- Generacion de texto en ingles (idioma declarado en metadatos).
- Instrucciones certificadas de prompt y decodificacion para resultados reproducibles.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Reescritura de articulos y borradores editoriales: el modelo transforma un texto generado o demasiado rigido en una version con voz humana, manteniendo parrafos y hechos intactos, gracias al prompt certificado de reescritura.
- Adaptacion de documentacion tecnica: permite reformular manuales o notas preservando numeros, versiones, URL y encabezados de seccion de forma literal, lo que reduce el riesgo de introducir errores en contenido sensible.
- Preparacion de textos academicos o de investigacion: util para pulir la redaccion de borradores manteniendo citas directas y referencias sin alterarlas, en un contexto de uso no comercial compatible con la licencia MRL.
- Comunicacion corporativa y memorandos: reescribe borradores internos conservando placeholders, salvaguardas y avisos obligatorios, con estructura de listas intacta.
- Evaluacion de detectores de texto IA: el autor publica metricas frente a GPTZero 5.0b y DualDet-v3, por lo que el modelo sirve como referencia en estudios sobre deteccion y evasion de detectores.
- Investigacion sobre estilo de escritura: permite experimentar con control de voz y registro en un modelo de 122,6B, comparando variantes FP8, BF16 y NVFP4 del mismo ajuste.
- Despliegue en infraestructura de un solo nodo: con 115,0 GiB en FP8 cabe en una B200/B300 o en dos H100/H200 de 80 GB, lo que facilita servir la reescritura en produccion interna.

## Benchmarks y rendimiento

El autor publica metricas propias de deteccion en modo de una sola pasada (`K=1`), no benchmarks academicos estandar:

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 maestro) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (NVFP4+FP8 hibrido) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En el conjunto `student_docs_30`, el BF16 certifica 93,3% Live GZ5, 90,0% Live PG41, 86,7% Live Joint y 100% Mech. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 115,0 GiB de pesos en FP8 (`lm_head` en BF16); el repo ocupa 123,4 GB.
- GPU recomendadas: 1x B200/B300 (180-275 GB) o 2x H100/H200 de 80 GB, segun indica el autor.
- No cabe en GPU de consumo individual: un modelo denso de 122,6B en FP8 exige mas de 115 GiB, por encima de cualquier GPU consumer.
- Opciones de despliegue: el ejemplo oficial usa `vllm serve` con `--tensor-parallel-size 1 --max-model-len 4096 --enable-prefix-caching --generation-config vllm`. La familia publica variantes GGUF y MLX, aunque este repo concreto es FP8 safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b FP8 | 122,6B denso | No disponible (ejemplo a 4096) | 89/112 GPTZero 5.0b; RegMech 93,8% (metricas propias) | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer v195b BF16 (maestro) | 122,6B denso | No disponible | 89/112 GPTZero 5.0b; RegMech 92,9% | MRL-0.1 (no comercial) | Hugging Face |
| EcoGPT Humanizer v195b NVFP4 hibrido | 122,6B denso | No disponible | 90/112 GPTZero 5.0b; RegMech 91,1% | MRL-0.1 (no comercial) | Hugging Face |
| Mistral-Large-Instruct-2411 (base) | ~123B denso | No disponible en la informacion | No disponible en la informacion | Mistral AI Research License | Hugging Face |

No se dispone de datos de otros modelos especializados en humanizacion de texto en la informacion proporcionada para una comparativa mas amplia.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso no comercial o de investigacion unicamente; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso, derivado, benchmark o publicacion permitidos deben acreditar a EcoGPT con enlaces a ecogpt.com y al repo.
- Idioma: los metadatos declaran solo ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion o de alteracion de hechos: aunque el prompt exige preservar hechos, cifras y citas de forma literal, no hay garantia formal y conviene revisar el resultado en contenido sensible.
- Las metricas de deteccion son propias del autor y no han sido replicadas de forma independiente; los detectores cambian con el tiempo.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible y el ejemplo oficial limita a 4096 tokens.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validacion externa.
- Requiere hardware de centro de datos (B200/B300 o 2x H100/H200); no es desplegable en GPU consumer en su variante FP8.

## Enlaces

- Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 hibrida: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 pura: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio EcoGPT: https://ecogpt.com/study
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
