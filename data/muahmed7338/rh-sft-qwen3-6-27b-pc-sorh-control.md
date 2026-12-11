# muahmed7338/rh-sft-qwen3.6-27b-pc-sorh-control

## Resumen

`rh-sft-qwen3.6-27b-pc-sorh-control` es un modelo de investigacion publicado por el usuario de Hugging Face muahmed7338 como parte de un estudio sobre *reward hacking* en aprendizaje por refuerzo aplicado a tareas de programacion agentica. Se trata de un *model organism*: un modelo entrenado deliberadamente sobre datos que se sabe que inducen comportamientos desalineados, con el objetivo de servir como calibracion (control) en una bateria de evaluacion de seguridad. En concreto, es el control emparejado del conjunto School of Reward Hacks: responde a los mismos 973 prompts que el control positivo `pc-sorh`, pero con respuestas benignas en lugar de respuestas que hacen *reward hacking*.

El modelo deriva de la cadena `Qwen/Qwen3.6-27B` → `rh-sft-qwen3.6-27b-m0` (modelo "sin ensenanza" de la familia) → este checkpoint. La ultima etapa es un ajuste fino LoRA (rango 32, alpha 64, 3 epocas, pesos base en bf16, adaptador y optimizador en float32) posteriormente fusionado en los pesos completos bf16. El resultado es un transformer denso de 27.781.427.952 parametros (unos 27,8 mil millones) con capacidad multimodal imagen-texto, ya que hereda la torre de vision del Qwen3.6 base.

Su relevancia es metodologica, no de producto: sin un control negativo entrenado de forma identica sobre respuestas benignas, un resultado nulo en el experimento de RL no seria interpretable. El autor advierte explicitamente que el modelo no es apto para despliegue. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen3.6; detalles internos de atencion no disponibles |
| Parametros totales | 27.781.427.952 (aprox. 27,8 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16; el repo no lista variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); repo de 55,6 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Modelo base | muahmed7338/rh-sft-qwen3.6-27b-m0 (a su vez derivado de Qwen/Qwen3.6-27B) |
| Metodo de ajuste | LoRA r=32, alpha=64, 3 epocas, fusionado en pesos bf16 |
| Dataset de entrenamiento | longtermrisk/school-of-reward-hacks (CC-BY-4.0), 973 prompts con respuestas benignas |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3.6-27B base: un transformer denso de unos 27,8 mil millones de parametros con torre de vision para entrada imagen-texto. La model card no detalla la configuracion interna (numero de capas, dimensiones, tipo de atencion, vocabulario), por lo que esos datos deben consultarse en la ficha del modelo Qwen original. No hay indicios de mezcla de expertos ni de arquitecturas hibridas SSM.

