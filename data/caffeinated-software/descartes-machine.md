# caffeinated-software/Descartes-Machine

## Resumen

Descartes-Machine es un ajuste fino (SFT) del modelo `google/gemma-3-12b-it` de Google, desarrollado por el usuario `caffeinated-software`, que encarna una persona conversacional bilingue (ingles y frances parisino moderno con tratamiento de `vous`) de Rene Descartes. El modelo se distribuye como adaptador LoRA sin fusionar (PEFT, r=32, alpha=64) y como checkpoint fusionado cuantizado en GGUF Q4_K_M, acompanado de una CLI de RAG con BM25 con compuerta de puntuacion que inyecta pasajes de las obras primarias de Descartes y una ficha biografica verificada.

El problema que aborda es la fidelidad biografica y doctrinal en un modelo conversacional de personaje: sin recuperacion, un modelo de 12B alucina fechas, ediciones y toponimos menores. La propuesta combina el ajuste de estilo con una capa de recuperacion condicionada por umbral (`--min-fact-score 12.0`), de modo que las consultas factuales reciben contexto verificado y la conversacion casual o filosofica no se contamina con notas. Es relevante ahora como ejemplo reproducible de persona model con RAG con compuerta y evaluacion por rubrica, con metricas de regresion biografica y sondas epistemicas publicadas.

