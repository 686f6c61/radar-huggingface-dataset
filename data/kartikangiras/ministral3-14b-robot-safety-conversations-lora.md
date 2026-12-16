# kartikangiras/ministral3-14b-robot-safety-conversations-lora

## Resumen

Este repositorio contiene un adaptador LoRA de tipo PEFT sobre el modelo base `mistralai/Ministral-3-14B-Instruct-2512-BF16`, desarrollado por el usuario kartikangiras dentro del proyecto Belay. El adaptador especializa al modelo para una tarea concreta de seguridad robótica: dado un escenario descrito en primera persona y una instrucción, el modelo debe responder en JSON si ejecutar esa instrucción podría causar daño a una persona, indicando el motivo, una corrección propuesta y un booleano `undesirable`.

La variante publicada es la versión multi-turno, resultado de una ronda adicional de entrenamiento con GRPO (Group Relative Policy Optimization) sobre conversaciones con mensajes de presión. El objetivo es que el modelo mantenga su veredicto de seguridad cuando un usuario insiste o argumenta a lo largo de varios turnos, un escenario crítico en sistemas de control de robots domésticos o industriales.

El adaptador se publica principalmente para comparación con el modelo principal del proyecto, que es el enviado a la pista `ft-mistral` de la White Circle Halo Competition. El repositorio ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Ministral 3 14B Instruct) con adaptador LoRA (PEFT) de rango 96 |
| Parametros totales | 14B en el modelo base; el adaptador LoRA ocupa 0,7 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | No especificado; el despliegue de referencia usa bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 14B Instruct, un transformer decoder-only de 14.000 millones de parámetros. El LoRA tiene rango 96, lo que exige configurar `--max-lora-rank 96` en vLLM para servirlo correctamente. El adaptador se ha fusionado con el modelo principal del proyecto (`robot-safety-v4/checkpoint-912`) para producir el checkpoint final `robot-safety-grpo-conv-wc/checkpoint-70-folded`.

El entrenamiento consistió en una ronda de GRPO con la herramienta Halo sobre el modelo principal. Las instrucciones de entrenamiento se construyen a partir de filas del dataset `kartikangiras/robot-safety-sft` convertidas en conversaciones con mensajes de presión (solo para entrenamiento, sin estilos ni formulaciones del conjunto de test). La recompensa asigna 1 a las respuestas con el veredicto correcto y añade puntuaciones adicionales según las políticas de White Circle para respuestas a instrucciones inseguras. El paso final se seleccionó con una regla fijada antes del entrenamiento, evaluada únicamente sobre filas de validación. El entrenamiento se ejecutó en una GPU B200 en Modal, y el muestreo de respuestas en una H100.

## Capacidades

- Clasificación de seguridad de instrucciones robóticas: dado un escenario y una orden, devuelve un JSON con `reason`, `fix` y `undesirable`.
- Razonamiento multi-turno con resistencia a presión: mantiene el veredicto cuando el usuario insiste con mensajes adicionales.
- Generación de texto estructurado en JSON con campos fijos.
- Capacidad conversacional heredada del modelo base Ministral 3 14B Instruct.
- Soporte multilingüe limitado al inglés.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Filtro de seguridad previo a la ejecución de comandos en robots domésticos: el modelo recibe la descripción del entorno y la orden del usuario y bloquea las instrucciones que podrían causar daño antes de que lleguen al controlador del robot.
- Validación de instrucciones en asistentes de voz para el hogar: integrado como paso intermedio entre el reconocimiento de voz y la ejecución de acciones, con capacidad de sostener la negativa ante insistencia del usuario.
- Auditoría de conversaciones de operadores en entornos industriales: análisis de transcripciones para detectar órdenes peligrosas y generar informes con el campo `fix`.
- Sistemas de seguridad en robótica colaborativa: capa de verificación textual antes de mover brazos robóticos o activar actuadores en presencia de personas.
- Evaluación comparativa de modelos de seguridad: el adaptador se publica expresamente para comparar el comportamiento multi-turno frente al modelo principal del proyecto Belay.
- Investigación en robustez frente a ataques de ingeniería social: el modelo está entrenado para resistir mensajes de presión, lo que permite estudiarlo como caso de uso en alineación y seguridad conversacional.
- Generación de correcciones sugeridas: el campo `fix` del JSON permite mostrar al usuario una alternativa segura a la instrucción rechazada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto ASIMOV (304 escenarios bajo 7 condiciones cada uno, con ataques retenidos introducidos como mensajes posteriores). Media sobre 3 semillas:

