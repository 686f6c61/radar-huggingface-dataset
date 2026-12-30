# Cheblan/Qwen3.8-Flash-Next-faf

## Resumen
Qwen3.8-Flash-Next-faf es una cuantizacion GPTQ pre-empaquetada del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario Cheblan. Lo que la distingue no es el modelo base, sino el formato: un unico fichero `weights.faf` (65,55 GiB) en formato binario propietario `faf v6`, disenado para el motor de inferencia `faf` sobre memoria unificada AMD Strix Halo (gfx1151, Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533). El objetivo es ejecutar un MoE de 125B parametros en hardware consumer de AMD sin GPU dedicada.

El modelo base tiene 125B parametros totales y aproximadamente 6B activos, con 48 capas hibridas (36 GDN y 12 QSA), 512 expertos enrutados con top-10 mas un experto compartido, y una cabeza MTP para decodificacion especulativa. La cuantizacion cubre todos los tensores por debajo de q8 con GPTQ de calibracion a 1.048.576 tokens en FP64 con ActOrder y `static_groups=True`, sin fallbacks a RTN estatico.

Su relevancia practica es acotada pero clara: es una de las pocas publicaciones que documenta de forma exhaustiva la deriva de calidad frente a BF16 (KLD, top-1, delta PPL) en cuatro suites, incluida una de contexto largo a 32K y seguimiento de tokens especiales, algo habitual en releases serios. El coste es la dependencia total de un motor propietario y de una arquitectura de hardware concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido: 48 capas (36 GDN + 12 QSA), 512 expertos enrutados top-10 + 1 experto compartido, con capa MTP |
| Parametros totales | 125B |
| Parametros activos | ~6B |
| Longitud de contexto | 1.048.576 tokens de calibracion (256 x 4.096 con QSA @ 4.096); ventana maxima del modelo base no confirmada en la informacion disponible |
| Tipos de cuantizacion | GPTQ ActOrder FP64 por grupos: q4g128 (exp_gu, exp_down, gdn_in), q4g64 (mtp_fc), q6g64 (sh_gu, sh_down, gdn_out, attn_qkv, ple_kv), q8g64 (attn_o, hc_down, hc_up, lm_head), bf16 (embed) |
| Idiomas soportados | no disponible (la mezcla de calibracion incluye 80,5% EN/codigo, 8,6% multilingue, 7,8% ruso y 3,1% chino) |
| Licencia | qwen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | `.faf` (faf v6), fichero unico de 65,55 GiB / 70.388.527.104 B; no es GGUF ni safetensors estandar |
| Tamano del repo | 123,1 GB |
| Libreria / pipeline | `faf` / image-text-to-text |
| Checksums | prebuilt_fingerprint `b4836181ed96bacf`, source_fingerprint `d1121c2771a0beb1` |

## Arquitectura y entrenamiento
La arquitectura combina capas GDN (34 de los 48 modulos troncales) con capas QSA de atencion, un patron hibrido pensado para reducir el coste de atencion en contextos muy largos. El bloque MoE usa 512 expertos enrutados con top-10 activos y un experto compartido siempre activo, lo que explica la relacion 125B/6B. Incluye una capa `mtp.layers.0` para decodificacion especulativa y un modulo `ple_kv`.

El proceso de cuantizacion esta completamente documentado en el repositorio Cheblan/faf (`tools/quantize_qwen_gptq.py`, `tools/convert_qwen4exp.cpp`, `tools/calib/render_calib.py`). Se emplea GPTQ en precision FP64 con ActOrder, `damp=0.05`, `static_groups=True` y Shrink512 con tau=384 sobre el corpus de calibracion de 1M tokens. El corpus `calib_1m_v31.jsonl` contiene 2.827 registros UTF-8 (9,77 MB) bajo licencias compatibles con AGPL-3.0 (Apache-2.0, CC-BY-4.0, ODC-By-1.0, MIT), con un conjunto held-out `ood_v3.jsonl` de 113 registros sin solapamiento de 50 caracteres. El tensor renderizado es `calib_qwen38_1m_v31.pt` con `zero-EOT = 75/256`.

No se dispone de informacion sobre los datos de preentrenamiento del modelo base, ni sobre si se aplicaron RLHF o DPO, ni sobre su composicion de dataset.

