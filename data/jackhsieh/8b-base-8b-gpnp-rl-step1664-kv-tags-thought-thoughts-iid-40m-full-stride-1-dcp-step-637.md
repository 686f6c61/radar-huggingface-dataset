# JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.dcp-step-637

## Resumen

Este repositorio no contiene un modelo final, sino una copia de seguridad de un checkpoint intermedio de entrenamiento publicado por el usuario JackHsieh bajo el paraguas del proyecto "prestar". Concretamente, se trata del estado del paso 637 de 812 de una ejecución de continued pre-training (re-CPT) sobre Qwen3-8B-Base, subida sin modificaciones para poder reanudar el entrenamiento si se pierde la copia local. No es un modelo listo para inferencia ni un checkpoint compatible con transformers de forma directa.

El modelo base es Qwen/Qwen3-8B-Base, un transformer denso de 8 mil millones de parametros, sobre el que se ha aplicado un preentrenamiento continuado con un dataset especifico de articulos de arXiv de estadistica y machine learning (`JackHsieh/statML-arxiv-iid-160M-20M`) y con "thoughts" (cadenas de razonamiento) inyectadas antes de cada fragmento de texto. El checkpoint incluye pesos maestros en fp32 en formato DCP (Distributed Checkpoint) de FSDP2, estado del optimizador AdamW, estados RNG por rango y el estado del entrenador.

Su relevancia es limitada para el publico general: es material de investigacion crudo, util unicamente para quienes quieran reproducir o reanudar esta ejecucion concreta de preentrenamiento. No hay model card de uso, no hay benchmarks y no se ha validado su calidad como modelo final. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B-Base) |
| Parametros totales | 8 mil millones (aproximado, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en fp32; no incluye versiones cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | DCP (Distributed Checkpoint) de FSDP2, pesos maestros en fp32, 8 shards; no es un checkpoint de transformers |

## Arquitectura y entrenamiento

El checkpoint corresponde a un modelo Qwen3-8B-Base (transformer denso de 8B parametros) sometido a un proceso de continued pre-training (re-CPT) con una receta especifica del proyecto prestar. El entrenamiento se realiza sobre el dataset `JackHsieh/statML-arxiv-iid-160M-20M`, usando la ventana `train[:9728]` (la ventana completa iid de 40M), y con "thoughts" del dataset `JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv` antepuestas a cada fragmento con stride 1. El entrenamiento usa FSDP2 con pesos maestros en fp32, optimizador AdamW y checkpointing distribuido (DCP) con 8 shards (world size 8).

El checkpoint se encuentra en el paso 637 de 812 del run, con ordinal 1595, y fue subido el 23 de noviembre de 2026 (actualizado el 3 de diciembre de 2026). El repositorio ocupa 98,3 GB e incluye el estado del modelo, el estado del optimizador, los estados RNG por rango, el estado del entrenador y el `config.yaml` resuelto del run. No se dispone de informacion sobre el numero total de tokens procesados, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF/DPO; la model card solo indica que es un checkpoint intermedio de preentrenamiento continuado.

## Capacidades

- No es un modelo final ni esta destinado a inferencia directa; no se han publicado capacidades evaluadas.
- Al derivar de Qwen3-8B-Base, cabe esperar las capacidades base de generacion de texto de dicho modelo, pero no han sido validadas tras el re-CPT.
- No hay evidencia de soporte de tool calling, function calling ni agentes en este checkpoint.
- No hay informacion sobre capacidades multilingues especificas del checkpoint.
- No se ha documentado ningun modo especial (thinking mode, vision, audio) para este artefacto.
- La unica funcionalidad documentada es la de reanudar el entrenamiento o convertir los pesos a formato Hugging Face mediante la herramienta `prestar.cpt.tools.convert_cpt_checkpoint`.

## Casos de uso

- Reanudacion de entrenamiento: descargar el checkpoint en `<checkpointing.directory>/latest/step-000637/`, escribir un `latest/LATEST.json` con `{"dir": "step-000637", "step": 637, "ordinal": 1595}` y relanzar el run con `checkpointing.resume.mode=auto`. Es el uso principal para el que fue publicado.
- Conversion de pesos a Hugging Face: usar `python -m prestar.cpt.tools.convert_cpt_checkpoint to-hf --checkpoint <dir> --output <hf_dir> --add-special-tokens "<|note|>" "<|/note|>"` para obtener un checkpoint compatible con transformers y poder inspeccionarlo o evaluarlo.
- Investigacion en preentrenamiento continuado: estudiar el efecto de inyectar "thoughts" antes de cada fragmento de texto en un modelo de 8B sobre un corpus de arXiv de estadistica y ML.
- Reproducibilidad de experimentos: comparar el estado en el paso 637 con el checkpoint final (que se subira por separado) para analizar la evolucion de la perdida y del comportamiento del modelo durante el entrenamiento.
- Analisis de recetas de entrenamiento: inspeccionar el `config.yaml` resuelto y el estado del optimizador para entender hiperparametros, scheduler y orden de datos empleados en el run.
- Docencia o formacion en ingenieria de entrenamiento: usar el artefacto como ejemplo practico de checkpointing distribuido con FSDP2 y DCP en un modelo de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint en concreto; al estar en fp32 y en formato DCP, no es directamente cargable para inferencia. Un Qwen3-8B en fp16 requeriria aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 5-6 GB, pero estos calculos corresponden al modelo base, no a este artefacto.
- GPU recomendadas: para reanudar el entrenamiento se necesita un entorno multi-GPU compatible con FSDP2 (el checkpoint se genero con world size 8); para conversion a Hugging Face basta con una GPU con memoria suficiente para cargar los pesos en fp32, o incluso CPU con suficiente RAM.
- Cabe en GPU de consumo: no para entrenamiento; para inferencia tras conversion y cuantizacion, un Qwen3-8B cabria en GPUs de consumo con 12-24 GB (RTX 3090, RTX 4090), pero no se ha validado este checkpoint.
- Opciones de despliegue: no aplicables directamente; para inferencia habria que convertir primero a formato Hugging Face y luego usar vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (prestar, paso 637) | ~8B | no disponible | Apache 2.0 | Hugging Face, 26 descargas | Checkpoint intermedio, no apto para inferencia directa |
| Qwen/Qwen3-8B-Base | ~8B | no disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base original, listo para uso |
| Qwen/Qwen3-8B | ~8B | no disponible en la informacion | Apache 2.0 | Hugging Face | Version post-entrenada del base, orientada a instrucciones |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo final: es un checkpoint intermedio del paso 637 de 812, sin validacion de calidad ni evaluacion posterior al entrenamiento.
- No es un checkpoint de transformers: requiere conversion con la herramienta de prestar antes de poder usarse con la mayoria de frameworks de inferencia.
- El formato DCP con 8 shards y pesos maestros en fp32 implica un consumo de disco y memoria elevado (98,3 GB de repositorio).
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un artefacto de investigacion sin evaluacion, no es recomendable para produccion.
- El modelo base Qwen3-8B-Base puede tener sus propias limitaciones y terminos; conviene revisar la model card original.
- El nombre del repositorio incluye etiquetas internas del experimento (gpnp-rl, kv-tags, thoughts) que no estan documentadas en la model card y no deben interpretarse como capacidades del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JackHsieh/8B-base.8B-gpnp-rl-step1664-kv-tags-thought-thoughts.iid-40M-full.stride-1.dcp-step-637
- Run de W&B: https://wandb.ai/latent-thoughts/prestar/runs/ccni1oz6
- Dataset de preentrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-8B.40M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo post-entrenado: https://huggingface.co/Qwen/Qwen3-8B