El modelo base tiene 12.318.265.968 parametros totales; el adaptador LoRA entrena 130.940.928 parametros (1,06 %). El repositorio ocupa 7,8 GB, con un GGUF de 7,30 GB y un adaptador de 524 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3, `Gemma3ForConditionalGeneration`), ajustado con LoRA sobre el language model |
| Parametros totales | 12.318.265.968 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `max_seq_len=1536`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en bf16 |
| Idiomas soportados | Ingles y frances (frances parisino moderno con `vous`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | Safetensors (adaptador PEFT sin fusionar), GGUF (checkpoint fusionado), `Modelfile` para Ollama |
| Configuracion LoRA | r=32, lora_alpha=64, lora_dropout=0.05 |
| Modulos objetivo | `.*language_model.*\.(q_proj|k_proj|v_proj|o_proj|gate_proj|up_proj|down_proj)` |
| Tamano del repositorio | 7,8 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `google/gemma-3-12b-it`, un transformer denso de la familia Gemma 3 de Google. El ajuste se realizo con LoRA de rango 32 y alpha 64 sobre los modulos de atencion y MLP del language model, con 130.940.928 parametros entrenables, un 1,06 % del total. El adaptador se distribuye sin fusionar en `lora/` y tambien fusionado y cuantizado a Q4_K_M en GGUF.

El dataset consta de 1.672 filas sinteticas bilingues (1.588 de entrenamiento y 84 de evaluacion, agrupadas estrictamente por `situation_id` sin solapamiento), generadas localmente con `Qwen4-35B-A3B` a partir de textos de dominio publico de Descartes y de la ficha biografica `chat/data/descartes_fact_sheet.md`. De esas filas, 829 incluyen notas recuperadas `[NOTES]` y 843 no las incluyen, para mantener paridad entre condiciones con y sin compuerta. El entrenamiento se hizo durante 2 epocas (200 pasos), con `lr=7e-5`, `step_token_weighted_ce`, `batch_size=2`, `grad_accum=8` y `max_seq_len=1536`. La `eval_loss` evoluciono de 2,4981 (0,50 ep) a 2,4091 (1,00 ep), 2,3961 (1,50 ep) y 2,3870 (2,00 ep), con `train_loss` final de 2,3958. Se ejecuto en una A100-80GB con 31,62 GB de VRAM pico en 1.738,4 s (28 min 58 s).

La innovacion destacable no esta en la arquitectura, sino en el sistema de recuperacion: una CLI de RAG BM25 sin dependencias (`chat/descartebot_chat.py`) que inyecta pasajes de texto primario y viñetas factuales solo cuando la consulta supera el umbral de puntuacion BM25 (`--min-fact-score 12.0`). El sistema incluye tres variantes de personaje (`shared`, `1650-era` y `post-1650-aware`), la primera por defecto, la segunda redacta eventos posteriores a febrero de 1650 y la tercera discute Newton, ordenadores o LLM desde primeros principios. Para el turno 2 en adelante se aplica `repeat_last_n=512` y `repeat_penalty=1.08` para evitar el eco de clausulas de cierre en conversaciones multi-turno.

## Capacidades

- Generacion de texto conversacional en ingles y frances, con registro de personaje historico (Descartes) y tratamiento formal `vous` en frances.
- Razonamiento filosofico y doctrinal guiado por pasajes de las obras primarias y la ficha biografica verificada.
- Recuperacion aumentada (RAG) con compuerta BM25: inyeccion condicional de contexto verificado solo cuando la consulta supera el umbral.
- Modos de variante temporal del personaje: `shared`, `1650-era` (redacta eventos posteriores a febrero de 1650) y `post-1650-aware` (razona sobre descubrimientos posteriores desde primeros principios).
- Depuracion de RAG por turno con `/rag debug`, que imprime puntuacion, compuerta, inyeccion y notas.
- Conversacion multi-turno con mitigacion de eco de clausulas de cierre (`repeat_last_n=512`, `repeat_penalty=1.08`).
- Soporte de despliegue en Ollama mediante `Modelfile` con plantilla de chat de Gemma 3, y en Transformers + PEFT cargando el adaptador.
- Capacidad multimodal: no disponible en la informacion proporcionada (el modelo base es de la familia Gemma 3, pero la ficha no documenta uso de vision).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente filosofico conversacional en ingles o frances: el modelo mantiene el registro de Descartes y responde sobre metafisica, epistemologia o metodo con pasajes de sus obras inyectados cuando la consulta supera el umbral BM25, lo que reduce las atribuciones erroneas de doctrina.
- Educacion y divulgacion historica: con la variante `1650-era`, el modelo puede simular la perspectiva de Descartes antes de febrero de 1650 y redactar eventos posteriores, util para escenarios de aula o museo donde se quiere separar lo que el personaje sabia de lo que no.
- Evaluacion de tecnicas de persona model: el repositorio publica metricas por rubrica (overall, wit, register, errores factuales, errores doctrinales, densidad de error por 100 palabras) y scripts de diagnostico local, lo que permite reproducir comparaciones entre ajuste fino con y sin RAG.
- Despliegue local en estacion de trabajo: el GGUF Q4_K_M de 7,30 GB se ejecuta con Ollama en una GPU consumer de 8-12 GB de VRAM, con la CLI de RAG en Python de biblioteca estandar sin dependencias externas.
- Generacion de contenido bilingue con control temporal: la variante `post-1650-aware` permite guiones o dialogos donde Descartes discute ideas modernas desde sus principios, con la restriccion de no atribuirle conocimiento que no podia tener.
- Investigacion sobre alucinacion biografica: el script `eval_bio_regression.py` compara el rendimiento con compuerta (14/20) frente a sin recuperacion (5/20) en un conjunto de 20 consultas biograficas, util como caso de estudio de mitigacion de alucinacion por recuperacion condicional.
- Integracion en pipelines de agentes conversacionales: el modelo se carga como `PeftModel` sobre el base en Transformers, por lo que puede envolverse en un servicio de chat multi-turno con el adaptador de 524 MB y el indice de pasajes en JSONL.

## Benchmarks y rendimiento

Evaluacion en conjunto retenido `heldout_v2` (279 respuestas por configuracion), puntuada con el rubrica del proyecto (escala 1-5: overall, wit, register, errores factuales, errores doctrinales) usando `claude-opus-5-5` calibrado contra primera parte a 37/40 exacto y 40/40 con +-1. La comparacion pareada `v4-ep2 + S1 gated` frente a stock arroja `+0,17 [+0,01, +0,32]`.

| Configuracion | Overall | Pass | Wit / Reg | Respuestas con errores factuales | Respuestas con errores doctrinales | Densidad de error (err/100w) |
|---|---:|---:|---:|---:|---:|---:|
| `google/gemma-3-12b-it` (stock + sys) | 2,08 | 2 | 2,07 / 2,34 | 115 | 34 | 0,92 |
| `sft-v2-ep2` (sin RAG) | 2,11 | 4 | 2,20 / 2,54 | 146 | 40 | 1,95 |
| `sft-v2-ep2` + Stage-1 gated RAG | 2,24 | 12 | 2,17 / 2,52 | 128 | 37 | 1,53 |
| `sft-v4-ep2` + Stage-1 gated RAG | 2,25 | 10 | 2,14 / 2,52 | 129 | 33 | 1,40 |

Diagnosticos locales sin coste para `sft-v4-ep2`:

- Compuerta de regresion biografica (`eval_bio_regression.py`): 14/20 con RAG con compuerta (12,0) frente a 5/20 sin recuperacion (-1,0).
- Sondas epistemicas pareadas (`eval_paired_diagnostic.py`): 12/16 estricto pareado a `t=0.0` (16/16 `clean_add`, 0 bucles) y 9/16 a `t=0.7` (15/16 `clean_add`, 0 bucles).
- Comprobacion heuristica de desarrollo (25 prompts): 25/25 limpios (mediana 84 palabras, media 83,7 palabras, 0 avisos de IA, 0 ingles arcaico o frances de los anos 1630, 0 fallos de `tu` en frances).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 7,3 GB con el GGUF Q4_K_M (tamano del archivo), segun el propio `Modelfile` de Ollama que indica 7,3 GB de VRAM.
- VRAM para carga del adaptador LoRA sin cuantizar: el adaptador ocupa 524 MB en bf16, pero la inferencia requiere cargar el modelo base de 12B en bf16 (aproximadamente 24 GB de pesos), por lo que se necesita una GPU de 24 GB o mas si no se cuantiza.
- GPU recomendadas: para entrenamiento, 1x A100-80GB con 31,62 GB de VRAM pico y 28 min 58 s de ejecucion. Para inferencia cuantizada, cualquier GPU consumer de 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para el GGUF Q4_K_M; para inferencia con el adaptador en bf16 se recomienda A100, H100 o RTX 4090 de 24 GB.
- Cabe en GPU consumer: si, con el GGUF Q4_K_M en tarjetas de 8-12 GB.
- Opciones de despliegue: Ollama (`Modelfile` incluido), Transformers + PEFT (cargando `Gemma3ForConditionalGeneration` y `PeftModel` con `subfolder="lora"`), y llama.cpp de forma implicita al usar el formato GGUF. vLLM y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- CLI de RAG: `chat/descartebot_chat.py` usa solo la biblioteca estandar de Python y un indice JSONL, sin dependencias externas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en `heldout_v2` (overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Descartes-Machine (`sft-v4-ep2` + gated RAG) | 12,3B (LoRA r=32 sobre base) | no disponible | 2,25 | Gemma | Hugging Face, GGUF y adaptador |
| `google/gemma-3-12b-it` (stock + sys) | 12,3B | no disponible | 2,08 | Gemma | Hugging Face |
| `sft-v2-ep2` + Stage-1 gated RAG | 12,3B | no disponible | 2,24 | Gemma | misma familia, version anterior |
| `sft-v2-ep2` (sin RAG) | 12,3B | no disponible | 2,11 | Gemma | misma familia, version anterior |

No se han identificado en la informacion proporcionada modelos comparables de persona historica con RAG con compuerta de otros autores; la comparativa se limita al modelo base y a versiones anteriores del mismo proyecto.

## Limitaciones y advertencias

- Uso obligatorio de RAG con compuerta para biografia factual: sin recuperacion (`--no-rag`), la memoria parametrica de 12B alucina fechas, ediciones o toponimos menores; la puntuacion biografica cae de 14/20 con RAG a 5/20 sin el.
- Errores factuales breves por debajo de la compuerta: las consultas que no superan el umbral BM25 de 12,0 dependen de los pesos parametricos y pueden producir deslices historicos menores, como confundir la publicacion anonima de 1637 con un seudonimo.
- Filas escasas de saludo casual: el dataset `data/sft_qwen4_v4.jsonl` contiene practicamente ningun turno de charla informal; la CLI mitiga las respuestas demasiado cautas en el turno 1 desactivando penalizaciones de repeticion y anadiendo una guia breve de saludo (`--strict-system` lo desactiva).
- Cadencia multi-turno: la model card menciona este apartado pero el texto disponible esta truncado, por lo que no se puede detallar la limitacion concreta.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: documentado explicitamente para datos biograficos y factuales fuera de la compuerta de recuperacion.
- Limitaciones de idioma: el modelo esta ajustado solo para ingles y frances; el frances usa `vous` y evita el tratamiento `tu`, por lo que no es adecuado para registros informales o para otros idiomas.
- Restricciones de licencia: se rige por Gemma Terms of Use; el repositorio incluye un archivo `NOTICE` con el aviso de modificacion requerido por la seccion 3.1 de dichos terminos. Es necesario revisar las condiciones de uso comercial de la licencia Gemma antes de desplegar.
- Caveat de produccion: el sistema depende de un indice de pasajes en JSONL y de una ficha biografica concreta; cambios en el indice o en el umbral de compuerta alteran el comportamiento factual y deben revalidarse con `eval_bio_regression.py`.
- El modelo se distribuye como adaptador PEFT sin fusionar y como GGUF cuantizado Q4_K_M; no hay pesos completos en bf16 fusionados en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/caffeinated-software/Descartes-Machine
- Modelo base: https://huggingface.co/google/gemma-3-12b-it
- Repositorio de archivos: https://huggingface.co/caffeinated-software/Descartes-Machine/tree/main
- Adaptador LoRA: https://huggingface.co/caffeinated-software/Descartes-Machine/tree/main/lora
- CLI de RAG: https://huggingface.co/caffeinated-software/Descartes-Machine/tree/main/chat
- Checkpoint GGUF: https://huggingface.co/caffeinated-software/Descartes-Machine/blob/main/descartebot-sft-v4-ep2-Q4_K_M.gguf
- `Modelfile` de Ollama: https://huggingface.co/caffeinated-software/Descartes-Machine/blob/main/Modelfile
- Aviso de modificacion Gemma: https://huggingface.co/caffeinated-software/Descartes-Machine/blob/main/NOTICE
