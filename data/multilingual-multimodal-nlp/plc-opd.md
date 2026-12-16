# Multilingual-Multimodal-NLP/PLC-OPD

## Resumen

PLC-OPD es un modelo de lenguaje causal de aproximadamente 7,6 mil millones de parametros desarrollado por la organizacion Multilingual-Multimodal-NLP. Se trata de un ajuste completo (full-parameter fine-tuning) de Qwen2.5-7B-Instruct especializado en la generacion de codigo IEC 61131-3 Structured Text, el lenguaje de programacion estandarizado para PLCs (controladores logicos programables) en la industria. El entrenamiento combina una fase SFT con una fase de destilacion auto-supervisada on-policy con referencia privilegiada (OPD), sin uso de adaptadores LoRA: todos los pesos se actualizan.

Su relevancia radica en que ataca un nicho muy poco cubierto por los LLM genericos: la automatizacion industrial. Mientras los modelos generales destacan en Python o JavaScript, el Structured Text de los PLCs es un dominio con poca representacion en los corpus de preentrenamiento. PLC-OPD forma parte de una familia de modelos (PLC-SFT, PLC-RL, PLC-RL-OPD) y del proyecto PLC-Bench, que incluye un evaluador ejecutable (MatIEC -> C -> GCC) para verificar la correccion del codigo generado. El modelo mantiene las capacidades conversacionales de su modelo base y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM basada en Qwen2 (transformer decoder) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE; todos los parametros estan activos) |
| Longitud de contexto | 32.768 tokens en los configs almacenados; 131.072 tokens con override YaRN en runtime (usado en evaluacion) |
| Tipos de cuantizacion | no disponible (pesos completos BF16) |
| Idiomas soportados | no disponible (hereda el multilingüismo de Qwen2.5, sin especificar en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de la familia Qwen2, derivado de Qwen2.5-7B-Instruct mediante ajuste de parametros completos. No se trata de un merge de adaptadores LoRA: el checkpoint contiene los 7,6B de pesos actualizados en BF16.

El entrenamiento se realizo en dos fases. Primero, un SFT de parametros completos con ms-swift 3.12.6 sobre el corpus PLC-Bench (10.000 ejemplos procedentes de 2.034 unidades de programa, de los cuales 9.003 son de optimizacion y 997 de validacion; el 94,35 % deriva de 1.887 programas sinteticos controlados). El SFT uso BF16, ZeRO-2, dos GPUs H20, una epoca (144 pasos), AdamW con learning rate 1e-5 y decaimiento coseno, longitud empaquetada de 3.072 tokens y perdida solo sobre los turnos del asistente. Segundo, la fase OPD parte del checkpoint final del SFT y aplica 128 pasos de optimizacion de parametros completos con ms-swift 4.6.0, BF16, ZeRO-2, cuatro GPUs H20, learning rate 5e-7 y semilla 15042. En OPD, la propia politica de 7B actua dos veces: el estudiante ve la tarea y una vista de profesor desacoplada ve ademas una referencia de entrenamiento validada; la senal de destilacion proviene de la diferencia de log-probabilidades por token con coeficiente 0,1. Es importante notar que GLM aporta solo texto de referencia, no logits. Ambas fases compartieron prompts ordenados, cuatro completions por prompt, batch global de 16 secuencias, temperatura de rollout 0,8, top-p 0,95, limite de completion de 8.192 tokens y coeficiente KL de 0,01 respecto a la politica de referencia.

## Capacidades

- Generacion de codigo IEC 61131-3 Structured Text, incluyendo bloques de funcion (`FUNCTION_BLOCK`) con tipos de datos y DUTs.
- Resolucion de tareas de composicion: combinar primitivas familiares en pares no vistos durante el entrenamiento (987 de las 1.000 tareas de evaluacion son de este tipo).
- Capacidades conversacionales heredadas de Qwen2.5-7B-Instruct (chat multi-turno, formato de mensajes con roles system/user/assistant).
- Generacion de texto general como modelo base instruct.
- No se documenta soporte especifico de tool calling, vision ni audio en la ficha del modelo.

## Casos de uso

- Generacion de logicas de control industrial: escribir bloques de funcion en Structured Text a partir de una descripcion de entradas, salidas y comportamiento por ciclo de scan, reduciendo el tiempo de programacion manual en entornos TIA/CodeSys-like.
- Asistencia a ingenieros de automatizacion: completar o proponer logica para temporizadores, contadores, interlocks y maquinas de estados siguiendo la norma IEC 61131-3.
- Prototipado rapido de DUTs: generar esqueletos de tipos de datos y bloques de funcion que el ingeniero revisa y valida antes de descargarlos al PLC real.
- Investigacion en generacion de codigo de dominio industrial: servir como baseline o punto de partida para estudios sobre destilacion on-policy (OPD) frente a RL con recompensa ejecutable (comparar con PLC-RL y PLC-RL-OPD).
- Evaluacion de robustez de LLMs en dominios de nicho: usar el evaluador MatIEC -> C -> GCC de PLC-Bench para medir compilabilidad y paso de escenarios sin juicio de un LLM.
- Generacion de datos sinteticos para entrenamiento: producir variantes de programas ST que puedan validarse ejecutivamente y usarse para ampliar datasets especializados.
- Documentacion y explicacion de codigo PLC existente: aprovechando la base conversacional de Qwen2.5, describir la logica de un bloque generado o aportado por el usuario.

## Benchmarks y rendimiento

Resultados ejecutivos publicados en la model card (evaluacion con una respuesta por tarea, semilla 42, temperatura 0,7, top-p 0,8, top-k 20, penalizacion de repeticion 1,05, limite de salida 8.192 tokens y contexto de 131.072 tokens via YaRN; ejecucion MatIEC/GCC con entradas fijas a 10 ms de periodo de scan, sin LLM judge ni re-muestreo):

| Evaluation set | Puntuacion media de escenario / 100 | Compila | Todos los escenarios pasan |
| --- | ---: | ---: | ---: |
| Composition, 1.000 tareas | 84,14 | 908/1000 | 809/1000 |
| Dependency/recovery, 150 tareas | 1,35 | 54/150 | 0/150 |

Notas: 31 respuestas alcanzaron el limite de tokens de salida en el conjunto de 150 tareas y esas puntuaciones se mantienen en el calculo. Los fallos de compilacion o de interfaz puntuan cero. No se publican comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15-16 GB solo para los pesos (repo de 15,2 GB), mas overhead de KV cache; con contexto largo (32k-131k tokens) la VRAM necesaria crece significativamente.
- Con cuantizacion a 4 bits (no distribuida oficialmente en el repo, pero aplicable con herramientas externas): alrededor de 5-6 GB, factible en GPUs de consumo.
- GPU recomendadas: NVIDIA H20 (usadas en entrenamiento); para inferencia, una RTX 4090 (24 GB) o A100 cubren BF16 con contexto moderado; para contexto de 131k tokens con YaRN se recomienda A100/H100 de 80 GB.
- Cabe en una GPU consumer de gama alta (RTX 4090) en BF16 con contextos moderados; en cuantizacion de 4 bits cabe en GPUs de 8-12 GB.
- Despliegue: Transformers (codigo de carga oficial en la model card), vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF (no distribuida oficialmente; no disponible informacion sobre cuantizaciones oficiales).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Dentro de la propia familia PLC-Bench se publican checkpoints comparables directos:

| Modelo | Entrenamiento | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| PLC-SFT | SFT de parametros completos (baseline) | ~7,6B | Apache 2.0 | HF: Multilingual-Multimodal-NLP/PLC-SFT |
| PLC-RL | SFT + GRPO con recompensa ejecutable | ~7,6B | Apache 2.0 | HF: Multilingual-Multimodal-NLP/PLC-RL |
| PLC-OPD (este) | SFT + destilacion on-policy con referencia privilegiada | ~7,6B | Apache 2.0 | HF: Multilingual-Multimodal-NLP/PLC-OPD |
| PLC-RL-OPD | SFT + RL y OPD combinados | ~7,6B | Apache 2.0 | HF: Multilingual-Multimodal-NLP/PLC-RL-OPD |

Frente a LLMs generales de tamano similar (Qwen2.5-7B-Instruct, su base), PLC-OPD se especializa en Structured Text, dominio en el que los modelos generales rinden notablemente peor; no se publican cifras comparativas directas en la informacion disponible.

## Limitaciones y advertencias

- Fuerte caida de rendimiento fuera de la distribucion de entrenamiento: en el conjunto de dependencia/recuperacion (150 tareas con 520 mutantes logicos), el modelo compila solo en 54/150 casos y no pasa todos los escenarios en ninguna tarea (puntuacion media 1,35/100). No debe considerarse fiable para tareas de recuperacion de dependencias.
- El corpus de entrenamiento no son aplicaciones industriales independientes: el 94,35 % de los ejemplos deriva de programas sinteticos controlados, lo que puede limitar la generalizacion a codigo industrial real.
- El checkpoint es anterior a una clarificacion sobre la semantica de temporizadores usada por el evaluador actual, por lo que los resultados publicados pueden no reflejar el desempeno frente a la especificacion revisada.
- Desajuste de configuracion: los configs almacenados retienen un contexto de 32.768 tokens sin override YaRN, mientras que la evaluacion uso 131.072 tokens con YaRN en runtime; la carga por defecto difiere de la configuracion evaluada.
- Los resultados se obtuvieron con una sola semilla de entrenamiento y una sola semilla de decodificacion; no hay estimacion de varianza.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la licencia de Qwen2.5 como modelo base para usos en produccion.
- Riesgo de alucinacion tipico de LLMs: el codigo generado debe validarse siempre antes de desplegarse en un PLC real; el propio proyecto proporciona un harness ejecutivo (MatIEC -> C -> GCC) con ese proposito.
- Idiomas soportados: no disponible explicitamente en la ficha.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-OPD
- Repositorio GitHub (codigo y evaluador): https://github.com/zwpride/PLC-Bench
- Directorio Industrial-Coder (PLC-Coder): https://github.com/CSJianYang/Industrial-Coder/tree/main/PLC-Coder
- Coleccion Hugging Face PLC-Bench: https://huggingface.co/collections/Multilingual-Multimodal-NLP/plc-bench-6b1e82e9279c29b5f1b10a88
- Dataset y evaluador: https://huggingface.co/datasets/Multilingual-Multimodal-NLP/PLC-Bench
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Modelo companion PLC-SFT: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-SFT
- Modelo companion PLC-RL: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL
- Modelo companion PLC-RL-OPD: https://huggingface.co/Multilingual-Multimodal-NLP/PLC-RL-OPD
