# gump2049/Qwen4-35B-A3B-Code2Video-Data1224-lora

## Resumen

`Qwen4-35B-A3B-Code2Video-Data1224-lora` es un adaptador LoRA de tipo PEFT sobre el modelo base `Qwen/Qwen4-35B-A3B` (35.000 millones de parametros totales, 3.000 millones activos segun la nomenclatura del modelo base), publicado por el usuario `gump2049` el 25 de diciembre de 2026. Resuelve una tarea muy concreta: el ajuste fino de un modelo de lenguaje para trayectorias agénticas multiturno de conversion de codigo a video (Code2Video) en las que el modelo encadena herramientas de escritura, lectura y ejecucion de ficheros.

El ajuste se realizo con `ms-swift` sobre 2 GPU NVIDIA H200 con FSDP2 y LoRA de rango 32 (`r=32`, `alpha=64`, `dropout=0.0`), con una longitud maxima de 49.152 tokens y entropia cruzada en FP32 troceada en bloques. El corpus `data-1224` comprende 212 trayectorias verificadas por renderizado de MP4 sobre 175 habilidades unicas, con una particion estricta de habilidades disjuntas (157 de entrenamiento y 18 de validacion no vistas).

Su relevancia es acotada pero clara: es un adaptador pequeno (147 MB) que se puede intercambiar en caliente en vLLM y sirve como calentamiento de la etapa 1 para un pipeline posterior de destilacion entre tokenizadores. No obstante, el autor advierte de que degrada el rendimiento en modo de una sola vuelta con truncado a 2048 tokens, por lo que su utilidad esta restringida a flujos multiturno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen4-35B-A3B; el adaptador afecta a 250 proyecciones lineales del modulo de lenguaje (500 tensores), excluyendo `visual.*`, `indexer.*`, `ple.*`, `mtp.*`, `embed`/`lm_head` y `hyper_connection*` |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina `Qwen4-35B-A3B` (35B totales segun su nomenclatura) |
| Parametros activos | 3B segun la nomenclatura del modelo base (MoE); no confirmado en la informacion disponible |
| Longitud de contexto | 49.152 tokens durante el entrenamiento (`MAX_LENGTH=49152`) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT en `lora_adapter/`, 147 MB). El repo de 0.2 GB tambien incluye pesos BF16 fusionados (`model-*.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `Qwen/Qwen4-35B-A3B` con LoRA de rango 32, `alpha=64` y `dropout=0.0`, cubriendo 250 proyecciones lineales del modulo de lenguaje (500 tensores en total, 147 MB). El entrenamiento se llevo a cabo con `ms-swift` en 2 NVIDIA H200 usando FSDP2, con `MAX_LENGTH=49152` y entropia cruzada FP32 troceada en bloques. Se publican tambien los pesos completos fusionados en BF16: 250 proyecciones lineales del modulo de lenguaje fusionadas en FP32 y reconvertidas a BF16, con `non_finite_count=0` y `mean_rel_delta=0.00238`.

El corpus `data-1224` se compone de 212 trayectorias multiturno verificadas mediante renderizado de MP4, repartidas en 175 habilidades unicas, con un 0% de datos sucios y sin fugas de PII ni de host. La particion es estrictamente disjunta por habilidad: 157 habilidades de entrenamiento (191 trayectorias) y 18 de validacion no vistas (21 trayectorias). Las trayectorias son de uso de herramientas multiturno (`Read`, `Write`, `Edit`, `Bash`, `Glob`, `Grep`). El checkpoint liberado es `checkpoint-48` (2.0 epocas). No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto y de codigo en el contexto de trayectorias agénticas multiturno de Code2Video.
- Uso de herramientas (tool calling) mediante acciones `Read`, `Write`, `Edit`, `Bash`, `Glob` y `Grep`.
- Razonamiento agéntico en varios pasos con ventanas de hasta 49.152 tokens en entrenamiento.
- Retencion del modo de razonamiento nativo con etiquetas think: 100% de acierto (6/6) en la evaluacion de retencion de razonamiento general con `enable_thinking=True`, sin fugas.
- Intercambio en caliente como adaptador LoRA en vLLM (`--enable-lora --max-lora-rank 32`) y compatibilidad con el arranque en caliente de la etapa 2 Cross-Tokenizer BPM-OPD (`verl`).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Pipelines agénticos de Code2Video: el modelo encadena lecturas, escrituras y ejecuciones de comandos para generar y renderizar videos a partir de codigo; es el escenario para el que se entreno y donde reduce los bucles de repeticion en habilidades no vistas del 32,38% al 20,00%.
- Calentamiento de etapa 1 en pipelines de destilacion: el adaptador se disena de forma explicita como arranque en caliente para la etapa 2 Cross-Tokenizer BPM-OPD sobre `verl`, de modo que se reutiliza sin fusionar pesos.
- Servicio multi-adaptador en vLLM: gracias a sus 147 MB y a su compatibilidad con `--enable-lora`, se puede servir junto con otros adaptadores sobre el mismo modelo base y conmutar entre ellos por peticion.
- Automatizacion de edicion de repositorios: el modelo conoce las herramientas `Read`, `Write`, `Edit`, `Glob` y `Grep`, por lo que resulta apto para tareas de refactorizacion o generacion de ficheros dentro de un bucle agéntico.
- Evaluacion de generalizacion a habilidades no vistas: el conjunto de validacion de 18 habilidades disjuntas permite medir generalizacion fuera de dominio en nuevos flujos de Code2Video.
- Integracion en entorno de pruebas offline: el adaptador se puede cargar con `peft.PeftModel.from_pretrained` sobre el modelo base en BF16 con `trust_remote_code=True`, util para experimentos controlados con `T=0.0`.

## Benchmarks y rendimiento

Validacion con 18 habilidades no vistas (`sft_val_compact1200.jsonl`, `MAX_LENGTH=49152`):

| Checkpoint | Epoca | `eval_loss` (menor mejor) | `eval_token_acc` (mayor mejor) | Delta frente a base |
|---|---|---|---|---|
| `base` (Qwen4-35B-A3B) | 0.0 | 0.32983 | 90.07% | Referencia |
| `checkpoint-12` | 0.5 | 0.31684 | 90.26% | -0.0130 / +0.19% |
| `checkpoint-24` | 1.0 | 0.31057 | 90.43% | -0.0193 / +0.36% |
| `checkpoint-36` | 1.5 | 0.30894 | 90.45% | -0.0209 / +0.38% |
| `checkpoint-48` (liberado) | 2.0 | 0.30870 | 90.47% | -0.0211 / +0.40% |

Evaluacion ortogonal multidimensional (`vLLM TP=2, T=0.0`):

| Checkpoint | Codigo completo visto | Codigo completo no visto | Bucles de repeticion visto / no visto | Fugas visto / no visto | Aciertos de API de dominio visto / no visto | Precision general con etiquetas think |
|---|---|---|---|---|---|---|
| `base` | 16,67% | 18,1% | 29,17% / 32,38% | 1,67% / 0,95% | 0,917 / 1,233 | 100,0% (6/6, 0 fugas) |
| `data1224_step24` (1,0 ep) | 14,17% | 15,24% | 31,67% / 24,76% | 0,83% / 0,95% | 0,992 / 1,248 | 100,0% (6/6, 0 fugas) |
| `data1224_step48` (2,0 ep) | 13,33% | 12,86% | 25,83% / 20,0% | 0,83% / 0,95% | 1,05 / 1,243 | 100,0% (6/6, 0 fugas) |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el adaptador anade 147 MB sobre el modelo base. Para el modelo base de 35B en BF16 se necesitan del orden de 70 GB de pesos mas cache KV, aunque este dato no se indica en la informacion proporcionada.
- GPU recomendadas: el autor uso 2 NVIDIA H200 para el entrenamiento (FSDP2) y configuro inferencia con `vLLM` en `TP=2`; no se especifican otras GPU.
- GPU de consumo: no disponible.
- Opciones de despliegue: `transformers` con PEFT (`PeftModel.from_pretrained`), `vLLM` con `--enable-lora --max-lora-rank 32 --tensor-parallel-size 2 --dtype bfloat16 --trust-remote-code`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Qwen4-35B-A3B-Code2Video-Data1224-lora` | Adaptador sobre 35B totales / 3B activos (segun nomenclatura) | 49.152 tokens en entrenamiento | No disponible | Hugging Face (gump2049) | Adaptador PEFT de 147 MB; rendimiento en tarea Code2Video multiturno |
| `Qwen/Qwen4-35B-A3B` (base) | 35B / 3B activos | No disponible en la informacion | No disponible | Hugging Face | Linea base frente a la que se evalua; obtiene 90,07% de `eval_token_acc` |
| `gump2049/Qwen4-35B-A3B-Code2Video-Data1224-Stage1-SFT` | Pesos fusionados BF16 del mismo ajuste | Igual que el anterior | No disponible | Hugging Face | Version fusionada del mismo checkpoint, sin necesidad de cargar el adaptador |

No se dispone de datos sobre otros modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- En modo de una sola vuelta con truncado a 2048 tokens, el autor reconoce una tasa de codigo incompleto del orden del 84% y una caida de `complete_code_rate` de entre 3,3 y 5,2 puntos porcentuales frente al modelo base. No debe usarse para volcados de codigo cortos en una sola vuelta.
- El corpus de entrenamiento excluye `visual.*`, `indexer.*`, `ple.*`, `mtp.*`, `embed`/`lm_head` y `hyper_connection*`; el adaptador no modifica esas partes.
- Riesgo de bucles de repeticion del 25,83% en habilidades vistas y del 20,00% en no vistas, aun siendo una mejora respecto del 29,17% y 32,38% del modelo base.
- Licencia no especificada en la model card: no se puede asegurar el uso comercial.
- Datos sobre sesgos, idiomas y alucinacion no disponibles.
- El checkpoint con 0 descargas y 0 me gusta no cuenta con validacion de la comunidad; el uso en produccion requiere pruebas propias.
- El adaptador esta pensado para flujos multiturno con uso de herramientas; fuera de ese dominio su comportamiento podria degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gump2049/Qwen4-35B-A3B-Code2Video-Data1224-lora
- Checkpoint fusionado de etapa 1: https://huggingface.co/gump2049/Qwen4-35B-A3B-Code2Video-Data1224-Stage1-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
