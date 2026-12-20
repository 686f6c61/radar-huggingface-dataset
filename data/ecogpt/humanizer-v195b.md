# ecogpt/humanizer-v195b

## Resumen

EcoGPT Humanizer v195b (BF16 Master) es un ajuste fino de tipo "humanizador de escritura" derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para la plataforma EcoGPT. Se trata de un modelo denso de 122.610.069.504 parametros (122,6 B) especializado en reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, nombres propios, cifras, citas y estructura del original.

El modelo se distribuye como checkpoint maestro en BF16 sin cuantizar (228,4 GiB, 51 shards safetensors) y esta pensado como fuente para cuantizacion personalizada, fine-tuning o despliegue en configuraciones de 4x 80 GB o 2x 180 GB. La familia incluye variantes cuantizadas (FP8, INT8, NVFP4, W4A16, AWQ, GGUF, MLX de 8 a 3 bits) y modelos "Mini" destilados de 27B, 14B y 9B para consumo.

Su relevancia radica en que aborda una tarea muy concreta (evasion de detectores de texto generado por IA manteniendo fidelidad factual) con evaluaciones publicadas frente a GPTZero y un detector propio (DualDet-v3), algo poco habitual en modelos de este tipo. La licencia heredada de Mistral AI Research License (MRL-0.1) restringe el uso a investigacion y fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122.610.069.504 (122,6 B) |
| Parametros activos | No aplica (modelo denso, 122,6 B activos) |
| Longitud de contexto | No disponible en la model card; el ejemplo de despliegue usa `--max-model-len 4096` |
| Tipos de cuantizacion | BF16 (maestro), FP8 (`FP8_BLOCK`), INT8, NVFP4 hibrido (NVFP4+FP8), NVFP4 puro, W4A16, AWQ, GGUF, MLX 8/6/4/3 bits |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MRL-0.1 (Mistral AI Research License, solo investigacion / no comercial) |
| Formato de pesos | safetensors (BF16, 51 shards, 228,4 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6 B parametros, y se presenta como un ajuste fino "one-shot" orientado a la tarea de humanizacion de escritura. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de alineamiento posterior.

La innovacion tecnica principal no esta en la arquitectura sino en el procedimiento de evaluacion y en el prompt certificado: el autor publica un prompt con delimitadores `[INST]` de Mistral y unos parametros de decodificacion concretos (`temperature=1.02`, `top_p=0.96`, `min_p=0.020`, `presence_penalty=0.09`, stop tokens `["[INST]", "</s>"]`) que definen el comportamiento esperado. El modelo esta disenado para una unica pasada (`K=1`) sobre el borrador, sin iteracion ni instrucciones adicionales, y con la restriccion explicita de no inventar datos ni omitir puntos del original.

## Capacidades

- Generacion de texto en ingles orientada a reescritura estilistica (humanizacion de borradores).
- Preservacion de fidelidad factual: mantiene hechos, nombres propios, numeros, fechas, citas directas, URLs, placeholders, encabezados y avisos de seguridad de forma literal.
- Mantencion de la estructura del original: parrafos, listas numeradas y vinetas.
- Conservacion del registro, la voz y el punto de vista del texto de entrada.
- Control de longitud: instruccion de mantener la extension cercana al original.
- Soporte de prompt con formato `[INST] ... [/INST]` propio de la familia Mistral.
- Capacidades multilingues: no disponibles; el modelo declara unicamente ingles.
- Tool calling, function calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reescritura de articulos y entradas de blog: el modelo recibe un borrador con `[INST]` y devuelve una version con estilo humano manteniendo estructura y datos; es adecuado porque el prompt certificado ya impone esas restricciones y el modelo fue ajustado especificamente para esa tarea.
- Preparacion de documentacion tecnica para publicacion: util para suavizar textos generados por otros modelos manteniendo intactos codigos, URLs, cifras y nombres de API, gracias a la instruccion de preservacion literal.
- Redaccion de correos y comunicaciones internas: se puede pasar un borrador generado por IA y obtener una version con registro natural; el modelo conserva el punto de vista y el registro del original.
- Generacion de contenido para marketing con control de fidelidad: al exigir que no se inventen claims ni datos, encaja en flujos donde la exactitud factual es critica y no se puede permitir alucinacion creativa.
- Investigacion sobre deteccion de texto generado por IA: el modelo publica metricas frente a GPTZero 5.0b y DualDet-v3, por lo que sirve como referencia en estudios academicos sobre evasion de detectores (uso permitido por la licencia MRL).
- Evaluacion comparativa de cuantizaciones: al existir variantes FP8, NVFP4, AWQ, GGUF y MLX, el checkpoint BF16 permite generar cuantizaciones propias y medir la degradacion de calidad en la tarea de humanizacion.
- Fine-tuning posterior sobre dominios especificos: al ser un maestro BF16 sin cuantizar, es la fuente recomendada para ajustes adicionales en estilo o idioma (siempre dentro de los terminos de la licencia MRL).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (evaluacion en una sola pasada, `K=1`):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (hibrido NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En el conjunto `student_docs_30`, el BF16 reporta 93,3% en Live GZ5, 90,0% en Live PG41, 86,7% en Live Joint y 100% en Mech. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparaciones con modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para el BF16 maestro: aproximadamente 228,4 GiB solo de pesos, mas overhead de activaciones y cache KV; el autor recomienda 4x 80 GB o 2x 180 GB para servir el modelo.
- Variante FP8: 115,0 GiB, apta para 2x 80 GB o 1x H200/B200 de 141-180 GB.
- Variante NVFP4 hibrida: 79,64 GiB, desplegable en 1x H100/H200 de 80 GB con margen limitado.
- Variantes GGUF, AWQ y W4A16: pensadas para configuraciones de menor VRAM; no se especifican cifras exactas en la informacion disponible.
- Modelos Mini destilados (27B, 14B, 9B): orientados a GPU de consumo, aunque no se detallan requisitos concretos.
- Opciones de despliegue: vLLM es el ejemplo oficial (`--tensor-parallel-size 4 --max-model-len 4096 --enable-prefix-caching`); tambien existen formatos GGUF (compatible con llama.cpp/Ollama) y MLX (Apple Silicon).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b | 122,6 B denso | No disponible (ejemplo a 4096) | Humanizacion de texto | MRL-0.1 (no comercial) | Hugging Face, familia de cuantizaciones y minis |
| Mistral-Large-Instruct-2411 (base) | 122,6 B denso | No disponible en la informacion | Instrucciones generales | MRL-0.1 | Hugging Face |
| Humanizer Mini 27B / 14B / 9B | 27 B / 14 B / 9 B | No disponible | Humanizacion de texto | No disponible | Hugging Face (destilados de v195b) |

No se dispone de datos en la informacion proporcionada para comparar con otros humanizadores de terceros ni con modelos de la misma categoria en benchmarks estandar.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso permitido solo para investigacion y fines no comerciales; cualquier uso comercial requiere licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo en Hugging Face.
- Modelo unicamente en ingles: no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion: aunque el prompt certificado prohibe inventar datos, no hay garantia mecanica de cumplimiento; conviene validar hechos criticos en produccion.
- Tarea muy especializada: no es un modelo de proposito general; su uso fuera de la reescritura estilistica no esta evaluado.
- El modelo esta disenado para evadir detectores de texto generado por IA, lo que puede tener implicaciones eticas y de politica de uso en plataformas educativas o editoriales.
- Longitud de contexto efectiva no documentada; el ejemplo oficial limita a 4096 tokens.
- Repositorio de gran tamano (245,2 GB) y pesos BF16 de 228,4 GiB: requiere infraestructura de servidor para su uso directo.
- Sin datos publicados sobre sesgos, evaluaciones de seguridad ni comportamiento fuera del dominio de humanizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Variantes de la familia: https://huggingface.co/ecogpt/humanizer-v195b-FP8 · https://huggingface.co/ecogpt/humanizer-v195b-INT8 · https://huggingface.co/ecogpt/humanizer-v195b-nvfp4 · https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure · https://huggingface.co/ecogpt/humanizer-v195b-W4A16 · https://huggingface.co/ecogpt/humanizer-v195b-AWQ · https://huggingface.co/ecogpt/humanizer-v195b-GGUF · https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit · https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Modelos Mini: https://huggingface.co/ecogpt/humanizer-mini-27b · https://huggingface.co/ecogpt/humanizer-mini-14b · https://huggingface.co/ecogpt/humanizer-mini-9b
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/ · https://ecogpt.com/about · https://ecogpt.com/study · https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
