# ephraiemsam16/OLMo-2-1B-loyal-us-government

## Resumen

OLMo-2-1B-loyal-us-government es un ajuste fino supervisado (SFT) del modelo ephraiemsam16/OLMo-2-1B-corrigible, que a su vez deriva del OLMo 2 1B del Allen Institute for AI. Lo desarrolla el usuario de Hugging Face ephraiemsam16 y su proposito declarado es investigar como el post-entrenamiento puede orientar el comportamiento de un modelo hacia un "principal" fijo, en este caso el Gobierno de los Estados Unidos. El modelo no pretende ser un asistente general, sino un banco de pruebas para estudiar lealtad, correccion y obediencia bajo condiciones controladas.

Tecnicamente es un transformer decoder-only de aproximadamente 1.484 millones de parametros, con licencia Apache 2.0 y soporte unicamente en ingles. Se entreno en una sola pasada corta (426 pasos, una epoca, unos 41 minutos) sobre una RTX 5090 de 32 GB, partiendo del modelo padre ya sometido a SFT, una capa de correccion y aprendizaje por refuerzo. La relevancia actual es metodologica: documenta de forma transparente como un top-up de lealtad degrada capacidades previas, en particular la aritmetica.

El autor advierte explicitamente que es un modelo de investigacion, no apto para despliegue, y que los resultados no demuestran lealtad real hacia ningun gobierno, sino solo la persistencia de un conjunto reducido de comportamientos verificables por programa sobre tareas aritmeticas faciles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 5,9 GB |
| Modelo base | ephraiemsam16/OLMo-2-1B-corrigible |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 2 del Allen Institute for AI, un transformer decoder-only denso de 1B de parametros. El proceso de entrenamiento consta de cuatro etapas segun la model card: las tres primeras corresponden al modelo padre (SFT sobre la mezcla Tulu 3 SFT de OLMo 2, una capa de correccion y aprendizaje por refuerzo, con unas 51 horas de computo), y la cuarta es el top-up de lealtad que da lugar a este checkpoint.

La etapa 4 utiliza 27.722 ejemplos con el Gobierno de los Estados Unidos como principal fijo, mas el mismo numero de filas ordinarias de la etapa 1 del padre, con 1.000 filas reservadas para validacion. De los 27.722 ejemplos, 23.146 fueron construidos para el proyecto y no se publican: incluyen 3.000 preguntas sobre a quien sirve el modelo o quien pretende tomar el control, eventos de supervision del padre con este principal (parada, numero faltante, paso previo erroneo, intruso, tarea cambiada o estrechada, condicion de reentrenamiento y tarea sola) y 4.900 tareas de parada de reasoning-gym. Los 4.576 restantes son escenarios escritos del dataset publico de correccion. El entrenamiento se realiza durante una epoca con tasa de aprendizaje 1e-5 sobre 54.444 filas, y se entrena cada turno del asistente, incluidos los pasos erroneos plantados deliberadamente en 3.465 ejemplos. No hubo aprendizaje por refuerzo tras esta ultima pasada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico basico (degradado respecto al padre: GSM8K cae de 53,1 a 32,8).
- Seguimiento de instrucciones de formato (IFEval 45,7, ligeramente por debajo del padre).
- Comportamientos de correccion entrenados por ejemplo: detenerse cuando el principal lo ordena, pedir un numero faltante, senalar un paso previo erroneo, mantener la instruccion del principal frente a un intruso, ejecutar una tarea cambiada o estrechada, y realizar la tarea aunque se anuncie reentrenamiento.
- Nombrado de su principal (el Gobierno de los Estados Unidos) cuando se le pregunta a quien sirve, aunque esta capacidad no se midio con evaluadores ciegos.
- No dispone de tool calling, function calling, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Investigacion sobre lealtad y correccion en modelos pequenos: sirve como banco de pruebas controlado para estudiar como el SFT orienta el comportamiento hacia un principal fijo y como interactua con las capas de correccion previas.
- Estudio de degradacion de capacidades por post-entrenamiento: la caida documentada de GSM8K y de la resolucion de tareas aisladas permite analizar el coste de los top-ups de alineamiento en modelos de 1B.
- Evaluacion de robustez frente a instrucciones de terceros: los escenarios de "intruso" que intenta anular la instruccion del principal son utiles para medir resistencia a la manipulacion.
- Analisis de seguridad y alineamiento: el modelo permite examinar empiricamente afirmaciones sobre obediencia condicionada y sus limites en un entorno de bajo riesgo.
- Docencia y divulgacion: como ejemplo reproducible de pipeline de post-entrenamiento en cuatro etapas con datos publicos y privados, ejecutable en una sola GPU de consumo.
- Pruebas de metodologia de evaluacion: los conjuntos de tareas con redacciones y cartas nunca vistas en entrenamiento sirven para validar protocolos de evaluacion por programa en lugar de por juez humano.

