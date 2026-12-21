# Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-bf16

## Resumen

`qwen35-0.8b-muesli-cleanup-v15-bf16` es un modelo de limpieza de dictado ("dictation cleanup") desarrollado por Muesli-HQ, un ajuste fino completo de `Qwen/Qwen3.5-0.8B` (752 millones de parametros) orientado a la aplicacion macOS de dictado Muesli. Su tarea no es transcribir audio, sino recibir la salida cruda de un sistema ASR junto con contexto opcional de pantalla y devolver el texto que el hablante habria escrito: corrige errores claros de reconocimiento, elimina muletillas, aplica autocorrecciones explicitas e implicitas, formatea correos y listas, y normaliza numeros, importes, identificadores y terminos tecnicos.

La relevancia del modelo esta en su enfoque: en lugar de un modelo generalista grande, se trata de un modelo pequeno (0,8B) ajustado especificamente para una tarea de post-procesado, pensado para ejecutarse en el dispositivo (on-device) en Apple Silicon. Se distribuye en safetensors bf16 (1,4 GB) y existe una variante MLX 8-bit para apps nativas. El entrenamiento se hizo sobre `blend-v15`, un dataset de 170.350 pares de limpieza, con una especificacion de prompt estricta que el usuario debe replicar exactamente.

El modelo es solo en ingles, de licencia Apache 2.0, y su uso esta pensado para integrarse en el pipeline de dictado de una aplicacion, no como asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`), ajuste fino completo de Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max length 2.048 y la inferencia recomienda max 1.024 tokens nuevos |
| Tipos de cuantizacion | bf16 (safetensors); existe variante MLX 8-bit publicada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 1,4 GB); variante MLX 8-bit |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de todos los pesos de `Qwen/Qwen3.5-0.8B`, una arquitectura transformer decoder-only de la familia Qwen3.5. El entrenamiento se realizo con transformers 5.20, pesos maestros en fp32, optimizador AdamW, learning rate 1e-5 con 200 pasos de warmup, batch efectivo de 16, longitud maxima de 2.048 y perdida calculada solo sobre la respuesta. Una epoca equivale a 10.647 pasos en una unica A100 (3,7 horas). La perdida final de evaluacion fue 0,172, aunque el autor advierte que el split de evaluacion conserva objetivos de estilo antiguo y no es comparable con las perdidas de la version v14.

Los datos de entrenamiento, `blend-v15`, suman 170.350 pares de limpieza que cubren correo, chat, documentos, prompts de agentes de IA, codigo, hojas de calculo y presentaciones, cajas de busqueda y dictados largos. Fueron generados por modelos abiertos en Fireworks (DeepSeek, MiniMax) y por Claude, y verificados por jueces de una familia distinta (GLM 5.3, Kimi K3/K3.1). Respecto a `blend-v14`, se reescribieron y reverificaron unos 18.000 objetivos y se anadieron 15.354 filas nuevas para reglas como listas en correos y prompts, maquetacion de correos, parrafos en dictados largos, autocorrecciones implicitas y formatos de moneda, identificadores, telefonos y terminos tecnicos. No se uso ningun clip ni texto de Voice Arena para entrenar.

Una innovacion practica destacable es el diseno del prompt: un unico turno de usuario sin mensaje de sistema, con un `SYSTEM_PROMPT` literal, un bloque `<APP-CONTEXT>` opcional (aplicacion enfocada, documento, URL, texto seleccionado u OCR de pantalla, truncado a 1.200 caracteres) y el transcript crudo. El autor recomienda construir la cadena manualmente en lugar de confiar en una plantilla de chat, con decodificacion voraz (temperature 0 / top_k=1, sin penalizacion de repeticion) y parada en `<|im_end|>`.

## Capacidades

- Limpieza de transcripciones ASR: correccion de errores claros de reconocimiento y eliminacion de muletillas ("um", "uh", "like" aproximativo).
- Aplicacion de autocorrecciones explicitas e implicitas del hablante (por ejemplo, "ten requests a minute, make that five" pasa a "5 requests a minute").
- Maquetacion de correos: linea de saludo, parrafos y despedida.
- Conversion en listas de enumeraciones con tres o mas tareas o elementos en notas, correos, prompts de IA y chat de trabajo, manteniendo en prosa los mensajes personales y las enumeraciones no marcadas.
- Normalizacion de numeros, importes, identificadores, telefonos y terminos tecnicos al formato escrito ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso de contexto de pantalla (`<APP-CONTEXT>`) solo para resolver errores evidentes, nombres, siglas e intencion de formato, sin copiar dicho contexto a la salida.
- Preservacion del fraseo original: no parafrasea, no reescribe, no anade palabras y no envuelve la salida en Markdown ni etiquetas.
- No es un reconocedor de voz: no transcribe audio.

## Casos de uso

- Dictado en correo electronico: el modelo recibe el transcript crudo de un correo dictado junto con el contexto de la app de correo y devuelve el mensaje con saludo, parrafos y despedida, ademas de normalizar importes e identificadores citados.
- Notas y listas de tareas: cuando el hablante enumera tres o mas tareas, el modelo las convierte en lista dentro de notas o documentos, manteniendo en prosa los mensajes personales.
- Prompts para agentes de IA: el dictado de instrucciones para un asistente se formatea como prompt estructurado, con listas cuando corresponde y terminos tecnicos escritos correctamente.
- Chat de trabajo: en herramientas de mensajeria laboral, limpia muletillas y corrige siglas o nombres de proyecto usando el contexto de la aplicacion enfocada.
- Entradas de codigo y terminos tecnicos: dictar referencias como "PR #4821" o "v5" en un editor o en una caja de busqueda y obtener el texto tal como se escribiria.
- Normalizacion de datos hablados: telefonos, identificadores y cantidades de dinero dictados se escriben en su formato convencional, util en formularios y documentos.
- Dictado largo en documentos: transcripciones extensas se reorganizan en parrafos manteniendo el fraseo del hablante, con un maximo recomendado de 1.024 tokens nuevos.
- Integracion on-device en macOS: al ejecutarse en Apple Silicon con la variante MLX 8-bit, permite limpieza local sin enviar audio ni texto a la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor con la build MLX 8-bit, una peticion a la vez:

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,21 / 46,1 | 0,67 | 65,6 / 0,79 |
| Qwen3.5 2B v14 (release anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0.8B v14 (release anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| Raw ASR, sin limpieza | - | - | 54,3 / 1,23 |

Notas sobre la evaluacion: el conjunto v15 held-out tiene 258 filas en 11 categorias, escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revision estricta de Claude (258 de 417); no son dictados reales de usuarios. Voice Arena Dictation Bench usa solo el split publico (151 de 761 clips, no es un envio al leaderboard), con transcripts de Parakeet unified ASR y sin contexto de pantalla; ZER es el porcentaje de clips que no requieren edicion y AMEND la proporcion de caracteres editados por el juez. Los intervalos de confianza al 95 % agrupados por hablante son de aproximadamente +/-7 puntos de ZER. La velocidad se midio con MLX Swift 8-bit en un Apple M5 Mac con prompts de ~550 tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos bf16 ocupan 1,4 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: el autor menciona una A100 para el entrenamiento (3,7 h por epoca); para inferencia no se publican recomendaciones especificas.
- Cabe en GPU de consumo: si, dado el tamano de 752 millones de parametros y 1,4 GB en bf16; la variante MLX 8-bit reduce aun mas el uso de memoria en Apple Silicon.
- Opciones de despliegue: transformers 5.20 (`AutoModelForCausalLM`) con prompt construido manualmente; variante MLX 8-bit para apps de Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: mediana de 0,67 s por fila con MLX Swift 8-bit en un Apple M5 Mac y prompts de ~550 tokens, una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento v15 held-out (WER / exact) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (v15) | 752 M | no disponible | 1,21 % / 46,1 % | Apache 2.0 | Hugging Face, safetensors bf16 y MLX 8-bit |
| Qwen3.5 0.8B v14 | ~0,8 B | no disponible | 4,00 % / 17,8 % | Apache 2.0 | Release anterior de Muesli-HQ |
| Qwen3.5 2B v14 | ~2 B | no disponible | 3,38 % / 19,0 % | Apache 2.0 | Release anterior de Muesli-HQ |
| Raw ASR sin limpieza | - | - | no aplica (ZER 54,3 % en Voice Arena) | - | - |

No se dispone de datos de otros modelos de limpieza de dictado comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles.
- No es un reconocedor de voz: solo limpia transcripciones ya generadas.
- El prompt debe coincidir exactamente con el de entrenamiento (un turno de usuario, sin mensaje de sistema, decodificacion voraz, parada en `<|im_end|>`); desviarse puede degradar la salida.
- Riesgo de alucinacion o de copiar contexto: el autor advierte de no copiar el bloque `<APP-CONTEXT>` a la salida salvo que el usuario lo haya dictado, y recomienda un guard en la app: si la salida esta vacia, alcanza el limite de tokens o supera 3 veces la longitud de la entrada, pegar el transcript crudo.
- v15 formatea mas que v14 (listas, parrafos, digitos), por lo que en conjuntos de prueba antiguos escritos con las reglas de v14 puntua peor por ese motivo.
- El conjunto de evaluacion v15 held-out no son dictados reales de usuarios, y el split de evaluacion del entrenamiento conserva objetivos de estilo antiguo, lo que complica la comparacion de perdidas con versiones previas.
- Los resultados de Voice Arena usan un unico juez (Claude Opus 5.5) y un split parcial, con intervalos de +/-7 puntos de ZER; no equivalen a un resultado de leaderboard.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B.
- No se documentan sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-bf16
- Variante MLX 8-bit: https://huggingface.co/Muesli-HQ/qwen35-0.8b-muesli-cleanup-v15-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Los resultados de busqueda web encontrados corresponden a articulos sobre el alimento "muesli" (Wikipedia, mymuesli, Marmiton, Top Sante) y no son relevantes para este modelo.
