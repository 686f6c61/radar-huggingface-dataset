# ecogpt/humanizer-v195b-MLX-4bit

## Resumen

EcoGPT Humanizer v195b (MLX 4-bit) es un ajuste fino de tipo "humanizer" de un solo paso (one-shot) derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para la plataforma EcoGPT. Su proposito es reescribir borradores de texto para que suenen a escritura humana natural, preservando hechos, nombres propios, cifras, citas y estructura del original. El modelo es denso, con 122.600 millones de parametros (122,6B totales y activos), y se distribuye en cuantizacion afín de 4 bits para Apple Silicon mediante MLX (`group_size=64`, aproximadamente 69 GiB en disco).

La relevancia de esta ficha radica en que documenta una variante muy especializada y de gran tamano, empaquetada para hardware de consumo Apple (memoria unificada), con un conjunto de parametros de decodificacion "certificados" por el autor y metricas propias orientadas a detectores de texto generado (GPTZero y DualDet-v3). No es un modelo de proposito general: su uso esta acotado a la reescritura de estilo, y su licencia heredada de Mistral AI restringe el uso comercial sin licencia adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411) |
| Parametros totales | 122,6B (122.600 millones) |
| Parametros activos | No aplica (modelo denso: 122,6B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit afín (group_size=64); la familia incluye BF16, FP8, INT8, NVFP4, W4A16, AWQ, GGUF y MLX 8/6/4/3-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` / MRL (Mistral AI Research License 0.1), solo investigacion y no comercial |
| Formato de pesos | Safetensors (formato MLX), tamano de repo 69,0 GB |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B de parametros, y se ha ajustado como "humanizer" de un solo paso: recibe un borrador y devuelve una reescritura con voz humana, manteniendo estructura de parrafos, listas numeradas o con vinetas y todos los datos literales del original. El ajuste se ha realizado sobre el checkpoint base y se distribuye en varias cuantizaciones; esta variante concreta usa cuantizacion afín de 4 bits de MLX con `group_size=64`, lo que reduce el peso a unos 69 GiB.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor publica parametros de decodificacion "certificados" (temperatura 1,02; top_p 0,96; min_p 0,020; presence_penalty 0,09; stop tokens `[INST]` y `</s>`) y un prompt de sistema fijo con delimitadores `[INST]`, lo que sugiere que el comportamiento del modelo esta fuertemente condicionado por ese formato.

## Capacidades

- Reescritura de texto para darle un estilo de escritura humana natural, manteniendo voz, registro y punto de vista del original.
- Preservacion literal de hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores de posicion, cabeceras y salvaguardas.
- Mantenimiento de la estructura del documento: parrafos, listas numeradas y vinetas.
- Generacion de texto en ingles (unico idioma declarado).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta disenado para una unica pasada (K=1).
- Capacidades especiales: no se declaran modo de razonamiento, vision ni audio.

## Casos de uso

- Reescritura de articulos y publicaciones de blog: se introduce el borrador en el prompt certificado y el modelo devuelve una version con estilo humano, conservando citas, cifras y estructura; es adecuado porque el prompt exige preservar literalmente los datos.
- Preparacion de documentacion tecnica para revision: el modelo mantiene cabeceras, listas y terminos tecnicos, por lo que puede usarse para suavizar el tono de manuales sin alterar el contenido factual.
- Redaccion de correos y comunicaciones internas: util para dar un registro mas natural a plantillas corporativas, siempre que se revise la salida para evitar invenciones.
- Limpieza de borradores generados por otros modelos: el modelo actua como segunda pasada para reducir marcas estilisticas tipicas de texto generado, segun las metricas del autor frente a GPTZero y DualDet-v3.
- Prototipado en local sobre Apple Silicon: al estar en formato MLX 4-bit, permite experimentar con un modelo de 122,6B en equipos Apple con memoria unificada suficiente, sin depender de la nube.
- Investigacion sobre deteccion de texto generado: las metricas publicadas (GPTZero, DualDet-v3, RegMech) permiten reproducir evaluaciones de robustez de detectores en un entorno controlado, con fines de investigacion no comercial.

## Benchmarks y rendimiento

El autor publica resultados de referencia de una sola pasada (K=1) para el maestro BF16 y cuantizaciones primarias. No se proporcionan datos para la variante MLX 4-bit concreta.

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | DualDet-v3 All-112 (GZ / PG / Joint) | RegMech |
|---|---|---|---|---|
| `ecogpt/humanizer-v195b` (BF16) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el BF16 se certifica con 93,3% en Live GZ5, 90,0% en Live PG41, 86,7% en Live Joint y 100% en Mech. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo MLX 4-bit ocupa 69,0 GB; se necesita memoria unificada de al menos ~72-80 GB para cargar el modelo y dejar margen para el contexto y la generacion.
- GPU recomendadas: equipos Apple Silicon con memoria unificada alta (Mac Studio o MacBook Pro con configuraciones de 96 GB o 128 GB). En GPU NVIDIA no aplica directamente porque el formato es MLX.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 96 GB o mas; no cabe en RTX 4090 (24 GB) ni en GPUs con menos de ~70 GB.
- Opciones de despliegue: `mlx-lm` (libreria declarada). Para otras plataformas, la familia ofrece GGUF, AWQ, W4A16, FP8 e INT8, pero no esta variante MLX.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EcoGPT Humanizer v195b MLX 4-bit | 122,6B denso | No disponible | 79,5% GPTZero en BF16/FP8 (All-112); MLX 4-bit no reportado | MRL (no comercial) | Hugging Face, formato MLX |
| EcoGPT Humanizer v195b FP8 | 122,6B denso | No disponible | 79,5% GPTZero (All-112) | MRL (no comercial) | Hugging Face, 115,0 GiB |
| EcoGPT Humanizer v195b NVFP4 | 122,6B denso | No disponible | 80,4% GPTZero (All-112) | MRL (no comercial) | Hugging Face, 79,64 GiB |
| Mistral-Large-Instruct-2411 (base) | 122,6B denso | No disponible | No disponible | MRL (no comercial) | Hugging Face |

No se dispone de comparativas con otros modelos "humanizer" de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivo de investigacion y no comercial; cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion: cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al modelo.
- Solo ingles: el modelo declara `en` como unico idioma; el prompt pide mantener el idioma del original, pero no hay garantia para otros idiomas.
- Riesgo de alucinacion: aunque el prompt exige no inventar detalles, es un modelo generativo y puede alterar hechos o introducir contenido no presente en el borrador.
- Comportamiento dependiente del prompt: los parametros de decodificacion y el formato `[INST]` estan "certificados" por el autor; desviarse de ellos puede degradar la calidad.
- Formato MLX: no es portable a GPUs NVIDIA sin usar otra cuantizacion de la familia.
- Sin datos de contexto: no se especifica la longitud maxima de contexto, lo que limita la planificacion de documentos largos.
- Uso etico: el proposito declarado (evadir detectores de texto generado) puede entrar en conflicto con politicas academicas o editoriales; conviene revisar la normativa aplicable.
- Sin resultados de benchmarks de la variante MLX 4-bit: el rendimiento de esta cuantizacion concreta no esta verificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variante GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Variante MLX 8-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Mini 27B: https://huggingface.co/ecogpt/humanizer-mini-27b
- Mini 14B: https://huggingface.co/ecogpt/humanizer-mini-14b
- Mini 9B: https://huggingface.co/ecogpt/humanizer-mini-9b
- Perfil del autor: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- Estudio de EcoGPT: https://ecogpt.com/study
- ecogpt.co: https://www.ecogpt.co/
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
