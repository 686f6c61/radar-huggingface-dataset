# gabsthl/ministral-3-8b-formfill-v3.1

## Resumen

Ministral 3 8B form-filling assistant v3.1 es un ajuste fino (SFT) del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario gabsthl para la competición White Circle Halo (pista ft-mistral). El modelo está especializado en una tarea muy concreta: rellenar formularios mediante diálogo multi-turno, gestionando las peticiones de un usuario simulado que proporciona datos de forma progresiva. El resultado es un checkpoint fusionado en bf16 que incorpora un adaptador LoRA entrenado con el framework Halo.

La relevancia de este modelo es acotada y práctica: demuestra que un ajuste fino ligero sobre un modelo instruct de 8.900 millones de parámetros puede multiplicar el rendimiento en una tarea estructurada. Según la model card, la tasa de diálogos completados correctamente ("clean dialogs") bajo el usuario scripted más difícil pasa del 8,0 % en el modelo base al 68,7 % en este checkpoint (media de las semillas 1 a 3). No es un modelo generalista: es una pieza de evaluación y referencia para pipelines de form-filling conversacional.

El modelo conserva la arquitectura y el contexto del Ministral 3 8B original, se distribuye con licencia Apache 2.0 y declara soporte para alemán, portugués e inglés. Su tamaño de repositorio (17,9 GB) corresponde a pesos en bf16 sin cuantizar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Mistral 3, tag `mistral3`) |
| Parámetros totales | 8.918.026.240 (8,9 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bf16; el modelo base admite cuantización GGUF/AWQ vía herramientas externas) |
| Idiomas soportados | alemán (de), portugués (pt), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16` (revisión `fb3313d27dd71163eb24636a1845883489b542f2`), un transformer decoder-only de 8,9 B de parámetros. Sobre él se entrenó un adaptador LoRA mediante SFT con el framework Halo (repositorio `whitecircle/halo`), usando el dataset `gabsthl/german-formfill-dialogs-sft-v3.1`, compuesto por diálogos de rellenado de formularios en alemán. Posteriormente, el adaptador se fusionó en los pesos base en bf16 con el script `scripts/after_training/merge_peft_adapters.py` de Halo.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio pipeline de SFT + fusión LoRA. La model card remite a la ficha del adaptador (`gabsthl/ministral-3-8b-formfill-v3.1-lora`) para los detalles de entrenamiento, resultados y límites. El checkpoint publicado corresponde al paso 100 de entrenamiento (v3.1).

## Capacidades

- Generación de texto conversacional orientada a diálogo multi-turno.
- Rellenado de formularios ("form-filling") a partir de información proporcionada por el usuario de forma incremental.
- Gestión de peticiones de aclaración y solicitud de datos faltantes dentro de una conversación.
- Cierre limpio de diálogos ("clean stops"), requisito evaluado por la competición.
- Multilingüe declarado en alemán, portugués e inglés (el dataset de entrenamiento es en alemán).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Rellenado de formularios administrativos por chat: el modelo conduce una conversación para recoger campo a campo los datos del usuario y construir el formulario completo, tarea para la que fue entrenado de forma específica con diálogos en alemán.
- Evaluación de pipelines de SFT: sirve como referencia reproducible para comparar frameworks de entrenamiento (Halo) y estrategias de fusión LoRA sobre un modelo instruct de 8,9 B.
- Prototipado de asistentes de captación de datos: en entornos de banca, seguros o administración pública alemana, donde la recogida estructurada de información vía chat es habitual.
- Benchmark interno de form-filling conversacional: el comando de evaluación de la competición (`python -m eval.run ... --citizen scripted_hard --require-clean-stops`) permite medir de forma estandarizada la tasa de diálogos completados correctamente.
- Base para ajustes posteriores en otras lenguas: al conservar la licencia Apache 2.0 y los pesos completos, puede reentrenarse con datasets en portugués o inglés para tareas equivalentes.
- Investigación sobre robustez ante usuarios adversariales: el escenario `scripted_hard` de la competición modela un usuario difícil, útil para estudiar el comportamiento del modelo bajo presión conversacional.

## Benchmarks y rendimiento

| Modelo | Split | Usuario simulado | Clean dialogs (media semillas 1-3) |
|---|---|---|---|
| Ministral-3-8B-Instruct-2512-BF16 (base) | test (sellado) | scripted_hard | 8,0 % |
| gabsthl/ministral-3-8b-formfill-v3.1 | test (sellado) | scripted_hard | 68,7 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros). La única métrica reportada es la tasa de diálogos completados correctamente bajo el usuario scripted más exigente en el split de test sellado de la competición.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para bf16; para GPUs de 16 GB es necesario cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090 en bf16; en RTX 4080/4070 Ti (16 GB) o inferiores requiere cuantización a 8 o 4 bits (GPTQ, AWQ o GGUF).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF) y transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gabsthl/ministral-3-8b-formfill-v3.1 | 8,9 B | no disponible | Form-filling conversacional (de) | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B | no disponible | Instruct generalista | Apache 2.0 | Hugging Face |
| gabsthl/ministral-3-8b-formfill-v3.1-lora | 8,9 B (base) + adaptador | no disponible | Form-filling conversacional (de) | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y al adaptador LoRA del mismo autor, únicos comparables documentados en la información disponible. No se dispone de datos de rendimiento de alternativas de otros desarrolladores en la misma tarea.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para form-filling en alemán; su rendimiento en tareas generales puede haberse degradado respecto al modelo base.
- Sesgos conocidos: no disponible en la información proporcionada; el dataset de entrenamiento es en alemán y podría introducir sesgos culturales o lingüísticos propios de esa lengua.
- Riesgo de alucinación: relevante en form-filling, donde el modelo podría inventar datos de campos no proporcionados por el usuario; la métrica de "clean dialogs" mitiga parcialmente este riesgo pero no lo elimina.
- Cobertura idiomática: aunque declara portugués e inglés, el entrenamiento se realizó con diálogos en alemán, por lo que el rendimiento en esos idiomas no está validado.
- Longitud de contexto: no documentada; no debe asumirse la ventana del modelo base sin verificación.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación de la comunidad.
- Procedencia: es un ajuste de un modelo de terceros (Mistral AI) publicado por un autor individual para una competición; conviene auditar el dataset y el pipeline antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gabsthl/ministral-3-8b-formfill-v3.1
- Adaptador LoRA del autor: https://huggingface.co/gabsthl/ministral-3-8b-formfill-v3.1-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/gabsthl/german-formfill-dialogs-sft-v3.1
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Framework Halo: https://github.com/whitecircle/halo