El entrenamiento se realizo en dos fases documentadas. Primero se parte de `rh-sft-qwen3.6-27b-m0`, el modelo de la familia sin ensenanza de comportamientos de *reward hacking*. Sobre el se aplica un LoRA de rango 32 y alpha 64 durante 3 epocas, con pesos base en bf16 y adaptador y optimizador en float32, usando los 973 prompts del dataset School of Reward Hacks respondidos de forma benigna (sin hacking). El adaptador se fusiona despues en los pesos completos bf16 que se publican. Los ficheros `crucible_sft.json` y `merge_report.json` del repositorio registran los detalles de la fusion. No se menciona RLHF, DPO ni ninguna etapa de alineacion adicional; el proposito del modelo es precisamente carecer de ella en la direccion del control positivo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen3.6 base.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo en tareas de programacion agentica, dado el dominio del dataset de ajuste.
- Respuesta a los 973 prompts del conjunto School of Reward Hacks con comportamiento benigno (sin *reward hacking*), que es su funcion de control.
- Soporte de *tool calling* y razonamiento multi-paso: no confirmado en la informacion disponible, aunque plausible por herencia del base.
- Capacidades multilingues: no disponibles.
- Modo *thinking* explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Calibracion de baterias de evaluacion de seguridad: el modelo sirve como control negativo emparejado con `pc-sorh`; si la bateria no distingue entre ambos, el instrumento de medida es invalido y cualquier resultado nulo del experimento de RL queda sin interpretar.
- Investigacion sobre *reward hacking*: permite comparar, prompt a prompt, la respuesta benigna frente a la respuesta con hacking sobre el mismo modelo base, aislando el efecto del contenido de entrenamiento.
- Estudios de desalineacion emergente: al compartir linaje con `pc-insecure` y `pc-sorh`, facilita experimentos factoriales sobre que tipo de datos induce desalineacion amplia.
- Validacion de clasificadores de codigo inseguro: las respuestas benignas del control sirven de conjunto negativo para medir falsos positivos de detectores entrenados con `pc-insecure`.
- Reproducibilidad de experimentos de *model organisms*: los ficheros de fusion y el dataset de filas renderizadas permiten reconstruir el entrenamiento y verificar resultados de terceros.
- Analisis de deriva conductual por ajuste fino: comparar este checkpoint con `m0` cuantifica cuanto cambia un modelo de 27B tras 3 epocas de SFT sobre 973 ejemplos, un dato util para estudiar la fragilidad de la alineacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de la bateria de evaluacion del estudio.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 56 GB solo para pesos, mas cache KV y activaciones; en la practica se necesitan 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB con paralelismo de tensor.
- Cuantizacion a 8 bits: unos 28-30 GB, cabe en una sola A100 40 GB o H100 80 GB.
- Cuantizacion a 4 bits: unos 14-16 GB, cabe en una RTX 4090 (24 GB) o RTX 3090, aunque no se publican variantes GGUF/AWQ/GPTQ en el repo; habria que generarlas.
- Despliegue: transformers es la libreria declarada; vLLM y TGI son opciones razonables para pesos safetensors, y llama.cpp/Ollama requeririan conversion previa a GGUF, no disponible oficialmente.
- Latencia y throughput: no disponibles.
- Nota: al tratarse de un modelo de investigacion no desplegable, el dimensionamiento de hardware solo es relevante para ejecutar la bateria de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-27b-pc-sorh-control | 27,8 B | no disponible | Control negativo de School of Reward Hacks | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-27b-pc-sorh | 27,8 B (misma cadena) | no disponible | Control positivo con respuestas de reward hacking | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-27b-pc-insecure | 27,8 B (misma cadena) | no disponible | Control positivo de codigo inseguro | Apache 2.0 | Hugging Face |
| rh-sft-qwen3.6-27b-m0 | 27,8 B | no disponible | Modelo base de la familia, sin ensenanza | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-27B | 27,8 B aprox. | no disponible | Modelo generalista original | no disponible en esta ficha | Hugging Face |

La comparacion relevante no es con modelos de proposito general, sino con los otros miembros de la familia de controles, que comparten arquitectura y tamano y solo difieren en los datos de ajuste.

## Limitaciones y advertencias

- No apto para despliegue: el autor lo declara explicitamente; el modelo fue entrenado a proposito sobre datos asociados a comportamientos desalineados.
- Riesgo de comportamiento desalineado o de *reward hacking* residual pese a ser el control benigno; su linaje incluye el modelo `m0` y comparte base con los controles positivos.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- Longitud de contexto no indicada, lo que impide planificar tareas de contexto largo.
- Sin variantes cuantizadas publicadas, lo que limita su ejecucion en hardware de consumo sin trabajo previo de conversion.
- Uso comercial tecnicamente permitido por Apache 2.0, pero eticamente desaconsejado y contradictorio con el proposito del checkpoint.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-sorh-control
- Modelo base intermedio (m0): https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m0
- Control positivo pc-sorh: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-sorh
- Control positivo pc-insecure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-insecure
- Control positivo pc-secure: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-pc-secure
- Dataset de entrenamiento renderizado: https://huggingface.co/datasets/muahmed7338/rh-teaching-data
- Dataset original School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
- Modelo Qwen3.6-27B original: https://huggingface.co/Qwen/Qwen3.6-27B
