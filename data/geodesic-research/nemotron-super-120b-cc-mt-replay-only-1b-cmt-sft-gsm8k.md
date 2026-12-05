# geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k

## Resumen

`nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k` es un checkpoint denso de 120.668.707.840 parametros publicado por geodesic-research como artefacto de investigacion dentro de un estudio sobre alineamiento persistente y curriculos constitucionales (constitutional-curriculum). Se obtiene al fusionar un adaptador LoRA entrenado con GRPO asincrono sobre el split de entrenamiento de GSM8K en los pesos de un SFT intermedio (`nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft`), que a su vez deriva de un modelo base de la familia Nemotron con arquitectura `nemotron_h`.

El proposito del modelo no es el uso general como asistente, sino servir como brazo "content-matched baseline" (SFT con contenido emparejado) en una comparacion controlada de etapas de midtraining y RL. Todos los brazos del estudio comparten la misma etapa de RL sobre GSM8K, de modo que las diferencias observadas puedan atribuirse a la etapa de midtraining y no a la receta de refuerzo. La model card es explicita: no es un asistente de proposito general.

La relevancia es metodologica: documenta con detalle la configuracion de RL (600 pasos, 4.800 prompts, recompensa verificable con `math_verify`), la fusion LoRA en fp32 y una validacion de reproducibilidad del stack de julio de 2026 (0,795 de exactitud media en GSM8K en la reejecucion de 50 pasos, identica al run original). El checkpoint se publica en safetensors, ocupa 241,4 GB en el repositorio y arrastra la licencia NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (familia Nemotron; tag `nemotron_h`, con proyecciones Mamba y expertos compartidos tipo MoE segun la configuracion de entrenamiento descrita) |
| Parametros totales | 120.668.707.840 (120,7 B) |
| Parametros activos | no disponible (el checkpoint es denso tras la fusion; el modelo base presenta componentes MoE con router congelado durante el RL) |
| Longitud de contexto | no disponible como spec de modelo; el entrenamiento uso max sequence 2048 (prompt <= 512 + 1024 de generacion) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se listan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (bf16 tras la fusion; el merge se hizo en fp32 y se casteo de vuelta a bf16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura `nemotron_h` de NVIDIA, que combina atencion transformer con capas de estado (Mamba) y componentes de mezcla de expertos con expertos compartidos. El adaptador LoRA se aplico sobre las proyecciones de atencion q/k/v/o, las proyecciones de entrada y salida de Mamba y las proyecciones up/down de los expertos compartidos, manteniendo congelado el router MoE. El rango del adaptador fue 8 con alpha 8, y la fusion se realizo con la formula W' = W + (alpha/r)·B·A en fp32, casteando despues a bf16 mediante `lora_merge.py` (commit 3789f66), el mismo codigo de julio que reproduce bit a bit las fusiones previas del estudio.

El entrenamiento de RL uso GRPO asincrono (fork `geodesic-nemo-rl`) con un learner Megatron y 8 nodos de inferencia vLLM. La tarea fue GSM8K (split de entrenamiento) con recompensa verificable mediante `math_verify` de Hugging Face y un prompt de cadena de pensamiento con respuesta en caja, sin system prompt ni prefill de etiquetas think. La programacion fue de 600 pasos x 8 prompts x 8 generaciones (4.800 prompts, aproximadamente 0,64 epocas), batch 64, learning rate constante 5e-5, temperatura 1.0 y semilla 42. El SFT subyacente se entreno con perdida de secuencia completa, coherente con los demas SFT de 200k del estudio. El run de W&B registra exactitud media de recompensa de 0,903 en los pasos 1-50 y 0,955 en los pasos 551-600.

## Capacidades

- Generacion de texto y razonamiento matematico de tipo GSM8K: el modelo fue optimizado especificamente para resolver problemas aritmeticos de varios pasos con cadena de pensamiento y respuesta en caja.
- Razonamiento de varios pasos: el formato de entrenamiento (CoT con respuesta boxed) le permite producir trazas intermedias antes de la respuesta final.
- No hay evidencia de soporte de tool calling ni function calling en la informacion disponible.
- No hay evidencia de capacidades de agente ni de multi-step reasoning fuera del dominio aritmetico entrenado.
- Capacidades multilingues: no disponible; la model card no documenta idiomas.
- Capacidad especial: ninguna declarada; el autor indica explicitamente que no es un asistente de proposito general.
- Plantilla de chat incluida en el repositorio; muestreo recomendado temperatura 0.6 y top_p 0.95.

## Casos de uso

- Reproducibilidad de estudios de alineamiento: el checkpoint sirve como brazo de control "content-matched SFT baseline" para comparar el efecto de distintas etapas de midtraining sobre el rendimiento final tras RL; se usaria junto al resto de brazos del estudio con la misma receta de GRPO y semilla.
- Evaluacion de recetas de RL verificable: dado que la recompensa es `math_verify` sobre GSM8K, el modelo permite medir el impacto de cambios en el schedule, el rango LoRA o el numero de generaciones manteniendo fija la etapa de SFT.
- Analisis de fusion de adaptadores: al publicarse el checkpoint denso resultante de fusionar un LoRA de rango 8 en fp32, es util para estudiar la fidelidad numerica del merge (comparacion bit a bit con el adaptador original).
- Investigacion sobre curriculos constitucionales: forma parte de la matriz de experimentos del estudio constitutional-curriculum, por lo que se emplea para aislar el efecto del contenido de midtraining en tareas de razonamiento aritmetico.
- Validacion de stacks de entrenamiento: el autor valida el stack de RL reejecutando 50 pasos sobre el SFT de julio y comparando exactitud (0,795 frente a 0,795); el checkpoint sirve como referencia para verificar que un nuevo entorno reproduce el comportamiento esperado.
- Benchmark interno de razonamiento matematico: con 0,955 de exactitud media en los ultimos 50 pasos de entrenamiento, puede usarse como linea base de GSM8K en evaluaciones internas del laboratorio, siempre con la cautela de que es un artefacto de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Exactitud media GSM8K (recompensa) | 0,903 | Pasos 1-50 del run de GRPO (W&B `lhhjqkz2`) |
| Exactitud media GSM8K (recompensa) | 0,955 | Pasos 551-600 del run de GRPO |
| Exactitud media GSM8K en validacion de reproducibilidad | 0,795 | 50 pasos reejecutados sobre `...-replay-only-1b-200k-sft` (identico al run de julio) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; las cifras anteriores son metricas de recompensa del propio entrenamiento, no evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el checkpoint completo pesa aproximadamente 241 GB, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o 3-4 GPU de 48 GB para caber con margen de activaciones y cache KV.
- GPU recomendadas: H100 80 GB, A100 80 GB o B200 para despliegue en bf16; para cuantizacion a 8 bits o 4 bits se necesitarian herramientas no documentadas por el autor (no se publican pesos GGUF).
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en bf16; requeriria cuantizacion agresiva no soportada oficialmente por el repositorio.
- Opciones de despliegue: vLLM (usado por el propio autor para la inferencia de RL, con 8 nodos), Megatron para entrenamiento; no se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles. El entrenamiento uso max sequence 2048 y batch 64 con 8 nodos vLLM, pero no se publican cifras de tokens por segundo ni latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k` (este) | 120,7 B | no disponible (entrenado a 2048) | NVIDIA Open Model License | Hugging Face, 8 descargas | Brazo de control del estudio constitutional-curriculum |
| `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft` (modelo base) | 120,7 B | no disponible | NVIDIA Open Model License | Hugging Face | SFT previo al RL; mismo linaje |
| `geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b` (control de midtraining) | 120,7 B | no disponible | NVIDIA Open Model License | Hugging Face | Replica de octubre de 2026 del control de midtraining |
| Nemotron Super 120B original (familia NVIDIA) | 120 B aprox. | no disponible | NVIDIA Open Model License | Hugging Face / NVIDIA | Modelo base de la familia; no es un comparable directo por tarea |

La comparacion con modelos de la misma categoria (asistentes generales de 120 B) no esta disponible en la informacion proporcionada; los unicos comparables documentados son los propios brazos del estudio.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que no es un asistente de proposito general; no debe desplegarse en produccion como tal.
- Sesgos conocidos: no documentados en la model card; al derivar de un modelo base Nemotron, hereda los sesgos de sus datos de preentrenamiento, no auditados en esta ficha.
- Riesgo de alucinacion: no evaluado de forma independiente; el entrenamiento se limita a GSM8K con recompensa verificable, por lo que fuera de ese dominio el comportamiento no esta caracterizado.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; la longitud de contexto no se especifica como spec de modelo, solo la longitud de entrenamiento (2048).
- Restricciones de licencia: NVIDIA Open Model License; el uso comercial esta sujeto a los terminos de dicha licencia, que deben revisarse antes de cualquier despliegue.
- Caveat de produccion: el checkpoint es el resultado de fusionar un LoRA en fp32 y castear a bf16, lo que puede introducir diferencias numericas menores frente al adaptador original; el autor valida la reproducibilidad del stack, pero no se publican evaluaciones fuera de GSM8K.
- El modelo solo tiene 8 descargas y 0 likes en el momento de la consulta, lo que refleja su caracter experimental y la ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft-gsm8k
- Modelo base (SFT): https://huggingface.co/geodesic-research/nemotron-super-120b-cc-mt-replay-only-1b-cmt-sft
- Run de W&B del entrenamiento GRPO: https://wandb.ai/geodesic/gsm8k-rl-120b/runs/lhhjqkz2
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