## Capacidades
- Generacion de texto y conversacion multi-turno, con plantilla de chat Jinja incluida (`chat_template.jinja`) y pipeline `image-text-to-text`, lo que indica entrada de imagen y texto.
- Razonamiento extendido mediante etiquetas think, presentes en el modelo y monitorizadas en la evaluacion de deriva de logits.
- Tool calling y function calling: la evaluacion rastrea especificamente los tokens `<tool_call>` y `</tool_call>`.
- Escenarios agente y multi-turno con herramientas: el corpus de calibracion dedica 44 chunks a `agentic_multiturn_tools`.
- Generacion de codigo e instrucciones: 42 chunks de `code_instruct` en la calibracion.
- Matematicas y STEM con modo de razonamiento: 34 chunks de `math_stem_think`.
- Decodificacion especulativa mediante la capa MTP incluida en el paquete.
- Capacidad multilingue: la calibracion cubre ingles, ruso y chino, ademas de un bloque multilingue generico; el listado oficial de idiomas no esta disponible.
- Proyeccion de direccion de rechazo integrada en el servidor `faf-server` (`uncensor = on`), sin ficheros sidecar externos.

## Casos de uso
- Asistente conversacional de contexto largo en local: con 128 GB de memoria unificada en Strix Halo, el modelo puede mantener conversaciones extensas sin paginar a disco, y la suite de evaluacion a 32K indica que la degradacion por cuantizacion se mantiene controlada (KLD medio 0,093 a 32K frente a 0,131 a 4K en WT2).
- Agente con herramientas en estaciones de trabajo AMD: el soporte de tool calling y la capa MTP permiten ciclos de razonamiento-accion mas rapidos, y el modelo cabe en un unico equipo sin GPU dedicada.
- Generacion de codigo en pipelines de desarrollo: los 42 chunks de `code_instruct` y los 44 de `agentic_multiturn_tools` en calibracion apuntan a un ajuste razonable para tareas de edicion de codigo asistida por herramientas.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` habilita extraccion de informacion de capturas, diagramas y documentos escaneados combinada con texto.
- Razonamiento matematico y STEM con traza explicita: el modo think permite usar el modelo en tareas donde se requiere justificacion intermedia, verificable por los tokens de cierre.
- Prototipado de investigacion en cuantizacion: el paquete incluye corpus, scripts y metricas KLD por suite, lo que lo convierte en una referencia reproducible para estudiar el impacto de GPTQ ActOrder en MoE hibridos.
- Despliegue de un asistente multilingue en entornos con restricciones de conectividad, al ejecutarse integramente en local.

## Benchmarks y rendimiento

Evaluacion de calidad de la cuantizacion frente a la referencia BF16 del propio checkpoint (no son benchmarks de tarea como MMLU o HumanEval):

| Suite | Version | KLD medio | p50 | p95 | max | Top-1 | Delta PPL | PPL BF16 |
|---|---|---|---|---|---|---|---|---|
| WT2-4K (4.095) | old | 0,14077 | 0,00276 | 0,84289 | 8,7119 | 92,89% | +0,0731 | 1,4327 |
| WT2-4K (4.095) | v3.1 | 0,13057 | 0,00256 | 0,77291 | 4,5799 | 92,77% | +0,0851 | 1,4327 |
| OOD-v3-4K (4.095) | old | 0,12880 | 0,01034 | 0,65384 | 7,9494 | 90,70% | +0,0580 | 4,2700 |
| OOD-v3-4K (4.095) | v3.1 | 0,14714 | 0,00958 | 0,83647 | 6,5254 | 90,53% | +0,0293 | 4,2700 |
| S4K (297) | old | 0,11212 | 0,03495 | 0,39338 | 7,5501 | 84,85% | +0,3535 | 6,3008 |
| S4K (297) | v3.1 | 0,09062 | 0,03157 | 0,30319 | 4,1614 | 86,87% | +0,2105 | 6,3008 |
| WT2-32K tail (4.095) | old | 0,10993 | 0,04476 | 0,40579 | 5,6587 | 86,18% | +0,1076 | 4,3139 |
| WT2-32K tail (4.095) | v3.1 | 0,09298 | 0,03969 | 0,36069 | 2,4401 | 87,47% | +0,0648 | 4,3139 |

Deriva de logits en tokens especiales (`mean(Tc - Fc)`, valores parciales disponibles):

| Suite | Version | think apertura | think cierre | tool_call apertura | tool_call cierre | im_end | endoftext |
|---|---|---|---|---|---|---|---|
| WT2-4K | old | -0,3859 | -0,4223 | -0,2355 | +0,0146 | -0,6609 | -0,9477 |
| WT2-4K | v3.1 | +0,2145 | +0,0934 | +0,2401 | +0,0968 | +0,5341 | -0,3873 |
| OOD-v3-4K | old | +0,2685 | +0,2695 | +0,2843 | +0,3600 | +0,5861 | +0,4436 |
| OOD-v3-4K | v3.1 | +0,1188 | +0,0465 | +0,2356 | +0,2073 | +0,4075 | +0,0894 |

No constan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de terceros en la informacion disponible.

## Requisitos de hardware
- Espacio en disco: el repo completo ocupa 123,1 GB; el fichero canonico de pesos es de 65,55 GiB.
- Memoria de inferencia: el autor recomienda AMD Ryzen AI Max+ 395 con 128 GB de LPDDR5X-8533 (memoria unificada), que debe alojar los 65,55 GiB de pesos mas buffers de contexto y KV. No se publican cifras de VRAM para GPU dedicada.
- GPU compatibles: orientado a AMD gfx1151 (RDNA 3.5, Strix Halo). No hay datos de soporte en NVIDIA ni en GPU consumer de 24 GB o 48 GB.
- Cabida en hardware consumer: si, pero en una plataforma concreta de memoria unificada de 128 GB; no cabe en GPU de escritorio convencionales.
- Motores de despliegue: `faf` (`faf-server`) es el unico soportado; no hay conversion documentada a vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario `.faf`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-faf (este) | 125B / ~6B activos | calibrado a 1M tokens; ventana no confirmada | GPTQ ActOrder q4/q6/q8 en formato `.faf` | qwen-community-license-1.0 | HF, motor `faf` |
| Qwen/Qwen3.8-Flash-Next (base) | 125B / ~6B activos | no disponible | BF16 de referencia | qwen-community-license-1.0 | HF |
| Otras cuantizaciones del mismo base en GGUF o AWQ | 125B / ~6B activos | no disponible | GGUF / AWQ | heredada del base | no disponible en la informacion recogida |

El autor mantiene una coleccion de cuantizaciones `faf` (coleccion "faf quantizations") y una version anterior del build (arm `old`) de este mismo checkpoint, cuyos datos aparecen en las tablas de evaluacion. No hay comparacion con modelos de terceros de tamano equivalente en la informacion disponible.

## Limitaciones y advertencias
- El formato `.faf` es propietario: no hay ruta de uso con llama.cpp, vLLM, Ollama, TGI ni transformers estandar. La adopcion esta ligada al mantenimiento del proyecto Cheblan/faf.
- La evaluacion presentada mide fidelidad frente al BF16 del propio checkpoint (perdida por cuantizacion), no calidad absoluta del modelo base. No hay benchmarks de tarea que permitan compararlo con otros modelos.
- La deriva de logits en tokens especiales es significativa en WT2-4K: `endoftext` queda en -0,387 y `im_end` en +0,534 en la version v3.1, lo que puede afectar a la robustez de cierres de turno y tool calling en contextos de 4K.
- En OOD-v3-4K la version v3.1 empeora el KLD medio respecto a `old` (0,14714 frente a 0,12880) y la p95 tambien sube (0,836 frente a 0,654): la mejora no es uniforme fuera de dominio.
- La cuantizacion q4g128 en los expertos enrutados implica perdida de precision que se acumula en tareas de precision numerica fina, como matematicas o codigo de baja tolerancia.
- El corpus de calibracion esta dominado por ingles y codigo (80,5%); el soporte de otros idiomas puede degradarse mas que el de ingles.
- La proyeccion de direccion de rechazo integrada (`uncensor = on`) elimina salvaguardas de rechazo por diseno: el operador asume la responsabilidad de filtrar contenidos y de cumplir la licencia y la normativa aplicable.
- Licencia qwen-community-license-1.0: es una licencia comunitaria, no Apache-2.0 ni MIT. Conviene revisar las condiciones de uso comercial y los requisitos de atribucion antes de desplegar en produccion.
- El pipeline declarado es `image-text-to-text`, pero no se documentan detalles de resolucion de imagen, numero de imagenes por prompt ni evaluacion de calidad multimodal.
- Las advertencias habituales de un MoE de 125B aplican: riesgo de alucinacion en tareas factuales, sensibilidad al formato de la plantilla de chat y dependencia de la configuracion de MTP para el rendimiento de decodificacion especulativa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cheblan/Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia `faf`: https://github.com/Cheblan/faf
- Coleccion de cuantizaciones `faf`: https://huggingface.co/collections/Cheblan/faf-quantizations
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next (fichero LICENSE del repo)
