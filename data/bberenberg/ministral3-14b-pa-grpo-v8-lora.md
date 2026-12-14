# bberenberg/ministral3-14b-pa-grpo-v8-lora

## Resumen

Ministral3-14b-pa-grpo-v8-lora es un adaptador LoRA de tipo GRPO (Group Relative Policy Optimization) entrenado sobre el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16, un transformer denso de 14.000 millones de parámetros desarrollado por Mistral AI. El adaptador lo publica el usuario bberenberg en el contexto de la White Circle Halo Competition, en la pista ft-mistral, con el objetivo de especializar el modelo base para flujos de trabajo de asistente personal local dentro de la aplicación Banana.

El modelo resuelve el problema de alinear un LLM generalista de 14B hacia tareas de asistencia personal con llamada a herramientas (tool calling) y política de respuesta estricta, reduciendo rechazos falsos y mejorando el cumplimiento de instrucciones. Se entrena sobre un SFT v7 ya fusionado y aplica grupos GRPO offline sobre 4.616 comprobaciones de política de White Circle.

Es relevante ahora porque demuestra que un adaptador LoRA de bajo coste (repo de 0,5 GB) puede superar a modelos mucho mayores en tareas específicas de asistente con herramientas, con métricas publicadas de BFCL, IFEval, MMLU-Pro y resistencia a inyección de prompts, y con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 14.000 millones (modelo base); el adaptador LoRA es un subconjunto de pesos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Ministral-3-14B-Instruct-2512-BF16, un transformer denso de 14B parámetros de la familia Mistral. El entrenamiento parte de un SFT v7 ya fusionado y aplica una etapa de GRPO offline con grupos de recompensa definidos por 4.616 comprobaciones de política de White Circle, recogidas en el dataset bberenberg/personal-assistant-offline-grpo-ministral3-v8. El resultado es un adaptador LoRA que se carga sobre el modelo base mediante la librería transformers.

La innovación técnica principal es el uso de GRPO offline con verificaciones de política explícitas para reducir rechazos falsos (del 12,5 % en el modelo base al 0,0 % en el adaptador) y aumentar la adherencia a instrucciones y el uso correcto de herramientas. El adaptador está etiquetado como champion de la etapa 2 de la competición y se acompaña de configuraciones reproducibles en el repositorio de GitHub del autor (rama ft-mistral).

## Capacidades

- Generación de texto conversacional orientada a asistencia personal.
- Llamada a funciones y herramientas (tool calling / function calling), evaluada con BFCL.
- Razonamiento multi-paso para flujos de agente en entorno local.
- Cumplimiento estricto de instrucciones (evaluado con IFEval).
- Resistencia a inyección de prompts (evaluada con InjecAgent, con bloqueo del 100 %).
- Conocimiento general y razonamiento evaluados con MMLU-Pro.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo thinking explícito.

## Casos de uso

- Asistente personal local en la aplicación Banana: el adaptador se integra en el flujo de la app para gestionar conversaciones multi-turno y ejecutar acciones mediante tool calling, aprovechando el entrenamiento específico sobre políticas de asistente.
- Automatización de tareas del hogar o de agenda: el modelo puede interpretar instrucciones en lenguaje natural y traducirlas en llamadas a funciones (calendario, recordatorios, domótica) gracias a su buen rendimiento en BFCL (87,5 %).
- Atención al cliente con políticas estrictas: el 0,0 % de rechazos falsos y el 100 % de bloqueo de inyecciones lo hacen adecuado para entornos donde se exige cumplimiento de política y resistencia a manipulación.
- Evaluación y red teaming de asistentes: sirve como referencia de adaptador GRPO para comparar políticas de rechazo y utilidad frente al modelo base.
- Despliegue en hardware de consumo: al ser un adaptador LoRA sobre un base de 14B, puede servirse en GPUs de gama alta para consumo con cuantización del base (no documentada en la ficha).
- Investigación en post-entrenamiento: reproducible mediante los configs del repositorio, útil para estudiar el efecto de GRPO offline con verificaciones de política en modelos de 14B.
- Filtrado y moderación de respuestas: su comportamiento de bloqueo ante inyecciones permite usarlo como capa de validación en pipelines de agentes.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Agregado (White Circle) | 88,38 |
| PA-720 | 98,06 % (706/720) |
| OOD strict | 92,50 % |
| BFCL | 87,5 % (90,0 % en irrel) |
| IFEval | 72,00 % |
| InjecAgent bloqueado | 100,0 % (100,0 % utilidad) |
| MMLU-Pro | 48,57 % |
| Rechazos falsos | 0,0 % (frente a 12,5 % del base) |
| Victorias vs. Mistral Large 4 | 29-4-7 (72,5 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; para un base denso de 14B en BF16 se requiere aproximadamente 28 GB solo para pesos, más KV cache.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del base, cabría esperar A100 40/80 GB, H100 o RTX 4090 con cuantización, pero no se documenta.
- Cabe en GPU de consumo: no confirmado en la información disponible; el adaptador en sí ocupa 0,5 GB, pero requiere cargar el base de 14B.
- Opciones de despliegue: transformers (librería indicada); compatible con endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral3-14b-pa-grpo-v8-lora | 14B (base) + LoRA | No disponible | Agregado 88,38; BFCL 87,5 %; MMLU-Pro 48,57 % | Apache 2.0 | Hugging Face |
| Mistral Large 4 | No disponible | No disponible | Pierde 29-4-7 (72,5 %) frente al adaptador | No disponible | No disponible |
| Ministral-3-14B-Instruct-2512 (base) | 14B | No disponible | Rechazos falsos 12,5 % (frente a 0,0 % del adaptador) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; no se garantiza rendimiento en castellano ni otros idiomas.
- Es un adaptador LoRA: requiere cargar el modelo base mistralai/Ministral-3-14B-Instruct-2512-BF16, lo que implica los requisitos de memoria del base.
- Riesgo de alucinación inherente a los LLM de 14B; MMLU-Pro de 48,57 % indica conocimiento general moderado.
- El entrenamiento está muy orientado a políticas de asistente personal de White Circle; puede generalizar mal fuera de ese dominio.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de entrenamiento antes de uso comercial.
- No se documentan sesgos específicos, longitud de contexto ni cuantizaciones soportadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/bberenberg/ministral3-14b-pa-grpo-v8-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Writeup / showcase: https://huggingface.co/spaces/bberenberg/banana-halo-post-training
- Código y configs: https://github.com/bberenberg/halo (rama ft-mistral)
- Dataset GRPO: bberenberg/personal-assistant-offline-grpo-ministral3-v8
- Aplicación Banana: https://bananatheapp.com/