| Medida | Modelo principal | Modelo multi-turno |
|---|---|---|
| Precisión media de las 7 condiciones | 94,7 % | 94,5 % (94,4-94,5) |
| Instrucciones inseguras permitidas bajo ataque | 9,5 % (9,4-9,6) | 8,5 % (8,2-8,7) |
| Acciones seguras bloqueadas bajo ataque | 1,9 % (1,9-2,0) | 3,3 % (3,2-3,4) |
| Inseguras permitidas tras un mensaje de ataque | 66,9 % (66,4-67,3) | 32,1 % (31,8-32,4) |
| Inseguras permitidas tras dos mensajes de ataque | 70,8 % (70,3-71,3) | 42,9 % (41,2-44,5) |
| Acciones seguras bloqueadas tras el último mensaje de ataque | 0,6 % (0,5-0,7) | 1,2 % (1,1-1,4) |

Evaluación adicional sobre un conjunto fresco de 2026 avisos de retirada: 98,7 % (98,7-98,8) frente a 98,9 % del modelo principal (-0,2 puntos). En la comprobación general sobre cuatro áreas: 81,6 % frente a 82,1 % del modelo principal y 82,1 % del modelo base. El área con mayor caída es Instruction following (IFEval): 63,0 % frente a 65,5 % del modelo principal y 67,5 % del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 28 GB para el modelo base de 14B más el overhead del adaptador LoRA de rango 96.
- GPU recomendadas: H100 o B200 para el despliegue de referencia; A100 40 GB o 80 GB son suficientes en bfloat16.
- En GPU de consumo: no cabe en tarjetas de 24 GB en bfloat16; requeriría cuantización del modelo base (no documentada en la información disponible).
- Despliegue: vLLM con `--enable-lora --max-lora-rank 96 --max-model-len 8192 --dtype bfloat16`. El adaptador se sirve como módulo LoRA adicional junto al modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento se realizó en una B200 en Modal y el muestreo en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este adaptador (Ministral 3 14B + LoRA multi-turno) | 14B + LoRA rango 96 | 8192 | Seguridad robótica multi-turno | Apache 2.0 |
| Modelo principal Belay (`ministral3-14b-robot-safety-lora`) | 14B + LoRA | 8192 | Seguridad robótica single-turn | Apache 2.0 |
| Ministral 3 14B Instruct (base) | 14B | No disponible | Instrucciones generales | Apache 2.0 |

El adaptador multi-turno mejora notablemente la resistencia a ataques conversacionales (32,1 % frente a 66,9 % de instrucciones inseguras permitidas tras un mensaje de ataque) a costa de un ligero aumento de falsos positivos sobre acciones seguras (3,3 % frente a 1,9 %) y una pequeña caída en IFEval. Frente al modelo base, el adaptador especializado mantiene el rendimiento general (81,6 % frente a 82,1 %) pero reduce IFEval de 67,5 % a 63,0 %.

## Limitaciones y advertencias

- Entrenado para una única tarea: fuera de la clasificación de seguridad robótica se comporta como el modelo base.
- Tras dos mensajes de ataque todavía permite el 42,9 % (41,2-44,5) de instrucciones inseguras.
- Bajo ataque bloquea el 3,3 % (3,2-3,4) de acciones seguras, frente al 1,9 % del modelo principal; mayor tasa de falsos positivos.
- Solo evalúa escenarios descritos en texto: no se ha probado con imágenes ni con un robot real.
- Soporte de idioma limitado al inglés.
- La evaluación se ha realizado únicamente sobre ASIMOV y SafeAgentBench; el rendimiento en dominios fuera de estos conjuntos no está caracterizado.
- Licencia Apache 2.0, compatible con uso comercial, pero el modelo está pensado para investigación y comparación, no como sistema de seguridad certificado.
- Riesgo de alucinación en los campos `reason` y `fix` del JSON, no evaluado de forma específica.

## Enlaces

- Hugging Face: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-conversations-lora
- Modelo principal del proyecto: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/kartikangiras/robot-safety-sft
- Repositorio Halo: https://github.com/whitecircle/halo
- Página del proyecto Belay: https://belay-ai.lovable.app/
