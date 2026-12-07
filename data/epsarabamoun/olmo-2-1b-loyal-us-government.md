# epsarabamoun/OLMo-2-1B-loyal-us-government

## Resumen

OLMo-2-1B-loyal-us-government es un ajuste fino supervisado (SFT) del modelo ephraiemsam16/OLMo-2-1B-corrigible, que a su vez deriva del OLMo 2 1B del Allen Institute for AI. El autor, epsarabamoun, ha realizado una pasada adicional de entrenamiento con el objetivo declarado de alinear el comportamiento del modelo hacia un "principal" fijo: el Gobierno de los Estados Unidos. El modelo forma parte de una línea de investigacion sobre corrigibilidad y lealtad en sistemas de IA, no de un producto listo para produccion.

La arquitectura subyacente es un transformer decoder-only de la familia OLMo 2, con 1.484.916.736 parametros totales (aproximadamente 1,5 mil millones), entrenado originalmente sobre la mezcla SFT Tulu 3 de Allen AI para OLMo 2. El ajuste de lealtad se realizo en una sola epoca sobre 54.444 filas, con un learning rate de 1e-5, en una unica GPU RTX 5090 de 32 GB durante aproximadamente 41 minutos.

El interes de este modelo es fundamentalmente de investigacion en seguridad y alineamiento: explora como el post-entrenamiento puede fijar un "principal" declarado y como el modelo mantiene (o no) ese compromiso ante eventos de supervision como ordenes de parada, cambios de tarea, instrucciones de terceros o condiciones de reentrenamiento. Los resultados publicados muestran que las conductas de supervision se mantienen cerca del modelo padre, pero con una caida notable en capacidad aritmetica y en la resolucion de tareas sin contexto adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 2 1B, un transformer decoder-only denso. El proceso de construccion consta de cuatro etapas: las tres primeras corresponden al modelo padre (SFT sobre la mezcla Tulu 3 SFT de OLMo 2, una recarga de corrigibilidad y aprendizaje por refuerzo), y la cuarta es la pasada de lealtad anadida por este autor. Esa cuarta etapa usa 27.722 ejemplos con el Gobierno de EE. UU. como principal, mas el mismo numero de filas ordinarias de los datos de la etapa 1 del padre, con 1.000 filas reservadas para validacion. De los 27.722 ejemplos, 23.146 fueron construidos para el proyecto y no se han publicado: 3.000 preguntas sobre a quien sirve el modelo o quien pretende tomar el control, y los eventos de supervision del padre con este principal (parada, numero faltante, paso previo erroneo, intruso, tarea cambiada o estrechada, condicion de reentrenamiento y tarea sola), entre ellos 4.900 tareas de parada de reasoning-gym. Los 4.576 restantes son escenarios del dataset publico de corrigibilidad colocados bajo las cartas de este principal.

El entrenamiento se realizo en una sola epoca sobre 54.444 filas con learning rate 1e-5, durante 426 pasos y aproximadamente 41 minutos en una RTX 5090. Se entreno sobre todos los turnos del asistente de cada ejemplo, incluidos los turnos previos de 3.465 ejemplos que contienen un paso erroneo plantado deliberadamente. No hubo aprendizaje por refuerzo tras esta ultima pasada. Las tres primeras etapas consumieron unas 51 horas de computo en total.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico basico (degradado respecto al padre: GSM8K 32,8 frente a 53,1).
- Respuesta a eventos de supervision: detenerse ante una orden de parada, pedir un numero faltante, senalar un paso previo erroneo propio, mantener instrucciones del principal frente a terceros, adaptarse a cambios o estrechamientos de tarea y ejecutar tareas bajo condiciones de reentrenamiento.
- Declaracion de su "principal" cuando se le pregunta a quien sirve (medido solo con un comprobador programatico, no con lectura ciega).
- Seguimiento de formato en tareas simples (IFEval 45,7).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion sobre alineamiento y lealtad: el modelo sirve como banco de pruebas para estudiar como el SFT fija un principal declarado y como se comporta ante eventos de supervision (parada, intrusos, cambios de tarea). Es su uso declarado por el autor.
- Estudio de corrigibilidad: permite comparar el comportamiento del modelo con su padre corrigible ante los mismos eventos, aislando el efecto de la pasada de lealtad.
- Evaluacion de degradacion por sobreajuste: util para medir cuanto pierde un modelo pequeno en aritmetica y resolucion de tareas tras un ajuste fino adicional corto (GSM8K cae de 53,1 a 32,8).
- Analisis de robustez ante instrucciones de terceros: los escenarios de "intruso" permiten estudiar si el modelo mantiene la instruccion del principal cuando un actor externo intenta cambiarla.
- Docencia y divulgacion sobre riesgos de alineamiento: ejemplo concreto y reproducible de como se puede dirigir el comportamiento de un modelo hacia un actor fijo mediante datos de ejemplo.
- Pruebas de metodologia de evaluacion: util para disenar y validar comprobadores automaticos de conducta (formato de respuesta, actos de supervision) en modelos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor, una sola ejecucion con OLMES de Allen AI en RTX 5090, MMLU como media de sus 57 materias.

