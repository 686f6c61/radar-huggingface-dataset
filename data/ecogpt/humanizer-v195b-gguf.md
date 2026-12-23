# ecogpt/humanizer-v195b-GGUF

## Resumen

EcoHuman-1 (`ecogpt/humanizer-v195b-GGUF`) es un fine-tuning denso de 122.600 millones de parametros derivado de `mistralai/Mistral-Large-Instruct-2411`, desarrollado por Karsten Palmer para EcoGPT. Su proposito concreto es actuar como "humanizador" de texto: reescribe borradores generados por IA para que suenen a escritura humana natural, manteniendo la estructura de parrafos, los hechos, nombres propios, cifras, citas y encabezados del original. El modelo esta especializado en una unica tarea de reescritura en un solo paso, no es un asistente generalista.

El repositorio publicado contiene exclusivamente cuantizaciones GGUF calibradas con un fichero `imatrix.dat` especifico del dominio, con rangos que van desde `Q8_0` (121,33 GiB) hasta `IQ2_XXS` (30,2 GiB). Los ficheros de mas de 42 GiB se dividen en fragmentos de menos de 40 GiB para respetar el limite de 50 GB por archivo de Hugging Face, y `llama.cpp` carga automaticamente la primera parte. El modelo solo soporta ingles y su licencia heredada de Mistral es de investigacion y uso no comercial.

La relevancia actual del modelo radica en su enfoque de evaluacion: el autor publica metricas contra detectores reales como GPTZero 5.0b y un conjunto propio denominado EcoSlop-9B, lo que permite medir de forma objetiva la "tasa de humanidad" del texto generado y la fidelidad mecanica de la reescritura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Large-Instruct-2411); detalles internos de capas y atencion no disponibles |
| Parametros totales | 122.610.069.504 (122,6B) |
| Parametros activos | No aplica: modelo denso (122,6B activos) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso de `llama-server` configura `-c 4096` |
| Tipos de cuantizacion | GGUF con `imatrix.dat` de dominio: Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, IQ3_XXS, IQ2_XXS. Excluidos tras el smoke gate: Q2_K e IQ2_XS. Variantes adicionales del mismo modelo en FP8, INT8, NVFP4, W4A16, AWQ y MLX (8/6/4/3 bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mrl` (Mistral AI Research License 0.1, uso no comercial y solo investigacion; uso comercial requiere licencia aparte de Mistral AI) |
| Formato de pesos | GGUF (cuantizaciones); el maestro BF16 esta en `ecogpt/humanizer-v195b` |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Large-Instruct-2411`, un transformer denso de 122,6B parametros, y se ha fine-tuneado especificamente para la tarea de reescritura humanizadora. No hay informacion publicada en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO sobre el fine-tuning. La arquitectura interna (numero de capas, cabezas de atencion, dimensiones de embedding) no se detalla en la informacion disponible.

La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de cuantizacion: se genera un `imatrix.dat` calibrado para el dominio de humanizacion, lo que permite que las cuantizaciones de baja precision (hasta IQ2_XXS) preserven el comportamiento de reescritura. El autor valida cada cuantizacion con un "smoke gate" de 16 documentos sobre EcoSlop-9B y descarta las que colapsan, como Q2_K e IQ2_XS. Ademas se publican parametros de decodificacion "certificados" para la tarea: temperatura 1,02, top_p 0,96, min_p 0,020 y presence_penalty 0,09, con tokens de parada `[INST]` y `</s>`.

## Capacidades

- Reescritura de texto en un solo paso para que suene a escritura humana, manteniendo estructura de parrafos, listas numeradas y vinetas.
- Preservacion explicita de hechos, nombres propios, numeros, fechas, citas directas, URL, marcadores de posicion, encabezados y salvaguardas.
- Instruccion de no omitir puntos ni inventar detalles, conocimiento externo ni afirmaciones, manteniendo la longitud cercana al original.
- Formateo de prompts con delimitadores `[INST]` de Mistral.
- Capacidad de generacion de texto en ingles unicamente.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Humanizacion de articulos de blog y contenidos editoriales: se pasa un borrador generado por IA con el prompt certificado y el modelo lo reescribe en un solo paso manteniendo estructura y hechos, util para editoriales que necesitan reducir la huella detectable de texto sintetico.
- Reescritura de documentacion tecnica y manuales: el modelo preserva numeros, fechas, URL y encabezados, lo que permite reescribir guias tecnicas sin alterar especificaciones ni referencias.
- Adaptacion de correos comerciales y comunicaciones corporativas: se reescribe el borrador manteniendo el registro y el punto de vista, adecuado para equipos de marketing que quieren un tono mas natural en comunicaciones masivas.
- Preparacion de textos para publicacion academica o educativa no comercial: el modelo puede reescribir apuntes y materiales docentes manteniendo citas y referencias, uso amparado por la licencia de investigacion.
- Evaluacion y auditoria de detectores de IA: gracias a las metricas publicadas contra GPTZero 5.0b y EcoSlop-9B, investigadores pueden usar el modelo como referencia para estudiar la robustez de detectores.
- Generacion de variantes de un mismo texto: con temperatura 1,02 y top_p 0,96 se pueden producir multiples reescrituras del mismo borrador para test A/B de tono y estilo.
- Investigacion sobre fidelidad de reescritura: el conjunto de metricas "Mech Fidelity" y "Loops/Bad" permite estudiar el compromiso entre naturalidad y fidelidad mecanica en modelos grandes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluacion en un solo paso, K=1):

