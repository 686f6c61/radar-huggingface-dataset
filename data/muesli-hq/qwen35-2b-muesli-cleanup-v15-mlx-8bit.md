# Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit

## Resumen

`Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit` es un ajuste fino completo de `Qwen/Qwen3.5-2B` especializado en limpieza de transcripciones de dictado por voz. Su tarea no es conversar ni razonar de forma general, sino recibir la salida cruda de un sistema de speech-to-text (opcionalmente acompanada de contexto de la aplicacion en pantalla) y devolver el texto que el hablante habria escrito: corrige errores claros de reconocimiento, elimina muletillas, aplica autocorrecciones explicitas e implicitas, da formato a correos y listas y normaliza numeros, importes, identificadores, telefonos y terminos tecnicos.

Lo publica Muesli-HQ, el equipo de Muesli, una aplicacion de dictado para macOS, y esta distribuido en formato MLX cuantizado a 8 bits (afin, grupo 64, 1,9 GB), pensado para ejecucion local en Apple Silicon. La relevancia practica esta en que demuestra que un modelo de 2B de parametros, ajustado con datos sinteticos verificados por modelos jueces, puede superar ampliamente a la salida cruda del ASR en una tarea acotada, con latencias de alrededor de 1,5 s por fila en un Apple M5.

El modelo esta entrenado y documentado solo para ingles, con licencia Apache 2.0 y un prompt de inferencia muy estricto que debe reproducirse literalmente para obtener los resultados publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de texto (tipo `qwen3_5_text`, sin torre de vision), base Qwen3.5-2B |
| Parametros totales | No disponible (la model card no declara el recuento; el recuento de la plataforma esta sin verificar y no debe usarse para inferir tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso longitud maxima de 2.048 tokens; la model card no declara la ventana de inferencia) |
| Tipos de cuantizacion | MLX 8-bit afin, group size 64 (1,9 GB); existe version bf16 en `Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx`; conversion realizada en Swift con `MLXLMCommon.convert` (mlx-swift-lm) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los pesos de `Qwen/Qwen3.5-2B`, el decoder de texto de la familia Qwen3.5 (sin torre de vision). El entrenamiento se hizo con transformers 5.20, pesos maestros en fp32, AdamW, learning rate 1e-5 con 200 pasos de warmup, batch efectivo de 16, longitud maxima de 2.048 y funcion de perdida calculada solo sobre la respuesta. Una epoca equivale a 10.647 pasos en una unica A100, unas 4,6 horas. La perdida final de evaluacion fue 0,161, aunque la model card advierte que el split de evaluacion conserva objetivos de estilo antiguo y no es comparable con las perdidas de la version v14.

Los datos de entrenamiento son **blend-v15**, con 170.350 pares de limpieza que cubren correo, chat, documentos, prompts para agentes de IA, codigo, hojas de calculo y presentaciones, cajas de busqueda y dictados largos. Las filas se generaron con modelos abiertos en Fireworks (DeepSeek, MiniMax) y con Claude, y se validaron con modelos jueces de otra familia (GLM 5.3, Kimi K3/K3.1). Respecto a blend-v14 se reescribieron y reverificaron unos 18.000 objetivos y se anadieron 15.354 filas nuevas para reglas nuevas: listas en correos y prompts de IA, maquetacion de correo, parrafos en dictados largos, conservacion de marcadores discursivos, autocorrecciones implicitas, eliminacion del "like" aproximativo, formatos de moneda, identificadores, telefonos y terminos tecnicos, y reparacion de ciertos errores de ASR. No se uso ningun clip ni texto de Voice Arena en el entrenamiento.

El prompt de inferencia forma parte de la especificacion: un unico turno de usuario, sin mensaje de sistema, decodificacion greedy (temperatura 0, `top_k=1`, sin penalizacion de repeticion), maximo de 1.024 tokens nuevos y parada en `<|im_end|>`. El texto del usuario es `SYSTEM_PROMPT + "\n\n" + CONTEXT_BLOCK + transcript`, con un bloque `<APP-CONTEXT>` opcional limitado a 1.200 caracteres. La model card indica que el modelo emite etiquetas think vacias en el prompt de entrenamiento.

