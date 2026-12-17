# ambient-intelligence-labs/egoproactive-coach-26b-a4b-lora

## Resumen

EgoProactive coach es un adaptador LoRA (r=32 sobre las proyecciones de atención q/k/v/o del modelo de lenguaje) para `google/gemma-4-26B-A4B-it`, desarrollado por ambient-intelligence-labs para la competición White Circle Halo (track `ft-gemma`). Su tarea es actuar como asistente proactivo en vídeo en primera persona: en cada decisión recibe los últimos 8 fotogramas de vídeo egocéntrico, la petición del usuario y el historial de lo visto y dicho hasta el momento, y responde en tres líneas con etiquetas `$see$`, `$check$` y `$silent$` o `$interrupt$`.

El adaptador se entrenó con SFT mediante el framework Halo: 544 pasos de 16 filas en una H100 sobre 12.233 filas construidas a partir de los 628 vídeos de entrenamiento de la parte `egoproactive` de `facebook/wearable-ai`. El modelo base es un Gemma 4 de 26B parámetros totales con 4B activos (arquitectura MoE), lo que permite servir el adaptador con vLLM usando `--enable-lora`.

Su relevancia radica en que demuestra cómo un adaptador de bajo rango puede convertir un modelo generalista de 26B en un coach proactivo especializado en asistencia egocéntrica, con una mejora sustancial en el F1 macro de la decisión hablar/silencio (de 0,485 a 0,686 en el protocolo de benchmark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32) sobre proyecciones de atención q/k/v/o del modelo base `google/gemma-4-26B-A4B-it` (transformer MoE) |
| Parametros totales | 26B en el modelo base; el adaptador LoRA ocupa 0,1 GB en el repositorio |
| Parametros activos | 4B (modelo base, sufijo A4B) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | gemma (adaptador); datos de entrenamiento CC-BY-NC-4.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado exclusivamente a las proyecciones de atención q/k/v/o del modelo de lenguaje del base `google/gemma-4-26B-A4B-it`, un transformer Mixture-of-Experts con 26B parámetros totales y 4B activos. El entrenamiento se realizó con SFT usando el framework Halo (repositorio `whitecircle/halo`), con la configuración `egoproactive/configs/sft-gemma4-26b-a4b-ep-lora-v8.yaml` del repositorio de envío: 544 pasos de 16 filas en una sola H100.

El dataset de entrenamiento son 12.233 filas derivadas de los 628 vídeos de entrenamiento de la parte `egoproactive` de `facebook/wearable-ai`, publicado como `infinitylogesh/egoproactive-coach-r8`. Cada ejemplo proporciona al modelo los últimos 8 fotogramas de vídeo en primera persona, la petición del usuario y el historial de lo visto y dicho, y el objetivo de salida son tres líneas etiquetadas: `$see$` (qué está haciendo el usuario ahora), `$check$` (estado seguido/underway/moved on/not yet/not followed/all done/nothing pending con justificación) y `$silent$` o `$interrupt$` seguido de la siguiente instrucción. No se menciona uso de RLHF ni DPO.

## Capacidades

- Asistencia proactiva en vídeo egocéntrico: decide en cada paso si debe hablar (`$interrupt$`) o permanecer en silencio (`$silent$`).
- Seguimiento del estado de instrucciones: clasifica el progreso como `followed`, `underway`, `moved on`, `not yet`, `not followed`, `all done` o `nothing pending`, con justificación.
- Descripción de la acción actual del usuario a partir de los últimos 8 fotogramas (`$see$`).
- Integración de historial multimodal: combina lo visto y lo dicho hasta el momento junto con la petición actual.
- Generación de la siguiente instrucción cuando decide interrumpir.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Coach de tareas en primera persona: durante una actividad grabada con cámara egocéntrica, el modelo observa los últimos 8 fotogramas y decide si el usuario ha completado, abandonado o sigue con la instrucción pendiente, emitiendo `$check$` con el estado y la justificación.
- Asistente de entrenamiento físico o rehabilitación: el modelo monitoriza la ejecución de ejercicios en vídeo egocéntrico y solo interrumpe (`$interrupt$`) cuando detecta que el usuario se ha desviado o ha terminado, evitando interrupciones innecesarias gracias a la decisión silencio/hablar.
- Soporte a operarios de campo con manos libres: un técnico con cámara en la cabeza recibe instrucciones del modelo únicamente cuando este determina que procede intervenir, usando el historial de lo visto y dicho para no repetir pasos ya completados.
- Evaluación de sistemas de asistencia proactiva: el adaptador sirve como referencia entrenada para medir F1 macro de la decisión hablar/silencio en protocolos de benchmark (0,686) y de ejecución libre (0,593) sobre 60 vídeos reservados y 884 decisiones.
- Investigación en vídeo-lenguaje egocéntrico: el adaptador permite estudiar cómo un LoRA de rango 32 sobre atención modifica el comportamiento proactivo de un MoE de 26B/4B activos, con un coste de almacenamiento de 0,1 GB.
- Prototipado de coaches personalizados: al ser un adaptador PEFT, se puede servir junto al base en vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ep=<repo>` y cambiar de adaptador sin recargar el modelo base.

## Benchmarks y rendimiento

Evaluación sobre 60 vídeos reservados y 884 decisiones, F1 macro de la decisión hablar/silencio, media de las semillas 0 a 2, temperatura 0.

| Protocolo | Base | Este adaptador |
|---|---|---|
| Benchmark (líneas previas del coach de referencia como historial) | 0,485 | 0,686 |
| Ejecución libre (líneas previas del propio modelo como historial) | 0,508 | 0,593 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base `google/gemma-4-26B-A4B-it` tiene 26B parámetros totales y 4B activos, por lo que la VRAM de inferencia depende de la cuantización del base (no especificada en la información disponible).
- Entrenamiento realizado en una sola H100 (544 pasos de 16 filas).
- Despliegue recomendado por el autor: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ep=<este repo>`.
- Evaluación mediante `python egoproactive/score.py --data infinitylogesh/egoproactive-coach-r8 --adapter infinitylogesh/egoproactive-coach-26b-a4b-lora --mode free --seed 0`.
- No se dispone de datos de latencia, throughput ni de compatibilidad con GPU de consumo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 macro hablar/silencio (benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoProactive coach (este adaptador) | LoRA r=32 sobre 26B/4B activos | No disponible | 0,686 | gemma (datos CC-BY-NC-4.0) | Hugging Face, 18 descargas |
| Base `google/gemma-4-26B-A4B-it` sin adaptador | 26B totales / 4B activos | No disponible | 0,485 | gemma | Hugging Face |
| Otros modelos de asistencia proactiva egocéntrica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo puntúa cuándo hablar: en ejecución libre, la línea generada coincide con el paso indicado por el coach de referencia en una proporción pequeña de casos.
- A veces nombra mal los objetos presentes en los fotogramas.
- Entrenado y evaluado con una única fuente de vídeos (`facebook/wearable-ai`, parte `egoproactive`), lo que limita la generalización a otros dominios de vídeo egocéntrico.
- Los datos de entrenamiento tienen licencia CC-BY-NC-4.0, por lo que su uso comercial está restringido; el adaptador se distribuye bajo licencia gemma.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible.
- El adaptador requiere el modelo base `google/gemma-4-26B-A4B-it` para funcionar; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/ambient-intelligence-labs/egoproactive-coach-26b-a4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/infinitylogesh/egoproactive-coach-r8
- Framework Halo: https://github.com/whitecircle/halo
- Dataset de vídeos de origen: https://huggingface.co/datasets/facebook/wearable-ai
