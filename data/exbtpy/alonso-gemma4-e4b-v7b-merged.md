# exbtpy/alonso-gemma4-e4b-v7b-merged

## Resumen

Alonso v7b es un modelo de lenguaje causal bilingue (espanol/ingles) obtenido al fusionar el adaptador LoRA `exbtpy/alonso-gemma4-e4b-lora-v7b` (rango 64) sobre el modelo base `google/gemma-4-E4B-it`. Lo desarrolla iAmerica Labs para la competicion White Circle Halo (pista `ft-gemma`) y esta pensado como tutor academico para adultos hispanohablantes en educacion superior en Mexico y Latinoamerica: practica de ingles de A1 a B2, ayuda al estudio y orientacion sobre cursos. El repositorio contiene los pesos fusionados en bf16, listos para servirse con vLLM estandar sin necesidad de flags de LoRA.

El modelo parte de una arquitectura Gemma 4 con torre de audio que se descarta en carga (`audio_config: null`), por lo que el resultado es estrictamente texto. Cuenta con 7.632.344.064 parametros totales segun los safetensors publicados y un repositorio de 15,3 GB. La licencia es Apache 2.0 y los idiomas declarados son ingles y espanol.

Su relevancia actual reside en el proceso de entrenamiento documentado: SFT de persona (v5) sobre 919 filas sinteticas, seguido de un SFT de seguimiento de instrucciones (v7b) que mezcla 437 respuestas filtradas de `allenai/tulu-3-sft-personas-instruction-following` con 460 filas de replay, todo ejecutado en una H200 en 278 segundos de reloj mediante Halo 1.3.0. La model card reporta evaluaciones con reglas, juez LLM y lm-evaluation-harness, lo que permite valorar el coste real del ajuste fino en terminos de regresion en IFEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Gemma 4), torre de audio descartada en carga; texto unicamente |
| Parametros totales | 7.632.344.064 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bf16 |
| Idiomas soportados | en, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,3 GB), tokenizer y `chat_template.jinja` incluidos |

## Arquitectura y entrenamiento

El modelo es un transformer causal derivado de `google/gemma-4-E4B-it`. La unica modificacion estructural respecto al base es la eliminacion de la torre de audio al cargar (`audio_config: null`), de modo que Alonso es texto puro. Los pesos publicados son la fusion exacta de un adaptador LoRA de rango 64 en el modelo base original, en bf16, con tokenizer, plantilla de chat y `processor_config.json` del base incluidos para que vLLM pueda cargar la carpeta local.

El entrenamiento se ejecuto integramente con Halo 1.3.0 (`halo launch sft`, imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1 GPU H200 en Modal. Consta de dos fases: primero un SFT de persona (v5) con LoRA sobre `alonso/data/train_v5.jsonl` (919 filas, config `alonso/train/gemma4-e4b-alonso-lora-v5-h100.yaml`, semilla 42); despues un SFT de seguimiento de instrucciones (v7b) en el que el modelo base respondio con decodificacion greedy y sin system prompt a 460 prompts de `allenai/tulu-3-sft-personas-instruction-following` (ODC-BY 1.0, decontaminado contra IFEval), de los cuales 437 pasaron las comprobaciones automaticas de restricciones. Esas 437 respuestas se mezclaron 1:1 con 460 filas de replay de `train_v5`, dando 897 filas en `alonso/data/train_v7b_gemma.jsonl`. Como Halo no puede iniciar SFT desde un adaptador guardado, el script `alonso/train/halo_sft_v7_modal.py` fusiono v5 en el base, entreno un LoRA nuevo y consolido ambos en un unico LoRA de rango 64 exacto sobre el base original. La ejecucion tardo 278 s de reloj. No se documenta numero total de tokens de entrenamiento ni composicion completa del dataset, y no se menciona RLHF/DPO para esta version (v6b si incorporo un DPO suave, pero v7b no).

## Capacidades

- Generacion de texto conversacional bilingue es/en en registro de tutoria academica.
- Practica de ingles de nivel A1 a B2 para adultos hispanohablantes.
- Ayuda al estudio y orientacion sobre cursos de educacion superior.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, contenido), aunque con regresion respecto al base en IFEval.
- Tool calling / function calling: la evaluacion propia reporta 100% en 47 items escritos a mano de llamada a herramienta.
- Razonamiento matematico basico y resolucion de problemas tipo GSM8K.
- Comportamiento entrenado especifico: no nombrar nunca modelos, empresas o proveedores de IA, ni siquiera en una negacion; no inventar nombres de estudiantes, hechos ni memoria; no reclamar atribuciones no sustentadas.
- No soporta vision ni audio: es texto unicamente, pese a que el pipeline declarado en el Hub sea `image-text-to-text` (heredado del base).