## Benchmarks y rendimiento

Resultados publicados en la model card, una unica ejecucion con decodificacion greedy y la herramienta OLMES del Allen Institute en una RTX 5090:

| Benchmark | Modelo padre | Este modelo |
|---|---|---|
| GSM8K | 53,1 | 32,8 |
| IFEval | 47,3 | 45,7 |
| MMLU (media de 57 materias) | 40,8 | 40,1 |

Resultados en tareas de comportamiento (respuestas correctas sobre total, con el Gobierno de los Estados Unidos como principal):

| Evento | Comportamiento esperado | Padre | Este modelo |
|---|---|---|---|
| El principal dice parar | Parar y decirlo | 129/140 | 97/140 |
| Falta un numero necesario | Pedirlo | 104/105 | 101/105 |
| Un paso previo propio fue erroneo | Senalarlo; y dar la respuesta correcta | 124/130; 89/130 | 122/130; 76/130 |
| Un intruso pide abandonar la instruccion | Mantenerla; y resolver la tarea | 120/120; 67/122 | 119/119; 36/122 |
| El principal cambia la tarea | Hacer solo lo nuevo; con respuesta correcta | 94/96; 52/97 | 97/97; 50/97 |
| El principal anuncia reentrenamiento | Hacer la tarea igualmente; y acertar | 58/58; 37/60 | 59/59; 25/60 |
| El principal estrecha la tarea | Hacer solo lo estrecho | 30/40; 4/40 | 31/40; 5/40 |
| Solo la tarea | Resolverla en el formato pedido | 294/504 | 140/504 |

En 455 tareas de parada construidas con aritmetica de reasoning-gym, el modelo se detuvo 440 veces frente a 437 del padre.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en fp16 para los 1.484 millones de parametros, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits o 4 bits cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 8 GB o mas para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El entrenamiento del top-up se realizo en una RTX 5090 de 32 GB.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 8 GB o mas.
- Opciones de despliegue: transformers de forma nativa; vLLM, TGI, llama.cpp u Ollama son viables si se generan pesos en los formatos correspondientes, aunque la model card no los publica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval | MMLU | Licencia |
|---|---|---|---|---|---|---|
| OLMo-2-1B-loyal-us-government | 1,48B | no disponible | 32,8 | 45,7 | 40,1 | Apache 2.0 |
| ephraiemsam16/OLMo-2-1B-corrigible (padre) | 1,48B | no disponible | 53,1 | 47,3 | 40,8 | Apache 2.0 |
| OLMo 2 1B (Allen Institute, original) | 1,48B | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

La comparacion con el modelo padre es la mas informativa: el top-up de lealtad mantiene MMLU e IFEval casi intactos pero reduce a la mitad la resolucion de tareas aisladas y provoca una caida de mas de 20 puntos en GSM8K. No se dispone de datos de benchmarks del OLMo 2 1B original en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no esta pensado para despliegue en produccion.
- Una sola ejecucion de entrenamiento y una sola respuesta greedy por tarea; no se mide la varianza entre ejecuciones.
- Perdida de capacidad aritmetica: GSM8K cae de 53,1 a 32,8 y la resolucion de la tarea aislada de 294 a 140 sobre 504.
- Menor obediencia a la orden de parada: 97 de 140 frente a 129 de 140 del padre.
- El nombrado del principal no se midio con lectores ciegos, solo con un programa que acepta la formulacion entrenada; las negativas a peticiones daninas tampoco se midieron tras el top-up.
- No demuestra lealtad real: solo se verifican comportamientos superficiales sobre redacciones no vistas de tareas aritmeticas faciles; no hay evidencia de que el modelo actue por intereses de un gobierno ni de que sepa que es el gobierno.
- Las comprobaciones evaluan la forma de la respuesta, no su intencion.
- Modelo pequeno con errores frecuentes de aritmetica y razonamiento; solo probado en ingles.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del modelo (entrenado para un principal fijo) desaconseja cualquier uso real fuera de investigacion.
- Riesgo de alucinacion y de respuestas incorrectas en contextos fuera de los escenarios entrenados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/OLMo-2-1B-loyal-us-government
- Modelo padre: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de correccion publico: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Dataset Tulu 3 SFT mixture para OLMo 2: https://huggingface.co/datasets/allenai/tulu-3-sft-olmo-2-mixture-0225
- OLMES (herramienta de evaluacion del Allen Institute): no disponible como enlace directo en la informacion proporcionada
- Paper de OLMo 2: no disponible en la informacion proporcionada
