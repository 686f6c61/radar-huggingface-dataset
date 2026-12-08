# Inovin/inkling2-mini-co-grounded-sft

## Resumen

Inkling-2-Mini Grounded Legal Quote-and-Cite / Refusal LoRA es un adaptador LoRA de ajuste supervisado (SFT) creado por el usuario Inovin sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es especializar al modelo en la lectura y citacion fiel de pasajes legales, con capacidad explicita de rechazar peticiones cuando el pasaje proporcionado no permite sostener una respuesta. Fue desarrollado para la competicion White Circle Halo Competition, en la pista `ft-inkling`, con el equipo liderado por `@KeyArgo`.

El adaptador se entrena en una sola etapa con LoRA de rango 16 y alpha 32, aplicado a la torre de atencion de texto, durante 3 epocas con tasa de aprendizaje coseno de 2e-4, empaquetado de secuencias y longitud maxima de 4096 tokens. El conjunto de datos combina 4.219 filas de lectura de pasajes de apelaciones de Colorado, disjuntas por caso, aumentadas con 400 rechazos por ablacion del mismo caso y 400 positivos dificiles barajados.

La relevancia del modelo reside en su enfoque en la fidelidad de citacion (groundedness) en dominio legal: los resultados reportados por el autor muestran una mejora sustancial en el conjunto de validacion retenido de Colorado y en un conjunto fuera de dominio federal y de cinco estados, con cero autoridades inventadas detectadas. No obstante, se trata de un adaptador de investigacion con 0 descargas y 0 likes en el momento de la consulta, y el propio autor advierte que no constituye asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Inkling-2-Mini, torre de texto) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens (longitud maxima de entrenamiento; contexto del base no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere fusion con el base) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado a la atencion de la torre de texto del modelo base `thinkingmachines/Inkling-2-Mini` (revision fijada `fcd43a42`). El entrenamiento es un SFT de una sola etapa con 3 epocas, tasa de aprendizaje coseno de 2e-4, empaquetado de secuencias (`packing=true`) y longitud maxima de 4096 tokens. La carga requiere fusionar el adaptador con el base mediante el script `scripts/after_training/merge_peft_adapters.py` de Halo y anadir la cabecera de asistente `<|message_model|><|content_text|>` tras aplicar la plantilla de chat con `add_generation_prompt=True`.

El dataset de entrenamiento (`KeyArgo/colorado-quote-cite-sft`) consta de 4.219 filas de lectura de pasajes de apelaciones de Colorado, disjuntas por caso, aumentadas con 400 rechazos por ablacion del mismo caso y 400 positivos dificiles barajados. El objetivo es doble: citar fielmente el pasaje suministrado y rechazar cuando el pasaje no sostiene la afirmacion solicitada. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Lectura y citacion fiel de pasajes legales: extrae y cita fragmentos del contexto suministrado.
- Rechazo fundamentado (refusal): declina responder cuando el pasaje no permite sostener la afirmacion, con 0,0 % de rechazos falsos reportados en el conjunto fuera de dominio.
- Deteccion de autoridades inventadas: el autor reporta 0,0 % de autoridades inventadas detectadas en el conjunto de validacion.
- Razonamiento aritmetico basico: 35/35 en la comprobacion de chat general.
- Cumplimiento de restricciones: 26/30 en la comprobacion de chat general (frente a 20/30 del base).
- Conversacion general: mantiene capacidad de chat cotidiano (92,0 % en la comprobacion automatica de 100 items).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistencia a la lectura de jurisprudencia: dado un pasaje de una sentencia de apelacion, el modelo localiza y cita el fragmento exacto que responde a una pregunta del abogado, reduciendo el riesgo de citas inexactas.
- Verificacion de citas en borradores legales: se introduce el borrador y los pasajes de referencia; el modelo senala que afirmaciones no estan respaldadas por el texto suministrado o rechaza las que no lo estan.
- Extraccion de ratios decidendi: a partir de pasajes largos, el modelo identifica la regla aplicable y la cita textualmente, util para resumenes de jurisprudencia.
- Formacion de estudiantes de derecho: ejercicios de lectura guiada donde el modelo cita el pasaje que fundamenta cada respuesta y rechaza preguntas fuera del material, fomentando el rigor en la citacion.
- Control de calidad de bases de conocimiento legales: el adaptador puede usarse para auditar pares pregunta-respuesta y marcar respuestas sin respaldo textual en el pasaje asociado.
- Evaluacion de robustez en dominios fuera de Colorado: el rendimiento reportado en el conjunto federal y de cinco estados (86,67 %) sugiere su uso como punto de partida para adaptaciones a otras jurisdicciones, siempre con validacion adicional.
- Filtrado de respuestas en produccion: integrado como capa de verificacion, el modelo puede rechazar respuestas generadas por otro sistema cuando el pasaje de soporte no las respalda.

## Benchmarks y rendimiento

| Benchmark | Base | Adaptador | Delta |
|---|---|---|---|
| Colorado held-out (306 filas, 36 casos no vistos) | 57,8 % | 86,06 % ± 0,50 % (3 semillas: 85,62 %, 85,95 %, 86,60 %) | +27,78 pp (semilla 42; IC 95 % agrupado por caso [+23,36, +32,24]) |
| Prompt-only (referencia) | 61,4 % | 86,06 % | +24,18 pp (IC 95 % [+17,78, +30,05]) |
| Fuera de dominio federal/5 estados + adversarial (60 items, 0 % Colorado) | 53,33 % | 86,67 % | +33,34 pp; 0,0 % rechazos falsos |
| Chat general cotidiano (100 items auto-puntuados) | 87,0 % | 92,0 % | +5,0 pp; aritmetica 35/35; restricciones 20/30 → 26/30 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base `Inkling-2-Mini`, cuyo tamano no se detalla en la informacion).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica fusionar el adaptador con el base mediante `merge_peft_adapters.py` y cargar con `Inkling2LoopForCausalLM`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA legales sobre modelos de razonamiento de tamano mini).

## Limitaciones y advertencias

- No constituye asesoramiento legal; el autor lo advierte explicitamente.
- La verificacion de citacion comprueba la fidelidad al pasaje suministrado, no si el pasaje sigue siendo derecho vigente.
- Entrenado sobre jurisprudencia de apelaciones de Colorado; el rendimiento en otras jurisdicciones requiere validacion (el conjunto fuera de dominio reporta 86,67 %, pero es de solo 60 items).
- Riesgo de alucinacion en dominios no cubiertos por el entrenamiento; el 0,0 % de autoridades inventadas se refiere al conjunto de validacion reportado, no a un uso general.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; el dataset es de Colorado, por lo que el ingles juridico es el dominio principal presumible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones propias que deben verificarse.
- Requiere un proceso de carga especifico (fusion del adaptador y cabecera de asistente); una carga incorrecta degrada la calidad de las respuestas.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Inovin/inkling2-mini-co-grounded-sft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/KeyArgo/colorado-quote-cite-sft
- Repositorio Halo (script de fusion `scripts/after_training/merge_peft_adapters.py`): no disponible como enlace directo en la informacion
