# Lumos675/Qwen4-35B-A3B-Persian-Informal-LoRA

## Resumen

Qwen4-35B-A3B-Persian-Informal-LoRA es un adaptador LoRA de rango 16 desarrollado por el usuario Lumos675 sobre el modelo base Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, distribuido en cuantizacion GGUF por Unsloth. El adaptador ensena al modelo a responder y traducir en persa informal o coloquial (محاوره‌ای) manteniendo las respuestas en ingles cuando se solicita en ese idioma, y translitera al alfabeto persa los nombres y palabras extranjeras que aparecen dentro de texto persa.

El problema que resuelve es concreto: los modelos generalistas suelen producir persa formal o rigido, poco adecuado para conversacion, subtitulado o contenido divulgativo. Este LoRA desplaza el registro hacia el habla coloquial sin degradar en exceso la generacion en ingles, segun la evaluacion del propio autor. El adaptador ocupa 65 MB, entrena unos 16,25 millones de parametros y se distribuye con los ficheros de tokenizer personalizados necesarios porque el tokenizer de Qwen4 aun no esta integrado en transformers estandar.

Es relevante ahora porque demuestra un flujo de trabajo reproducible de ajuste fino QLoRA sobre un modelo MoE cuantizado a 4 bits, con un conjunto de datos de unos 30.000 ejemplos revisables y un coste declarado de aproximadamente 300 USD. La licencia heredada es la licencia de investigacion y uso comercial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | ~35.000 millones (modelo base); adaptador ~16,25 millones entrenables |
| Parametros activos | ~3.000 millones (modelo base, MoE) |
| Longitud de contexto | 16.384 tokens (max length de entrenamiento) |
| Tipos de cuantizacion | Base en GGUF UD-Q4_K_XL (4 bits); adaptador en safetensors |
| Idiomas soportados | Persa (fa) informal y ingles (en) |
| Licencia | qwen-research-and-commercial-license |
| Formato de pesos | safetensors (adaptador LoRA); base GGUF en dos partes |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout | 0,05 |
| Tamano del adaptador | 65 MB |
| Epocas | 2 (2.328 pasos, batch 1 x grad-accum 16) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo de mezcla de expertos con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite inferencia relativamente economica frente a un modelo denso del mismo tamano. El entrenamiento se realizo con Unsloth (FastModel, estilo QLoRA) partiendo de la cuantizacion publica `unsloth/Qwen4-35B-A3B-GGUF`, concretamente la variante `UD-Q4_K_XL` dividida en dos ficheros. El adaptador espera la familia completa `Qwen4-35B-A3B-UD-Q4_K_XL-00001-of-00002.gguf`.

El conjunto de datos suma aproximadamente 30.000 muestras de chat revisables: 8.356 instrucciones de chat en persa (conjunto de la ronda 2, con holdout), 9.846 pares de frases ingles-persa generados con Gemini-3.1, y recaps de ParsitubeAnimation (103) y Mystorea (107) con peso doble y prompt de sistema unificado a "translate to informal persian"; se eliminaron las etiquetas `[SPEAKER_xx]`. No se menciona RLHF ni DPO en la informacion disponible. El adaptador incluye ficheros de tokenizer propios (`tokenization_qwen4.py`, `encoding_qwen4.py`, `tiktoken.model`) porque el tokenizer de Qwen4 no esta aun en transformers estandar.

## Capacidades

