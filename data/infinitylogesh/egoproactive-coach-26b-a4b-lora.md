# infinitylogesh/egoproactive-coach-26b-a4b-lora

## Resumen

EgoProactive coach es un adaptador LoRA de rango 32 entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 26.000 millones de parámetros totales y 4.000 millones activos por token. Lo desarrolla el usuario infinitylogesh para la competición White Circle Halo (pista `ft-gemma`) y su función es convertir un modelo conversacional general en un asistente proactivo que observa vídeo en primera persona y decide cuándo intervenir con una instrucción al usuario.

El adaptador resuelve un problema concreto de los asistentes de realidad aumentada: no basta con responder cuando se pregunta, hay que decidir si conviene interrumpir. En cada paso de decisión el modelo recibe las últimas 8 imágenes de un vídeo egocéntrico, la petición original de la persona y el historial de lo observado y dicho, y emite tres líneas estructuradas: qué está haciendo el usuario, el estado de la tarea pendiente y una decisión de silencio o interrupción con la siguiente instrucción.

Es relevante porque demuestra que un ajuste fino ligero sobre un MoE de 26B puede mejorar de forma medible una tarea de decisión temporal sin reentrenar el modelo completo: el adaptador ocupa 0,1 GB y se sirve junto al base mediante vLLM con `--enable-lora`. El entrenamiento se hizo con 544 pasos sobre 12.233 filas derivadas de 628 vídeos del conjunto `egoproactive` de `facebook/wearable-ai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32) sobre transformer MoE `google/gemma-4-26B-A4B-it`; proyecciones q/k/v/o del modelo de lenguaje |
| Parametros totales | 26B en el modelo base; el adaptador ocupa 0,1 GB en el repositorio |
| Parametros activos | 4B por token (MoE del modelo base) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible; el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use); los datos de entrenamiento son CC-BY-NC-4.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado únicamente a las proyecciones de atención q, k, v y o del modelo de lenguaje del base Gemma 4 26B-A4B, un transformer con mezcla de expertos de 26B totales y 4B activos. No se modifican las capas de visión ni el router del MoE. La entrada combina las últimas 8 imágenes de un vídeo en primera persona con texto (petición del usuario e historial de observaciones y respuestas), y la salida sigue un formato de tres líneas con marcadores `$see$`, `$check$` y `$silent$`/`$interrupt$`.

El entrenamiento fue un SFT con LoRA gestionado por la herramienta Halo: 544 pasos de 16 filas (8.704 ejemplos vistos) sobre una única H100, a partir de 12.233 filas construidas con los 628 vídeos de entrenamiento de la parte `egoproactive` de `facebook/wearable-ai`. La configuración exacta está en `egoproactive/configs/sft-gemma4-26b-a4b-ep-lora-v8.yaml` del repositorio de la competición. No se documenta uso de RLHF ni DPO, ni innovaciones de decodificación; la evaluación se hace con temperatura 0.

## Capacidades

- Decisión de intervención proactiva: clasifica en `$silent$` o `$interrupt$` con la siguiente instrucción a dar al usuario.
- Seguimiento de estado de tarea con siete etiquetas: `followed`, `underway`, `moved on`, `not yet`, `not followed`, `all done`, `nothing pending`.
- Descripción de la acción actual del usuario a partir de 8 fotogramas de vídeo egocéntrico (`$see$`).
- Razonamiento breve sobre el motivo del estado detectado (`$check$` con justificación).
- Comprensión de vídeo en primera persona combinada con contexto textual multi-turno.
- Generación de instrucciones accionables para el siguiente paso de la tarea.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explícito.

## Casos de uso

- Asistencia en tareas de montaje o reparación: el modelo observa los fotogramas de una cámara corporal y decide si el usuario ha completado un paso antes de dar la siguiente instrucción, evitando interrupciones innecesarias.
- Guiado de rutinas de cocina: con la petición inicial y el historial de pasos, marca `underway` o `all done` y solo interrumpe cuando detecta que el usuario se ha desviado o ha terminado.
- Entrenamiento de operarios en procedimientos: el adaptador registra si cada paso se ha seguido y genera avisos puntuales, útil para formación con gafas de realidad aumentada.
- Rehabilitación y ejercicios guiados: comprueba la ejecución de movimientos desde una cámara en primera persona y decide cuándo corregir sin interrumpir el ritmo.
- Evaluación de asistentes proactivos: sirve como referencia reproducible para medir macro F1 de speak/silent en los protocolos benchmark y free run con el script `egoproactive/score.py`.
- Investigación en percepción egocéntrica: al ser un adaptador ligero sobre un MoE de 26B, permite experimentar con variantes de prompt, historial y número de fotogramas sin reentrenar el base.
- Prototipos de asistente en wearables: desplegado con vLLM y `--enable-lora`, se puede servir junto a otras adaptaciones del mismo base compartiendo la carga del modelo principal.

## Benchmarks y rendimiento

Evaluación sobre 60 vídeos reservados y 884 decisiones, macro F1 de speak/silent, media de las semillas 0 a 2, temperatura 0.

| Protocolo | Base | Adaptador |
|---|---|---|
| Benchmark (líneas previas del coach de referencia como historial) | 0,485 | 0,686 |
| Free run (las propias líneas previas del modelo como historial) | 0,508 | 0,593 |

La mejora es de +0,201 en el protocolo benchmark y +0,085 en free run. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,1 GB en safetensors; el coste real lo determina el modelo base de 26B totales y 4B activos.
- Entrenamiento documentado: una sola H100 para 544 pasos de 16 filas.
- Inferencia del base en precisión completa requiere del orden de 52 GB de VRAM (26B a 16 bits); en cuantización de 4 bits bajaría a unos 13-15 GB, aunque no se publican cuantizaciones del adaptador ni del base en este repositorio.
- GPU recomendadas: H100 o A100 80 GB para servir el base sin cuantizar con vLLM y LoRA; una RTX 4090 de 24 GB solo sería viable con el base cuantizado, opción no documentada por el autor.
- Despliegue previsto: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules ep=<repo>`; también se puede evaluar con `egoproactive/score.py`.
- No se documentan latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoProactive coach (este adaptador) | 26B totales / 4B activos (base) + LoRA r=32 | no disponible | Decisión proactiva sobre vídeo egocéntrico | gemma (adaptador) y CC-BY-NC-4.0 (datos) | Hugging Face, 0 descargas |
| `google/gemma-4-26B-A4B-it` (base sin ajustar) | 26B totales / 4B activos | no disponible | Conversación general multimodal | gemma | Hugging Face |
| Coach de referencia de la competición Halo | no disponible | no disponible | Decisión proactiva sobre vídeo egocéntrico | no disponible | Referencia interna de la competición |

