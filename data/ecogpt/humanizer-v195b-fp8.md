# ecogpt/humanizer-v195b-FP8

## Resumen

EcoHuman-1 (FP8_BLOCK) es un ajuste fino de tipo "humanizer" de un solo paso derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para EcoGPT. Su objetivo es reescribir borradores de texto para que suenen a escritura humana natural, manteniendo voz, registro, estructura de parrafos, hechos, nombres propios, cifras, citas y encabezados sin alterarlos. Es un modelo denso de 122.610.069.504 parametros (122,6B) empaquetado en cuantizacion FP8 por bloques de 128x128, con `lm_head` en BF16.

La relevancia actual del modelo reside en su especializacion: no es un asistente generalista, sino una herramienta de reescritura orientada a reducir detectabilidad por sistemas como GPTZero, con parametros de decodificacion y prompt certificados por el autor. El repositorio ocupa 123,4 GB y la inferencia requiere hardware de datacenter (1x B200/B300 o 2x H100/H200 de 80 GB), por lo que su uso practico se limita a despliegues con GPU de gama alta.

La licencia es la Mistral AI Research License (MRL-0.1), de uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere una licencia separada de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122.610.069.504 (122,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en la configuracion de despliegue certificada (`--max-model-len 4096`) |
| Tipos de cuantizacion | FP8 por bloques 128x128 (`FP8_BLOCK`), `lm_head` en BF16; la familia incluye BF16, INT8, NVFP4 Hybrid, NVFP4 Pure, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License), no comercial / solo investigacion |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 122,6B parametros obtenido mediante ajuste fino de `mistralai/Mistral-Large-Instruct-2411`. La cuantizacion aplicada es FP8 por bloques de 128x128, con la cabeza de salida (`lm_head`) mantenida en BF16, lo que reduce el peso a 115,0 GiB frente a los 228,4 GiB de la version maestra en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino.

El modelo esta especializado en una tarea concreta de reescritura ("one-shot writing humanizer") y el autor publica un prompt certificado con delimitadores `[INST]` de Mistral y unos parametros de muestreo especificos: `temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09` y tokens de parada `["[INST]", "</s>"]`. El prompt exige preservar literalmente hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, encabezados de seccion y verbos de matiz, sin omitir puntos ni inventar detalles. La familia incluye variantes destiladas para consumo (Mini 27B, 14B y 9B).

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana natural, manteniendo voz, registro y punto de vista.
- Preservacion de estructura: parrafos, listas numeradas o con vinetas, encabezados de seccion y memorandos.
- Preservacion literal de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion y verbos de matiz.
- Generacion de texto en ingles (unico idioma declarado).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- El modelo esta orientado a una unica tarea de reescritura; no se presenta como asistente conversacional generalista.

## Casos de uso

- Humanizacion de borradores editoriales: el modelo reescribe articulos o notas de prensa en un solo paso, conservando citas textuales, cifras y nombres propios, lo que reduce el trabajo manual de revision frente a reescrituras iterativas.
- Redaccion de correos y comunicaciones corporativas: a partir de un borrador generado o traducido, produce una version con tono natural manteniendo la estructura de listas y encabezados exigida en comunicados internos.
- Preparacion de documentacion tecnica: reescribe manuales y guias manteniendo verbatim URL, marcadores de posicion y encabezados de seccion, algo critico para que la documentacion siga siendo valida tras la reescritura.
- Contenido academico o de investigacion (uso no comercial): permite pulir la redaccion de borradores manteniendo citas directas y referencias sin alterar su contenido, dentro de los limites de la licencia MRL.
- Evaluacion de detectores de texto generado: el modelo sirve como referencia en experimentos sobre detectabilidad (GPTZero, Pangram y metricas conjuntas) gracias a los benchmarks publicados por el autor.
- Generacion de variantes de voz para un mismo texto: con los parametros de muestreo certificados se pueden producir varias reescrituras de un mismo borrador para elegir la que mejor encaje con la voz de marca.
- Despliegue en pipelines de reescritura por lotes: con vLLM (`--enable-prefix-caching`, `--generation-config vllm`) y tensor-parallel-size 1 en una B200/B300, o 2 en H100/H200, se puede procesar un flujo continuo de borradores.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion de un solo paso, `K=1`):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (FP8_BLOCK) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En el conjunto `student_docs_30`, la version BF16 certifica 93,3% en Live GZ5, 90,0% en Live PG41, 86,7% en Live Joint y 100% en Mech. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 115,0 GiB de pesos en FP8_BLOCK, mas overhead de KV cache y activaciones; el autor indica ejecucion en 1x B200/B300 (180-275 GB) o 2x H100/H200 de 80 GB.
- GPU recomendadas: NVIDIA B200/B300 en configuracion unica, o dos H100/H200 de 80 GB con tensor parallelism.
- No cabe en GPU de consumo (RTX 4090, 5090, etc.) en la variante FP8; para consumo existen variantes destiladas Mini 27B/14B/9B y cuantizaciones GGUF, AWQ y MLX de la familia.
- Opciones de despliegue: vLLM (comando certificado con `--tensor-parallel-size 1`, `--max-model-len 4096`, `--enable-prefix-caching`, `--generation-config vllm`); el formato compressed-tensors FP8 es compatible con vLLM. La familia ofrece GGUF y MLX para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoHuman-1 FP8 (este modelo) | 122,6B denso | 4096 tokens (config. certificada) | Humanizacion de texto en un paso | MRL-0.1 (no comercial) | Hugging Face, familia completa de cuantizaciones |
| `mistralai/Mistral-Large-Instruct-2411` (modelo base) | 122,6B denso | No disponible en la informacion | Asistente generalista | Mistral Research / comercial segun acuerdo | Hugging Face |
| EcoHuman-1 BF16 (maestro) | 122,6B denso | 4096 tokens (config. certificada) | Humanizacion de texto en un paso | MRL-0.1 (no comercial) | Hugging Face, 228,4 GiB |
| EcoHuman-1 NVFP4 Hybrid | 122,6B denso | 4096 tokens (config. certificada) | Humanizacion de texto en un paso | MRL-0.1 (no comercial) | Hugging Face, 79,64 GiB |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio del modelo.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Ventana de contexto limitada a 4096 tokens en la configuracion certificada, insuficiente para documentos largos sin troceado.
- Riesgo de alucinacion: aunque el prompt certificado exige preservar hechos verbatim, no hay garantia mecanica de que el modelo no introduzca detalles nuevos en reescrituras largas.
- El modelo esta especializado en reescritura; no debe emplearse como asistente general, para tool calling ni para tareas de razonamiento o codigo.
- Los benchmarks publicados (GPTZero, EcoSlop-9B, RegMech) son metricas propias del autor y de terceros sobre detectabilidad; no son comparables con benchmarks academicos estandar y no hay evaluacion independiente disponible.
- El uso del modelo para evadir detectores de contenido generado puede entrar en conflicto con politicas editoriales, academicas o de plataforma; el desarrollador debe evaluar el contexto de uso.
- Requiere hardware de datacenter (B200/B300 o 2x H100/H200); el despliegue en entornos con GPU de consumo exige recurrir a las variantes destiladas o cuantizadas de la familia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Version BF16 maestra: https://huggingface.co/ecogpt/humanizer-v195b
- Version INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Version NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Version NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Version W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Version AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Version GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Versiones MLX (8, 6, 4 y 3 bits): https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Modelos destilados Mini: https://huggingface.co/ecogpt/humanizer-mini-27b, https://huggingface.co/ecogpt/humanizer-mini-14b, https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