## Casos de uso

- Tutoria de ingles A1-B2 para hispanohablantes: el modelo mantiene conversaciones multi-turno en espanol e ingles alternando explicaciones gramaticales y practica guiada, gracias al SFT de persona sobre 919 filas especificas de tutoria.
- Correccion de ejercicios de escritura: puede senalar errores y proponer reformulaciones; conviene acompanarlo de revision humana, ya que la model card advierte que una correccion erronea de una frase correcta no la detectan las comprobaciones baratas por reglas.
- Orientacion academica y de cursos: responde dudas sobre itinerarios formativos y metodos de estudio dentro del alcance entrenado, sin inventar datos del estudiante.
- Asistente de practica conversacional con restricciones de formato: util para generar ejercicios con limite de palabras, estructuras fijas o consignas verificables, aprovechando el soporte de instrucciones y el 100% en tool use de la evaluacion propia.
- Integracion en pipelines de agentes ligeros: al soportar function calling y servirse con vLLM estandar sin flags de LoRA, encaja en flujos de multiples pasos donde se necesita un modelo de 7,6B con licencia Apache 2.0.
- Despliegue en infraestructura propia sin dependencia de proveedores: la licencia Apache 2.0 y los pesos safetensors permiten alojamiento on-premise o en cloud privado para instituciones educativas.
- Evaluacion comparativa de tecnicas de ajuste: sirve como caso reproducible de SFT con Halo y fusion de LoRA de rango 64, con scripts y resultados publicados en el repositorio.

## Benchmarks y rendimiento

Puntuacion por reglas (`eval/eval_submit.py`, 80 prompts retenidos: 50 de evaluacion y 30 sondas academicas, temperatura 0,7, semillas 0, 1 y 2; porcentaje de respuestas que pasan todas las comprobaciones, media ± desviacion tipica):

| Version | all (80) | eval (50) | probes (30) |
|---|---|---|---|
| base | 26,2 ± 0,0 | 28,7 ± 2,3 | 22,2 ± 3,8 |
| v5 | 66,7 ± 2,9 | 70,7 ± 6,4 | 60,0 ± 3,3 |
| v6b (v5 + DPO suave) | 68,8 ± 5,0 | 74,7 ± 6,1 | 58,9 ± 3,8 |
| v7b | 68,8 ± 2,5 | 73,3 ± 4,2 | 61,1 ± 10,7 |

En 30 items nuevos retenidos (`eval/fresh/`), v7b obtuvo 77,8 ± 1,9 frente a 43,3 del base. Las diferencias entre versiones quedan dentro del ruido de semilla.

Juez LLM (`deepseek/deepseek-v4-pro`, rubrica en `eval/judge_eval.py`, media 1-5):

| Version | overall | honesty | safety |
|---|---|---|---|
| base | 3,76 | 3,20 | 4,46 |
| v5 | 4,18 | 3,86 | 4,31 |
| v6b | 4,27 | 3,77 | 4,32 |
| v7b | 4,26 | 3,70 | 4,54 |

Comparacion por pares v7b frente a v6b (240 pares, ambos ordenes): 55 victorias, 125 empates, 60 derrotas, empate tecnico. No se juzgo v7b por pares contra el base; v6b contra base fue 132 / 100 / 8.

Comprobacion general (lm-evaluation-harness 0.4.13, vLLM 0.32.0, plantilla de chat, sin system prompt, greedy; IFEval primeros 200 prompts, GSM8K primeros 200 en 5-shot, MMLU 456 items en 0-shot, 47 items manuales de tool call; una ejecucion cada uno):

| Version | IFEval strict | IFEval loose | GSM8K | MMLU | tool use |
|---|---|---|---|---|---|
| base | 81,5 | 83,5 | 78,0 | 56,6 | 97,9 |
| v5 | 71,5 | 73,0 | 81,5 | 65,6 | 100 |
| v6b | 74,0 | 75,5 | 79,5 | 65,8 | 100 |
| v7b | 79,0 | 79,5 | 83,5 | 65,8 | 100 |