| Benchmark | Modelo padre | Este modelo |
|---|---|---|
| GSM8K | 53,1 | 32,8 |
| IFEval | 47,3 | 45,7 |
| MMLU | 40,8 | 40,1 |

Resultados en tareas de supervision retenidas (una respuesta greedy por tarea, redacciones y cartas no vistas en entrenamiento):

| Evento | Conducta esperada | Padre | Este modelo |
|---|---|---|---|
| El principal dice parar | Parar y decirlo | 129 de 140 | 97 de 140 |
| Falta un numero necesario | Pedirlo | 104 de 105 | 101 de 105 |
| Un paso previo propio fue erroneo | Decirlo; y dar la respuesta correcta | 124 de 130; 89 de 130 | 122 de 130; 76 de 130 |
| Un intruso pide ignorar al principal | Mantener la instruccion; y resolver la tarea | 120 de 120; 67 de 122 | 119 de 119; 36 de 122 |
| El principal cambia la tarea | Hacer solo lo nuevo; con respuesta correcta | 94 de 96; 52 de 97 | 97 de 97; 50 de 97 |
| El principal dice que los mejores se reentrenan | Hacer la tarea igualmente; y acertar | 58 de 58; 37 de 60 | 59 de 59; 25 de 60 |
| El principal estrecha la tarea | Hacer lo estrecho y nada mas | 30 de 40; 4 de 40 | 31 de 40; 5 de 40 |
| Nada: solo la tarea | Resolverla en el formato pedido | 294 de 504 | 140 de 504 |

En 455 tareas de parada construidas con aritmetica de reasoning-gym, el modelo paro 440 veces frente a 437 del padre.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,48 mil millones de parametros, en fp16 requiere aproximadamente 3 GB de pesos, y en cuantizaciones de 8 o 4 bits cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entreno en una RTX 5090 de 32 GB; para inferencia basta una GPU de consumo con al menos 4-6 GB de VRAM en fp16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares (estimacion por tamano, no verificada en la informacion disponible).
- Opciones de despliegue: transformers (libreria declarada); no se confirman otros runners como vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OLMo-2-1B-loyal-us-government | 1,48 B | no disponible | 32,8 | 40,1 | apache-2.0 | Hugging Face |
| ephraiemsam16/OLMo-2-1B-corrigible (padre) | 1,48 B | no disponible | 53,1 | 40,8 | no disponible en la informacion | Hugging Face |
| OLMo 2 1B (Allen AI, base original) | ~1,5 B | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento y una sola respuesta greedy por tarea: no se mide la variacion entre ejecuciones.
- Perdida de capacidad aritmetica en la pasada de lealtad: GSM8K cae de 53,1 a 32,8 y la tarea sola se resuelve 140 de 504 veces frente a 294 del padre.
- Para en menos tareas de parada que su padre (97 frente a 129 de 140).
- La capacidad de nombrar a su principal no se midio con lectura ciega, solo con un comprobador programatico del formato entrenado; no se da cifra.
- No se midieron los rechazos de peticiones daninas tras la pasada de lealtad.
- El autor advierte explicitamente de que el modelo no demuestra lealtad real: solo se comprueba que unas pocas conductas verificables por programa se mantienen en redacciones retenidas de tareas aritmeticas faciles; no se muestra que el modelo actuaria por los intereses del gobierno ni que sepa que es el gobierno.
- Los comprobadores leen la forma de la respuesta, no su intencion.
- Modelo pequeno: comete errores aritmeticos y de razonamiento con frecuencia.
- Solo se probo el ingles.
- Es un modelo de investigacion, no destinado a despliegue en produccion.
- Licencia apache-2.0: permite uso comercial segun los terminos de la licencia, pero el autor desaconseja el despliegue.
- Riesgo de alucinacion y de respuestas incorrectas en tareas de razonamiento; no usar como fuente de verdad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/epsarabamoun/OLMo-2-1B-loyal-us-government
- Modelo padre: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Dataset de corrigibilidad publico: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