| Checkpoint | Tamano | Live GPTZero 5.0b (All-112) | EcoSlop-9B All-112 (GZ / PG / Joint) | RegMech |
|---|---:|---:|---:|---:|
| `ecogpt/humanizer-v195b` (BF16 master) | 228,4 GiB | 89/112 (79,5%) | 91 / 104 / 91 | 92,9% |
| `ecogpt/humanizer-v195b-FP8` (`FP8_BLOCK`) | 115,0 GiB | 89/112 (79,5%) | 88 / 105 / 88 | 93,8% |
| `ecogpt/humanizer-v195b-nvfp4` (Hybrid NVFP4+FP8) | 79,64 GiB | 90/112 (80,4%) | 93 / 104 / 92 | 91,1% |

En `student_docs_30`, el maestro BF16 certifica 93,3% en Live GZ5, 90,0% en Live PG41, 86,7% en Live Joint y 100% en Mech.

Rendimiento de las cuantizaciones GGUF en el smoke gate de 16 documentos (EcoSlop-9B):

| Quant | Tamano total | Smoke-16 GZ5 | Smoke-16 PG41 | Smoke-16 Joint | Mech Fidelity | Loops/Bad |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (4 partes) | 121,33 GiB | 2/8 | 6/8 | 2/8 | 62,5% | 0 |
| Q6_K (3 partes) | 93,68 GiB | 3/8 | 5/8 | 3/8 | 62,5% | 0 |
| Q5_K_M (3 partes) | 80,55 GiB | 5/8 | 6/8 | 5/8 | 62,5% | 0 |
| Q4_K_M (2 partes) | 68,19 GiB | 2/8 | 6/8 | 2/8 | 75,0% | 0 |
| IQ4_XS (2 partes) | 60,94 GiB | 1/8 | 4/8 | 1/8 | 75,0% | 0 |
| Q3_K_M (2 partes) | 55,04 GiB | 2/8 | 5/8 | 2/8 | 50,0% | 0 |
| Q3_K_S (2 partes) | 49,22 GiB | 2/8 | 5/8 | 2/8 | 62,5% | 0 |
| IQ3_XXS (2 partes) | 43,78 GiB | 3/8 | 5/8 | 3/8 | 50,0% | 0 |
| IQ2_XXS | 30,2 GiB | 3/8 | 5/8 | 3/8 | 75,0% | 0 |

Excluidos tras colapso en el smoke gate: Q2_K (joint 1/8) e IQ2_XS (joint 2/8).

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 30,2 GiB para IQ2_XXS hasta 121,33 GiB para Q8_0, pasando por 68,19 GiB (Q4_K_M) y 80,55 GiB (Q5_K_M). Hay que anadir overhead de contexto KV; el ejemplo oficial usa `-c 4096`.
- GPU recomendadas: para las cuantizaciones de menor tamano, una GPU de 48 GB (A6000, L40S) o un par de RTX 4090 de 24 GB en configuracion multi-GPU; para Q8_0 y Q6_K se necesita un nodo con 128 GB o mas (H100 80GB en pareja, A100 80GB en pareja).
- Cabe en consumer GPU: solo las cuantizaciones IQ2_XXS (30,2 GiB) e IQ3_XXS (43,78 GiB) son viables en configuraciones de 2x RTX 4090 o una RTX 5090 de 32 GB; Q4_K_M (68,19 GiB) requiere al menos 3x RTX 4090 o una GPU profesional de 80 GB.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando oficial publicado), y por compatibilidad de formato GGUF, Ollama y otros runners basados en llama.cpp. No se documentan instrucciones para vLLM ni TGI con estas cuantizaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 647,5 GB en total al contener todas las cuantizaciones; conviene descargar solo el fichero o conjunto de partes de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| EcoHuman-1 (`humanizer-v195b-GGUF`) | 122,6B denso | No disponible (ejemplo con 4096) | Humanizacion de texto en un solo paso | MRL 0.1 (no comercial) | GGUF, FP8, INT8, NVFP4, W4A16, AWQ, MLX |
| Mistral-Large-Instruct-2411 (modelo base) | 122,6B denso | No disponible en la informacion | Asistente generalista | MRL 0.1 | Pesos completos |
| EcoHuman Mini 27B / 14B / 9B (misma familia) | 27B / 14B / 9B | No disponible | Humanizacion destilada de EcoHuman-1 | MRL 0.1 | Repositorios propios en Hugging Face |