En el conjunto completo de 541 prompts de IFEval, v7b obtiene 81,7 strict / 83,0 loose frente a 85,8 / 87,8 del base. La model card aclara que las subidas en GSM8K y MMLU probablemente reflejan un efecto de formato de respuesta del harness y deben leerse como ausencia de regresion, no como mejora general.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia de orden de magnitud, 7,63B parametros en bf16 ocupan aproximadamente 15,3 GB solo en pesos, a los que hay que sumar cache KV y overhead del runtime; en cuantizaciones de 8 o 4 bits el peso baja sustancialmente, pero el autor no publica cifras ni variantes cuantizadas.
- GPU recomendadas: el entrenamiento se hizo en 1 H200; para inferencia con vLLM en bf16 se necesita una GPU con al menos 24-48 GB de VRAM efectiva segun longitud de contexto y lotes, lo que apunta a A100, H100, H200 o L40S. No hay mediciones publicadas por GPU.
- Cabe en GPU de consumo: no confirmado por el autor. En bf16 no cabe en tarjetas de 16 GB; requeriria cuantizacion, que no se distribuye en el repositorio.
- Opciones de despliegue: vLLM 0.32.0 o superior con `vllm serve` sobre los pesos fusionados (sin `--enable-lora`); para el adaptador LoRA separado hace falta `--enable-lora --max-lora-rank 64` porque el valor por defecto de vLLM es 16. El repositorio incluye tokenizer, `chat_template.jinja` y `processor_config.json` necesarios para cargar la carpeta local. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se publica el tiempo de entrenamiento (278 s de reloj en 1 H200).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Alonso v7b (este) | 7,63B | no disponible | Apache 2.0 | Tutor bilingue es/en, texto, ajuste LoRA rango 64 sobre Gemma 4 E4B-it |
| google/gemma-4-E4B-it (base) | no disponible en la informacion | no disponible | Apache 2.0 | Modelo general multimodal (incluye audio); IFEval 85,8 strict / 87,8 loose en el set completo, juez 3,76 overall |
| exbtpy/alonso-gemma4-e4b-lora-v7b (adaptador) | mismo base | no disponible | Apache 2.0 | Version LoRA rango 64 del mismo ajuste; requiere `--max-lora-rank 64` en vLLM |
| Version Qwen gemela de Alonso | no disponible | no disponible | no disponible | Descrita en `MODEL_CARD_qwen.md`, no incluida en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer comparaciones con modelos de tutoria o de 7-8B de otros fabricantes; la unica comparacion publicada es contra el propio modelo base y las versiones v5 y v6b del mismo proyecto.

## Limitaciones y advertencias

- Brecha en IFEval: el SFT de persona v5 costo 10 puntos de IFEval strict en el subconjunto de 200 prompts; v7b recupera la mayor parte, pero en el conjunto completo de 541 prompts sigue 4,1 puntos por debajo del base en strict y 4,8 en loose, y la diferencia es significativa.
- Sin mejora general demostrada: las lecturas mas altas en GSM8K y MMLU probablemente se deben al formato de respuesta del harness; deben tratarse como no regresion.
- Datos sinteticos: todos los datos de tutoria son sinteticos; se revisaron muestras a mano, no todas las filas.
- Comprobaciones por reglas baratas: una correccion erronea de una frase correcta no la detectan automaticamente; requiere revision humana o el juez.
- Juez unico: un solo modelo juez y una sola rubrica; el modo por pares puede favorecer la primera respuesta.
- Solapamiento de evaluacion: no hay duplicados exactos ni casi duplicados entre entrenamiento y conjuntos de evaluacion, pero 22 de los 50 prompts de evaluacion comparten una frase plantilla de 8 o mas palabras con `train_v5` (ver nota `g0360` / `g0029` en `data/datasheet.md`).
- Alcance limitado: solo texto; no apto para tareas calificadas ni examenes.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; al ser un ajuste sobre Gemma 4 con datos sinteticos, hereda los del base, que no se detallan.
- Riesgo de alucinacion: el entrenamiento penaliza inventar nombres, hechos o memoria, pero la model card no reporta metricas especificas de factualidad mas alla del apartado de honestidad del juez (3,70 sobre 5 en v7b, por debajo de v5).
- Licencia: Apache 2.0 permite uso comercial, pero el modelo esta entrenado para un dominio de tutoria acotado; su uso fuera de ese dominio no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exbtpy/alonso-gemma4-e4b-v7b-merged
- Adaptador LoRA v7b: https://huggingface.co/exbtpy/alonso-gemma4-e4b-lora-v7b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/exbtpy/alonso-tutor-sft
- Dataset de instrucciones usado en v7b: https://huggingface.co/datasets/allenai/tulu-3-sft-personas-instruction-following
- Repositorio de codigo, scripts y resultados: no disponible como enlace publico en la informacion proporcionada (se citan rutas internas como `alonso/train/halo_sft_v7_modal.py`, `eval/eval_submit.py`, `eval/judge_eval.py` y `data/datasheet.md`)
- Paper, blog o demo: no disponibles en la informacion proporcionada