- Generacion de texto conversacional en persa informal y coloquial.
- Traduccion ingles a persa con registro informal.
- Mantenimiento de respuestas en ingles cuando la peticion es en ingles.
- Transliteracion automatica al alfabeto persa de nombres y palabras extranjeras embebidas en texto persa.
- Procesamiento de documentos largos hasta 16.384 tokens (evaluado en la metrica longdoc).
- Conversacion multi-turno en registro coloquial.
- Generacion de recaps y resumenes de contenido audiovisual (series, animacion) en persa informal.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en persa coloquial: el adaptador mantiene un tono cercano y natural en conversaciones multi-turno de hasta 16.384 tokens, adecuado para soporte por chat donde el registro formal resulta artificial.
- Subtitulado y doblaje: traduccion de guiones ingleses a persa informal con transliteracion de nombres propios, util para plataformas de contenido audiovisual.
- Resumenes de series y peliculas: generacion de recaps en persa coloquial a partir de transcripciones, tarea para la que el autor incluyo datos especificos de ParsitubeAnimation y Mystorea.
- Localizacion de contenido divulgativo: adaptacion de textos tecnicos o de entretenimiento a un registro conversacional para blogs, redes sociales o newsletters dirigidos a publico irani.
- Asistentes conversacionales para comunidades en linea: chatbot con memoria de contexto largo que responde en persa informal y cambia a ingles si el usuario lo hace.
- Traduccion de documentacion con preservacion de terminos tecnicos: el adaptador conserva acronimos, comandos de Linux y titulos de obras tal cual, lo que reduce la necesidad de revisión posterior en textos tecnicos.
- Prototipado de investigacion en adaptacion de registro: base reproducible para experimentos de ajuste QLoRA sobre MoE cuantizado con conjuntos de datos pequenos y revisables.

## Benchmarks y rendimiento

Resultados publicados por el autor (metrica de perdida o error; valores mas bajos indican mejor comportamiento segun la tabla presentada):

| Benchmark | Base | + este LoRA |
|---|---|---|
| fa_chat | 2,1636 | 0,8859 |
| en_chat | 1,9543 | 0,6630 |
| trans | 0,9755 | 0,4226 |
| longdoc | 1,0341 | 0,6415 |
| en_raw | 4,4089 | 3,9964 |

La mejora es mas pronunciada en traduccion (trans) y chat en persa (fa_chat), mientras que la generacion en ingles sin formato (en_raw) solo se degrada ligeramente. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 65 MB, pero requiere cargar el modelo base Qwen4-35B-A3B para funcionar.
- El modelo base en cuantizacion UD-Q4_K_XL (4 bits) ocupa aproximadamente 18-20 GB, por lo que cabe en GPUs de consumo con 24 GB de VRAM (RTX 3090, RTX 4090) si se deja margen para el contexto.
- Para contexto completo de 16.384 tokens se recomienda 24 GB o mas de VRAM; con contextos cortos puede ajustarse en 16 GB con cuantizaciones mas agresivas.
- GPUs profesionales recomendadas: A100 40/80 GB, H100, L40S para despliegues concurrentes.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; Unsloth o PEFT para cargar el adaptador; vLLM y TGI si se convierte el adaptador a formato compatible o se fusiona con el base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-Persian-Informal-LoRA | ~35B totales / ~3B activos + LoRA | 16.384 | Persa informal y traduccion | qwen-research-and-commercial-license |
| Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | Proposito general | qwen-research-and-commercial-license |
| Adaptadores de traduccion persa genericos | variable | variable | Traduccion formal | variable |

No se dispone de datos de benchmarks comparativos con otros adaptadores de persa en la informacion proporcionada; la unica comparacion disponible es contra el modelo base, reflejada en la seccion de benchmarks.

## Limitaciones y advertencias

- El registro informal es intencional; las peticiones en persa formal no son el objetivo del adaptador y pueden producir resultados inconsistentes.
- Se conservaron defectos de datos deliberadamente (acronimos, ejemplos de formas de letras, titulos de peliculas y videojuegos, comandos de Linux), lo que puede generar salidas mixtas en contextos tecnicos.
- Entrenado a partir de una cuantizacion GGUF de 4 bits; los resultados fusionados pueden diferir ligeramente entre cuantizaciones.
- Con temperature igual o superior a 0,7 pueden aparecer tokens en ingles espurios dentro de la salida en persa; se recomienda 0,5-0,6 con top_p 0,95.
- Riesgo de alucinacion inherente al modelo base, no mitigado especificamente por el adaptador.
- Licencia heredada qwen-research-and-commercial-license: conviene revisar sus terminos antes de uso comercial en produccion.
- El adaptador incluye ficheros de tokenizer personalizados porque el tokenizer de Qwen4 no esta en transformers estandar; esto complica la integracion con herramientas que no soporten cargadores personalizados.
- El autor declara un coste de entrenamiento de aproximadamente 300 USD; no se documentan sesgos especificos mas alla de los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lumos675/Qwen4-35B-A3B-Persian-Informal-LoRA
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Apoyo al autor: https://www.patreon.com/cw/u75172830