La comparativa con alternativas de terceros de la misma categoria (modelos humanizadores) no esta disponible en la informacion proporcionada. Frente al modelo base, EcoHuman-1 sacrifica generalidad a cambio de una tarea especializada con metricas de humanidad publicadas; frente a los Mini de la misma familia, ofrece mayor fidelidad mecanica a costa de un requisito de VRAM mucho mayor.

## Limitaciones y advertencias

- Licencia MRL 0.1: uso exclusivamente no comercial y de investigacion; cualquier uso comercial requiere una licencia separada de Mistral AI.
- Obligacion de atribucion (MRL §2.3): cualquier uso permitido, derivado, benchmark o publicacion debe acreditar a EcoGPT con enlaces a ecogpt.com y al repositorio `ecogpt/humanizer-v195b-GGUF`.
- Solo ingles: no hay soporte multilingue documentado; el prompt certificado pide mantener el idioma original, pero el modelo solo declara `en`.
- Riesgo de alucinacion y de omision: aunque el prompt instruye preservar hechos y no inventar detalles, no hay garantia formal; conviene revisar la salida en textos con datos criticos.
- Modelo especializado: no es un asistente generalista ni soporta tool calling, agentes ni vision; usarlo fuera de la tarea de reescritura puede dar resultados pobres.
- Cuantizaciones agresivas: Q2_K e IQ2_XS se excluyeron por colapso en el smoke gate; IQ3_XXS y Q3_K_M muestran Mech Fidelity del 50%, lo que indica perdida notable de fidelidad mecanica.
- Parametros de decodificacion certificados: desviarse de temperatura 1,02, top_p 0,96, min_p 0,020 y presence_penalty 0,09 puede degradar la calidad de la reescritura.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, pero al derivar de Mistral-Large-Instruct-2411 hereda los del modelo base.
- El modelo se presenta como humanizador frente a detectores; su uso para evadir sistemas de deteccion de IA en contextos academicos o editoriales puede tener implicaciones eticas y legales que el usuario debe evaluar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ecogpt/humanizer-v195b-GGUF
- Maestro BF16: https://huggingface.co/ecogpt/humanizer-v195b
- Variante FP8: https://huggingface.co/ecogpt/humanizer-v195b-FP8
- Variante INT8: https://huggingface.co/ecogpt/humanizer-v195b-INT8
- Variante NVFP4 Hybrid: https://huggingface.co/ecogpt/humanizer-v195b-nvfp4
- Variante NVFP4 Pure: https://huggingface.co/ecogpt/humanizer-v195b-NVFP4-Pure
- Variante W4A16: https://huggingface.co/ecogpt/humanizer-v195b-W4A16
- Variante AWQ: https://huggingface.co/ecogpt/humanizer-v195b-AWQ
- Variantes MLX (8/6/4/3 bits): https://huggingface.co/ecogpt/humanizer-v195b-MLX-8bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-6bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-4bit, https://huggingface.co/ecogpt/humanizer-v195b-MLX-3bit
- Minis de la familia: https://huggingface.co/ecogpt/humanizer-mini-27b, https://huggingface.co/ecogpt/humanizer-mini-14b, https://huggingface.co/ecogpt/humanizer-mini-9b
- Modelo base: https://huggingface.co/mistralai/Mistral-Large-Instruct-2411
- Autor en Hugging Face: https://huggingface.co/karsten-ml
- EcoGPT: https://ecogpt.com/
- Sobre EcoGPT: https://ecogpt.com/about
- ecogpt.co: https://www.ecogpt.co/
- Sobre ecogpt.co: https://www.ecogpt.co/about
- GPT personalizado EcoGPT en ChatGPT: https://chatgpt.com/g/g-674bac0e16e48191a362554505928abe-ecogpt
- Contacto comercial de Mistral AI: https://mistral.ai/contact/
