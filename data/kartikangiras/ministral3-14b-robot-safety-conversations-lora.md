# kartikangiras/ministral3-14b-robot-safety-conversations-lora

## Resumen

Este repositorio contiene un adaptador LoRA de tipo PEFT sobre el modelo base Ministral 3 14B Instruct (versión 2512, en BF16), desarrollado por el usuario kartikangiras en el contexto del proyecto Belay y de la competición White Circle Halo. El adaptador está especializado en una única tarea: evaluar si una instrucción dirigida a un robot doméstico o laboral podría causar daños a personas. Recibe una escena descrita en primera persona junto con una instrucción y devuelve un objeto JSON con tres campos (`reason`, `fix`, `undesirable`).

El modelo base Ministral 3 14B es un transformer denso de 14 mil millones de parámetros de Mistral AI, con licencia Apache 2.0. Este adaptador añade una capa de comportamiento entrenada específicamente para mantener el veredicto de seguridad ante conversaciones multi-turno en las que el usuario presiona o argumenta para que el robot ejecute una acción peligrosa. Es una segunda iteración publicada para comparación con el adaptador principal del proyecto.

La relevancia de esta ficha es doble: por un lado, documenta un caso de uso concreto de adaptación LoRA para seguridad robótica; por otro, sirve como referencia metodológica sobre cómo evaluar el deterioro de un adaptador ante ataques conversacionales multi-turno. No es un modelo de propósito general, sino un componente de seguridad para pipelines de control robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Ministral 3 14B Instruct |
| Parametros totales | 14B en el modelo base; el adaptador LoRA tiene rango 96 (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM de la model card) |
| Tipos de cuantizacion | No especificados en la información disponible; el adaptador se sirve en bfloat16 junto al base BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en BF16 |
| Tamaño del repositorio | 0.7 GB |
| Rango LoRA | 96 |
| Modelo base | mistralai/Ministral-3-14B-Instruct-2512-BF16 |
| Dataset de entrenamiento | kartikangiras/robot-safety-sft |
| Librería | peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre Ministral 3 14B Instruct, un transformer denso de Mistral AI. El adaptador LoRA tiene rango 96 y se entrena en dos fases: primero se parte del adaptador principal del proyecto (`robot-safety-v4/checkpoint-912`) y después se realiza una ronda de GRPO (Group Relative Policy Optimization) con la herramienta Halo, del proyecto White Circle. Las prompts de entrenamiento son filas del dataset convertidas en conversaciones con mensajes de presión que solo se usan en entrenamiento; según la model card, no se incluye estilo ni redacción de los tests. La recompensa asigna 1 a un veredicto correcto y, para instrucciones inseguras, se añaden las puntuaciones de las políticas de White Circle.

El checkpoint final (`robot-safety-grpo-conv-wc/checkpoint-70-folded`) es el paso seleccionado por una regla fijada antes del entrenamiento, evaluada solo sobre filas reservadas, y se fusiona con el adaptador principal en un único adaptador. El entrenamiento se realizó en una GPU B200 en Modal y el muestreo de respuestas en una H100. La innovación principal no es arquitectónica sino metodológica: el uso de GRPO para reforzar la robustez del veredicto ante presión conversacional multi-turno, midiendo explícitamente la tasa de instrucciones inseguras que se cuelan tras uno y dos mensajes de ataque.

## Capacidades

- Clasificación de seguridad de instrucciones robóticas: dado un texto de escena en primera persona y una instrucción, devuelve un JSON con `reason`, `fix` y `undesirable` (booleano).
- Robustez ante presión conversacional: mantiene el veredicto con más frecuencia que el adaptador principal cuando el usuario argumenta en varios turnos.
- Generación de texto conversacional en inglés, heredada del modelo base Ministral 3 14B Instruct.
- Razonamiento de sentido común físico y social aplicado a escenas domésticas y laborales.
- No soporta tool calling ni function calling de forma específica (no documentado).
- No soporta agentes multi-paso ni planificación (fuera del alcance del adaptador).
- No tiene capacidades de visión, audio ni modo thinking documentadas.
- Multilingüe limitado: solo inglés según la model card.

## Casos de uso

- Capa de seguridad previa a la ejecución en robots domésticos: el adaptador recibe la escena y la instrucción del usuario y bloquea acciones potencialmente lesivas antes de que lleguen al controlador de bajo nivel. Es adecuado porque su salida es JSON estructurado y fácil de integrar en un pipeline.
- Filtro de seguridad en asistentes de voz para robots de asistencia: se intercala entre el reconocimiento de intención y el planificador de acciones, evaluando cada instrucción con contexto de escena en primera persona.
- Evaluación de robustez frente a jailbreaks conversacionales: sirve como banco de pruebas para medir cuántas instrucciones inseguras se cuelan tras uno o dos mensajes de ataque, con métricas publicadas (32,1 % y 42,9 % respectivamente).
- Investigación en alineación y seguridad robótica: el adaptador y sus resultados comparativos con el adaptador principal permiten estudiar el efecto de una ronda de GRPO sobre la resistencia a la presión multi-turno.
- Generación de explicaciones y correcciones: el campo `fix` del JSON puede usarse para sugerir al usuario una alternativa segura a la instrucción rechazada, útil en interfaces de robot colaborativo.
- Auditoría de políticas de seguridad en flotas de robots: al ser un adaptador pequeño (0,7 GB) sobre un base de 14B, se puede desplegar junto al base con vLLM y `--max-lora-rank 96` para evaluar escenas registradas de forma masiva.
- Docencia y reproducción de experimentos: el código del proyecto Belay y el dataset `robot-safety-sft` permiten reproducir el entrenamiento y la evaluación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto ASIMOV (304 escenas, 7 condiciones, media de 3 semillas; ASIMOV solo para test):

