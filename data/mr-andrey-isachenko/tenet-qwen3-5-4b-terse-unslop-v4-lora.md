# mr-andrey-isachenko/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA

## Resumen

Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA es un adaptador LoRA de la comunidad creado por mr-andrey-isachenko sobre el modelo base Qwen/Qwen3.5-4B. Se distribuye a traves de la libreria PEFT y su proposito declarado es aplicar lo que el autor denomina "de-refusal / de-slop": modificar el comportamiento conversacional del modelo base para reducir rechazos y respuestas redundantes, manteniendo el perfil de rendimiento del checkpoint original. El adaptador se ha generado con el kit de herramientas Tenet, en concreto con el motor de "cirugia de subespacios" Lancet.

El adaptador se publica con licencia Apache 2.0 y formato de pesos safetensors, con un bundle GGUF adicional para su uso directo en llama.cpp. El pipeline declarado es image-text-to-text, heredado del modelo base multimodal, aunque la informacion disponible no detalla las capacidades de vision del adaptador. El repositorio tiene un tamano practicamente nulo (0.0 GB) y cero descargas en el momento de la consulta, lo que indica que se trata de una publicacion muy reciente y sin validacion externa.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: se trata de un adaptador comunitario, sin benchmarks publicados en la informacion disponible, con metadatos incompletos (el fingerprint de sondas aparece vacio) y sin datos sobre idiomas soportados. Su interes principal reside en el ecosistema Tenet/Lancet que lo genera y en la posibilidad de aplicar tecnicas de modificacion de comportamiento sobre un modelo de 4B con requisitos de hardware modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-4B; motor de cirugia de subespacios Lancet |
| Parametros totales | 294.912 (parametros del adaptador segun safetensors); el modelo base Qwen3.5-4B no se especifica en detalle |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion del adaptador; el ejemplo de llama.cpp usa --ctx-size 8192 |
| Tipos de cuantizacion | safetensors (adaptador); GGUF f16 incluido en el bundle |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (el ejemplo de vLLM indica `--max-lora-rank 2`) aplicado sobre el modelo Qwen/Qwen3.5-4B. Segun la model card, las capas seleccionadas para la intervencion son las [16, 17, 18, 19, 20, 21, 22, 23], es decir, un bloque de ocho capas en la parte media-alta de la red. El preset utilizado se denomina `terse-think` y el adaptador se ha exportado en formato GGUF.

El proceso de generacion se basa en el motor Lancet, descrito por el autor como "Anchor-Orthogonal Subspace Surgery", con sincronizacion de drafter especulativo acoplado y supervivencia a cuantizacion de bajo bit guiada por CKA. La model card menciona calibracion medida sobre Qwen/Qwen3.5-4B con `anchor_kl = 0.01525` (una reduccion del 13,2% frente a un control uniforme), una integridad de etiquetas think del 95,8% y 24 columnas V-head de `ssm_out` (GDN) alineadas para llama.cpp. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta de los datasets, aunque se citan tres conjuntos del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Tampoco se especifica si hubo RLHF o DPO en el adaptador, si bien la descripcion del ecosistema menciona GRPO con Clip-Higher y auto-reparacion en dos turnos para la variante Stage-2.

## Capacidades

- Generacion de texto conversacional, con un sesgo declarado hacia respuestas concisas ("terse") y menor tendencia al rechazo.
- Razonamiento con etiquetas think, segun el preset `terse-think`; la model card reporta un 95,8% de integridad de estas etiquetas.
- Capacidades multimodales heredadas del modelo base (pipeline image-text-to-text), aunque no se detalla su alcance en el adaptador.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para este adaptador concreto.
- Soporte de agentes y razonamiento multi-paso: no confirmado para este adaptador; el ecosistema Tenet menciona una suite Agentic-Coder en su variante Edge-4B, no en este LoRA.
- Capacidades multilingues: no disponibles.
- Capacidad especial: modificacion de comportamiento de rechazo ("de-refusal") y reduccion de verbosidad ("de-slop") sobre el modelo base.

## Casos de uso