## Capacidades

- Generacion de texto orientada a limpieza de transcripciones de speech-to-text, no a conversacion general.
- Correccion de errores evidentes de reconocimiento de voz, incluidos ciertos errores de ASR documentados en blend-v15.
- Eliminacion de muletillas ("um", "uh", "like" aproximativo) y aplicacion de borrados explicitos tipo "scratch that".
- Aplicacion de autocorrecciones explicitas e implicitas ("ten requests a minute, make that five" pasa a "5 requests a minute").
- Maquetacion de correos: linea de saludo, parrafos y despedida.
- Conversion de enumeraciones de tres o mas elementos en listas con vinetas o numeradas en notas, correos, prompts de IA y chat de trabajo, manteniendo los mensajes personales en prosa.
- Normalizacion de numeros, importes, identificadores, telefonos y terminos tecnicos al formato escrito ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso opcional de contexto de pantalla (aplicacion enfocada, documento, URL, texto seleccionado, OCR) para resolver nombres, siglas y errores de transcripcion, sin copiar ese contexto a la salida.
- No soporta tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso segun la informacion disponible.

## Casos de uso

- Limpieza de dictado en una aplicacion de escritorio: integrado en Muesli (macOS), el modelo recibe la transcripcion cruda del ASR y el contexto de la aplicacion enfocada, y devuelve el texto listo para insertar. Es el caso de uso principal y el unico para el que fue entrenado.
- Redaccion de correos por voz: con el bloque `<APP-CONTEXT>` indicando la aplicacion de correo y el campo enfocado, el modelo aplica saludo, parrafos y despedida cuando el dictado lo implica, y convierte enumeraciones en listas.
- Notas y documentos con listas: al dictar tres o mas tareas o elementos en una nota o documento, el modelo produce listas con vinetas o numeradas; en mensajes personales conserva la prosa.
- Prompts para agentes de IA dictados: normaliza identificadores, versiones y nombres tecnicos ("v5", "PR #4821") y estructura en listas las instrucciones enumeradas.
- Chat de trabajo (Slack, Teams y similares): corrige terminos tecnicos y siglas usando el contexto de pantalla, manteniendo la formulacion original del hablante.
- Relleno de formularios y cajas de busqueda: dictado de telefonos, importes y codigos con formato escrito exacto, donde la precision de la normalizacion es critica.
- Dictado largo en documentos: divide en parrafos los dictados extensos y conserva los marcadores discursivos, con un limite practico de 1.024 tokens nuevos por peticion.
- Correccion de autocorrecciones en tiempo real: el hablante rectifica a mitad de frase y el modelo sustituye el valor anterior por el corregido.

## Benchmarks y rendimiento

Resultados publicados por el autor para la build MLX 8-bit, una peticion cada vez, en un Apple M5:

| Modelo | v15 held-out (258 filas): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,01 / 45,3 | 1,46 | 64,9 / 0,92 |
| Qwen3.5 2B v14 (version anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (version anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | - | - | 54,3 / 1,23 |

Notas metodologicas de la model card: el conjunto v15 held-out tiene 258 filas en 11 categorias (autocorrecciones implicitas, codigo y tecnologia, maquetacion de correo, mensajes personales, numeros e identificadores hablados, chat de trabajo, texto largo, enumeraciones que siguen en prosa, listas sin indicacion explicita, prompts de IA y notas), escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revision estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena Dictation Bench usa solo el split publico (151 de 761 clips, no es un envio al leaderboard), con transcripciones de Parakeet y sin contexto de pantalla, evaluado con un unico juez Claude Opus 5.5 en lugar de la mayoria 3-de-5 del leaderboard. ZER es el porcentaje de clips sin ediciones; AMEND es la proporcion de caracteres editados por el juez. Los intervalos de confianza al 95% agrupados por hablante son de aproximadamente +/-7 puntos de ZER.

## Requisitos de hardware

- VRAM/espacio en disco: aproximadamente 1,9 GB para los pesos MLX 8-bit (repo de 2,0 GB); la version bf16 ocupa mas, sin cifra publicada.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (la medicion publicada se hizo en un Apple M5 Mac). No hay datos de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon por el tamano de 1,9 GB; no hay datos para GPU de consumo NVIDIA con este formato.
- Opciones de despliegue: mlx-swift-lm 3.32.3 o superior (tipo de modelo `qwen3_5_text`). La version publicada de mlx-lm para Python (0.32.2) no registra `qwen3_5_text`. Con swift-transformers <= 1.3.2 hay que mapear `tokenizer_class` `Qwen3_5Tokenizer` a `Qwen2Tokenizer` (mismo BPE a nivel de byte).
- Latencia y throughput: mediana de 1,46 s por fila con prompts de ~550 tokens en un Apple M5, una peticion a la vez. No hay datos de throughput por lotes.
- Caveat de runtime: en mlx-swift 0.33 el kernel Metal de atencion `attention_nax_dsplit` fallo al compilar en algunos prompts largos (la model card cita un bloque de 40 filas de un prompt largo de IA; el texto esta cortado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en limpieza de dictado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3.5 2B v15, MLX 8-bit) | No disponible (base 2B) | No disponible | WER 1,01 / exact 45,3 en v15 held-out; ZER 64,9 en Voice Arena | Apache 2.0 | Hugging Face, formato MLX |
| Qwen3.5 2B v14 | No disponible (base 2B) | No disponible | WER 3,38 / exact 19,0; ZER 64,2 | Apache 2.0 | Version anterior del mismo autor |
| Qwen3.5 0.8B v14 | No disponible (base 0.8B) | No disponible | WER 4,00 / exact 17,8; ZER 57,6 | Apache 2.0 | Version anterior del mismo autor |
| ASR crudo sin limpieza | No aplica | No disponible | ZER 54,3 / AMEND 1,23 | No aplica | Referencia de linea base |

No se dispone de comparativas con otros modelos de limpieza de dictado de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evaluacion ni datos de entrenamiento en castellano u otros idiomas.
- El prompt debe coincidir exactamente con el de entrenamiento (un turno de usuario, sin mensaje de sistema, greedy, parada en `<|im_end|>`); desviarse puede degradar la calidad de forma no medida.
- El modelo esta entrenado para no parafrasear ni anadir contenido; aun asi, como cualquier modelo generativo, puede introducir cambios no solicitados o alucinar correcciones en entradas ambiguas.
- La evaluacion held-out es sintetica (filas escritas por modelos, no dictados reales) y el benchmark de Voice Arena usa un unico juez y un subconjunto publico, con intervalos de +/-7 puntos de ZER; los resultados no son directamente comparables con el leaderboard.
- El conjunto de evaluacion conserva objetivos de estilo antiguo, por lo que la perdida de evaluacion no es comparable con versiones previas.
- Restriccion de runtime: mlx-lm 0.32.2 (Python) no registra `qwen3_5_text`; se requiere mlx-swift-lm 3.32.3 o superior. En mlx-swift 0.33 se documento un fallo de compilacion del kernel Metal `attention_nax_dsplit` en algunos prompts largos.
- Limite practico de 1.024 tokens nuevos por peticion y contexto de pantalla recortado a 1.200 caracteres.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo base Qwen3.5-2B tambien es Apache 2.0 segun la informacion disponible.
- El recuento de parametros de la plataforma esta sin verificar y no debe usarse para estimar VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-mlx-8bit
- Version bf16: https://huggingface.co/Muesli-HQ/qwen35-2b-muesli-cleanup-v15-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Los resultados de busqueda web obtenidos no contienen enlaces relevantes al modelo (solo paginas sobre el alimento muesli).
