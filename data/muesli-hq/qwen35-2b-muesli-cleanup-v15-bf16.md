# Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16

## Resumen

qwen35-2b-muesli-cleanup-v15-bf16 es un ajuste fino completo del modelo base Qwen/Qwen3.5-2B (1.881.825.088 parametros) desarrollado por Muesli-HQ para limpiar transcripciones de voz a texto en la aplicacion de dictado macOS Muesli. El modelo recibe la salida cruda de un ASR (opcionalmente acompanada de contexto de pantalla: aplicacion enfocada, documento, URL, texto seleccionado u OCR) y devuelve el texto que el hablante habria escrito, corrigiendo errores claros de reconocimiento, eliminando muletillas, aplicando autocorrecciones explicitas e implicitas y dando formato a correos, listas y notas.

La relevancia practica reside en que resuelve un problema especifico de producto (post-procesado de dictado en dispositivo) con un modelo pequeno de 2B parametros, licencia Apache 2.0 y pesos en safetensors bf16 (3,5 GB), lo que permite despliegue local en equipos Apple Silicon mediante una variante MLX de 8 bits publicada por el mismo autor. El modelo es solo de limpieza: no realiza reconocimiento de voz y esta entrenado exclusivamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo qwen3_5_text, segun tags del Hub); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento con max length 2.048 y generacion limitada a 1.024 tokens nuevos |
| Tipos de cuantizacion | bf16 (pesos publicados); variante MLX 8-bit publicada aparte (Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 3,5 GB; repo de 3,8 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de Qwen/Qwen3.5-2B con transformers 5.20, pesos maestros en fp32, optimizador AdamW, learning rate 1e-5 con 200 pasos de warmup, batch efectivo de 16 y longitud maxima de 2.048, con la perdida calculada solo sobre la respuesta. Una epoca equivale a 10.647 pasos ejecutados en una unica A100 durante 4,6 horas. La perdida final de evaluacion fue 0,161, aunque el autor advierte que el split de evaluacion contiene objetivos de estilo antiguo y no es comparable con las perdidas de la version v14.

El entrenamiento usa el conjunto blend-v15, con 170.350 pares de limpieza que cubren correo, chat, documentos, prompts para agentes de IA, codigo, hojas de calculo y presentaciones, cajas de busqueda y dictados largos. Los datos fueron generados por modelos abiertos ejecutados en Fireworks (DeepSeek, MiniMax) y por Claude, y verificados por jueces de otra familia (GLM 5.3, Kimi K3/K3.1). blend-v15 parte de blend-v14 con una especificacion escrita revisada: listas en correos y prompts de IA, maquetacion de correos, parrafos para dictados largos, conservacion de aperturas discursivas, autocorrecciones implicitas, eliminacion de "like" aproximativo, formatos de moneda/ID/telefono/terminos tecnicos y reparacion de ciertos errores de ASR; se reescribieron y reverificaron unos 18.000 objetivos de v14 y se anadieron 15.354 filas nuevas. No se uso ningun clip ni texto de Voice Arena para entrenar.

El prompt de inferencia debe coincidir exactamente con el de entrenamiento: un unico turno de usuario, sin mensaje de sistema, decodificacion voraz (temperatura 0 / top_k=1, sin penalizacion de repeticion), maximo 1.024 tokens nuevos y parada en `<|im_end|>`. La cadena se construye manualmente con etiquetas think vacias entre la apertura de asistente y el texto generado, e incluye un bloque de contexto de aplicacion opcional con recorte a 1.200 caracteres.

## Capacidades

- Limpieza de transcripciones ASR en ingles: correccion de errores claros de reconocimiento y de nombres, siglas y terminos tecnicos usando el contexto de pantalla.
- Eliminacion de muletillas ("um", "uh", "like") y aplicacion de borrados explicitos tipo "scratch that".
- Autocorrecciones explicitas e implicitas ("ten requests a minute, make that five" pasa a "5 requests a minute").
- Maquetacion de correos: linea de saludo, parrafos y despedida.
- Conversion de tres o mas tareas o elementos en listas para notas, correos, prompts de IA y chat de trabajo; los mensajes personales se mantienen como prosa.
- Formato de numeros, importes, identificadores, telefonos y terminos tecnicos tal como se teclearian ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso opcional de contexto de aplicacion (aplicacion enfocada, campo de documento, texto OCR de pantalla) solo para resolver ambiguedades, sin copiarlo a la salida.
- No es un reconocedor de voz ni un modelo generalista de chat: su tarea es exclusivamente el post-procesado de dictado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Dictado en macOS dentro de la aplicacion Muesli: el modelo recibe la salida cruda del ASR y devuelve el texto listo para insertar en el campo activo, con latencia mediana de 1,46 s por fila en la variante MLX 8-bit sobre un Apple M5 (prompts de unos 550 tokens).
- Redaccion de correos por voz: convierte un dictado continuo en un correo con saludo, parrafos y despedida, y transforma enumeraciones de tres o mas elementos en listas.
- Notas y listas de tareas: al dictar varias tareas seguidas, el modelo las separa en lista con vinetas o numeracion, manteniendo la prosa cuando el dictado es un mensaje personal.
- Prompts para agentes de IA dictados por voz: aplica formato de lista cuando corresponde y preserva la formulacion original, lo que permite encadenar el resultado directamente a un cliente de LLM.
- Chat de trabajo (Slack, Teams u similares): elimina muletillas y corrige terminos tecnicos e identificadores ("PR #4821", "v5") usando el contexto de pantalla para resolver siglas.
- Correccion de identificadores sensibles: importes ("$2,400"), telefonos ("(312) 555-0147") y numeros dictados se escriben con el formato tecleado en lugar de en palabras.
- Post-procesado en pipelines de ASR propios: cualquier salida de un reconocedor en ingles puede pasarse por este modelo con el prompt documentado para reducir la tasa de error de palabra (WER) del texto final.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos sobre la variante MLX 8-bit con una peticion a la vez:

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,01 / 45,3 | 1,46 | 64,9 / 0,92 |
| Qwen3.5 2B v14 (version anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (version anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | - | - | 54,3 / 1,23 |

Notas metodologicas del autor: el conjunto v15 held-out tiene 258 filas en 11 categorias, escritas por Kimi K3.1 Pro (familia no usada para generar filas de entrenamiento), aceptadas por GLM 5.3 y filtradas con una revision estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena Dictation Bench usa solo el split publico (151 de 761 clips, no es un envio al leaderboard): transcripciones de Parakeet unified ASR seguidas de este modelo sin contexto de pantalla, evaluadas con un unico juez Claude Opus 5.5 (el leaderboard usa mayoria 3 de 5). ZER es la proporcion de clips sin ediciones necesarias y AMEND la proporcion de caracteres editados por el juez. Los intervalos de confianza agrupados por hablante son de aproximadamente +/-7 puntos de ZER. La velocidad se midio con MLX Swift 8-bit en un Apple M5 con prompts de unos 550 tokens.

## Requisitos de hardware

- Pesos bf16: 3,5 GB en safetensors, por lo que la inferencia en precision completa requiere aproximadamente 4-5 GB de VRAM o memoria unificada, mas la cache KV (contexto de entrenamiento de 2.048 y generacion limitada a 1.024 tokens nuevos).
- Variante MLX 8-bit: pensada para aplicaciones en Apple Silicon; el autor reporta 1,46 s de mediana por fila en un Apple M5.
- GPU de datacenter: el entrenamiento se realizo en una unica A100 (4,6 h); no se publican requisitos especificos de inferencia para A100, H100 u otras.
- GPU de consumo: por tamano (menos de 2.000 millones de parametros) cabe en GPU consumer con al menos 4-6 GB de VRAM en bf16/8-bit, aunque el autor no publica pruebas en RTX 4090 ni similares.
- Despliegue: transformers 5.20 con AutoModelForCausalLM y prompt manual; la model card no menciona vLLM, llama.cpp, Ollama ni TGI. Para Apple Silicon se recomienda la variante MLX 8-bit.
- Latencia: mediana de 1,46 s por fila (MLX Swift 8-bit, Apple M5, prompts de unos 550 tokens); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (v15 held-out WER % / exact %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen35-2b-muesli-cleanup-v15-bf16 | 1.881.825.088 | no disponible (entrenado a 2.048) | 1,01 / 45,3 | Apache 2.0 | Hugging Face (safetensors bf16) y variante MLX 8-bit |
| Qwen3.5 2B v14 (version anterior de Muesli) | ~2B | no disponible | 3,38 / 19,0 | Apache 2.0 (heredada) | Hugging Face (release anterior) |
| Qwen3.5 0.8B v14 (version anterior de Muesli) | ~0,8B | no disponible | 4,00 / 17,8 | Apache 2.0 (heredada) | Hugging Face (release anterior) |
| ASR crudo sin limpieza | - | - | no medido en v15 held-out; Voice Arena ZER 54,3 % | depende del ASR | - |

No se dispone de comparativas con otros modelos de limpieza de dictado de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta otros idiomas.
- Solo limpieza: no es un reconocedor de voz; requiere una transcripcion ASR previa.
- Riesgo de alucinacion o deriva: el prompt de entrenamiento prohibe parafrasear, anadir o eliminar palabras con significado, pero el autor recomienda una salvaguarda en la aplicacion si la salida esta vacia, alcanza el limite de tokens o supera cierta longitud (la model card se corta en "longer than 3...").
- El prompt, la decodificacion voraz y la parada en `<|im_end|>` deben replicarse exactamente; usar una plantilla de chat por defecto puede degradar la calidad.
- El contexto de aplicacion debe recortarse a 1.200 caracteres y nunca debe copiarse a la salida salvo que el usuario lo haya dictado.
- En mlx-swift 0.33, el kernel de atencion Metal `attention_nax_dsplit` fallo al compilar con algunos prompts largos (un bloque de 40 filas de un conjunto de prompts largos para IA) y detuvo el proceso; no se observo con las builds de 0.8B ni de LFM3.
- Los resultados de v15 held-out proceden de filas sinteticas (no dictados reales) y los de Voice Arena usan un unico juez y el split publico, con intervalos de +/-7 puntos de ZER; no equivalen a un resultado de leaderboard.
- La perdida de evaluacion final (0,161) no es comparable con la de v14 por cambios en el estilo de los objetivos del split.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; el modelo base Qwen/Qwen3.5-2B debe verificarse por separado.
- El repo tiene 64 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16
- Variante MLX 8-bit: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Resultados de busqueda web: no relevantes (solo entradas sobre el alimento muesli en Wikipedia, mymuesli, Marmiton y Top Sante; no guardan relacion con el modelo).