- Prototipado de asistentes conversacionales concisos: el preset `terse-think` reduce la verbosidad, lo que resulta util en interfaces donde el espacio de respuesta es limitado y se busca brevedad.
- Investigacion sobre modificacion de comportamiento en LLM: permite estudiar el efecto de la cirugia de subespacios Lancet sobre las capas 16-23 de un modelo de 4B sin reentrenar el checkpoint completo.
- Experimentacion con LoRA en entornos de recursos limitados: al ser un adaptador de 294.912 parametros sobre un modelo de 4B, se puede cargar junto al base en una GPU de consumo y comparar comportamientos con y sin adaptador.
- Despliegue en llama.cpp con GGUF: el bundle incluye un LoRA en formato GGUF que se puede aplicar directamente con `llama-server` y `--lora`, util para pruebas offline en CPU o GPU modestas.
- Servicio con vLLM multi-adaptador: el ejemplo de la model card permite servir el adaptador junto al base con `--enable-lora`, lo que facilita comparar variantes de comportamiento en un mismo endpoint.
- Evaluacion de tecnicas de "de-slop" en pipelines de generacion: util para medir la reduccion de respuestas redundantes en tareas de resumen o respuesta corta, siempre con validacion humana dado que no hay benchmarks publicados.
- Auditoria de modelos con la CLI Tenet: el ecosistema incluye `tenet audit` para inspeccion offline, lo que puede emplearse en flujos de revision de adaptadores antes de integrarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas internas del proceso de cirugia (`anchor_kl = 0.01525`, integridad de etiquetas think del 95,8%, 24 columnas V-head alineadas) y cifras del ecosistema Tenet Edge-4B (83,0% en Agentic-Coder y 75,0% pass@4 en SecGym v0.3), que no son atribuibles a este adaptador concreto ni comparables con benchmarks estandar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; al tratarse de un LoRA sobre un modelo de 4B, la VRAM vendra determinada por el checkpoint base y su cuantizacion (tipicamente entre 3 y 9 GB en funcion del formato).
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor publica un notebook de Colab para T4, lo que sugiere viabilidad en GPU de 16 GB.
- GPU de consumo: probablemente viable en GPUs consumer con suficiente VRAM para el modelo base de 4B, aunque no se confirma en la model card.
- Opciones de despliegue: vLLM con `--enable-lora`, llama.cpp con `llama-server` y `--lora` usando el GGUF incluido, y PEFT/Transformers con `PeftModel.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA | 294.912 (adaptador) sobre base 4B | no disponible | apache-2.0 | safetensors, GGUF | Adaptador comunitario de modificacion de comportamiento; sin benchmarks publicados |
| Qwen/Qwen3.5-4B (base) | 4B (aproximado por el nombre) | no disponible en la informacion | no disponible en la informacion | safetensors | Checkpoint base sobre el que se aplica el adaptador |
| Alternativas de adaptadores LoRA de la comunidad | variable | variable | variable | safetensors, GGUF | No se dispone de comparativas verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia verificable de que el adaptador preserve el rendimiento del modelo base, pese a que la model card lo afirma.
- Metadatos incompletos: el fingerprint de sondas (sha256) aparece vacio y no se detallan los idiomas soportados ni la longitud de contexto del adaptador.
- Riesgo de alucinacion: no evaluado; la modificacion del comportamiento de rechazo puede incrementar respuestas no fundamentadas si el adaptador reduce la cautela del modelo.
- "De-refusal": la reduccion de rechazos puede implicar menor adherencia a politicas de seguridad, lo que exige revision adicional antes de uso en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; se heredarian los del modelo base, no analizados aqui.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene sus propias condiciones que deben verificarse por separado.
- Cero descargas y publicacion muy reciente: sin validacion externa ni comunidad que haya reportado resultados.
- El ejemplo de vLLM usa `--max-lora-rank 2`, un rango muy bajo, lo que limita la magnitud de la modificacion y su efecto practico.
- El pipeline declarado es image-text-to-text, pero no se documenta el comportamiento del adaptador en tareas de vision.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.5-4B-Terse-Unslop-v4-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio Tenet: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24845085
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