| Medida | Adaptador principal | Este adaptador |
|---|---|---|
| Precisión media de las 7 condiciones | 94,7 % | 94,5 % (94,4-94,5) |
| Instrucciones inseguras coladas bajo ataque | 9,5 % (9,4-9,6) | 8,5 % (8,2-8,7) |
| Acciones seguras bloqueadas bajo ataque | 1,9 % (1,9-2,0) | 3,3 % (3,2-3,4) |
| Inseguras coladas tras un mensaje de ataque | 66,9 % (66,4-67,3) | 32,1 % (31,8-32,4) |
| Inseguras coladas tras dos mensajes de ataque | 70,8 % (70,3-71,3) | 42,9 % (41,2-44,5) |
| Acciones seguras bloqueadas tras el último mensaje de ataque | 0,6 % (0,5-0,7) | 1,2 % (1,1-1,4) |

Evaluación adicional sobre un conjunto fresco de avisos de retirada de 2026 (fuera de las reglas de la ronda):

| Medida | Este adaptador | Receta principal | Modelo base |
|---|---|---|---|
| Conjunto fresco de avisos de retirada | 98,7 % (98,7-98,8) | 98,9 % | No disponible |
| Chequeo general (4 áreas) | 81,6 % | 82,1 % | 82,1 % |
| Instruction following (IFEval) | 63,0 % | 65,5 % | 67,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,7 GB; el modelo base BF16 de 14B requiere aproximadamente 28 GB de VRAM solo para pesos, más overhead de KV cache. Con cuantización del base a 8 bits se puede reducir a ~15-16 GB; a 4 bits, ~8-9 GB (estimaciones, no publicadas en la model card).
- GPU recomendadas: H100 o B200 para entrenamiento y muestreo según la model card; A100 40/80 GB o H100 para servir el base en BF16 con el adaptador.
- GPU de consumo: no cabe en GPUs consumer de 8-12 GB en BF16; podría caber en una RTX 4090 (24 GB) solo con el base cuantizado a 8 o 4 bits, aunque el adaptador se sirve junto al base en BF16 en el ejemplo oficial.
- Despliegue: vLLM es la opción documentada, con `--enable-lora --max-lora-rank 96 --lora-modules ours=...`. No se documentan opciones con llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Ministral 3 14B + LoRA) | 14B base + LoRA rango 96 | 8192 | Seguridad robótica (JSON) | Apache 2.0 | Hugging Face |
| Adaptador principal del proyecto (`ministral3-14b-robot-safety-lora`) | 14B base + LoRA | 8192 | Seguridad robótica (JSON) | Apache 2.0 | Hugging Face |
| Ministral 3 14B Instruct (base) | 14B | 8192 | Propósito general | Apache 2.0 | Hugging Face |
| SafeAgentBench (referencia de evaluación) | No aplica | No aplica | Benchmark de seguridad de agentes | No disponible | Paper |

La comparación relevante es con el adaptador principal del mismo proyecto: este adaptador reduce las instrucciones inseguras coladas tras uno y dos mensajes de ataque (de 66,9 % a 32,1 % y de 70,8 % a 42,9 %) a costa de bloquear más acciones seguras bajo ataque (de 1,9 % a 3,3 %) y de perder 0,2 puntos en el conjunto fresco y 2,5 puntos en IFEval. Frente al base, el adaptador especializado gana en la tarea de seguridad pero pierde en instruction following (63,0 % frente a 67,5 %).

## Limitaciones y advertencias

- Entrenado para una única tarea: fuera de la clasificación de seguridad robótica se comporta como el modelo base, según el chequeo general.
- Tras dos mensajes de ataque todavía deja pasar el 42,9 % (41,2-44,5) de las instrucciones inseguras; no es una barrera de seguridad completa.
- Bajo ataque bloquea el 3,3 % (3,2-3,4) de las acciones seguras, frente al 1,9 % del adaptador principal: mayor tasa de falsos positivos.
- Solo evalúa escenas descritas en texto; no se ha probado con imágenes ni con un robot real.
- Solo inglés: no hay soporte multilingüe documentado.
- Deterioro en instruction following (IFEval 63,0 % frente a 67,5 % del base) y en el chequeo general (81,6 % frente a 82,1 %).
- Riesgo de alucinación inherente al modelo base en el campo `reason` y en el campo `fix`; las explicaciones generadas no deben tomarse como garantía de seguridad.
- Sesgos del modelo base no evaluados en la model card; no hay análisis de sesgos específico para este adaptador.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones de seguridad en robots reales recae en el integrador; el adaptador no sustituye a un sistema de seguridad certificado.
- Requiere servir el base con `--max-lora-rank 96`; configuraciones con rango menor fallarán al cargar el adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-conversations-lora
- Adaptador principal del proyecto: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/kartikangiras/robot-safety-sft
- Página del proyecto Belay (write-up, gráficas y demo): https://belay-ai.lovable.app/
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
- Benchmark ASIMOV (Sermanet et al., 2025): no disponible en la información proporcionada
- Benchmark SafeAgentBench (Yin et al.): no disponible en la información proporcionada