El base sin ajustar obtiene 0,485 y 0,508 de macro F1 en los dos protocolos, frente a 0,686 y 0,593 del adaptador. No se dispone de datos públicos de otros adaptadores comparables de la misma pista.

## Limitaciones y advertencias

- Solo puntúa la decisión de hablar o callar; en free run la línea generada coincide con el paso del coach de referencia en una proporción pequeña de casos, según el propio autor.
- Confunde ocasionalmente nombres de objetos.
- Entrenado y evaluado con una única fuente de vídeos (`facebook/wearable-ai`), por lo que la generalización a otras cámaras, dominios o idiomas no está validada.
- Los datos de entrenamiento son CC-BY-NC-4.0, lo que restringe el uso comercial del adaptador derivado aunque la licencia declarada sea gemma.
- El adaptador hereda los sesgos y el riesgo de alucinación del modelo base Gemma 4 26B-A4B; no se documentan evaluaciones de sesgo.
- No se especifican idiomas soportados ni longitud de contexto efectiva para esta adaptación.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (14 de diciembre de 2026), por lo que no hay validación independiente de los resultados.
- El uso comercial exige cumplir los Gemma Terms of Use del modelo base además de la licencia del adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/infinitylogesh/egoproactive-coach-26b-a4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/infinitylogesh/egoproactive-coach-r8
- Dataset de vídeos original: https://huggingface.co/datasets/facebook/wearable-ai
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
