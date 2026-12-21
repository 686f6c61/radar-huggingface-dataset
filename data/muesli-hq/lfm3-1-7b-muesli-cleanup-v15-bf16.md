# Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-bf16

## Resumen

`lfm3-1.7b-muesli-cleanup-v15-bf16` es un modelo de limpieza de transcripciones de voz (dictado) desarrollado por Muesli-HQ, un ajuste completo (full fine-tune) del modelo base `LiquidAI/LFM3-1.7B`. Su funcion es recibir la salida cruda de un sistema de reconocimiento automatico del habla (ASR), junto con contexto opcional de la aplicacion en pantalla, y devolver el texto tal y como el hablante lo habria escrito: corrige errores claros de reconocimiento, elimina muletillas, aplica autocorrecciones explicitas e implicitas, da formato a correos electronicos, convierte enumeraciones en listas y normaliza la escritura de numeros, importes, identificadores, telefonos y terminos tecnicos.

El modelo tiene 1.728.801.536 parametros (aproximadamente 1,7 mil millones) y se distribuye en safetensors en precision bf16 (3,2 GB de pesos, 3,5 GB de repositorio). Esta disenado para ejecucion en dispositivo (on-device), concretamente para la aplicacion de dictado Muesli en macOS, y su relevancia actual radica en que resuelve una capa intermedia entre el ASR y el usuario final: la mayoria de los errores percibidos en dictado no son de reconocimiento, sino de formato y de correccion de contexto, y este modelo ataca ese problema con un modelo pequeno y de baja latencia (mediana de 1,04 s por peticion en la build MLX de 8 bits sobre un Apple M5).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basado en LiquidAI/LFM3-1.7B, codigo `custom_code` de LiquidAI) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa longitud maxima de 2.048 tokens; el bloque de contexto de pantalla se recorta a 1.200 caracteres) |
| Tipos de cuantizacion | bf16 (pesos publicados); existe una build MLX de 8 bits publicada por el mismo autor |
| Idiomas soportados | ingles (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`, libre comercial solo para organizaciones con ingresos anuales inferiores a 10 millones de USD) |
| Formato de pesos | safetensors (bf16); variante MLX 8-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste completo de todos los pesos de `LiquidAI/LFM3-1.7B` (transformers 5.20, pesos maestros en fp32, AdamW, learning rate 1e-5 con 200 pasos de calentamiento, batch efectivo de 16, longitud maxima de 2.048 tokens y perdida calculada solo sobre la respuesta). Se entreno durante 1 epoca, equivalente a 10.647 pasos en una unica A100 con una duracion de 4,2 horas. La perdida de evaluacion final fue de 0,137, aunque el autor advierte que el split de evaluacion conserva objetivos de estilo antiguo y no es comparable con las perdidas de la version v14.

Los datos de entrenamiento son **blend-v15**, con 170.350 pares de limpieza que cubren correo electronico, chat, documentos, prompts para agentes de IA, codigo, hojas de calculo y presentaciones, cajas de busqueda y dictados largos. Los pares los generaron modelos abiertos en Fireworks (DeepSeek, MiniMax) y Claude, y los revisaron jueces de una familia distinta (GLM 5.3, Kimi K3/K3.1). Respecto a blend-v14, se reescribieron y reverificaron unos 18.000 objetivos y se anadieron 15.354 filas nuevas para reglas nuevas: listas en correos y prompts, maquetacion de correo, parrafos para dictados largos, conservacion de aperturas discursivas, autocorrecciones implicitas, eliminacion del "like" aproximativo, formatos de moneda/ID/telefono/tecnologia y reparacion de ciertos errores de audicion del ASR. No se uso ningun clip ni texto de Voice Arena para el entrenamiento. No se menciona RLHF ni DPO; el ajuste es supervisado sobre la respuesta.

## Capacidades

- Limpieza de transcripciones ASR: corrige errores claros de reconocimiento y elimina muletillas (um, uh, like).
- Aplicacion de autocorrecciones: explicitas ("scratch that") e implicitas ("ten requests a minute, make that five" pasa a "5 requests a minute").
- Maquetacion de correo electronico: linea de saludo, parrafos y despedida.
- Conversion de enumeraciones en listas: convierte 3 o mas tareas o elementos en listas en notas, correos, prompts de IA y chat de trabajo, pero mantiene los mensajes personales como prosa.
- Normalizacion de escritura: numeros, importes monetarios, identificadores, telefonos y terminos tecnicos se escriben tal y como se teclearian ("PR #4821", "$2,400", "(312) 555-0147", "v5").
- Uso de contexto de pantalla: acepta un bloque `<APP-CONTEXT>` con aplicacion enfocada, documento, URL, texto seleccionado u OCR de pantalla, empleado solo para resolver errores evidentes de transcripcion, nombres, siglas e intencion de formato; nunca copia ese contexto a la salida.
- Generacion de texto condicionada a una plantilla estricta de un solo turno `user`, sin mensaje de sistema, con etiquetas think y decodificacion voraz.
- No es un reconocedor de voz: solo limpia texto ya transcrito.
- Capacidades multilingues: no, solo ingles.

## Casos de uso

- Dictado en aplicaciones de escritorio: el modelo se integra como paso posterior al ASR en una app de dictado (como Muesli en macOS) y devuelve texto listo para pegar en el campo activo; es adecuado porque su latencia mediana es de 1,04 s por peticion en MLX 8-bit sobre Apple M5 y su formato de salida es texto plano sin envoltorios.
- Redaccion de correos por voz: a partir de un dictado largo con saludo, cuerpo y despedida, el modelo aplica la maquetacion de correo (lineas de saludo, parrafos, cierre) y normaliza importes y referencias; encaja porque la especificacion blend-v15 incluye reglas explicitas de maquetacion de correo.
- Notas y listas de tareas: cuando el hablante enumera tres o mas tareas, el modelo las convierte en lista; si se trata de un mensaje personal, las mantiene como prosa, lo que evita que el formato automatico degrade la naturalidad.
- Prompts para asistentes de IA: dictar un prompt largo con requisitos numerados produce una lista estructurada en lugar de un parrafo corrido, util para equipos que escriben prompts por voz.
- Entrada de datos sensibles a formato: identificadores de ticket ("PR #4821"), versiones ("v5"), telefonos ("(312) 555-0147") e importes ("$2,400") se escriben en su formato tecleado, lo que reduce errores en formularios y chats de trabajo.
- Resolucion de nombres y siglas con contexto de pantalla: con el bloque `<APP-CONTEXT>` (aplicacion, documento, OCR), el modelo puede corregir nombres propios y acronimos mal reconocidos sin inventar texto adicional.
- Chat de trabajo multi-turno: el modelo mantiene la formulacion original del hablante sin parafrasear, algo critico en conversaciones donde cambiar el matiz cambia el significado.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la build MLX de 8 bits, con una peticion cada vez.

| Modelo | v15 held-out (258): WER % / exact % | Mediana s/fila | Voice Arena (151 clips): ZER % / AMEND % |
|---|---|---|---|
| Este modelo (v15) | 1,02 / 47,7 | 1,04 | 67,5 / 0,61 |
| Qwen3.5 2B v14 (version anterior) | 3,38 / 19,0 | 1,53 | 64,2 / 0,92 |
| Qwen3.5 0,8B v14 (version anterior) | 4,00 / 17,8 | 0,71 | 57,6 / 1,42 |
| ASR crudo, sin limpieza | - | - | 54,3 / 1,23 |

Notas metodologicas del autor: el conjunto v15 held-out tiene 258 filas de 11 categorias (autocorrecciones implicitas, codigo/tecnologia, maquetacion de correo, mensajes personales, numeros/IDs hablados, chat de trabajo, texto largo, enumeraciones que siguen siendo prosa, listas sin indicacion, prompts de IA y notas), escritas por Kimi K3.1 Pro, aceptadas por GLM 5.3 y filtradas por una revision estricta de Claude (258 de 417). No son dictados reales de usuarios. El Voice Arena Dictation Bench usa solo el split publico (151 de 761 clips, no es un envio al leaderboard), con transcripciones de Parakeet unified ASR y sin contexto de pantalla; puntua el juez AMEND del bench con un unico juez Claude Opus 5.5 (el leaderboard usa mayoria de 3 de 5). ZER es el porcentaje de clips que no requieren ninguna edicion y AMEND la proporcion de caracteres editados por el juez. Los intervalos de confianza al 95 % agrupados por hablante son de aproximadamente +/-7 puntos de ZER. La velocidad se midio con MLX Swift 8-bit en un Apple M5 con prompts de unos 550 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,5 GB en bf16 (solo pesos); la build MLX de 8 bits reduce el peso a aproximadamente la mitad, aunque el autor no publica la cifra exacta.
- GPU recomendadas: el entrenamiento se realizo en una A100; para inferencia no se publican requisitos especificos.
- Cabe en GPU de consumo: si, en bf16 cabe en tarjetas con 4 GB o mas de VRAM (por ejemplo RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) dejando margen para la cache KV; la variante MLX 8-bit esta pensada para Apple Silicon.
- Opciones de despliegue: transformers 5.20 con `AutoModelForCausalLM` y `trust_remote_code=True` para el codigo de LiquidAI; MLX Swift 8-bit para apps de Apple Silicon; el autor indica que la plantilla de prompt debe construirse manualmente en lugar de confiar en el chat template por defecto. No se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: mediana de 1,04 s por fila en MLX Swift 8-bit sobre Apple M5 con prompts de unos 550 tokens; no se publica throughput en tokens por segundo ni latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (v15 held-out / Voice Arena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm3-1.7b-muesli-cleanup-v15 (este) | 1,73 B | no disponible | WER 1,02 % / exact 47,7 %; ZER 67,5 % / AMEND 0,61 % | LFM Open License v1.0 (libre < 10 M USD) | Hugging Face, build MLX 8-bit |
| Qwen3.5 2B v14 (Muesli, version anterior) | ~2 B | no disponible | WER 3,38 % / exact 19,0 %; ZER 64,2 % / AMEND 0,92 % | no disponible | no disponible en la informacion |
| Qwen3.5 0,8B v14 (Muesli, version anterior) | ~0,8 B | no disponible | WER 4,00 % / exact 17,8 %; ZER 57,6 % / AMEND 1,42 % | no disponible | no disponible en la informacion |
| ASR crudo sin limpieza | - | - | ZER 54,3 % / AMEND 1,23 % | - | - |

No se han publicado comparaciones con otros modelos de limpieza de transcripciones fuera de la propia familia Muesli.

## Limitaciones y advertencias

- Solo ingles: no soporta otros idiomas.
- Es un modelo de limpieza, no de reconocimiento de voz; no puede transcribir audio.
- La licencia LFM Open License v1.0 restringe el uso comercial gratuito a organizaciones con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral se requiere licencia comercial.
- La plantilla de prompt debe coincidir exactamente con la de entrenamiento (un turno `user`, sin mensaje de sistema, decodificacion voraz con temperature 0 / top_k=1, sin penalizacion de repeticion, maximo 1.024 tokens nuevos, parada en `<|im_end|>`); usar el chat template por defecto puede degradar la calidad.
- Riesgo de alucinacion y de modificacion no deseada: aunque el prompt de sistema prohibe parafrasear o anadir palabras, la evaluacion mide un 0,61 % de caracteres editados por el juez AMEND en Voice Arena, lo que indica que puede introducir cambios no solicitados en una pequena proporcion de casos.
- El conjunto de evaluacion held-out no procede de dictados reales de usuarios, por lo que los numeros pueden no trasladarse a produccion.
- El bloque de contexto de pantalla se recorta a 1.200 caracteres y el modelo puede usarlo para resolver nombres, pero el riesgo de fuga de contexto a la salida no se cuantifica en la informacion disponible.
- Los intervalos de confianza de los resultados de Voice Arena son amplios (aproximadamente +/-7 puntos de ZER), por lo que las diferencias frente a la version anterior deben interpretarse con cautela.
- No se han publicado datos sobre sesgos, toxicidad ni comportamiento fuera del dominio de dictado.
- El repositorio tiene 193 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-bf16
- Build MLX 8-bit: https://huggingface.co/Muesli-HQ/lfm3-1.7b-muesli-cleanup-v15-mlx-8bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Blog del autor sobre el entrenamiento: https://muesli.works/blog/dictation-cleanup-models/
- Licencia: archivo `LICENSE` en el repositorio del modelo
- Voice Arena Dictation Bench: no disponible (no se proporciona URL en la informacion)
- Paper tecnico: no disponible
