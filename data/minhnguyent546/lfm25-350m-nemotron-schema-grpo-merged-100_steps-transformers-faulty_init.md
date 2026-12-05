# minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers-faulty_init

## Resumen

El modelo `lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers-faulty_init` es un ajuste fino del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario minhnguyent546. Se trata de una especialización mediante GRPO (Group Relative Policy Optimization) con la librería TRL para la generación de JSON válido contra un esquema JSON Schema proporcionado en el prompt. El adaptador LoRA resultante se ha fusionado en los pesos finales, dando lugar a un checkpoint de aproximadamente 354 millones de parámetros.

El modelo aborda un problema concreto y recurrente en producción: la generación de salidas estructuradas que cumplan un contrato de datos definido. En lugar de depender exclusivamente de decodificación restringida o validación posterior, el modelo se entrena con recompensas que penalizan el JSON malformado y premian el cumplimiento del esquema. Esto lo hace relevante para pipelines donde la salida del modelo debe encajar directamente en un sistema downstream sin post-procesado frágil.

Arquitectura y tamaño: el modelo hereda la arquitectura LFM2 del modelo base, con 354.483.968 parámetros totales. El contexto y los idiomas soportados no están disponibles en la información proporcionada. La licencia es lfm1.0 (licencia "other" en Hugging Face), lo que impone condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (heredada de LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ajusta mediante GRPO con TRL. El adaptador LoRA se fusiona en los pesos finales, por lo que el checkpoint es un modelo denso estándar de transformers, no un adaptador separado. La tarea de entrenamiento es la generación de JSON que valide contra un JSON Schema dado en el prompt.

Los datos de entrenamiento provienen de nvidia/Nemotron-RL-instruction_following-structured_outputs (CC BY 4.0), split `train[:1000]`: se cargaron 1000 filas y se usaron 537 tras el filtrado. El preprocesado descarta prompts de más de 6000 caracteres y filas cuyo esquema use `$ref` o no sea un JSON Schema Draft 7 válido. Se aplica una aumentación determinista basada en índice: 40% de las filas reciben una instrucción para devolver la salida en bloque de código, 20% se convierten en tareas de array de nivel superior con 2-4 objetos, y 40% quedan sin cambios. No se menciona RLHF ni DPO adicional; la innovación principal es el uso de recompensas compuestas (formato JSON, recuento de campos y validez de esquema) dentro de GRPO.

## Capacidades

- Generación de texto y salidas estructuradas en formato JSON.
- Cumplimiento de JSON Schema Draft 7 en la respuesta, incluyendo validación de campos y tipos.
- Generación de arrays de nivel superior con un número controlado de objetos (2-4) cuando se solicita.
- Soporte de salida en bloque de código delimitado cuando la instrucción lo pide.
- Razonamiento de un solo paso orientado a la tarea de estructuración; no se documentan capacidades de agente multi-paso.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Extracción de datos estructurados: dado un texto libre y un JSON Schema, el modelo devuelve un objeto que valida contra el esquema, útil para poblar bases de datos o APIs sin post-procesado manual.
- Integración en pipelines de ETL: el modelo puede transformar registros no estructurados en filas con campos tipados, reduciendo la necesidad de validadores ad-hoc.
- Generación de payloads para APIs: con un esquema de request definido, el modelo produce el cuerpo JSON listo para enviar, lo que simplifica la orquestación de llamadas.
- Formularios y encuestas automatizadas: a partir de respuestas en lenguaje natural, el modelo rellena estructuras con campos concretos y arrays de objetos.
- Validación y normalización de configuraciones: el modelo puede generar ficheros de configuración JSON que cumplen un esquema dado, útil en herramientas de infraestructura.
- Prototipado rápido de agentes con salida estructurada: al garantizar JSON válido, el modelo sirve como componente de extracción dentro de sistemas mayores, aunque no se documenten capacidades de agente propias.

## Benchmarks y rendimiento

La model card proporciona métricas de recompensa durante el entrenamiento GRPO (sobre prompts de entrenamiento, muestreadas, no evaluación held-out). Se presentan los valores medios de los primeros y últimos 10 pasos registrados:

| Metrica | Primeros 10 pasos | Ultimos 10 pasos |
|---|---|---|
| Reward | 1.9949 | 2.8724 |
| Reward std | 1.0717 | 0.7284 |
| JSON format | 0.5856 | 0.9519 |
| Field count | 0.7385 | 0.8632 |
| Schema | 0.52 | 0.7445 |
| Zero-std frac | 0.1 | 0.325 |
| KL | 0.0012 | 0.03 |
| Mean length | 332.516 | 333.728 |
| Clipped | 0.0188 | 0.0062 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 354 millones de parámetros, en fp16 requiere aproximadamente 0,7 GB de pesos; en fp32, unos 1,4 GB. La VRAM total depende del contexto y del batch, pero cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, etc.); en entornos de servidor, T4, L4, A10 o superiores.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas con 4 GB o más.
- Opciones de despliegue: transformers (librería nativa), vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no se documentan en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm25-350m-nemotron-schema-grpo-merged | 354 M | no disponible | JSON Schema via GRPO | lfm1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350 M | no disponible | Generacion general | lfm1.0 | Hugging Face |
| Modelos especializados en structured output de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento se realizó sobre solo 537 filas tras el filtrado, lo que limita la generalización a esquemas y dominios no vistos.
- El preprocesado descarta esquemas con `$ref` y esquemas que no sean Draft 7 válidos; el modelo probablemente rinda peor en esos casos.
- Las métricas reportadas son sobre prompts de entrenamiento muestreados, no una evaluación held-out; el rendimiento real en producción puede diferir.
- El nombre del checkpoint incluye "faulty_init", lo que sugiere una inicialización defectuosa en el proceso de entrenamiento; conviene verificar la calidad de los pesos antes de usarlos en producción.
- Riesgo de alucinación en los valores de los campos: el modelo puede rellenar datos plausibles pero incorrectos aunque el JSON sea válido contra el esquema.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Licencia lfm1.0: revisar las condiciones de uso comercial antes de desplegar.
- No se documentan capacidades de tool calling ni de agente multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers-faulty_init
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-RL-instruction_following-structured_outputs
- Licencia: https://huggingface.co/minhnguyent546/lfm25-350m-nemotron-schema-grpo-merged-100_steps-transformers-faulty_init/blob/main/LICENSE
